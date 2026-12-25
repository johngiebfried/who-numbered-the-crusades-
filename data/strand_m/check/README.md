# Checks, 25 December 2026

`wording_check.txt` is the output of `scripts/strand_m/check_sources.py`: the first pass (96 works, 31 other counts) plus the second pass (`/all` rows, one per crusade told or numbered in `all_crusades.csv`). In the first pass 103 of 127 were exact and 4 near; the other 20 were read by eye:

- Old type or broken OCR, read in the OCR text at the locator: M003, M005, M007, M009, M010, M011, M013, M016, M017, M018, M023 (twice), M105 (twice), M119, M036/CH.
- M020 (Foscarini) checked on the page image, p. 121. M102 and M121: the words are there, split by a line break or a snippet edge.
- M067 is a title-only record. Nobody has opened the book.

Second pass, rows not exact: old type or broken OCR, read at the locator (M003, M005, M009, M013, M024/F, M026/F, M029/E3, M040/L1, M040/L2); near matches in Google Books snippets (M021/F, M025/L1, M030/E3, M039/D, M065/F, M077/L2). Three long phrases are not found by the search box: M021/L2 was read on the page image, M041/L2 and M065/L2 in the snippet. Page images were read for Musatti 1881 (pp. 184, 216), Bellomo 1840 (pp. 252, 472, 473), Pianton 1855 (p. 978) and Sandi 1755 (p. 665).

Silences: no text coded without a number contains "fourth/fifth crusade" of 1202-04. The three hits in M006 are Carile's own prose, not the chronicles. The two in M030 are other expeditions.

`negatives_sample.txt`: 60 random texts from the 2,008 Venetian-layer texts in which the detector found no account (seed 20261225). One of the 60 did number the expedition in passing (Rawdon Brown 1865, a second copy of M048). So the frame misses passing mentions.

The same reader (Claude) coded and checked. No human has second-coded any of this.
