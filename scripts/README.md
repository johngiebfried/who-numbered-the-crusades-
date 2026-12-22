# Scripts

Since data model v2 (2 December 2026) the numbering record is `data/claims.csv`. A session that adds or corrects numbering adds or edits rows there (new claims take the next free `claim_id`; ids are never reused), edits `data/works.csv` only for bibliographic and work-level fields, then runs, in order:

```
python3 scripts/derive_from_claims.py     # slot columns, numberings.csv, numbering_profile.csv
python3 scripts/d2_analyses.py            # Strand D2 analysis tables
python3 scripts/validate.py --report data/validation_report.md
```

Every search still goes in `data/search_log.csv`. CI runs the first and third and fails if a derived file is out of date or the data has an error.

## Current

| Script | Does |
|---|---|
| `derive_from_claims.py` | Writes the slot columns of `works.csv`, `numberings.csv` and `numbering_profile.csv` from `claims.csv`, `referents.csv` and `referent_links.csv`. The header states the rules for the profile codes |
| `referents_lib.py` | Reads the referents layer and expands claims on bundles into one row per comprised expedition (used by the deriver and the analyses) |
| `validate.py` | Checks every table in `datapackage.json`, the row rules for `claims.csv`, and the agreement of `works.enumerates` and `highest_ordinal` with the claims |
| `make_datapackage.py` | Generates `datapackage.json`. Edit this, not the JSON |
| `d2_analyses.py` | Writes the D2 analysis tables in `data/strand_d2/` (Fourth by decade, pivot and series; Gibbon; Edward timeline and firsts; conversation edges; national) |
| `strand_k_rates.py` | Strand K rates: reads `data/strand_k/draw.csv`, `ref_panel.csv` and `works.csv`, writes `data/strand_k/rates.csv` (share numbering past the Third, share per scheme family, Wilson intervals, by decade and period) |
| `browser/strand_k_draw.js` | Strand K school-book draw from archive.org, to paste into the browser console (protocol `notes/strand-k-protocol.md`) |
| `export_frame.py` | Prints a filtered view of `works.csv` (by census frame, source table or language) |
| `browser/archiveorg_d2.js` | The archive.org full-text sweeps of 28 November, to paste into the browser console on archive.org (see `browser/README.md`) |
| `build_ledger.py`, `ledger_code_corpus.py` | Build the ledger visualization tables (`data/ledger/`). The ledger is still hand-coded in `ledger_code_corpus.py`; `data/reconciliation/ledger_map.csv` maps its rows to `work_id` |
| `build_wikipedia.py`, `build_wikipedia_chart.py` | Wikipedia sub-project |

## Dated session scripts (v2; rerunnable, skip what is already applied)

- `pin_evidence_2026_12_02.py` (2 Dec, step 6): claim-level wording and locators for the bracket works; adds claims the texts show
- `add_strand_c_2026_12_02.py` (2 Dec, step 5): works, claims, agents, reasons and citations from the Strand C sweep; Beck 1790 corrected

- Later sessions have one `add_<topic>_<date>.py` each; the header says what it adds. The last is `add_handover_checks_2026_12_22.py`.

Run `derive_from_claims.py`, `d2_analyses.py` and `validate.py` after any of them, and `build_viz_data.py` to refresh the site.

## One-time conversions (do not rerun)

- `migrate_referents_2026_12_12.py` (12 Dec): schema option 2. Renamed `expedition_id` to `referent_id`, wrote `referents.csv`, `referent_links.csv` and `reconciliation/claim_merges.csv`, merged bundles into single claims, moved their loci and attributes. Guarded: exits if `claims.csv` has no `expedition_id`. The session scripts `add_*` before this date write the old layout and must not be rerun.

- `migrate_v2.py` (2 Dec): converted the v1 numbering record into `claims.csv`, from the v1 files frozen in `data/archive/2026-12-pre-v2/`. Deterministic, so rerunning it reproduces the conversion, but it would overwrite every claim added or corrected since. `data/archive/2026-12-pre-v2/unconverted.csv` lists what it left for review.
- `reconcile_works.py` (28 Nov): merged the strand tables into `works.csv`. Guarded: exits if run.

## Historical (guarded or failing; kept as the record)

These wrote the v1 layout (slot columns as the record, `stated_count`, the D2 numbering attributes) or the per-strand tables retired on 28 November. They exit with a message if run.

- `d2_lib.py` and the session blocks `d2_block1_2026_11_28.py` … `d2_block6_2026_11_28.py`, `d2_block4_legacy_attrs_2026_11_28.py` (28 Nov, Strand D2)
- `add_answer_books_2026_11_28.py` (28 Nov)
- `build_strand_a.py` (10 Nov), `add_gaps_2026_11_23.py`, `add_window_2026_11_27.py`, `add_followup_2026_11_27.py`, `verify_german_snippets_2026_11_28.py`
- `derive_numberings.py` (v1 deriver) was removed on 2 December; `derive_from_claims.py` replaces it.
