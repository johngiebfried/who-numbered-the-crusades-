# Strand K: sampling frame for rates (1800–1914)

Protocol: `notes/strand-k-protocol.md`. Findings: `notes/findings/2026-12-19-strand-k-session-1.md`.

- `ref_panel.csv`: reference shelf panel, one row per series × decade. `fill` = `read` (edition in force is a corpus row), `proxy` (nearest read edition of the same series within five years), `to_read`, `blank_not_yet`, `blank_closed`.
- `universe.csv`: the archive.org universe per language-decade cell: size, items examined and the count failing each mechanical rule, pre-screened, kept.
- `draw.csv`: the 315 pre-screened items of the 20 December draw, in hash rank per cell, with the coder's screening decision, status (`kept`, `kept_uncoded`, `in_not_kept`, `out`) and the work row a kept book became. Findings: `notes/findings/2026-12-20-strand-k-session-2.md`.
- `rates.csv`: derived by `scripts/strand_k_rates.py`; do not edit.
