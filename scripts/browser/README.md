# Browser-side code

The project workspace cannot reach archive.org, Gallica, Google Books or MDZ, so reading and counting there happened in a browser tab, in JavaScript typed into the console. This folder keeps that code so the results can be audited and rerun.

| File | Session | Produces |
|---|---|---|
| `archiveorg_d2.js` | Strand D2, 28 November 2026 | `data/usage/archiveorg_d2_phrases_by_decade.csv`, `archiveorg_d2_fourth_referent_by_decade.csv`, `archiveorg_d2_referents_by_decade.csv`; the "ninth crusade" second pass behind `data/strand_d2/ninth_crusade_hits_by_work.csv`; the helpers used to read individual books (`analyze`, `runIds2`, `g2`) |

How to run, what is verbatim and what is reconstructed, and what the classifiers count: see the header of each file.

## Check of 30 November 2026

The session tab still held the 5,628 classified hits of 28 November. The reconstructed exporters, run on those stored hits, reproduce:

- `archiveorg_d2_fourth_referent_by_decade.csv`: byte for byte (SHA-256 12eb4980…).
- `archiveorg_d2_phrases_by_decade.csv`: byte for byte (SHA-256 72debcf0…).
- `archiveorg_d2_referents_by_decade.csv`: byte for byte after one correction. The committed file labeled the eighth-crusade rows `"eighth crusade" AND Edward`; they were classified from the plain query `"eighth crusade"` (totals 7, 136, 269 … per decade). The label was corrected on 30 November; the counts were right.

Two other facts the check surfaced: the Boolean queries `fourthH6` and `fifthC` in `SWQ` returned 0 hits in every decade (the full-text endpoint did not honor them), which is why they are absent from the published tables; and `ORD`, the ordinal list used by `analyze`, had to be reconstructed.

## Not kept

The 5,628 hit-level rows (identifier, year, class, snippet) were not exported: the workspace cannot receive files from the browser except through a download to the author's computer. `D2.hitsCSV()` writes them; running it in the session tab and saving the file into the repository would make every count traceable to its items. A fresh `D2.sweep()` will not match the 2026 totals exactly, because archive.org's index and OCR change.

The archive.org title census (`data/strand_d2/census_archiveorg_titles.csv`) and the encyclopedia volume checks were also run in the browser; their queries are in `data/search_log.csv`, but the filtering code was not preserved and the census was condensed by hand.
