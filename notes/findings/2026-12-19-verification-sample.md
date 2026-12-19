# Verification sample and second coding, 19 December 2026

Sampled from main at 86808cb (814 works, 2,397 claims). Nothing in `data/works.csv` or `data/claims.csv` was changed: every difference is logged in `data/verification/2026-12-19/disagreements.csv` for adjudication.

## Design

- **Unit:** the work (cluster sample: all of a sampled work's claims come with it).
- **Strata:** `works.verification_level`. 12% of each stratum, rounded up, at least one per stratum. Seed 20261219. Script: `scripts/verification/draw_sample.py`.
- **Drawn:** 101 of 814 works (12.4%), carrying 311 of 2,397 claims (13.0%). full_text 66, snippet 29, contents 3, paper_table 1, secondary 1, unverified 1.
- **Blind packet:** the second coder saw only bibliographic fields, the URL and the claim locators (`blind_packet.csv`), never the codes, phrases or notes. Each work was coded from the source, in the notation in `recode.txt`.
- **Comparison:** `scripts/verification/compare.py` compares main-count ordinals by slot (bundle claims count for every member, as in `derive_from_claims.py`), the stated total, and the hand-coded work fields. Blank `scheme_family` is read as `none`, blank `signature_match` as `no`.

## Reach

| Route | Works |
|---|---|
| OCR text layer read in full or around the locator (archive.org, GEI-Digital, MDZ hOCR) | 62 |
| Page image viewed (MDZ IIIF) | 1 |
| Passage not found in the text | 1 |
| Not reached | 37 |

64 of 101 works were recoded (63%). Reach is uneven by stratum: full_text 50 of 66, snippet 12 of 29, contents 1 of 3, and none of the paper_table, secondary and unverified rows. The 37 not reached are Gallica (Cloudflare), ANNO (Cloudflare), Google Books (403), Wikisource (429), archive.org lending items with no public text layer, and rows with no URL. Most need John's browser. **The agreement figures below therefore describe the open full-text part of the record much better than the snippet part.**

## Agreement (63 works compared)

| Field | % agreement | Cohen's κ |
|---|---|---|
| H6 | 96.8 | 0.86 |
| C | 81.0 | 0.68 |
| D | 92.1 | 0.86 |
| F | 95.2 | 0.92 |
| B | 93.7 | 0.57 |
| L1 | 85.7 | 0.77 |
| L2 | 92.1 | 0.87 |
| E | 95.2 | −0.02 |
| total | 96.8 | 0.74 |
| enumerates | 65.1 | 0.44 |
| highest_ordinal | 87.3 | 0.84 |
| scheme_family | 74.6 | 0.66 |
| signature_match | 93.7 | 0.84 |
| all eight slots identical (H6–E) | 61.9 | – |

By stratum (full_text n=50 / snippet n=12): C 86.0 / 58.3, L1 88.0 / 83.3, scheme_family 80.0 / 50.0, enumerates 70.0 / 41.7, all eight slots identical 68.0 / 41.7. Full table: `agreement.csv`.

κ for E is near zero only because Edward is almost never numbered (prevalence problem); its raw agreement is 95%. E1–E3 are left out of the headline: the record codes the First to Third only sporadically (251 claims in all), while the recode coded them whenever printed, so 117 of their 122 differences are a coverage convention, not disagreements.

## What the differences are

Of 149 slot cells where **both** coders recorded an ordinal, 146 agree (98.0%). Almost all the slot disagreement is about **what was captured**, not **what the source says**:

- **Recode found more (25 cells in 20 works).** The second coder read the whole text and found ordinals the record does not have, usually a C 4 or an L1 next to a captured D 5/F 6 (Sargent 1849 C 5, Coulton 1930 L1 7/L2 8, Macquer DE 1774 L1 5/L2 6, Malet 1928 C 4, Gindely 1871 C 4). This is the record's evidence scope (many rows were coded from the snippet or passage that answered a strand's question), and it is why `enumerates` is `partial` in the record and `yes` in the recode in 18 works.
- **Count assignment (4 works).** Same claims, different count chosen as `main`: Adams 1883 (table vs narrative), Bréhier 1908 (record main, recode `reported`: "It has been customary to describe the Crusades as eight"), Anquetil 1817 (index vs Table chronologique), and Haydn 1866 (bundle vs `included` for Richard of Cornwall and Edward).
- **Substantive conflicts needing a page check (3 works):**
  - `sb-de-1842-streit-atlas`: record F 5; recode reads the Zeittafel as "1228 Vierter Kreuzzug" (F 4) and "1248 Fünfter u. letzter Kreuzzug" (L1 5).
  - `sd2-1886-stubbs-lectures`: record D 5; recode found no D 5, and found a running head "THE FIFTH CRUSADE" over the Villehardouin crusade (C, coded alt).
  - `si-1850-cantu-vii-t3-versailles`: record puts the Barons' Crusade (B) in the fifth list; recode puts 1270 names (L2) in the sixth. Reading of a name list, not of an ordinal.

The low-agreement work fields follow the same pattern: `scheme_family` disagreements are mostly `none` vs `other` where one coder saw more ordinals than the other.

## Caveats for publication

1. **The second coder is not independent.** Both codings were made by Claude models. Blind to the codes, but same training, same reading habits, and this session had project notes in context that mention some findings (e.g. the Cantù and Weiß results). Report this as an intra-tool consistency check, not inter-rater reliability. For Digital Medievalist, a human second coder on a subset (say 30 works drawn from `sample.csv`) is needed.
2. **OCR, not page images.** 62 of 64 recodes used the OCR text layer; one used the page image. OCR loses ordinals (e.g. Streit's "4.7" for the third). This tests coding consistency more than transcription.
3. **Snippet rows are under-tested** (12 of 29 reached), and they are where the record is weakest.
4. Cohen's κ is computed per field over all categories present, unweighted; for slot fields the categories are the ordinals plus "-" (not numbered or not captured).

## Next steps

- Adjudicate `disagreements.csv` (column `adjudication` is blank). The three substantive conflicts first.
- Reach the 37 works through John's browser (Gallica, ANNO, Google Books, archive.org lending), then rerun `compare.py`.
- Human second coder on a subset, for a reportable inter-rater figure.
- Decide whether "recode found more" rows should get the extra claims (that would be new coding, under ids c09201–c09499, not a correction).
