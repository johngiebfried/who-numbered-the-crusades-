# Who Numbered the Crusades?

A digital humanities project on how the crusades acquired their numbers. It began as an article on the origin of the one-to-eight sequence and grew into a survey of crusade numbering across languages, genres and countries, centered on the nineteenth and early twentieth centuries. John Giebfried, University of Vienna.

**Where the answer stands (November 2026).** The modern one-to-eight sequence is first attested complete in C.-O. Desmichels's *Tableau chronologique de l'histoire du moyen âge*, a Paris school text registered in December 1822; its total goes back to Moréri's dictionary (by 1689) and its fourth to seventh slots to Koch (1771). It reached English through translated French schoolbooks from 1851 and was fixed in English reference books by Bréhier (1908) and Barker (1911). The full, graded statement is `notes/interim-conclusions-2026-11-28.md`. An earlier version of this page named Bouillet (1842); that claim is superseded.

## Start here

| If you want | Read |
|---|---|
| What is known, how firmly, and what is open | `notes/interim-conclusions-2026-11-28.md` |
| What each session found | `notes/findings/` (dated notes); `docs/RESEARCH_LOG.md` (newest first) |
| What every column and code means | `docs/CODEBOOK.md` (prose) and `datapackage.json` (machine-readable schema) |
| How the evidence was gathered and graded | `docs/SEARCH_PROTOCOL.md`; for English 1800–1945 also `notes/strand-d2-protocol.md` |
| Why the data look the way they do | `docs/DECISIONS.md` (newest first; many entries still provisional) |
| How to query the data in SQL | `docs/QUERIES.md` |
| Where the data model is going (proposal) | `docs/design/data-model-v2.md` |
| How a table was built | `data/README.md`, `scripts/README.md`, `scripts/browser/README.md` |

## The data in one paragraph

`data/works.csv` is the single source: one row per edition, translation or catalog read (347 rows), with bibliographic fields, provenance (verification level, URL, quotation) and eight slot columns, `H6` to `E`, holding the ordinal each edition gives each contested expedition. Those slot columns are the record. `data/numberings.csv` is the same information in long form, derived by `scripts/derive_numberings.py`; `data/expeditions.csv` is the lookup table. Around them: `citations.csv` (who cites or copies whom), `reasons/reasons.csv` (explicit statements about counts), `search_log.csv` (every search, negative ones included), census frames per strand (`strand_b/frame.csv`, `strand_d2/frame.csv`), a one-to-one extension table for the English pass (`strand_d2/attributes.csv`), reconciliation reports (`reconciliation/`), derived analysis tables, and the separate Wikipedia sub-project (`data/wikipedia/`), whose rows are page revisions, not editions.

## Checking the data

```
python3 scripts/validate.py --report data/validation_report.md
python3 scripts/derive_numberings.py      # after any edit to the slot columns of works.csv
python3 scripts/d2_analyses.py            # rebuilds the Strand D2 analysis tables
```

`validate.py` checks every file described in `datapackage.json` (columns, types, vocabularies, keys, foreign keys) with the standard library only, and fails on errors. Warnings are known debts, listed in `data/validation_report.md`. The package also validates with the Frictionless tool (`frictionless validate datapackage.json`).

## How reliable is a row

Every row carries `verification_level`: `full_text` (read in the book, 241 rows), `contents`, `snippet` (84 rows: a search hit, a lead rather than a reading), `paper_table` (from the 2022 manuscript), `secondary`, `unverified`. Title pages are checked for few rows (`title_page_checked`). No row has had a second coder. Reading was done by Claude in browser sessions with the author deciding coding and scope questions; see the interim conclusions, section 5.2, on roles and disclosure.

## What is here

| Folder | Contents |
|---|---|
| `data/` | The dataset; `data/archive/` holds frozen pre-merge tables, not to be edited |
| `docs/` | Plan, codebook, search protocol, decisions and research logs, query recipes, sub-project briefs; `docs/archive/` holds superseded briefs |
| `notes/` | Findings notes, the interim conclusions, protocol for the English pass, read lists given to delegated agents (`read_lists/`), work notes (`works/`) |
| `scripts/` | Python that builds and checks derived data; `scripts/browser/` the JavaScript run in browser sessions; `scripts/agents/` code written by delegated agents on 13 November |
| `site/` | Visualizations (the ledger, the Wikipedia story and timeline). The ledger is still hand-coded and lags the data |
| `paper/` | The essay outline (it predates the Desmichels finding) |
| `sources/` | Bibliography exports |

`docs/PLAN.md` states the project's goals and scope; its section 2 (thesis) is out of date, as is the essay outline. The 2022 manuscript is not in this repository.

## License

Data, notes and text: [CC BY 4.0](LICENSE-DATA-TEXT.md). Code: [MIT](LICENSE).

## Citation

See `CITATION.cff`. Author: John Giebfried, University of Vienna.
