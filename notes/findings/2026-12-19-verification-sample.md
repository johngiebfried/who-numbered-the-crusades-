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
| OCR text layer read in full or around the locator (archive.org, GEI-Digital, MDZ hOCR; Gallica, ANNO and Google Books text in John's Chrome) | 73 |
| Search snippets only (archive.org full-text search on lending items; Google Books snippet images) | 16 |
| Page image viewed (MDZ IIIF; Google Books, Delavigne 1835) | 2 |
| Proofread transcription (Wikisource) | 1 |
| Passage not found in the text | 1 |
| Not reached | 8 |

92 of 101 works were recoded (91%). By stratum: full_text 63 of 66, snippet 28 of 29, contents 2 of 3; the paper_table, secondary and unverified rows were not reached. Four legacy rows with no title or URL (Ploetz 1867, Raumer 1823, Damen-Conversations-Lexikon, Pütter 1795) were identified from author and year and read on archive.org/MDZ. The browser pass on 20 December reached Gallica and ANNO (Claude in Chrome passes the Cloudflare check), Google Books page and snippet images, and 14 archive.org lending items through the full-text search API filtered to one identifier. Le Bas 1847 (t. 2) was found in Google Books full view on 21 December and read there; that read was not blind, because the record codes were already known. The 8 not reached are legacy rows that cannot be identified from the record or whose edition is not online (Ploetz 1883, Pütz 1849, Cantù 1848, Michaud–Poujoulat 1838, Carion–Bullinger 1550, Pasquier 1590, English Wikipedia 2026, Netzwerk Lernen 2018).

**Two cautions on the new rows.** The 16 snippet recodes see only what a phrase search returns, so a blank in the recode is weak evidence of absence. Two ANNO articles (1932, 1944) were read through Chrome's automatic English translation; the German wording must be checked before anything is coded from them.

## Agreement (92 works compared)

| Field | % agreement | Cohen's κ |
|---|---|---|
| H6 | 97.8 | 0.88 |
| C | 83.7 | 0.72 |
| D | 92.4 | 0.86 |
| F | 94.6 | 0.91 |
| B | 95.7 | 0.65 |
| L1 | 89.1 | 0.82 |
| L2 | 94.6 | 0.91 |
| E | 95.7 | 0.58 |
| total | 91.3 | 0.64 |
| enumerates | 67.4 | 0.50 |
| highest_ordinal | 83.7 | 0.80 |
| scheme_family | 71.7 | 0.63 |
| signature_match | 93.5 | 0.83 |
| all eight slots identical (H6–E) | 66.3 | – |

By stratum (full_text n=62 / snippet n=28): C 87.1 / 75.0, L1 88.7 / 92.9, scheme_family 75.8 / 60.7, enumerates 67.7 / 67.9, all eight slots identical 71.0 / 60.7. Full table: `agreement.csv`.

κ for E is lower than its raw agreement (95.7%) because Edward is rarely numbered (prevalence problem). E1–E3 are left out of the headline: the record codes the First to Third only sporadically (251 claims in all), while the recode coded them whenever printed, so nearly all their differences are a coverage convention, not disagreements.

## What the differences are

Of 209 slot cells (H6–E) where **both** coders recorded an ordinal, 206 agree (98.6%); the three conflicts are the same as before the browser pass. Almost all the slot disagreement is about **what was captured**, not **what the source says**:

Every slot difference was adjudicated on 20 December (`adjudication.csv`, merged into `disagreements.csv`). Page images were read where a reading was in doubt (archive.org IIIF and MDZ; copies in the project files under `evidence/verification-2026-12-19/`).

| Verdict (cells in H6–E and total) | Cells | Works |
|---|---|---|
| Record incomplete: the source prints an ordinal or total the record lacks | 28 | 20 |
| Count assignment: same claims, different count chosen as `main` | 16 | 4 |
| Interpretive (both readings defensible) | 5 | 4 |
| Coding convention (codebook silent) | 4 | 3 |
| Unconfirmed: record value not found by the recoder (Langer 1940 total 8; snippet search) | 1 | 1 |
| Record right, recode wrong or incomplete | 4 | 4 |
| Both right (different tables in one work) | 2 | 1 |

(Before the browser pass this table also counted E1–E3 cells; it now counts only H6–E and the total.)

**Headline for the article: no ordinal in the record was contradicted by its source.** The record's errors are omissions: in 20 of 92 checked works (22%) the source prints at least one ordinal the record does not capture, usually a C 4 or an L1/L2 next to a captured D 5/F 6 (Sargent 1849 C 5, Coulton 1930 L1 7/L2 8, Malet 1928 C 4, Gindely 1871 C 4, Corso 1851 D in the sixth; from the browser pass, Sethe 1955 C 4 and F 5 beside the coded L1 6/L2 7, Nouveau Petit Larousse 1952 C 4 and D 5, Le Bas 1847 D 5). This is the record's evidence scope: many rows were coded from the passage that answered a strand's question. It is also why `enumerates` is `partial` in the record and `yes` in the recode in many works. Counts and family codes built on these rows are lower bounds, not wrong values.

The three conflicts:

- `sd2-1886-stubbs-lectures`: **record right.** Page image p. 197: the running head THE FIFTH CRUSADE sits over Andrew of Hungary's 1217 expedition and "the expedition against Damietta in 1219"; the Villehardouin crusade ends on the previous page. The recode misread it.
- `sb-de-1842-streit-atlas`: **both right.** The German table has "1228 Fünfter Kreuzzug" (record F 5); the universal Zeittafel has "1228 Vierter Kreuzzug" and "1248 Fünfter u. letzter Kreuzzug" (recode F 4, L1 5 last). The universal table could be added as an alt count.
- `si-1850-cantu-vii-t3-versailles`: **interpretive.** Name lists, not ordinals: the fifth list includes grand masters up to 1250, the sixth includes Thibaut of Champagne (1239) and 1270 crusaders.

Three record values the blind recode missed were confirmed by targeted checks on 21 December: Fleury t. 18 C 4 ("quatriéme Croisade", missed because of the accent), Csendes 1996 E1/E2 (timeline "Erster/Zweiter Kreuzzug", nominative), Le Moyen Âge 2001 "Il y eut en tout neuf croisades". Le Bas 1847 heads "§ II. CINQUIÈME CROISADE" for Andrew of Hungary and runs Frederick II on inside it, with no § III: the sixth is skipped in print, then § IV SEPTIÈME and § V HUITIÈME. Desmichels 1827 lists "le prince Edouard" among the chefs of the "Huitième et dernière croisade": a bundle-vs-leader convention question. Other verdicts worth acting on: Macquer's German church history (1774) has "zum sechsten Kreutzzug" for 1270 on p. 329 (page image), where the record codes the last crusade unnumbered; the 1861 Codice's "quarta Crociata" belongs to the liceo programme, not the technical-school row (recode wrong; the liceo programme could be a row of its own). Two convention questions for the codebook: bundle vs `included` for an expedition told inside another (Haydn 1866), and whether a modern scholar's use of "Fourth Crusade" as a name is an ordinal claim (Constable 2001).

The low-agreement work fields follow the same pattern: `scheme_family` disagreements are mostly `none` vs `other` where one coder saw more ordinals than the other.

## Caveats for publication

1. **The second coder is not independent.** Both codings were made by Claude models. Blind to the codes, but same training, same reading habits, and this session had project notes in context that mention some findings (e.g. the Cantù and Weiß results). Report this as an intra-tool consistency check, not inter-rater reliability. For Digital Medievalist, a human second coder on a subset (say 30 works drawn from `sample.csv`) is needed.
2. **Mostly OCR, not page images.** 73 of 92 recodes used the OCR text layer; page images were read for the doubtful cases only (Stubbs, Macquer DE, Mosheim). OCR loses ordinals (e.g. Streit's "4.7" for the third). This tests coding consistency more than transcription.
3. **Snippet rows are now reached (28 of 29) but tested more weakly**: 16 recodes rest on search snippets, so the recode misses what a phrase search does not return. Two ANNO rows were read in machine translation.
4. Cohen's κ is computed per field over all categories present, unweighted; for slot fields the categories are the ordinals plus "-" (not numbered or not captured).

## Next steps

- Add the missing ordinals for the 19 "record incomplete" works (new coding, ids c09201–c09499), and the Streit universal table as an alt count.
- Settle the two codebook conventions above.
- Identify the eight legacy rows or drop them from the frame.
- Human second coder on a subset, for a reportable inter-rater figure.

## Record fill (21 December 2026)

The record-incomplete works are now filled: `scripts/add_verification_fill_2026_12_21.py` adds 57 claims (c09201–c09257) to 20 works and brings their work-level fields (shorthand, `enumerates`, `highest_ordinal`, `scheme_family`, `signature_match`) into line. Every phrase was re-read on 21 Dec: archive.org djvu text for open items, archive.org full-text search on lending items (snippets, signed in), GEI-Digital plaintext for Gindely, and the page images or Google Books readings already made for Macquer 1774 and Le Bas 1847.

- Added: Sargent C 5; Willson total 6, E2, L1 6; Coulton E2, E3, L1 7, L2 8; Macquer E2, L1 5 (index), L2 6; Sickenberger C 4; Stüve E1–E3, L1 5 (last); Desing E1, L1 5; Malet E1–E3, C 4; Corso D 6; De Sanctis E1–E3, C 4; Enciclopedia militare E1–E3, H6 4, C 5, D 6, F 6; Gindely E1, E2, C 4; Baedeker E1, E3, C 4; Le Bas E2, E3, D 5; Sethe E1–E3, C 4, F 5; Knaur F 5 (weak: table line without its year); Nouveau Petit Larousse E3, C 4, D 5; Layman's guide total 10; Damen-Lexikon total 6; Streit universal table as an alt count (E1, F 4, L1 5 last).
- D+F sixths (Corso, Enciclopedia militare) are coded as two plain claims with the same ordinal, as in the London Encyclopaedia, not as bundle referents.
- Not added: Neues Wiener Tagblatt 1944 total 7 (already a reported total, c04420, which is what the German says); E1 where a source uses "first crusade" only as a name.
- New readings: Sethe 1955 is a full Frederick-fifth seven (C 4, F 5, L1 6, L2 7); Sickenberger 1895 is near_modern (C 4, D 5, F 6); the Enciclopedia militare 1933 has a Moréri-slot eight in its Crociate article.
- The agreement tables above compare the second coding with the record **before** this fill. They were not rerun, since a rerun would compare the recode with claims copied from it.

Counts after the fill (on main of 21 Dec): 902 works, 2,831 claims, 0 errors / 173 warnings.
