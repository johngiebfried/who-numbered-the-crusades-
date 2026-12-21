# Strand K: Italian and US school-book cells (21 December 2026)

Protocol: `notes/strand-k-protocol.md`, amendment "Italy and US cells" (21 Dec, written before the draw). Draw: `scripts/strand_k_draw.py` (container port of the browser script, same rules and hash order). Rows: `scripts/add_strand_k_it_us_2026_12_21.py` (works `rk-`, claims c07401–c07489). Data: `data/strand_k/draw.csv`, `universe.csv`, `rates.csv`. Built on PR 38 (session 3 gap fill).

## 1. What was done

24 new cells (Italian and US English, 1800–1914), run to the stop rule (10 pre-screened or 150 examined, or the universe exhausted). 2,040 items examined, 158 pre-screened, **49 kept** (11 Italian, 38 US), all coded. Three kept books were already in the corpus (Lévi Alvarès in Italian 1845, Zalla 1890, Anderson 1870) and got `k_school` added. Validation: 0 errors, 173 warnings (unchanged).

**Italian yield is poor.** The title universe (*storia d'Italia*, *storia universale*, *medio evo* …) on archive.org is dominated by learned works (Cantù, Botta, Balbo, Gregorovius, Rohrbacher) and source editions. Five cells kept nothing (1800s, 1850s, 1880s, 1900s, 1910–14), and the 1890–1914 pool is one book. The session-3 rule (10), continuing empty cells down the hash order, was **not** applied here: every empty Italian cell except 1850s exhausted its universe, so continuing would add nothing. A better Italian universe would be the Biblioteca Digitale Italiana / Internet Culturale school-book collections or the INDIRE *Edisco* textbook database; neither was tried.

**US yield is good.** Every US cell from the 1830s on kept 3–4 books. The 1820s kept none (the universe is mostly reprints of British learned histories), and the 1800s cell's second book is a misdated 1900 college text (below).

## 2. Rates (from `rates.csv`; Wilson 95% intervals there)

| | 1800–29 | 1830–59 | 1860–89 | 1890–1914 | all |
|---|---|---|---|---|---|
| Italian coded | 3 | 4 | 3 | 1 | 11 |
| Italian numbering past the Third | 0 | 1 (Lévi Alvarès 1845, modern eight) | 2 (De Angeli 1870 C 4; Sforzosi 1873 C 4) | 1 (Zalla 1890, Frederick-fifth seven) | 4 (36%) |
| US coded | 4 | 11 | 11 | 12 | 38 |
| US numbering past the Third | 2 | 7 | 7 | 8 | 24 (63%) |
| US modern eight | 0 | 1 (Hart 1849) | 2 (Thalheimer 1874, Steele 1883) | 2 (Duruy tr. 1891, Myers 1905) | 5 |
| US other full schemes | Guggenberger [1900] Gibbon seven | Kerney 1855 Henry VI fourth (Moréri slots) | Anderson 1870 Frederick-fifth seven; Quackenbos 1879 Gibbon seven; P. Smith 1885 Henry VI fourth | Harding 1912 Frederick-fifth (C 4, F 5, L1 6) | |
| US partial | Tytler 1813 (C 4, D 5; table L1 5) | Frost 1832, Worcester 1833/1854 (C 4), Russell 1839/1854 (L2 "eighth and last") | Taylor 1861 (C 4, D 5, total 7), Keightley 1875 (C 4, table L1 5) | School Hist. of France 1897, Duruy HoF 1896 (C 4, L1 7), Thalheimer 1903 (L2 8), Thomas 1913 (C 4, L2 8), Adams 1914 (C 4, "eight crusades, as they are commonly reckoned") | |

Misdated item (amendment 12): Guggenberger, *General History of the Christian Era*, is catalogued 1800 and has a 1900 imprimatur. Without it the US 1800–29 pool is 1 of 3 numbering (Tytler), and the all-period rate 23 of 37.

## 3. Readings

- **US school books number far more than British ones.** 63% of US school books number past the Third against 28% of British-imprint books in the same frame (8 of 29). The difference is there from the 1830s.
- **No dominant US scheme before 1914.** Of 24 numbering books, 5 have the full modern eight, 2 the Frederick-fifth seven, 2 the Gibbon seven, 2 Henry VI fourth, and 13 number only a few slots. The partial ones are mostly British texts reprinted or adapted (Tytler, Keightley, Russell after Sadler) and carry the C 4 that all schemes share. The modern eight arrives in US school books in 1849 (Hart) and is the most common full scheme after 1870, often via translated French textbooks (Duruy 1891) and the Myers texts. Quackenbos 1879 and Guggenberger 1900 show the Gibbon seven (F unnumbered) still in use.
- **Adams 1914** ("eight crusades, as they are commonly reckoned") and P. Smith 1885 ("variously reckoned the Seventh or the Eighth") show US college texts treating the count as a convention, as Grégoire–Gaillard did in France in 1895.
- **Italian school books rarely number.** The 1860s–70s books number the Fourth and stop. This fits Strand I (programmes: technical schools 1860–61 "sette crociate", Naval Academy 1896 "otto"), but N = 11 can only say that numbering past the Fourth was not routine in Italian school books.

## 4. Limits

- Coding scope: ordinals from the fourth up, totals and "last" were coded for every kept book; E1–E3 only where the passage read showed them. Rates do not depend on E1–E3.
- Screening is one coder (Claude) on the first 3,000 characters plus the crusade passages; the decisions and reasons are in `draw.csv`.
- US imprint rule: the first place found in publisher + first 6,000 characters; American reprints of British books count as US (they were sold and used there). That inflates the partial category with British texts.
