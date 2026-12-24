# Strand L: Spanish-language works, 1500-2026

Collected 24 December 2026, after version 0.9.0 was frozen, at the author's request. **Kept apart from `data/works.csv` and `data/claims.csv`.** Nothing here has been merged into v0.9.0 and no v0.9.0 count includes it.
Protocol: `notes/strand-l-protocol.md`. Findings: `notes/findings/2026-12-24-spain-reconquista.md`.

| File | What it holds |
| --- | --- |
| `works_es.csv` | One row per work or copy with a numbered crusade, a stated total, or an Iberian code. `year` is the copy read; `text_first_printed` is filled only where the copy is a late reprint of a text used in the findings |
| `claims_es.csv` | One row per number (four and up) or total, with wording and locator |
| `iberia.csv` | How a work places Iberian campaigns against the count |
| `frame.csv` | Every archive.org text searched whole, including those with no number. The only file that supports rates |
| `search_log.csv` | Google Books queries, with volumes kept (these overlap) |
| `results.txt` | Output of `analysis/strand_l_analysis.py` |
| `review/` | The hand decisions the tables are built from |
| `check/` | The random samples drawn for the check |

Locators: for archive.org, a fraction (0.695 = 69.5% of the way through the OCR text); for Google Books, the page id. `referent` uses the codes of `data/expeditions.csv` (`CH` = Children's, `X` = rhetorical); blank means the number was seen and its crusade was not recorded.

Evidence: `full_text_searched` (whole OCR), `in_volume_search` (Google search inside the book), `snippet` (one Google snippet). Wording from works after 1930 is cut to eight words.

Iberian codes: `I_continuous` (the Reconquista as one unbroken crusade), `I_equated` (same kind of war, no count), `I_named` (an Iberian campaign called a crusade, no number), `I_first`, `I_second` (part of the Second Crusade), `I_numbered`, `I_parallel` (a separate Spanish count), `I_linked`, `I_reason` (the text says why). Endings `_reported` and `_denied` mean the author reports or rejects the view. Rows with coder `machine_located` were found by script and not read one by one.
