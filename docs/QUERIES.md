# Querying the data in SQL

The CSV files can be queried in place with [DuckDB](https://duckdb.org), no database to build: `pip install duckdb`, then `duckdb` at the repository root (or `python3 -c "import duckdb; print(duckdb.sql('...'))"`). Read every file with `all_varchar=true` so ids and mixed cells stay as written; cast where you need numbers. The recipes below were run against the data on 30 November 2026.

Three things to know before writing your own queries:

- **The slot columns are the record.** `works.H6` … `works.E` hold the ordinal each edition gives each expedition. A cell can hold two ordinals (`5;6`); use `string_split(col, ';')`. A blank cell means "no number recorded": the work may leave the expedition unnumbered, or the reader may not have reached that passage. `notes` and, for English rows, `strand_d2/attributes.csv` say which.
- **`numberings.csv` is the long form of the same thing**, one row per work, expedition and ordinal, with `shared_with` for expeditions counted under one number. It is derived; never edit it.
- **Not every id resolves.** `citations.cited` and `works.stemma_parent` mix work ids with names in words; old ids resolve through `works.alt_ids` and `reconciliation/id_map.csv`. `scripts/validate.py` lists what does not resolve.

## Who has Henry VI's expedition as the fourth, by decade (English)

```sql
SELECT CAST(year_sort AS INT)//10*10 AS decade, count(*) AS n,
       string_agg(work_id, '; ' ORDER BY year_sort) AS works
FROM read_csv('data/works.csv', all_varchar=true)
WHERE list_contains(string_split(H6, ';'), '4') AND language = 'English'
GROUP BY ALL ORDER BY decade;
```

## Every number given to Edward's crusade, with what it is counted with

```sql
SELECT w.year_sort, w.label, n.ordinal, n.shared_with, w.verification_level
FROM read_csv('data/numberings.csv', all_varchar=true) n
JOIN read_csv('data/works.csv', all_varchar=true) w USING (work_id)
WHERE n.expedition_id = 'E'
ORDER BY CAST(w.year_sort AS INT);
```

## Works that cite Gibbon, and whether they use his numbers

```sql
SELECT c.citing_work_id, c.relation, a.fourth_identity, a.gibbon_numbers
FROM read_csv('data/citations.csv', all_varchar=true) c
LEFT JOIN read_csv('data/strand_d2/attributes.csv', all_varchar=true) a
       ON a.work_id = c.citing_work_id
WHERE c.cited = 'Gibbon';
```

## How many rows each scheme family has

```sql
SELECT scheme_family, count(*) AS n
FROM read_csv('data/works.csv', all_varchar=true)
WHERE scheme_family <> ''
GROUP BY ALL ORDER BY n DESC;
```

## Only what was read in the book

Add `AND verification_level = 'full_text'` to any query on `works.csv`. 241 of 347 rows qualify; 84 are snippet-level leads.
