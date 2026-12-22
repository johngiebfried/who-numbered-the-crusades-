# Strand K protocol: a sampling frame for rates, 1800–1914

Drafted 19 December 2026 with session 1. Coding is under data model v2 with the referents layer (`docs/CODEBOOK.md`); the earlier strand protocols apply where this one is silent. Changes go in the amendments list, dated.

## 1. Why this strand exists

Every earlier strand found rows by looking for them: targeted searches, ordinal sweeps, known series. That design answers "who printed a count first" and cannot answer "how common was it". A book that numbers the crusades is far more likely to be found by an ordinal sweep than one that does not, so any share computed from the corpus overstates numbering, and any share of one scheme among enumerators is a share of what was found, not of what was printed. Strands G, H and J each say so ("no rates").

Strand K adds two samples whose membership is fixed by a rule written before any book is read, so that a reader can rebuild the sample and the denominators include the books that do not number.

## 2. Questions

1. **K1.** By decade, 1800–1914, what share of school history books in French, German and English (British imprints) number the crusades past the Third at all?
2. **K2.** Among those that do, what share use each scheme family (modern eight, Frederick-fifth seven, German six, Moréri eight, other)?
3. **K3.** In the general reference works on the shelf in each decade, which count did the edition then in force print?
4. **K4.** By when was the modern eight the majority scheme among numbering school books in each language, if ever before 1914? ("First" to "dominant by when.")

## 3. Two frames

### 3.1 `k_school`: a random sample from a defined digital universe

**Universe.** archive.org items (`mediatype:texts`) whose metadata date falls in the decade and whose title carries a general-history phrase. The exact queries, run 19 December 2026, are in `scripts/browser/strand_k_draw.js` and `data/strand_k/universe.csv`. In short:

- French: *moyen âge* (any spelling), *histoire de France*, *histoire universelle*, *histoire générale*.
- German: *Weltgeschichte*, *allgemeine Geschichte*, *Geschichte des Mittelalters*, *mittlere Geschichte*, *Mittelalter*, *deutsche Geschichte*, *Geschichte der Deutschen*, *vaterländische Geschichte*, *Universalgeschichte*.
- English: *history of England*, *English history*, *general history*, *universal history*, *modern history*, *Middle Ages*, *mediaeval/medieval*, *history of Europe*, *history of the world*, *history of Great Britain*, *British history*, *history of France*, *history of Britain*, *ancient and modern*.

The universe is deliberately wider than school books. Whether a book is a school book is decided on its text (rule 3), because many school books carry plain titles (Desmichels's *Histoire générale du moyen âge*) and many titles with *précis* or *cours* are not school books.

Decades are 1800–09 … 1900–09, and 1910–14 (the window ends at the war).

**Order.** Within each language-decade cell the universe is put in a fixed pseudo-random order: ascending 32-bit FNV-1a hash of the string `rk2026|<identifier>` (ties by identifier). No seed is chosen after seeing results; the string is fixed here. Anyone can recompute the order from the universe list.

**Eligibility,** checked in that order, item by item, until K = 4 items in the cell are eligible (at most 60 examined per cell):

1. The item has an OCR text file (`_djvu.txt`). The Google Books notice at the head of Google scans is removed first (its French text says "à l'usage des particuliers", which would pass rule 3).
2. The text mentions the crusades at least three times (stem *croisade*, *Kreuzz-/Kreuzf-*, *crusade*, with the long s read as *f* allowed). This drops books that do not cover the period without looking at numbering.
3. **School book.** The title or the first 3,000 characters of the text (title page, preface) carry a school marker: French *à l'usage*, *classe(s) de / élémentaires / supérieures …*, *collège*, *lycée*, *élèves*, *écoles*, *enseignement*, *baccalauréat*, *programme*, *pensionnat*, *jeunesse*, *jeunes gens*, *instruction*, *examen*, *cours de*; German *Schule*, *Gymnasium*, *Unterricht*, *Lehranstalt*, *Realschule*, *Jugend*, *Lehrer*, *Klassen*, *Seminar*, *Zöglinge*, *Lehrbuch*, *Leitfaden*; English *school(s)*, *pupils*, *scholars*, *students*, *classes*, *young persons/people/readers*, *youth*, *for the use of*, *examination*, *college*, *teachers*, *instruction*, *juvenile*, *children*. The regexes are in the script. The marker is mechanical: a learned history whose preface mentions *instruction* passes. The findings report how many drawn items are not school books on reading.
4. English only: British or Irish imprint. In the metadata publisher plus the first 6,000 characters of OCR, the first place name found is a British or Irish town, not an American or Canadian one. French and German take any francophone or German-language imprint; the country is recorded.
5. Not the same title (first 30 letters) as an item already drawn in the cell (a second volume or a second scan of one edition).

Every examined item, eligible or not, is logged with its rank and reason in `data/strand_k/draw.csv`. Nothing is dropped for what it says about the crusades.

**What a draw is.** A drawn item is a book-edition as scanned, not a series. A series reprinted every year can be drawn more than once across decades; that is intended, because a rate of what was printed should weight series by how often they were printed and scanned. The known biases of the universe (what libraries scanned; Google scans of German and French books dominate; English titles are more numerous and more often American) are stated in the findings, not corrected.

**Reading.** The whole OCR text of each drawn book is searched by script for ordinals four and up with the crusade stem, for "last crusade" phrases, and for totals ("huit croisades", "sieben Kreuzzüge", "eight crusades"). Each hit is read in context and coded as claims. A book with no such hit is coded `enumerates=no` if it narrates crusades after the Third without numbering them, or `partial` if it numbers only the First to Third. OCR misses (Fraktur, broken lines) are a known source of false negatives: where the text has a crusade chapter structure but the regex finds nothing, the chapter headings are read by hand, and the row says so.

**Coding.** `research_pass=strand_k`, `census_frame=k_school`, work ids `rk-<year>-<slug>`, `verification_level=full_text` (OCR of the whole book), `title_page_checked=yes_ocr` when the imprint is read in the OCR. If a drawn item is already a row in `works.csv`, the existing row is used and only the frame link is added.

### 3.2 `k_ref`: a shelf panel of reference series

**Series,** fixed in advance as the general reference works of each language that went through at least two editions in the window or that the earlier strands treat as the standard of their country:

- French: Bouillet, *Dictionnaire universel d'histoire et de géographie* (1842–1914); *Dictionnaire de la conversation et de la lecture* (1832–39, 1851–58); *Encyclopédie des gens du monde* (1833–44); Courtin, *Encyclopédie moderne* (1824–32, 1846–51); Dezobry and Bachelet, *Dictionnaire général de biographie et d'histoire* (1857–89); Larousse (GDU 1866–76, *Nouveau Larousse illustré* 1897–1904); *Petit Larousse* (1905–); *La Grande Encyclopédie* (1886–1902).
- German: Brockhaus, Meyer, Pierer, Herder.
- English (British): *Encyclopaedia Britannica* (3rd ed. to 11th); Rees, *Cyclopaedia*; *Penny Cyclopaedia* and *English Cyclopaedia*; *Chambers's Encyclopaedia*; Haydn, *Dictionary of Dates*.

**Cell.** Series × decade. The edition in force is the latest edition (or volume carrying *Croisades / Kreuzzüge / Crusades*) published on or before the fifth year of the decade (1805, 1815, …), provided the series was still current (reprinted or on sale; a series with no edition for 30 years is closed). Cells where the series did not yet exist or had closed are structural blanks, not missing data.

**Fill.** Existing corpus rows fill cells where they are the edition in force. Unread cells are listed as `to_read`; rates are given only with the N of read cells.

## 4. Rates

`scripts/strand_k_rates.py` writes `data/strand_k/rates.csv` from `works.csv`, `claims.csv`, `draw.csv` and `ref_panel.csv`: for each frame, language and decade, N drawn (or cells read), N numbering past the Third, and N per scheme family. Rates are reported with Wilson 95% intervals. With K = 4 a decade cell is not a rate; the findings pool decades into periods (1800–29, 1830–59, 1860–89, 1890–1914) and say so. K can be raised later by drawing further down the same order; the eligibility log tells where to resume.

## 5. Hypotheses and what sinks them

- **K-H1. The modern eight was the French school majority by the 1840s.** Sinks it: fewer than half of numbering French school books in the 1830–59 pool use it.
- **K-H2. German school books did not converge on the modern eight before 1914.** Sinks it: modern eight is the majority of numbering German school books in the 1890–1914 pool.
- **K-H3. English school books rarely numbered past the Third before 1870.** Sinks it: a numbering share above one third in 1800–69.
- **K-H4. Most school books do not number at all.** The share numbering past the Third is under half in every language and period. Sinks it: a pool where most books number.

## 6. Ids

Coordinated with four parallel threads (19 December 2026): Strand K uses claims `c07001`–`c07999`, reasons `r501`–`r599`, referents `R0150`–`R0169`, work prefix `rk-`.

## Amendments

**19 December 2026 (before any book was coded).** Two draft runs of the draw were discarded before coding. The first used school-word title queries (*précis, cours, Lehrbuch, school* …) and a 3-mention rule only; it filled French cells with natural history ("Histoire naturelle des crustacés") and social history ("Histoire des classes ouvrières"). The second added a school marker in the first 8,000 characters and found that the Google Books notice and publishers' advertisements passed it. The rules above (topic-phrase universe, notice removed, marker in the first 3,000 characters) are the third and final version, fixed before any drawn book was read for numbering. The discarded runs are not logged.

**19 December 2026 (session 1, after the first look at drawn items).** The mechanical school marker (rule 3) is too loose for French and German: in the first drawn items it passed Sismondi's *Républiques italiennes* ("cours de" in front matter), Villemain's Sorbonne lectures, Henri Martin's *Histoire de France*, Rey's *Domination française en Syrie*, Rehm's university *Handbuch* and Rosenkranz's *Geschichte der Poesie*. Rule 3 becomes two steps. (a) The marker regex stays as a pre-screen. (b) The coder then screens each pre-screened item **on the first 3,000 characters only** (title page, preface), before any ordinal context is displayed, and keeps it if the book is meant for primary or secondary schools, school classes, pupils or exam candidates, or for young readers (title, preface, a ministry approval, an author styled as a school teacher with a manual-type title). University lecture courses and learned histories are excluded even when the author is a professor. The screening decision and the words it rests on go in `draw.csv` (`screen`, `school_marker`). The script collects up to 10 pre-screened items per cell (at most 150 examined) so that 4 can survive screening; the coder keeps the first 4 in rank order. Examples on screening: Becker, *Weltgeschichte für die Jugend* (1814) and Lavisse, *Histoire de France, cours élémentaire* (1913) are in; Lavisse's *Histoire de France illustrée* (1911) is out.

**20 December 2026 (session 2, before coding).** (1) The Google-notice filter of rule 1 missed OCR'd notices (the URL is broken by OCR), so Google scans had their title page pushed past 3,000 characters and failed rule 3, and the French notice ("Programme Google") passed it. The filter now cuts everything up to the last "search the full text of this book" sentence in English, French or German. The draw was rerun from the start with this filter; nothing from earlier runs is used. (2) archive.org dates are metadata, and Google-scan dates are sometimes those of the series or first volume (Weiß, *Lehrbuch der Weltgeschichte*, catalogued 1859, is a volume of 1872). A drawn book whose title page shows a year outside its cell is kept in the cell it was drawn for and coded with its title-page year; the row's note says so. (3) The draw stops a cell at 10 pre-screened items or 150 examined.

**20 December 2026 (session 2, after the draw, before coding).** (4) Browser-cache bug: in the third run the browser served the cached 24,000-byte Range response for the full-text fetch, so the crusade-mention count (rule 4) saw only the head of each book. The fourth run fetches with `cache: 'no-store'` and refetches when the body is shorter than Content-Length; it is the run used. (5) Volume rule: if the drawn volume does not cover the crusades, the volume of the same edition that does is read; both identifiers go in `draw.csv` and the row's note. If no such volume is on archive.org or its OCR is unusable, the book is `kept_uncoded` and is not a unit in the rates. (6) Screen-out reasons added during screening: a book whose period excludes the crusades (scope), a second copy or edition of a work already in the cell (duplicate work), and French-language imprints outside Europe (New York, Montréal); Brussels counterfeits are in. (7) `draw.csv` lists the 315 pre-screened items with the coder's decision; items that failed the mechanical rules are counted per reason in `universe.csv` and can be regenerated by rerunning the script. Status values: `kept`, `kept_uncoded`, `in_not_kept` (fifth or later eligible item), `out`. (8) Rate families: `near_modern` (three or four of the signature slots) is reported separately, and a row whose numbered slots fit no family is `partial`, not `other`. (9) The ordinal-context regexes only shape what the coder sees after screening; they do not affect eligibility. The low-ordinal counter was dropped.

**21 December 2026 (session 3, gap fill, before coding).** (10) A cell that kept nothing under the 20 December stop rule is continued in the same hash order until 4 books are kept or the universe is exhausted. The universe is re-queried first; its size and the ranks of the earlier pre-screened items must match the earlier run (they did for all eight cells). Items ranked after the 4th kept book are not logged. (11) A fetch error that is not retried counts under `no_text` in `universe.csv`, and the count goes in the row's note. (12) Misdated items stay in their drawn cell (amendment 2). When one of them changes a bin's rate, the findings report the rate with and without it. (13) Reference shelf: an American reprint of a British reference text may serve as a proxy within the 5-year rule if no British edition of the period is on archive.org; the cell's note says so.

**21 December 2026 (Italy and US cells, written before the draw was run).** John asked for rates frames for Italy and the United States. Two new `k_school` languages are added with the same rules, order string (`rk2026|<identifier>`), K = 4 kept from up to 10 pre-screened, stop at 150 examined, decades 1800–09 … 1910–14:

- **Italian (`it`).** Universe: `mediatype:texts AND title:("storia d'italia" OR "storia italiana" OR "storia universale" OR "storia generale" OR "medio evo" OR "medio-evo" OR medioevo OR "evo medio")`. Crusade stem *crociat-*. School marker in the title or first 3,000 characters: *ad uso*, *scuola/e*, *ginnasio*, *liceo/i*, *alunni*, *allievi*, *scolari*, *studenti*, *classe/i*, *giovani/gioventù*, *fanciulli*, *istruzione*, *insegnamento*, *programma/i*, *collegio/i*, *seminario/i*, *educazione*, *esami*, *scuole tecniche/normali/elementari*. Any Italian-language imprint (Ticino and Trieste included); the place is recorded. Tradition Italy.
- **US English (`us`).** Universe: the English query above. Rule 4 is inverted: the first place name found in publisher + first 6,000 characters is a US town (Canadian and British imprints are out). Tradition US. Rates report it as `English (US)`, separate from British-imprint English.

The draw is run from the container in Python (`scripts/strand_k_draw.py`), a port of `scripts/browser/strand_k_draw.js`: archive.org advancedsearch and `/metadata`, full text from `archive.org/stream/<id>/<file>_djvu.txt` (the datanode hosts are not reachable from the container). The Google-notice filter, normalisation and regexes are the same. Coder screening and coding follow the 20 December amendments.
