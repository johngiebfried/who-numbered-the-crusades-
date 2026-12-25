# Checks, 25 December 2026

`wording_check.txt` is the output of `scripts/strand_m/check_sources.py`: 127 checks (96 works, 31 other counts). 103 are exact and 4 near. The other 20 were read by eye:

- Old type or broken OCR, read in the OCR text at the locator: M003, M005, M007, M009, M010, M011, M013, M016, M017, M018, M023 (twice), M105 (twice), M119, M036/CH.
- M020 (Foscarini) checked on the page image, p. 121. M102 and M121: the words are there, split by a line break or a snippet edge.
- M067 is a title-only record. Nobody has opened the book.

Silences: no text coded without a number contains "fourth/fifth crusade" of 1202-04. The three hits in M006 are Carile's own prose, not the chronicles. The two in M030 are other expeditions.

`negatives_sample.txt`: 60 random texts from the 2,008 Venetian-layer texts in which the detector found no account (seed 20261225). One of the 60 did number the expedition in passing (Rawdon Brown 1865, a second copy of M048). So the frame misses passing mentions.

The same reader (Claude) coded and checked. No human has second-coded any of this.
