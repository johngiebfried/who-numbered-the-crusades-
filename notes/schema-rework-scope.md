# Schema rework: scope of options 1 and 2, with the witness layer recorded for later

> **Status, 12 December 2026:** option 2 (the referents layer) is built: see `docs/DECISIONS.md` (12 Dec) and `docs/CODEBOOK.md`. Option 1 (qualifiers) is not built; the `[Q:]` tags in the claim notes wait for it. Option 3 remains unscheduled.

Written 5 December 2026, at the close of Strand E. This turns the discussion of that day into a work plan. The evidence is the 18 entries in `notes/schema-oddities.md`. The plan is to build option 1 in a separate conversation, then option 2 before Strand F begins coding. Option 3, the witness layer, is a future expansion and is not scheduled.

## Where things stand

The record lives in `data/claims.csv`, one row per claim. Its columns are `claim_id, work_id, count, expedition_id, claim_type, ordinal, label, shared_with, referent_text, phrase, locator, evidence_scope, verification_level, checked_on, coder, notes`. Everything else is derived from it by `scripts/derive_from_claims.py`, and the vocabularies are defined in `scripts/make_datapackage.py`. Strand E added four companion tables keyed on `claim_id` or `work_id`: `claim_loci`, `claim_attrs`, `work_attrs` and `divisions`.

Counts at close: 412 works and 1,507 claims.
- 224 claims use `shared_with`.
- 31 ordinal claims have no `expedition_id` and carry `referent_text` instead.
- `count` takes the values main, alt, alt2, reported and aside.
- 179 or more claims keep facts in `notes` that no query can reach.

The odd-cases list falls into three kinds of problem:
- **How a number is claimed:** rows 2, 3, 4, 5, 12, 13, 16 and 18. Option 1 handles these.
- **What a number refers to:** rows 1, 6, 7, 11 and 17 in part. Option 2 handles these.
- **Which text carries the number:** rows 8, 9, 10, 14, 15 and 17. These are left for option 3.

A split of the schema at 1900 was considered and rejected. The odd cases are not confined to early print: most `shared_with` rows are modern, and translation chains run through the nineteenth century. A split would also put a join at the point where the project most needs continuity (Fleury → Koch → Michaud). The period can be a filter or a validation rule instead.

---

## Option 1: a claim-qualifier table (next conversation)

### What it is

A new table, `data/claim_qualifiers.csv`, with one row per qualifier on a claim:

| column | meaning |
|---|---|
| `claim_id` | the claim qualified |
| `qualifier` | from a controlled list (below) |
| `value` | the qualifier's value: free text, or a code where the list says so |
| `target_work_id` | optional: another work the qualifier points to (reported counts, translations) |
| `evidence_phrase` | the words in the source that carry the qualifier, quoted |
| `notes` | |

A claim can have any number of qualifiers. This is the structured version of the "string of extra odd variants": each variant is its own row, so it can be counted and queried.

### Proposed qualifier list (to test, not final)

| qualifier | value | covers oddity | example |
|---|---|---|---|
| `relative_to` | person or agent_id | 2 | Besold's "secundam eius expeditionem" (Louis IX's second) |
| `rank` | the rank word as printed | 4 | "Haupt-Expeditiones" (Hübner), "Crociata capitale" (*Gran teatro*), "generalis" (Besold) |
| `reported_from` | a description; `target_work_id` if known | 5 | Besold reporting Miraeus; Echard's "some Writers" |
| `custom` | the hedge as printed | 16 | Le Beau, "que l'on compte ordinairement" |
| `scope` | the subset counted | 12 | Daniel's five, "où la France eut toujours plus de part" |
| `locus_conflict` | the other reading and its locus | 3 | *Gran teatro*: margin "quarta", text "terza" |
| `unconfirmed` | where the prior claim came from | 13 | Velly, "Cinquième Croisade. 1244" |
| `duplicate_ordinal` | the claim_id of the other claim with the same ordinal | 18 | Maclaine's two fifths |
| `printed_date` | the date as printed, if wrong | — | Hübner 1697 "Anno 1099"; Desing "1160" |
| `translator_word` | the word the translator added | 9 (in part) | "capitale" in the Italian |

### Migration

- **`count`.** `count = reported` becomes `count = main` plus a `reported_from` qualifier. Keep `alt` and `alt2`, which mark second series in one work. `aside` needs a decision.
- **`claim_attrs`.** `unit_term` and `naming_mode` either move into the qualifier table (`qualifier = unit_term`) or stay where they are. Recommendation: they stay, because they apply to every claim rather than to odd cases, and a qualifier should be the exception.
- **Back-filling.** Go through the 18 odd cases and the claims whose notes hold a qualifier. This is a hand job, roughly 60–120 rows. A regex pass over `notes` can propose candidates, but a person confirms each.
- **Scripts.** `make_datapackage.py` gets the table and the qualifier list. `validate.py` checks that each `claim_id` exists, that each qualifier is in the list, and that `value` is present where required. `derive_from_claims.py` is untouched, because qualifiers do not change slots.

### Acceptance test

Each of rows 2, 3, 4, 5, 12, 13, 16 and 18 in the odd-cases list can be answered by a query on the new table, with no reading of `notes`. Example queries:
- "Which works rank their series?"
- "Which counts are reported rather than asserted, and from whom?"
- "Which claims state a custom?"

### Cost

One conversation: the design and the vocabulary, about 100 back-filled rows, the script changes and the validation. Nothing that exists breaks.

---

## Option 2: a referents layer (before Strand F coding)

### What it is

`expedition_id` on a claim is replaced by `referent_id`, which points to a new table, `data/referents.csv`:

| column | meaning |
|---|---|
| `referent_id` | E1…L2 keep their codes; new ones get R-codes (R0001…) |
| `kind` | `standard` (the current expeditions), `author_defined` (a grouping or split an author made), `event` (something with no standard code: 1101, Las Navas, the Albigensian crusade), `unit` (a part of one expedition, such as an army) |
| `label`, `start`, `end` | |
| `defined_in` | the work_id where an author-defined referent first appears, or blank |
| `notes` | |

There is also a relation table, `data/referent_links.csv`, with the columns `referent_id, relation, other_id, notes`. The relations are:

| relation | meaning | example |
|---|---|---|
| `comprises` | the referent is made up of these | Moréri's sixth (1213–1244) comprises D and F; Hübner's fourth (1697) comprises F and L1 |
| `part_of` | a piece of a larger referent | Richard and Philip's voyage part_of E3; the *Gran teatro*'s first army part_of E1 |
| `overlaps` | partial overlap with no clean containment | Lenfant's sixth |
| `same_as` | an author-defined referent that turns out to equal a standard one | |

### What it fixes

- **Row 1 (bundles with vague edges).** A bundle becomes one author-defined referent with `comprises` links, instead of two claims tied by `shared_with`. Most of the 224 `shared_with` rows convert mechanically. A few need a person to decide.
- **Row 6 (numbered units).** These become `unit` referents, `part_of` the expedition, and can be coded for the first time.
- **Rows 7 and 11 (events with no code, mixed theatres).** The 31 claims that have only `referent_text` get real referents. 1101, Las Navas, the Albigensian crusade and Richard and Philip's split each become a row.
- **Row 17 (Hübner).** This is the clearest test. The 1697 fourth is an author-defined referent comprising F and L1, and the 1698 fourth and fifth are the standard F and L1. The query "who split Frederick II from Louis IX, and when" becomes answerable.

### Migration

- **`claims.csv`.** Rename `expedition_id` to `referent_id`. The values stay valid, because the standard codes are kept.
- **`shared_with`.** Convert to author-defined referents in a script, one per distinct (work, ordinal, set of expeditions). Keep `shared_with` for one release as a check, then drop it.
- **`referent_text`.** Each distinct value becomes a referent row, de-duplicated by hand: "1101" under several spellings is one event.
- **`derive_from_claims.py`.** This is the real cost. Slots are now computed per standard expedition. A claim on an author-defined referent needs a rule for which slots it fills. Proposed rule: the slot of each standard expedition the referent `comprises`, marked as bundled. This reproduces today's `shared_with` output, so the numbers in `numberings.csv` should not move. A diff of `numberings.csv` before and after is the regression test.
- **`validate.py` and `make_datapackage.py`.** These get the two new tables and the relation list.

### Acceptance test

- `numberings.csv` is unchanged, or each changed row is explained.
- Rows 1, 6, 7 and 11 can be queried without `notes`.
- The Hübner 1697/1698 pair shows the split in one query.

### Cost

One to two conversations. Most of the risk is in the derive script. Strand F will mostly add author-defined referents (medieval counts that group expeditions differently), so this should be in place before Strand F codes its first claim.

---

## Option 3: a witness layer (future expansion, not scheduled)

### The idea

Separate the work from its versions and copies:
- **work:** Moréri's *Grand dictionnaire*;
- **version:** the Dutch translation, the 1725 edition, a continuation;
- **edition:** a specific printing;
- **copy:** the scan that was read.

Claims attach to an edition plus a locus, and the copy read is recorded on the locus. The links between versions are typed: `translates`, `abridges`, `reprints`, `revises`, `continues`, `extracts`. `citations.csv` already has `abridges`, `reprints` and `revises` in its relation list, so part of this exists as citation edges.

### What it would fix

- **Composite editions (row 8).** Fleury's discourse is one version in several printings.
- **Translation chains (rows 9 and 14).** German → French 1703 → Italian 1722 becomes a chain of `translates` links. The Italian translator's "capitale" is then something a query can find (with option 1's `translator_word`).
- **Discovery path (row 10).** This moves to the copy, where it belongs.
- **Apparatus (row 15).** The Gibbon index becomes a locus on the London edition, inherited by the Dublin reprint, instead of a separate work row.
- **Revisions (row 17).** Hübner 1697 → 1698 becomes a `revises` link between two editions of one work.

### Why it waits

- The edition-level data is thin for about half of the record. Many rows record "the copy read" with no edition statement.
- Building the layer means going back to the catalog records, which is cataloging work rather than research.
- There are about a dozen cases today, not enough to justify the cost. That changes if Strand F turns up many manuscript-to-print or translation chains.

### What to do in the meantime

1. Keep one work row per edition when the numbers differ, as was done for Hübner, Daniel and Gibbon.
2. Record translation and revision as `citations.csv` rows (`follows` with "translates" in the note, or `revises`).
3. Never merge rows from two editions.

Done this way, the layer can later be built from the record without re-reading sources.

### When to revisit

- When the translation, revision and composite cases pass about 25.
- When an argument in the essay depends on tracing a number through a translation chain.
- When the project moves the data to a graph store. In a graph, works, versions, editions, referents and agents are nodes, and claims and citations are typed edges. The CSVs would remain the published form.
