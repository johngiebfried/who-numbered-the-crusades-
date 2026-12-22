# Verification sample, 19 December 2026

Report: `notes/findings/2026-12-19-verification-sample.md`.

| File | What it is |
|---|---|
| `sample.csv` | The drawn works (seed 20261219, 12% per `verification_level` stratum), from `scripts/verification/draw_sample.py` |
| `blind_packet.csv` | What the second coder saw: bibliographic fields, URL, claim locators; no codes |
| `recode.txt` | The blind recode as written, one line per work: `work_id \| route \| enumerates \| highest \| scheme \| signature \| claims \| note` |
| `recode.csv` | `recode.txt` parsed, with main-count slots |
| `agreement.csv` | Per field: n, agreements, percent agreement, Cohen's kappa, overall and by stratum |
| `work_summary.csv` | Per work: slot conflicts, codes only in the record, codes only in the recode |
| `disagreements.csv` | Every work × field difference: category (e123_coverage, recode_found_more, record_only, conflict, work_field, summary), verdict from `adjudication.csv`, recoder's note |
| `adjudication.csv` | Hand verdicts per work (field `*` = all fields): record_incomplete, record_right, count_assignment, interpretive, convention, both_right, unconfirmed (record value not found by the recoder); with the evidence checked |

Claims notation in `recode.txt`: `X=n` main ordinal of referent X; `!` = labelled last; `alt:`, `alt2:`, `rep:` (reported), `aside:` prefix another count; `T=n` stated total; `X~` unnumbered; `X-` absent; `X>Y` X included in Y; `D+F=5` a bundle. Routes: `ocr_text`, `page_image`, `transcription`, `snippet` (search snippets only: archive.org full-text search on lending items, Google Books), `not_found`, `not_reached`.

Rerun after more works are recoded: `python3 scripts/verification/compare.py`. The comparison only reads `works.csv` and `claims.csv`.
