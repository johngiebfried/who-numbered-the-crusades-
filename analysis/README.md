# Analysis scripts (Frame and Fill, 4 December 2026)

The scripts behind `notes/findings/2026-12-04-frame-and-fill.md` (project copy `claude/findings-2026-12-04-frame-and-fill.md`). They read `data/` and change nothing in it.

Run from this folder with Python 3, pandas and SciPy:

```
export CRUSADE_REPO=/path/to/checkout
mkdir -p out
python3 a2_descriptives.py
```

| Script | What it does | Findings |
| --- | --- | --- |
| `lib.py` | Loader: one scheme per work from main-count claims; entropy, periods, genre groups | all |
| `a1_median.py` | Consensus score of all 3,280 monotone numberings of the post-Third expeditions | 5 |
| `a1b_median_variants.py` | The 255 merge-free candidates; pre-1823 corpora split by genre | 5 |
| `a1c_plurality_and_compilers.py` | Slot-wise plurality; Monte Carlo of synthesizing compilers | 5 |
| `a2_descriptives.py` | Total conservation, positional instability, merge gravity, genre roles, rates by language | 1, 3, 4, 7, 8 |
| `a2b_compensation.py` | Permutation test of insertions against deletions | 1 |
| `a2c_replication.py` | Distinct configurations and how many works carry each | 1 |
| `a2d_complete.py` | Complete schemes; defines `complete()` | 1 |
| `a3_checks.py` | Edward, Henry VI and Barons rates; ordinal entropy by language | 2, 3, 8 |
| `a5_transmission.py` | Agreement on shared slots along stemma links and citations | 6 |
| `charts_data.py` | Data for the charts on totals and hinges | 1, 3 |
| `v_check.py` | Independent re-implementation of the key figures | check |

**Out of date since:** the report describes the record of 4 December 2026 (133 complete schemes). On the record of 22 December every script here still runs, and `v_check.py` gives 258 complete schemes in 54 configurations, 131 ending at eight. The report's figures have to be recomputed before they are cited. `CRUSADE_REPO` is now optional: the scripts default to the checkout they sit in.

Checked on commit 0b1e96c on 5 December 2026: `v_check.py` gives 133 complete schemes, 80 ending at eight, the modern eight ranked 52nd of 255 against pre-1823 print, and `a2b_compensation.py` p = 0.29 by distinct configuration, as in the report. One change from the project copy: `v_check.py` reads `CRUSADE_REPO` instead of a hard-coded path.
