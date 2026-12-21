# Strand K session 2: the school-book draw, filled and coded (20 December 2026)

Protocol: `notes/strand-k-protocol.md` (amendments of 20 December). Session 1 (reference shelf): `notes/findings/2026-12-19-strand-k-session-1.md`. Data: `data/strand_k/draw.csv`, `universe.csv`, `rates.csv`. Rows: `scripts/add_strand_k_2026_12_20.py` reading `scripts/strand_k_coding.json`.

## 1. What was done

The `k_school` draw was rerun from the start in the desktop browser on archive.org with the fixed script (`scripts/browser/strand_k_draw.js`, fourth version: notice filter, no browser cache, full texts checked against Content-Length). All 36 language-decade cells ran to their stop rule.

- **Examined:** 3,481 items in hash order; **pre-screened:** 315; **screened in by the coder on the first 3,000 characters:** 64; **kept** (first 4 per cell): 60, of which **57 coded** and 3 kept uncoded (the volume with the crusades is not on archive.org or its OCR is unreadable: Ségur 1834, Dürr–Klett–Treuber 1896, Assmann 1902).
- **Rows:** 49 new `rk-` works and 163 claims (c07001–c07163). Eight drawn books were already in the corpus and got `k_school` added to `census_frame`; three of those were recoded from the full text (section 4).
- Validation: 0 errors, 174 warnings (unchanged from main).

**Yield.** The archive.org universe is mostly learned history. Eight cells kept no book at all (FR 1810s, 1870s, 1900s; DE 1910–14; EN 1800s, 1820s, 1830s, 1890s), and many kept fewer than four. English cells lose most items to the British-imprint rule and to the school screen. So the school frame gives **57 books, not 144**, and every rate below has a wide interval. Treat the pools as indications, not estimates.

## 2. School rates by pool

Numbering = numbers at least one crusade past the Third. Family shares are of numbering books. From `data/strand_k/rates.csv` (Wilson 95% intervals there).

| | 1800–29 | 1830–59 | 1860–89 | 1890–1914 | all |
|---|---|---|---|---|---|
| French books coded | 2 | 3 | 4 | 4 | 13 |
| French numbering | 0 | 2 | 4 | 3 | 9 (69%) |
| French modern eight | – | 1 (Desmichels 1847) | 1 (Duruy) | 1 (Grégoire–Gaillard 1895) | 3 |
| French other numbering | – | Bonnechose 1850 (C 4, L1 5) | Magin-Marrens 1860 near-modern; Trognon 1863 C 4; Raffy 1884 C 5, L2 8 | Parmentier 1896 C 4; Debidour 1895 C 4 | |
| German books coded | 12 | 9 | 8 | 1 | 30 |
| German numbering | 5 | 4 | 6 | 1 | 16 (53%) |
| German Frederick-fifth seven | 0 | 2 (Handbuch 1835, Dietsch 1854) | 2 (Weber 1879, 1888) | 1 (Sattler 1896) | 5 |
| German near-modern (C4 D5 F6) | 0 | 1 (Dittmar 1841) | 1 (Valkus 1870) | 0 | 2 |
| German other | 3 (Becker 1804, 1814 split Third; Cammerer 1828 ten) | 1 (Höfler 1845 C4 D5) | 2 (Zarański 1865 D4 F5 L1 6 L2 7; *Weltgeschichte in Biographien* 1868 F 4) | 0 | 6 |
| German partial | 2 (Bredow 1806 C4 D5; Breyer 1817 C 4) | 0 | 1 (Welter 1868 C 4) | 0 | 3 |
| English books coded | 2 | 3 | 7 | 2 | 14 |
| English numbering | 0 | 0 | 3 | 1 | 4 (29%) |
| English numbering books | – | – | Ince & Gilbert 1864 (seven, L2 6); Engelbach 1862 (nine, L1 8, L2 9); Guizot–Masson 1889 (L1 6) | Church 1914 (C 4) | |

No German or English school book in the sample prints the modern eight. No school book in any language has Henry VI fourth.

## 3. Hypotheses (protocol section 5)

- **K-H1 (French school majority modern eight by the 1840s): not settled.** The 1830–59 pool has two numbering books, one modern eight (Desmichels's own *Précis*, 1847) and one Millot-type count (Bonnechose 1850). Half is not "fewer than half", so the test does not sink the hypothesis, but N = 2 cannot carry it either. Across 1830–1914 only 3 of 9 numbering French school books carry the full modern eight; the rest number a few slots (usually C 4) without committing. The modern eight is the most common complete scheme in French school books, not the majority of numbering ones.
- **K-H2 (German school books did not converge on the modern eight before 1914): holds.** None of 16 numbering German school books has it. The Frederick-fifth seven is the most common complete scheme (5 of 16) from the 1830s on. The near-modern C4 D5 F6 run appears twice (Dittmar 1841, Valkus 1870) without Louis IX's two crusades as seventh and eighth.
- **K-H3 (English school books rarely numbered past the Third before 1870): holds, weakly.** 2 of 8 English books in 1800–69 number past the Third (25%, under the one-third line), and both are 1860s books with idiosyncratic counts (seven; nine).
- **K-H4 (most school books do not number): holds for English (4 of 14) and for German books before 1860 (9 of 21), fails for French from 1830 (9 of 11) and German 1860–89 (6 of 8).** Numbering a crusade past the Third became the norm in French school books by mid-century, but numbering all of them did not.

## 4. Corrections to existing rows

- **Duruy, *Histoire de France* (ss-fr-1876-duruy-hdf).** The same scan, t. 1 ch. XX pp. 276–277, numbers the full modern eight ("La cinquième (1217) et la sixième (1228) furent sans importance"); the row had C 4 only. Recoded modern_eight.
- **Becker, *Weltgeschichte für die Jugend* (sb-de-1804-becker-weltgeschichte).** Theil 4 read in full: Barbarossa's expedition is the third and Richard and Philip's the fourth, so C is fifth without Henry VI. Recoded from moreri_eight to other (split Third). L1 7 still rests on the earlier snippet of Theil 5. The 1814 edition (rk-1814-becker-weltgeschichte) has the same scheme.
- **Cammerer, *Grundriß* 1828 (sb-de-1828-cammerer-grundriss).** The synchronistic table numbers ten crusades: 1101 second, Henry VI fifth, C sixth, D seventh, F eighth, the Barons' crusade ninth, L1 tenth. Upgraded from snippet to full text.

## 5. Calls made (coordinator judgement)

- Person-relative ordinals ("la seconde croisade de saint Louis", "Ludwigs zweiter Kreuzzug") are `unnumbered` with a note, as in Strand F.
- Volume rule: when the drawn volume does not cover the crusades, the volume of the same edition that does is read and the row's note names both identifiers. Where that volume is missing or unreadable, the book is kept uncoded and does not count in the denominators.
- Sinnett 1853: only "Richard I. 1189 Fourth Crusade" is coded; the rest of the chart's labels could not be placed with confidence from the OCR.
- Zarański 1865 (Vienna, k. k. ministry approval) is tradition Austria; Menzel 1825 (Zürich imprint, German author) is Germany.
- Grégoire–Gaillard 1895 §14, "Le chiffre des croisades est de pure convention", is noted here; no reason row added.

## 6. Next steps

1. Raise K where cells fell short only if a second universe is added (Gallica, HathiTrust full-text search, GEI-Digital for German school books): archive.org is close to exhausted for school books in several cells.
2. Read the 46 `to_read` reference cells (session 1 §4).
3. The three kept-uncoded books need their crusade volumes from another library.
