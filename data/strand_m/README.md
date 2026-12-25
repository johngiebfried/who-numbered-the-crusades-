# Strand M: Venice and the expedition of 1202-04

Collected 24-25 December 2026, after version 0.9.0 was frozen, at the author's request. **Kept apart from `data/works.csv` and `data/claims.csv`.** Nothing here is merged into v0.9.0.
Protocol: `notes/strand-m-protocol.md`. Findings: `notes/findings/2026-12-25-venice-fourth-crusade.md`.

| File | What it holds |
| --- | --- |
| `works_ve.csv` | 101 works: how each names the expedition, whether it says crusade, and what number it gives |
| `other_counts.csv` | Numbers the same works give to other expeditions, including Venice's own of 1122-24 |
| `all_crusades.csv` | Second pass: every crusade in the 79 Venetian and translated works, one row per book and crusade |
| `frame.csv` | 60 archive.org text versions that tell the story, with and without a number. The only file that supports rates |
| `frame_excluded.csv` | What was removed from the frame by hand, and why |
| `search_log.csv` | Google Books queries, with volumes kept |
| `results.txt` | Output of `analysis/strand_m_analysis.py` |
| `check/` | The checks |

`layer`: `venetian` (written in or for Venice, or published there on its history; authors' birthplaces not systematically checked), `foreign_in_translation`, `italian` (comparison only).

`status`: `no_crusade_noun` (no word for "crusade" found for this expedition; "crusaders" may occur), `crusade_unnumbered`, `numbered`, `numbered_qualified` ("so-called", "improperly"), `implicit` (neighbours are numbered, so the number follows by position), `ordinal_expedition` ("fourth expedition"), `counted_not_a_crusade`, `editor_number` (a modern editor's number on a text that has none), `other_expedition_only`.

`state` in `all_crusades.csv`: `numbered`; `told_without_number` (a passage was read and has no number); `no_passage_found` (whole text searched with cue words, which can miss a passage); `not_checked`. The last two are not evidence of silence. M077 to M081 were found by searching for numbers, so do not compute shares from them.

`composed` and `edition_read` are separate because medieval texts were read in later editions. Locators: a decimal is a position in the archive.org OCR text (0.695 = 69.5% of the way through); otherwise a page, or a Google Books page id (`PA`, `PT`, `RA`).
Codes in `other_counts.csv` follow `data/expeditions.csv`, plus `V1100` (Venetian fleet of 1099-1104) and `V1122` (Doge Domenico Michiel's crusade, 1122-24).
Wording is given in modern spelling where old type splits or confuses letters. Wording after 1930 is cut to eight words.
