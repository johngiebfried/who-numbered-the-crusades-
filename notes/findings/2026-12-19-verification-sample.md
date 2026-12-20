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
| OCR text layer read in full or around the locator (archive.org, GEI-Digital, MDZ hOCR) | 67 |
| Page image viewed (MDZ IIIF) | 1 |
| Proofread transcription (Wikisource) | 1 |
| Passage not found in the text | 1 |
| Not reached | 31 |

70 of 101 works were recoded (69%). Reach is uneven by stratum: full_text 56 of 66, snippet 13 of 29, contents 1 of 3, and none of the paper_table, secondary and unverified rows. Four legacy rows with no title or URL (Ploetz 1867, Raumer 1823, Damen-Conversations-Lexikon, Pütter 1795) were identified from author and year and read on archive.org/MDZ. The 31 not reached are Gallica and ANNO (Cloudflare), Google Books (403), 13 archive.org lending items with no public text layer, and legacy rows that cannot be identified from the record (no title) or whose edition is not online. These need John's browser; it went offline on 20 December before they could be read. **The agreement figures below therefore describe the open full-text part of the record much better than the snippet part.**

## Agreement (69 works compared)

| Field | % agreement | Cohen's κ |
|---|---|---|
| H6 | 97.1 | 0.87 |
| C | 82.6 | 0.71 |
| D | 92.8 | 0.87 |
| F | 95.7 | 0.93 |
| B | 94.2 | 0.64 |
| L1 | 85.5 | 0.76 |
| L2 | 92.8 | 0.87 |
| E | 95.7 | −0.02 |
| total | 95.7 | 0.71 |
| enumerates | 63.8 | 0.43 |
| highest_ordinal | 85.5 | 0.82 |
| scheme_family | 72.5 | 0.62 |
| signature_match | 94.2 | 0.83 |
| all eight slots identical (H6–E) | 63.8 | – |

By stratum (full_text n=55 / snippet n=13): C 87.3 / 61.5, L1 87.3 / 84.6, scheme_family 78.2 / 46.2, enumerates 67.3 / 46.2, all eight slots identical 69.1 / 46.2. Full table: `agreement.csv`.

κ for E is near zero only because Edward is almost never numbered (prevalence problem); its raw agreement is 95%. E1–E3 are left out of the headline: the record codes the First to Third only sporadically (251 claims in all), while the recode coded them whenever printed, so nearly all their differences are a coverage convention, not disagreements.

## What the differences are

Of 162 slot cells where **both** coders recorded an ordinal, 159 agree (98.1%). Almost all the slot disagreement is about **what was captured**, not **what the source says**:

Every slot difference was adjudicated on 20 December (`adjudication.csv`, merged into `disagreements.csv`). Page images were read where a reading was in doubt (archive.org IIIF and MDZ; copies in the project files under `evidence/verification-2026-12-19/`).

| Verdict | Cells | Works |
|---|---|---|
| Record incomplete: the source prints an ordinal or total the record lacks | 20 | 14 |
| Count assignment: same claims, different count chosen as `main` | 18 | 3 |
| Record right, recode wrong | 4 | 4 |
| Interpretive (both readings defensible) | 5 | 4 |
| Coding convention (codebook silent) | 3 | 2 |
| Both right (different tables in one work) | 2 | 1 |

**Headline for the article: no ordinal in the record was contradicted by its source.** The record's errors are omissions: in 14 of 69 checked works (20%) the source prints at least one ordinal the record does not capture, usually a C 4 or an L1/L2 next to a captured D 5/F 6 (Sargent 1849 C 5, Coulton 1930 L1 7/L2 8, Malet 1928 C 4, Gindely 1871 C 4, Corso 1851 D in the sixth). This is the record's evidence scope: many rows were coded from the passage that answered a strand's question. It is also why `enumerates` is `partial` in the record and `yes` in the recode in 18 works. Counts and family codes built on these rows are lower bounds, not wrong values.

The three conflicts:

- `sd2-1886-stubbs-lectures`: **record right.** Page image p. 197: the running head THE FIFTH CRUSADE sits over Andrew of Hungary's 1217 expedition and "the expedition against Damietta in 1219"; the Villehardouin crusade ends on the previous page. The recode misread it.
- `sb-de-1842-streit-atlas`: **both right.** The German table has "1228 Fünfter Kreuzzug" (record F 5); the universal Zeittafel has "1228 Vierter Kreuzzug" and "1248 Fünfter u. letzter Kreuzzug" (recode F 4, L1 5 last). The universal table could be added as an alt count.
- `si-1850-cantu-vii-t3-versailles`: **interpretive.** Name lists, not ordinals: the fifth list includes grand masters up to 1250, the sixth includes Thibaut of Champagne (1239) and 1270 crusaders.

Other verdicts worth acting on: Macquer's German church history (1774) has "zum sechsten Kreutzzug" for 1270 on p. 329 (page image), where the record codes the last crusade unnumbered; the 1861 Codice's "quarta Crociata" belongs to the liceo programme, not the technical-school row (recode wrong; the liceo programme could be a row of its own). Two convention questions for the codebook: bundle vs `included` for an expedition told inside another (Haydn 1866), and whether a modern scholar's use of "Fourth Crusade" as a name is an ordinal claim (Constable 2001).

The low-agreement work fields follow the same pattern: `scheme_family` disagreements are mostly `none` vs `other` where one coder saw more ordinals than the other.

## Caveats for publication

1. **The second coder is not independent.** Both codings were made by Claude models. Blind to the codes, but same training, same reading habits, and this session had project notes in context that mention some findings (e.g. the Cantù and Weiß results). Report this as an intra-tool consistency check, not inter-rater reliability. For Digital Medievalist, a human second coder on a subset (say 30 works drawn from `sample.csv`) is needed.
2. **Mostly OCR, not page images.** 67 of 70 recodes used the OCR text layer; page images were read for the doubtful cases only (Stubbs, Macquer DE, Mosheim). OCR loses ordinals (e.g. Streit's "4.7" for the third). This tests coding consistency more than transcription.
3. **Snippet rows are under-tested** (13 of 29 reached), and they are where the record is weakest.
4. Cohen's κ is computed per field over all categories present, unweighted; for slot fields the categories are the ordinals plus "-" (not numbered or not captured).

## Next steps

- Add the missing ordinals for the 14 "record incomplete" works (new coding, ids c09201–c09499), and the Streit universal table as an alt count.
- Settle the two codebook conventions above.
- Reach the remaining 31 works through John's browser (Gallica, ANNO, Google Books, archive.org lending), then rerun `compare.py`. The archive.org lending items can be searched with the full-text API filtered to one identifier (snippets only).
- Human second coder on a subset, for a reportable inter-rater figure.
