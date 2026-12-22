# Who Numbered the Crusades?

A digital humanities project on how the crusades acquired their numbers. It began as an article on the origin of the one-to-eight sequence and grew into a survey of crusade numbering across languages, genres and countries, centered on the nineteenth and early twentieth centuries. John Giebfried, University of Vienna.

**Where the answer stands (22 December 2026).** Nobody can yet be shown to have invented the modern one-to-eight sequence. Its fourth to seventh numbers are first found in Christophe-Guillaume Koch's *Tableau des révolutions de l'Europe* (1771), which counts seven. The complete eight is first found in print in a note to Maxime de Choiseul-Daillecourt's *De l'influence des croisades* (Paris, 1809), which reports it as a count others already made. The first school text found with it is C.-O. Desmichels's *Tableau chronologique de l'histoire du moyen âge* (Paris, dated 1823). "First" here always means the earliest found so far. Earlier versions of this page named Bouillet (1842) and then Desmichels; both are superseded.

**Data collection is closed** apart from the short list in `docs/HANDOVER.md`, section 5. This is version 0.9.0, the record the analysis starts from.

## Start here

| If you want | Read |
|---|---|
| **The whole project on a few pages: findings, data, traps, open items** | **`docs/HANDOVER.md`** |
| The longer argument as of 28 November (partly superseded, see its first note) | `notes/interim-conclusions-2026-11-28.md` |
| What each session found | `notes/findings/` (dated notes); `docs/RESEARCH_LOG.md` (newest first) |
| What every column and code means | `docs/CODEBOOK.md` (prose) and `datapackage.json` (machine-readable schema) |
| How the evidence was gathered and graded | `docs/SEARCH_PROTOCOL.md`; for English 1800–1945 also `notes/strand-d2-protocol.md` |
| Why the data look the way they do | `docs/DECISIONS.md` (newest first; many entries still provisional) |
| How to query the data (SQL; a Neo4j loading sketch) | `docs/QUERIES.md` |
| Why the data model is shaped as it is | `docs/design/data-model-v2.md` (v2, built 2 December 2026) |
| How a table was built | `data/README.md`, `scripts/README.md`, `scripts/browser/README.md` |

## The data in one paragraph

Two tables carry the project. `data/works.csv` has one row per edition, translation or catalog read (1,003 rows), with bibliographic fields and provenance. `data/claims.csv` is the numbering record: one row per thing an edition says about the numbering (3,114 claims): that it calls an expedition the Nth, names it without a number, tells it inside another, leaves it out, or states a total; each claim says which count it belongs to (the book's own, a parallel count printed beside it, a count it reports, or a passing slip) and carries its own evidence where it has been recorded. The eight slot columns of `works.csv` (`H6` to `E`), `numberings.csv` and `numbering_profile.csv` are derived from the claims. People are in `agents.csv` (with Wikidata ids where certain), linked to works by `work_agents.csv`; `citations.csv` and `stemma.csv` link works to the works or people they cite or copy. Around them: `expeditions.csv` (lookup), `reasons/reasons.csv` (explicit statements about counts), `search_log.csv` (every search, negative ones included), census frames per strand, a one-to-one extension table for the English pass (`strand_d2/attributes.csv`), derived analysis tables, and the separate Wikipedia sub-project (`data/wikipedia/`), whose rows are page revisions, not editions.

## Checking the data

```
python3 scripts/derive_from_claims.py     # after any edit to claims.csv
python3 scripts/d2_analyses.py            # rebuilds the Strand D2 analysis tables
python3 scripts/validate.py --report data/validation_report.md
```

`validate.py` checks every file described in `datapackage.json` (columns, types, vocabularies, keys, foreign keys), the row rules of `claims.csv`, citations and the stemma, with the standard library only, and fails on errors. CI also fails if a derived file is out of date. Warnings are known debts, listed in `data/validation_report.md`. The package also validates with the Frictionless tool (`frictionless validate datapackage.json`).

## How reliable is a row

Every work and every claim carries `verification_level`: `full_text` (732 works), `snippet` (239 works: a search hit, a lead rather than a reading), `contents`, `paper_table` (from the 2022 manuscript), `secondary`, `unverified`. A claim also says whether its own wording or page is recorded (`evidence_scope = claim`, 2,381 of 3,114) or it rests on the book's quotation. The title page was seen as an image for 32 works. In a random sample recoded blind from the sources (92 works, `data/verification/2026-12-19/`), no recorded number was contradicted, but 20 works lacked ordinals the source prints; those 20 are now filled, and the unsampled works have not been checked for the same gap. The second coder was also Claude, so this tests consistency, not reliability: **no human has second-coded any row**. Reading was done by Claude in browser sessions with the author deciding coding and scope questions; see the interim conclusions, section 5.2, on roles and disclosure.

## What is here

| Folder | Contents |
|---|---|
| `data/` | The dataset; `data/archive/` holds frozen pre-merge tables, not to be edited |
| `docs/` | Plan, codebook, search protocol, decisions and research logs, query recipes, sub-project briefs; `docs/archive/` holds superseded briefs |
| `notes/` | Findings notes, the interim conclusions, protocol for the English pass, read lists given to delegated agents (`read_lists/`), work notes (`works/`) |
| `scripts/` | Python that builds and checks derived data; `scripts/browser/` the JavaScript run in browser sessions; `scripts/agents/` code written by delegated agents on 13 November |
| `site/` | Visualizations. `site/viz/` (ten interactive pages) is built from the data; the older ledger page is hand-coded and lags it |
| `paper/` | The essay outline (out of date: it is built on Bouillet) |
| `sources/` | Bibliography exports |

`docs/PLAN.md` states the project's goals and scope. The 2022 manuscript is not in this repository.

## License

Data, notes and text: [CC BY 4.0](LICENSE-DATA-TEXT.md). Code: [MIT](LICENSE).

## Citation

See `CITATION.cff`. Author: John Giebfried, University of Vienna.
