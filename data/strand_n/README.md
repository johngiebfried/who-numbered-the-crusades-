# Strand N: names versus numbers (25 December 2026)

Tests John Giebfried's conjecture that a crusade with no easy name tends to get a number. Protocol: `notes/strand-n-protocol.md`. Findings: `notes/findings/2026-12-25-names-versus-numbers.md`. Separate from v0.9.0, which is unchanged.

| File | What it is |
|---|---|
| `cases.csv` | 26 crusades with the facts used in the tests, coded without reference to numbers |
| `scan_names.py` | Finds names around every crusade word in a text (English, French, German, Italian) |
| `rejects.csv` | False matches, with the reason |
| `name_hits.csv` | Every match with its context. `reject` blank = counted |
| `build.py`, `n6_rivals.py` | Make `n2_agreement.csv`, `n6_rivals.csv`, `results.txt`. Need pandas and SciPy, and the project's `units.csv` |
| `ngrams_per_billion.csv` | Google Books Ngrams (2019 corpora), uses per billion words by period |

513 texts scanned. 80 accepted matches read at random: 77 right. Coded by Claude; no human has second-coded it. Latin, Dutch and Spanish texts were not scanned for names. Works on lending only (89 scans) could not be read.
