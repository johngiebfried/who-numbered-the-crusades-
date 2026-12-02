# Strand C: blind full-text sweep, 2 December 2026

- `hits_1750_1822.csv`: every hit dated 1750–1822 returned for the signature strings by the archive.org full-text search API (year filter in the query; up to 300 hits per string) and the MDZ search API (up to 600 hits per string, filtered by year after retrieval). One row per query and item; `snippet` is the first highlight or OCR snippet; `work_id` is set where the item became a row in `works.csv`. Dates are the catalogs' and include misdated items (see the findings note).
- `query_totals.csv`: per query, MDZ totals (all years, pre-1823 retrieved, 1823–1845) and archive.org pre-1823 counts.

Every item was triaged from its snippet; the items read are listed in `data/search_log.csv` (2 December 2026) and `notes/findings/2026-12-strand-c-and-evidence.md`. Exported from the browser session tabs the same day (the browser code is not preserved as a script).
