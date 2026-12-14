# Strand I, session 2: Italian diffusion 1870–1914, programmes, page-image checks

13 December 2026. Protocol `notes/strand-i-protocol.md`; script `scripts/add_strand_i_2026_12_13.py`; frame and work attributes in `data/strand_i/`. New: 21 works, 58 claims (c03201+), 1 reason (r221+), 2 stemma rows, 3 frame rows, 18 search-log rows; one prior row upgraded (Bragagnolo 1894). Record: 630 works, 1,833 claims, 0 errors, 174 warnings (none new). Branched from the session 1 branch (PR 14), which also carries this session's corrections to session 1 (section 5).

**How this was read.** The built-in browser on John's computer was back. archive.org full-text search for *quinta/sesta/settima/ottava crociata* and "ottava ed ultima" in 1870–89 and 1890–1914, the lost 1840–69 windows for *quinta* and *sesta*, and the totals "otto crociate" / "sette crociate" from 1823. Each fts call returns at most 100 hits; *quinta crociata* 1840–69 had 177 and only the first 100 were read; *quarta crociata* (228 and 291 hits) was not read. Hits were followed with in-book search (OCR). Page images (archive.org IIIF, MDZ IIIF) were viewed for: the 1861 programme, the 1896 programme, Ceccaroni's summary list, Zalla p. 91, and the session 1 checks in section 5. Everything else is OCR or snippet, as each row says. No login or bot check was needed.

## 1. Headline

**Official programmes went from seven to eight.** The 1860–61 programme for technical schools under the Casati law prescribes "le sette crociate" (page image). The 1896 programme for the Naval Academy entrance exam, printed in the *Gazzetta Ufficiale*, asks for "ciascuna delle otto crociate principali" (page image). Both are bare totals with no list, and two programmes make a direction, not a rate. The ginnasio and liceo programmes of 1867–1904 were not read and are where a rate would come from.

**Between 1870 and 1914 the modern eight is the usual count in what was found, but not the only one.**

| Count | Witnesses 1866–1906 (this session) |
|---|---|
| Modern eight or its slots | Rovighi 1873 (C4 D5 F6 L1 7 L2 8, snippets), Casagrandi-Orsini 1888 (D5 F6 L1 7 L2 8, tables; also 1895), **Bragagnolo 1894** (Turin: Paravia, school; C4 D5 F6 L1 7 L2 8), Almanacco italiano 1896, Petrocchi 1903, D'Ancona–Bacci 1900, Fumagalli 1901, Benigni 1906, Bocci 1873, Thouar's *Racconti* (total 8, notes), *Storia d'Italia nel Medio Evo* 1867 and *Rivista … della Palestina* 1866 (D5 F6) |
| Frederick-fifth seven | **Boccardo's *Nuova enciclopedia italiana* 1878** (C4 F5 L1 6, Edward 7 "settima ed ultima"; Andrew II "insignificante", unnumbered), **Zalla 1890** (Florence: Bemporad, school; C4, "Federigo II ne intraprese una quinta nel 1228", "la sesta e settima … da Luigi IX"; page image) |
| Moréri's eight | **Ceccaroni 1897** (Milan: Vallardi, Catholic dictionary): "Contansi otto crociate" with H6 4, C 5, D 6, L1 7, L2 8 (page images). Its body headings then make Frederick the sixth: two counts in one article |
| Louis IX sixth | Joinville in Italian, *La sesta crociata* (1872, title) |

Bold = read beyond snippets. So the Frederick-fifth seven was still in an Italian school manual in 1890 and in the main Italian encyclopedia in 1878, the latter by carrying Pomba's 1840s text forward.

## 2. The Pomba–Teatro–Boccardo text

One encyclopedia article on the crusades runs from Pomba's *Nuova enciclopedia popolare* (1844 printing, t. 4 1848, 1858) through *Teatro universale* (vol. 12, 1845) to Boccardo's UTET sixth edition (vol. VI, 1878). It numbers C 4, Frederick II 5, Louis IX 6 (both expeditions), and **Edward's crusade 7, "settima ed ultima … intrapresa dall'Inghilterra"**. *Teatro* alone puts D and F together as the fifth "per secondar l'uso". German name forms ("Gualtieri Habenichts", "Emiko di Leiningen") suggest the article was translated from a German or Anglo-German encyclopedia; Pomba's title page claims English, German and French sources. The source was not identified. A candidate to test is the *Encyclopaedia Americana* (1829–33), which was built on Brockhaus. Coded `frederick_fifth_seven_variant`.

## 3. Lost 1840–69 windows (re-run)

- D 5 with F 6 appears in popular and school books by 1866–67 (*Rivista … della Palestina*, *Storia d'Italia nel Medio Evo*), and F 6 in a chronology of 1848.
- The French six (Louis IX's first crusade as the fifth) is in an 1841 chronology (Benigni's *Discorso*: "1249 Quinta crociata intrapresa da Luigi IX"). An 1856 *Compendio* counts six, with Louis IX's sixth "e l'ultima".
- Moroni (1840s) has C 5 (Quinta Crociata 1198–1204) and a sixth of 1213–1240. *Storia di Gerusalemme* (1857) has H6 5 and C 6.
- Nothing before 1823 was in these windows, and nothing here bears on Desmichels. **No threat to "first complete eight".**

## 4. Rates

None. Two programmes, an fts cap of 100 hits, and no frame read in full.

## 5. Corrections to session 1 (made on PR 14's branch)

- **Teatro universale is 1845, not 1834.** archive.org dates the item by the series start; the volume is v. 12 (1845) and running heads read 1845 on the page image. Its seventh is Edward's crusade (added E 7). The "three years before the Penny Cyclopaedia" claim is withdrawn: it is eight years after.
- **Pomba 1848's seventh is Edward's crusade, not Tunis** (in-book search). Recoded L2 7 to E 7, family `frederick_fifth_seven_variant`.
- **Lévi Alvarès in Italian is Florence, not Milan**, and a "libera traduzione italiana con note ed aggiunte" by the Piarist Eustachio Della Latta (title page image). The translator, who announces additions, may have supplied the eight.
- Confirmed on page images: Lévi Alvarès 1845 (C 4 p. 137, "Ottava ed ultima" p. 143), Prezziner 1821 (D 5 p. 191, L1 7 p. 240), Cantù 1851 (D/F p. 60, L1/L2 p. 204), Zalla 1890 (p. 91).

## 6. Not reached (explicit list)

- Ministerial programmes for ginnasio and liceo (1867, 1884, 1888, 1904) and for normal and technical schools after 1861; other *Gazzetta Ufficiale* exam programmes.
- School series: Ricotti, Bertolini, Rinaudo, Manfroni, Pellegrini; later Paravia and Bemporad manuals.
- *quarta crociata* windows (519 hits) and hits 101–177 of *quinta crociata* 1840–69.
- Boccardo's other volumes (the 1882 snippet volume), Cantù 8th ed. (1856–57), Moroni's Crociate article in full.
- The source of the Pomba–Teatro–Boccardo text (Americana / Brockhaus check).
- SBN/OPAC, Wikisource, Google Books (not tried).
- Page images for Boccardo 1878, Bragagnolo 1894, Casagrandi 1888 (OCR is clean; not viewed).

## 7. Calls made (John deferred the session 1 calls; same logic applied)

1. **Pomba, Teatro, Boccardo with Edward seventh** coded `frederick_fifth_seven_variant`, not a new family. If more Edward-seventh witnesses turn up, a family of its own may be cleaner.
2. **Ceccaroni 1897**: the page-imaged summary list is the main count (Moréri eight). The body headings (OCR) are coded as count `alt`, with a reason row.
3. **Programmes as their own rows** with bare totals (enumerates = no), as for other syllabi.
4. **Merge order**: PR 14 first, then this PR (based on PR 14's branch; retarget to main after PR 14 merges).

## 8. Next session

1. The ginnasio/liceo programmes 1867–1904 (Gazzetta Ufficiale and the *Bollettino ufficiale del Ministero*), read as a frame.
2. Identify the source of the Pomba–Teatro–Boccardo article.
3. A defined school-manual frame (Paravia, Le Monnier, Bemporad, Sansoni history manuals with a 1870–1914 edition) read in full, so a rate can be given.
