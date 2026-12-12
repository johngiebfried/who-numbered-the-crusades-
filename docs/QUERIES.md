# Querying the data

The CSV files can be queried in place with [DuckDB](https://duckdb.org), no database to build: `pip install duckdb`, then `duckdb` at the repository root (or `python3 -c "import duckdb; print(duckdb.sql('...'))"`). Read every file with `all_varchar=true` so ids and mixed cells stay as written; cast where you need numbers. The SQL recipes below were run against the data on 12 December 2026 (data model v2 with the referents layer).

Four things to know before writing your own queries:

- **`claims.csv` is the record.** One row per thing a work says about the numbering: an ordinal, an unnumbered mention, an absence, a stated total. `count` separates the work's own count (`main`) from parallel counts printed in the same book (`alt`), counts it reports from others (`reported`) and passing slips (`aside`). Most questions want `count = 'main'`; questions about what a book *says anywhere* want all counts.
- **The slot columns of `works.csv`, `numberings.csv` and `numbering_profile.csv` are derived** from the main count. Convenient for quick work, never edited. A blank slot does not mean "unnumbered": look for an `unnumbered`, `absent` or `included` claim.
- **Evidence is per claim, but mostly inherited.** `evidence_scope = 'claim'` means the claim's own `phrase` and `locator` support it; `work` means it inherited the book-level `works.quote` at the v2 conversion. On 2 December 2026, 131 of 1,174 claims had their own evidence.
- **Claims point at referents, not expeditions** (schema option 2, 12 December 2026). `claims.referent_id` is one of the thirteen expedition codes, or an R-code from `referents.csv`: an `author_defined` bundle (Moréri's sixth = D + F + B, one claim instead of three), an `event` with no standard code (1101, the Albigensian crusade), a `unit` inside one expedition (Richard and Philip's part of the Third), or a `series` behind a bare total (Jurieu's eight). Questions about one expedition want the bundles expanded: run the two views below first and query `claim_exp`, which has an `expedition_id` column as before. Retired claim ids resolve through `reconciliation/claim_merges.csv`.
- **Citations and the stemma link by id.** A citation points to a work (`cited_work_id`) when the record says which edition, otherwise to a person (`cited_agent_id`). Old work ids resolve through `works.alt_ids` and `reconciliation/id_map.csv`.

## Views used below: referents and claims expanded to expeditions

```sql
CREATE OR REPLACE VIEW refs AS
SELECT r.*, string_agg(l.other_id, '+' ORDER BY l.other_id) FILTER (WHERE l.relation = 'comprises') AS comprises,
       string_agg(l.other_id, '+') FILTER (WHERE l.relation = 'part_of') AS part_of
FROM read_csv('data/referents.csv', all_varchar=true) r
LEFT JOIN read_csv('data/referent_links.csv', all_varchar=true) l USING (referent_id)
GROUP BY ALL;
CREATE OR REPLACE VIEW claim_exp AS
SELECT c.*, r.kind, CASE WHEN r.kind = 'standard' THEN c.referent_id ELSE l.other_id END AS expedition_id
FROM read_csv('data/claims.csv', all_varchar=true) c
LEFT JOIN read_csv('data/referents.csv', all_varchar=true) r USING (referent_id)
LEFT JOIN read_csv('data/referent_links.csv', all_varchar=true) l
       ON l.referent_id = c.referent_id AND l.relation = 'comprises' AND r.kind = 'author_defined';
```

## Who has Henry VI's expedition as the fourth, by decade (English, in any of the book's own counts)

```sql
SELECT CAST(w.year_sort AS INT)//10*10 AS decade, count(DISTINCT c.work_id) AS works,
       string_agg(DISTINCT c.work_id, '; ') AS ids
FROM claim_exp c
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE c.expedition_id = 'H6' AND c.ordinal = '4' AND c.count IN ('main', 'alt', 'alt2')
  AND w.language = 'English'
GROUP BY ALL ORDER BY decade;
```

## Everything said about Edward's crusade: numbered, unnumbered, inside another, absent

```sql
SELECT w.year_sort, w.label, c.count, c.claim_type, c.ordinal, c.label AS last, c.shared_with, c.phrase
FROM claim_exp c
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE c.expedition_id = 'E'
ORDER BY CAST(w.year_sort AS INT), c.count;
```

## Works that cite Gibbon, how, and whether they use his numbers

```sql
SELECT c.citing_work_id, c.relation, c.relation_note, p.fourth_identity, a.gibbon_numbers
FROM read_csv('data/citations.csv', all_varchar=true) c
LEFT JOIN read_csv('data/numbering_profile.csv', all_varchar=true) p ON p.work_id = c.citing_work_id
LEFT JOIN read_csv('data/strand_d2/attributes.csv', all_varchar=true) a ON a.work_id = c.citing_work_id
WHERE c.cited_agent_id = 'gibbon-edward' OR c.cited_work_id LIKE '%gibbon%';
```

## Books that print more than one count

```sql
SELECT work_id, count,
       string_agg(coalesce(referent_id, '?') || ' ' || ordinal, ', ' ORDER BY CAST(ordinal AS INT)) AS numbers
FROM read_csv('data/claims.csv', all_varchar=true)
WHERE count <> 'main' AND claim_type = 'ordinal'
GROUP BY ALL ORDER BY work_id, count;
```

## How much of the record rests on claim-level evidence

```sql
SELECT verification_level, evidence_scope, count(*) AS claims
FROM read_csv('data/claims.csv', all_varchar=true)
GROUP BY ALL ORDER BY verification_level, evidence_scope;
```

## Who wrote the most works in the corpus, with Wikidata links

```sql
SELECT a.name, a.wikidata, count(*) AS works, string_agg(DISTINCT wa.role, ', ') AS roles
FROM read_csv('data/work_agents.csv', all_varchar=true) wa
JOIN read_csv('data/agents.csv', all_varchar=true) a USING (agent_id)
GROUP BY ALL ORDER BY works DESC;
```

## How many rows each scheme family has

```sql
SELECT scheme_family, count(*) AS n
FROM read_csv('data/works.csv', all_varchar=true)
WHERE scheme_family <> ''
GROUP BY ALL ORDER BY n DESC;
```

## Only what was read in the book

Add `AND c.verification_level = 'full_text'` (claims) or `AND w.verification_level = 'full_text'` (works). Add `AND c.evidence_scope = 'claim'` to keep only claims whose own wording is recorded.

## Bundles: which works number several expeditions under one ordinal (schema oddities row 1)

```sql
SELECT r.comprises, c.ordinal, count(*) AS works,
       string_agg(c.work_id || ' (' || w.year_sort || ')', '; ' ORDER BY CAST(w.year_sort AS INT)) AS ids
FROM read_csv('data/claims.csv', all_varchar=true) c
JOIN refs r USING (referent_id)
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE r.kind = 'author_defined' AND c.claim_type = 'ordinal'
GROUP BY ALL ORDER BY works DESC, r.comprises;
```

## Ordinals on referents that are not one of the thirteen: events and units (rows 6, 7 and 29)

```sql
SELECT w.year_sort, c.work_id, c.count, c.ordinal, r.referent_id, r.kind, r.label, r.part_of
FROM read_csv('data/claims.csv', all_varchar=true) c
JOIN refs r USING (referent_id)
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE r.kind IN ('event', 'unit') AND c.claim_type = 'ordinal'
ORDER BY r.kind, r.start, CAST(w.year_sort AS INT);
```

## Series that mix theatres of war: a crusade outside the eastern Mediterranean numbered in the series (rows 11 and 32)

```sql
SELECT w.year_sort, c.work_id, c.count, c.ordinal, r.label, r.theatre, r.target
FROM read_csv('data/claims.csv', all_varchar=true) c
JOIN refs r USING (referent_id)
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE c.claim_type = 'ordinal' AND r.theatre NOT IN ('levant', 'egypt', 'constantinople', 'tunis')
ORDER BY CAST(w.year_sort AS INT);
```

## Hübner splits Frederick II from Louis IX between 1697 and 1698 (row 17)

```sql
SELECT w.year_sort, c.work_id, c.expedition_id, c.ordinal, c.referent_id, c.kind
FROM claim_exp c
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE c.work_id LIKE 'se-169%-huebner-kurtze-fragen' AND c.expedition_id IN ('F', 'L1') AND c.claim_type = 'ordinal'
ORDER BY w.year_sort, c.expedition_id;
```

The general form, every work that puts Frederick II and Louis IX's first crusade under one ordinal: `WHERE r.comprises LIKE '%F%' AND r.comprises LIKE '%L1%'` in the bundles query above.

## Bare totals: what is known of the series behind a stated total (row 31)

```sql
SELECT c.work_id, c.ordinal AS total, r.referent_id, r.label, r.comprises,
       (SELECT count(*) FROM read_csv('data/claims.csv', all_varchar=true) o
        WHERE o.work_id = c.work_id AND o.claim_type = 'ordinal') AS ordinal_claims
FROM read_csv('data/claims.csv', all_varchar=true) c
JOIN refs r USING (referent_id)
WHERE c.claim_type = 'total' AND r.kind = 'series';
```

## Loading into Neo4j (sketch, not run here)

The v2 tables are a property graph as they stand: works, agents and referents are nodes; claims, authorship, citations and stemma links are relationships. Copy `data/*.csv` into Neo4j's `import/` folder, then:

```cypher
LOAD CSV WITH HEADERS FROM 'file:///works.csv' AS r
MERGE (w:Work {id: r.work_id}) SET w.label = r.label, w.year = toInteger(r.year_sort),
  w.language = r.language, w.family = r.scheme_family;
LOAD CSV WITH HEADERS FROM 'file:///agents.csv' AS r
MERGE (a:Agent {id: r.agent_id}) SET a.name = r.name, a.wikidata = r.wikidata;
LOAD CSV WITH HEADERS FROM 'file:///referents.csv' AS r
MERGE (e:Referent {id: r.referent_id}) SET e.kind = r.kind, e.label = r.label, e.start = toInteger(r.start);
LOAD CSV WITH HEADERS FROM 'file:///referent_links.csv' AS r
MATCH (a:Referent {id: r.referent_id}), (b:Referent {id: r.other_id})
CREATE (a)-[:REFERENT_LINK {relation: r.relation}]->(b);

LOAD CSV WITH HEADERS FROM 'file:///claims.csv' AS r
WITH r WHERE r.referent_id IS NOT NULL
MATCH (w:Work {id: r.work_id}), (e:Referent {id: r.referent_id})
CREATE (w)-[:CLAIMS {id: r.claim_id, count: r.count, type: r.claim_type,
  ordinal: toInteger(r.ordinal), phrase: r.phrase, evidence: r.evidence_scope}]->(e);

LOAD CSV WITH HEADERS FROM 'file:///work_agents.csv' AS r
MATCH (w:Work {id: r.work_id}), (a:Agent {id: r.agent_id})
CREATE (a)-[:MADE {role: r.role, attribution: r.attribution}]->(w);

LOAD CSV WITH HEADERS FROM 'file:///citations.csv' AS r
MATCH (w:Work {id: r.citing_work_id})
OPTIONAL MATCH (t:Work {id: r.cited_work_id})
OPTIONAL MATCH (p:Agent {id: r.cited_agent_id})
WITH w, coalesce(t, p) AS target, r WHERE target IS NOT NULL
CREATE (w)-[:CITES {relation: r.relation, note: r.relation_note}]->(target);

LOAD CSV WITH HEADERS FROM 'file:///stemma.csv' AS r
MATCH (c:Work {id: r.child_work_id})
OPTIONAL MATCH (pw:Work {id: r.parent_work_id})
OPTIONAL MATCH (pa:Agent {id: r.parent_agent_id})
WITH c, coalesce(pw, pa) AS parent, r WHERE parent IS NOT NULL
CREATE (c)-[:DESCENDS_FROM {basis: r.basis}]->(parent);
```

Then, for example, every path by which a book that cites Gibbon reached a count Gibbon did not use:

```cypher
MATCH (w:Work)-[:CITES]->(:Agent {id: 'gibbon-edward'}),
      (w)-[c:CLAIMS {count: 'main'}]->(e:Expedition)
WHERE (e.id = 'H6' AND c.ordinal = 4) OR (e.id = 'F' AND c.ordinal = 6)
RETURN w.label, w.year, e.id, c.ordinal ORDER BY w.year;
```
