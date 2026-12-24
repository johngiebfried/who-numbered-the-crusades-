# Strand L protocol: Spain, the Reconquista and the count

24 December 2026. The author asked for a full study of Spanish writers from 1500 to the present: how the Reconquista and the crusade numbers overlay. This overrides the 22 December decision to stop collecting, for Spain only.

## Questions

1. Do Spanish-language writers put Iberian campaigns inside the numbered count, count them separately, or leave them out? When does that change?
2. Where did the numbers come from? The author's hunch: from France, under the Bourbons.

## Two layers

**Frame.** archive.org texts in Spanish dated 1500-1935 whose titles match eight subject queries (universal, church, Spanish and regional history, crusades and orders, reference works, school books, military and literary history; queries in `scripts/strand_l/uni.py`). 3,773 texts were fetched and 3,377 have over 20,000 characters. A script searched the whole OCR for ordinals from four up with *cruzada*, for totals, and for *cruzada* near Iberian place names. Rates come from this layer only.

**Found works.** 323 Google Books queries, 6,367 volumes kept, 706 searched inside. These were found by looking for numbers and Reconquista phrases, so they support no rates.

The 505 frame texts dated before 1760 were fetched a second time and searched with wider patterns that allow for the long s.

## Coding

A script proposed the crusade meant by each number; Claude read every proposal and corrected it (`data/strand_l/review/`). Works are deduplicated by copy, and tables count a series once per period. Dates of *Espana sagrada* vols. 30-51 are corrected from the catalogue's blanket date.

## Check

- 70 numbers drawn at random (seed 20261224) and looked up again: 66 stand, 2 wrong, 2 not supported by the visible text. All four fixed.
- All 226 rows that had been accepted from the script were then reread, and four more corrected.
- 60 frame texts coded "no number" were searched again with a different pattern: none missed.
- **No human has second-coded this strand.**

## Limits

OCR before 1750 is poor. Most works after 1935 are snippets. Country of printing is not coded. Translations are marked only where known, so their share is a minimum. Catalogue dates of journals and reprints are often wrong.
