# Strand K session 3 (21 December 2026): gap fill

Protocol: `notes/strand-k-protocol.md` (amendments of 21 December). Script: `scripts/add_strand_k_2026_12_21.py` reading `scripts/strand_k_coding_2026_12_21.json`. Claims c07164–c07277. No new reasons or referents.

## 1. What was filled

**School draw (`k_school`).** The eight cells that kept nothing on 20 December were continued in the same FNV-1a hash order past the old stop rule (amendment 10). The universes were re-queried on 21 December; sizes and the ranks of the old pre-screened items matched the 20 December run.

| cell | universe | examined (total) | kept | end |
|---|---|---|---|---|
| fr1810 | 224 | 224 | 0 | universe exhausted |
| fr1870 | 344 | 344 | 2 | universe exhausted |
| fr1900 | 348 | 348 | 3 | universe exhausted |
| de1910 | 254 | 254 | 0 | universe exhausted |
| en1800 | 599 | 599 | 3 | universe exhausted |
| en1820 | 837 | 829 | 4 | 4 kept |
| en1830 | 742 | 574 | 4 | 4 kept |
| en1890 | 2,568 | 390 | 4 | 4 kept |

fr1810 and de1910 are an honest zero: archive.org's topic-phrase universe holds no school history for those cells. 20 books were kept and coded, plus Ségur 1834 (fr1830), which the volume rule now codes from the crusade volumes of the same Lacrosse edition (`histoiredefranc18sggoog`, `histoiredefranc14sggoog`). 114 pre-screened items were screened and logged in `draw.csv` (now 429 rows).

**Still uncoded.** Dürr–Klett–Treuber 1896 (de1890) and Assmann 1902 (de1900) stay `kept_uncoded`. The medieval volumes are on neither archive.org nor MDZ. `bub_gb_qr4EAAAAYAAJ`, earlier taken for Assmann's crusade volume, is Abt. 3 (from 1273). Google Books could not be searched because the API returned 429 (quota exceeded) from both the container and the browser. That was not worked around.

**Reference shelf (`k_ref`).** 10 more cells filled; 36 remain `to_read`.
- Courtin, *Encyclopédie moderne* (Didot 1847), art. CROISADES: full modern eight. The eighth runs from Tunis 1270 to Edward leaving Palestine in 1272. Fills KR-FR-COU 1850–1870.
- *Nouveau Larousse illustré* t. 3 (1898), art. CROISADE: modern eight. It calls the eight a convention of French historians: "Ils comptent huit croisades, de 1095 à 1270". It also says the 1101 expedition is left off "la liste ... telle que l'ont établie les historiens français". This is the clearest statement of the convention found so far in a reference work. Fills KR-FR-LAR 1900 and 1910.
- *English Cyclopaedia*, Arts and Sciences vol. 3 (c. 1860), art. CRUSADES: two schemes in one article. The section headings run First to Fourth (Constantinople), put "Fifth Crusade" over the 1244 Khwarazmian capture (not coded), make Louis 1249 the Sixth with Tunis unnumbered inside it, and make Edward the "seventh and last". The closing analysis gives Andrew of Hungary the fourth, Frederick II the fifth, and Louis's two the sixth and seventh, which is the Brockhaus D-fourth pattern. The article reads as a translation from German. Coded `other`. Fills KR-EN-PEN 1860–1880.
- Haydn, *Dictionary of Dates*, London 1855: numbers First to Third only (KR-EN-HAY 1850). The New York (Putnam) 1870 reprint of Vincent's London text numbers I–VIII with Henry VI fourth and Constantinople fifth (`moreri_eight`). It is used as a proxy for KR-EN-HAY 1870 because the London edition of 1871–75 is not on archive.org.
- German lexica: archive.org full-text search finds the Meyer 3rd-ed. K volume (1874, `bub_gb_lgkbAAAAYAAJ`, "Der sogen. vierte Kreuzzug"), but it has no text file, only hOCR, and the hOCR download failed in the browser. The Brockhaus, Pierer and Herder K volumes could not be identified from the metadata (Google scans carry no volume field). Bouillet 1870s–1900s and Dezobry editions are not on archive.org. Chambers's 1908 has only vols. 1 and 10 there.

## 2. Coding calls (coordinator judgement, noted per standing rule)
- Out: Tytler's *Elements* (university lectures), Sanderson 1893 (general readers and young students), Lyttelton–Goldsmith *Letters* 1823 (no school purpose stated), Masson's *Medieval France* (Story of the Nations), Dussieux's *Grands faits* (source reader), Pestonjee 1839 (Bombay, not a British imprint), US college French readers (Super/Ducoudray, Michelet).
- In: Lamé Fleury's *Histoire de France racontée à la jeunesse* in a London school reprint (French-language book with a European imprint, so kept by rule 6; flag), and Adam's *Summary of Geography and History* (by the Rector of the Edinburgh High School, for his pupils).
- Misdated items kept in their drawn cell (amendment 2): Meiklejohn 1897 (12th ed.) in en1800 and Pinnock's undated *Catechism* (c. 1830) in en1800. Warner's *Brief Survey* (title page 1899) is read from the 1938 new edition, in en1890. **Meiklejohn is the only English school book in 1800–1829 that numbers past the Third. Without it the bin is 0/8, not 1/9.**
- Adam 1824 calls Barbarossa's crusade "the second crusade" (a conflation of 1147 and 1190). This is coded R0004 2 with a note.
- English Cyclopaedia: both schemes coded. C 4 and D 4 conflict, and E 7 (heading) and L2 7 (analysis) conflict.

## 3. Readings (small N)
- French school books: 14 of 19 number past the Third, and 5 of those 14 give the full modern eight: Duruy 1870 and Blanchet–Toutain 1904 here, plus three from session 2. The French reference shelf is 14/22 modern eight, all from the 1840s on.
- English school books: 8 of 29 number past the Third. They give no modern eight; the numbering schemes are one Moréri eight (Prince 1838), one Gibbon seven (Meiklejohn) and scattered single ordinals. Gardiner's *Student's History* numbers Edward's crusade "seventh" in the index only. The English shelf is mainly Henry-VI-fourth (17/30).
- German: no change from session 2. No modern eight anywhere, in school books or on the shelf.

## 4. Limits
- `fetch_error` items in the English cells (13, 17, 24 and 25) were not retried. They are counted under `no_text` in `universe.csv`. In en1820, en1830 and en1890 a school book could sit among them ahead of the 4th kept book.
- The browser run went past the 4th kept book in en1830 and en1890. Items past that rank were dropped and are not logged.
- archive.org is now exhausted for five cells. Any more school books must come from Gallica, HathiTrust or GEI-Digital. HathiTrust is to be read by hand only.
