# Strand K: sampling frame for rates (1800–1914)

Protocol: `notes/strand-k-protocol.md`. Findings: `notes/findings/2026-12-19-strand-k-session-1.md`.

- `ref_panel.csv`: reference shelf panel, one row per series × decade. `fill` = `read` (edition in force is a corpus row), `proxy` (nearest read edition of the same series within five years), `to_read`, `blank_not_yet`, `blank_closed`.
- `universe.csv`: the archive.org universe per language-decade cell (query dates, size where captured).
- `draw.csv`: every item examined in the school draw, in hash order, with its eligibility status and the work row it became. Empty until the draw is rerun.
- `rates.csv`: derived by `scripts/strand_k_rates.py`; do not edit.
