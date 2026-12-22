# Hand-over: from data collection to analysis

22 December 2026, version 0.9.0. Written for someone who has seen nothing of the project before. It says what was asked, what was found and how firmly, what the data can and cannot bear, and what is still open. Where it disagrees with an older file in this repository, this one is right.

## 1. The question

Everyone learns eight crusades. The people who went on them did not number them, and older books count four, six, seven, eight, nine or ten, with different expeditions in the same slots. The project asks where the usual list came from and how it won. It began as a 2022 article manuscript by John Giebfried, which answered "Mombert, 1894". That answer is wrong. The planned outputs are an article for *Digital Medievalist*, a citable dataset and a public site.

The usual list, called the **modern eight** here:

| No. | Expedition | Code |
|---|---|---|
| 1-3 | 1096-99; 1147-49; 1189-92 | E1, E2, E3 |
| 4 | Constantinople, 1202-04 | C |
| 5 | Andrew II and Damietta, 1217-21 | D |
| 6 | Frederick II, 1228-29 | F |
| 7 | Louis IX in Egypt, 1248-54 | L1 |
| 8 | Louis IX at Tunis, 1270 | L2 |
| none | Henry VI's crusade, 1197 (H6); the Barons' Crusade, 1239-41 (B); Edward, 1271-72 (E) | |

Its main rivals:

| Name in the data | Slots | Where it lived |
|---|---|---|
| Moréri eight | H6 4, C 5, D (often with F and B) 6, L1 7, L2 8 | French dictionaries from 1689, Britannica to the nineteenth century |
| Hénault six | C 4, L1 5, L2 6 | French national history, 1744 on |
| Koch seven (`near_modern`) | C 4, D 5, F 6, L1 7; Tunis unnumbered | Koch 1771 and his translators |
| Frederick-fifth seven | C 4, F 5, L1 6, L2 7 | German reference books to about 1990 |

## 2. What was found

**Firm** means read in the source, on the page image for the key texts. "First" always means the earliest found so far.

| Finding | Standing | Where |
|---|---|---|
| Koch, *Tableau des révolutions de l'Europe* (1771), p. 64, has slots 4 to 7 of the modern list and counts seven | Firm | `sb-1771-koch-tableau` |
| Choiseul-Daillecourt, *De l'influence des croisades* (1809), n. 12, pp. 224-225, is the first print with the full modern eight, and presents it as other people's count | Firm for the text; "first" is as good as the searches | `sc-1809-choiseul-daillecourt-influence` |
| Peignot (1817) copies Choiseul's list and names him | Firm | `sc-1817-peignot-pragmatiques` |
| Desmichels, *Tableau chronologique* (dated 1823, registered December 1822), is the first school text with it. His official outline of 1820 still had seven, with Frederick fifth | Firm | `sb-1823-...`, `sb-1820-...` |
| Koch is Choiseul's model | **Inferred.** Same slots and leaders; Choiseul cites Koch's book twice on other matters, never for the count | `notes/findings/2026-12-19-chain-mosheim-desmichels.md` |
| Choiseul is Desmichels's model | **Inferred.** Desmichels cites him only later, by about 1840 | same |
| Who made the eight, and whose seven Choiseul means | **Unknown** | `notes/findings/2026-12-22-handover-checks.md` |
| No official French school programme read for 1820-1880 numbers past the fourth after 1820 | Firm for the texts read | `notes/findings/2026-12-19-french-programmes-1820-1880.md` |
| The eight becomes the norm of French reference books from the 1840s; the *Nouveau Larousse illustré* (1898) calls it a convention of French historians | Probable; small sample | `data/strand_k/`, `2026-12-21-strand-k-session-3.md` |
| It reached English by 1840 (Riddle; Talboys) through tables and translated handbooks | Probable | `2026-12-19-strand-d3-english-1800-1850.md` |
| German reference books keep Frederick II as the fifth to about 1990 | Probable; later rows are mostly snippets | Strands H and J notes |
| "Tunis eighth, Edward ninth" first found in the Columbia Encyclopedia, 1950 | Probable; its link to Wikipedia is a hypothesis | `2026-12-14-strand-j-session-2.md` |
| Medieval writers hardly number. Mamerot (c. 1474) is the exception: 1101 second, Conrad's third | Firm for the manuscripts read | `2026-12-21-mamerot-body.md` |

**Superseded answers, still visible in older files:** Mombert 1894, Bouillet 1842, Desmichels 1823 as first in print.

**A safe way to put the thesis:** nobody we can name invented the eight. It surfaces in print in 1809 as something people already said, on a sequence Koch had printed by 1771, and French reference books made it look natural.

## 3. The data

1,003 works and 3,114 claims, from a few medieval texts to today, with most between 1500 and 2000: 346 English, 263 French, 201 German, 88 Italian, 79 Latin, the rest Spanish, Dutch and Greek. It passes `python3 scripts/validate.py` with 0 errors and 173 warnings, all known gaps.

- `data/claims.csv` is the record: one row per thing an edition says about the numbering. `count` separates the book's own count (`main`) from a second count, a reported one or an aside.
- `data/works.csv` has one row per edition. Its slot columns (`H6` to `E`) are derived. Never edit them; edit claims and run `scripts/derive_from_claims.py`.
- `referents.csv` and `referent_links.csv` handle cases where one number covers several expeditions.
- `stemma.csv` (who copied whom, documented or inferred), `citations.csv`, `reasons/reasons.csv` (what books say about the counting itself), `search_log.csv` (every search, failures included).
- `data/strand_k/` is the only part built as a sample: a random draw of school books and a fixed shelf of reference series, 1800-1914, with rates and intervals in `rates.csv`.

Columns and codes: `docs/CODEBOOK.md`. Ready-made queries: `docs/QUERIES.md`. The folders called strands (A to K) are the separate collecting campaigns; each has a protocol in `notes/` and dated reports in `notes/findings/`.

## 4. Traps for the analysis

1. **The corpus is not a sample.** Most works were found by searching for numbered crusades. "X per cent of books in the corpus" says nothing about books in general. For rates use `data/strand_k/rates.csv`, and give the interval, because the cells are small.
2. **What the rates say is awkward for a school-led story.** In the random draw 14 of 19 French school books number past the Third, but only 5 have the full modern eight. For the US it is 24 of 38 and 5, for Britain 8 of 29 and 0, for Germany 16 of 30 and 0, for Italy 4 of 11 and 1. On the French reference shelf 14 of 22 have the modern eight. Reference books look like the carrier.
3. **A blank slot does not mean "unnumbered".** It means no ordinal is recorded. Unnumbered and absent expeditions have their own claims.
4. **Some rows are incomplete.** In a random sample, 20 of 92 works lacked ordinals the source prints. Those were filled; the other works were not checked. Do not read a missing slot as evidence without opening the source.
5. **The `modern_eight` label is wider than the scheme.** It is on 109 works, of which 69 have all five slots from C to L2 recorded.
6. **Evidence is uneven.** 239 works are snippet-level. 760 of 2,262 main-count ordinals from the fourth up lack wording or a locator. Filter on `verification_level` and `evidence_scope`, and report results both ways.
7. **Editions, reprints and translations are separate rows.** Decide whether to count texts or printings before counting anything. A few catalogue dates are known to be wrong (Guggenberger "1800" is 1900; Meiklejohn is 1897): see the Strand K notes.
8. **Mamerot's second count** (Godfrey "second") counts French passages, not crusades. Leave it out of crusade counts.
9. **The analysis of 4 December ("Frame and Fill") is out of date.** The scripts in `analysis/` still run, but the figures in the report come from less than half the present record, and it takes Desmichels as the origin. At least one finding has fallen: it says only English writers call the numbering arbitrary, and French ones do too (Seignobos in Lavisse and Rambaud, 1893: "Nous avons l'habitude, en France, de compter huit croisades : c'est un chiffre arbitraire"). Recompute before citing.
10. **No human has second-coded anything.** Claude read and coded; Claude also did the second coding. The agreement figures measure consistency.
11. **Post-1945 works (about 100) are a coda**, not a survey.

## 5. What is still open

**Only the author can do these**

| Item | Why it matters |
|---|---|
| Search IMB, RI-OPAC and JSTOR for prior work on the numbering | Sets how much novelty the article can claim. Do this first |
| Order BnF G-31078, *Questions sur l'histoire* (Brunot-Labbe, 1822), question 14 and the title page | The one official text that could have the eight before Desmichels. Cannot move the 1809 date |
| Get scans of the crusade section of the *Tableau sommaire*, 2nd ed. (October 1822): Grenoble J.5046, La Rochelle 19257 C or Rochefort 1538 | Same |
| Find a human to recode 20 to 30 works blind (`data/verification/2026-12-19/`) | The only real reliability test, and *Digital Medievalist* will ask |

**Settled on 22 December: Murray 2006.** "The Crusades: Names and Numbers" is a one-page, unsigned note in the front matter of *The Crusades: An Encyclopedia*, ed. Alan V. Murray (ABC-CLIO, 2006), vol. 1, p. xxxv. It is not one of the A to Z entries. Read on the page. It dates the first numbering to the eighteenth century, gives no source, and names no historian, book or country. It does not anticipate the article. The date is too late: Lonicer (1578), Bizzarri (1579) and Pasquier (1596) already number past the Third. Cite it and correct it.

**Optional, and none of it blocks the article**

- Choiseul's seven without Andrew II: no source found before 1809.
- The wording and page gaps in trap 6, for whichever works the article cites.
- 36 empty cells on the reference shelf, mostly German encyclopedia volumes with no usable text online.
- One probable duplicate: `se-1611-bongars-gesta` and `sf-1611-bongars-gesta-dei`.
- `docs/DECISIONS.md` holds coding calls marked for the author to confirm.

## 6. Where to start the analysis

1. Read sections 2 and 4 above, then `docs/CODEBOOK.md` and `docs/QUERIES.md`.
2. Fix the unit of analysis (text, edition or series) and the evidence threshold, and write both down before computing anything.
3. Rerun `analysis/` on this version and compare it with the 4 December report, finding by finding.
4. Test the main claim: was it reference books, not school books, that carried the eight in France, and why did Germany and Britain keep other counts?
5. Then draft the article. Work from version 0.9.0, commit `83f15fb`, so the numbers in the text can be reproduced. (No git tag exists yet; add `v0.9.0` on that commit from GitHub's Releases page.)

New readings may still turn up. Add them as claims with wording, page and link, rerun the scripts in `scripts/README.md`, and note the change in `docs/RESEARCH_LOG.md`.

## 7. What is not in the repository

- The 2022 manuscript. The author has it.
- Page images of the key texts (Koch, Choiseul, Peignot, Desmichels, Mamerot, Anquetil, and the verification checks), about 12 MB. They are kept with the original Claude project under `evidence/`. Small copies of some are in `site/viz/evidence/`, and the `url` and `locator` columns lead back to the originals.
