# Strand I, session 1: Italian diffusion, 1800–1914

12 December 2026. Protocol `notes/strand-i-protocol.md`; script `scripts/add_strand_i_2026_12_12.py`; frame and work attributes in `data/strand_i/`. New: 28 works, 82 claims, 4 referents (R0118–R0121), 4 reasons (r201+), stemma rows for editions and translations, 15 search-log rows. Corrections to two prior Cantù rows (1842, 1851). Record: 609 works, 1,775 claims, 0 errors, 175 warnings (none new).

**How this was read.** archive.org full-text search (1800–1869 windows for the Italian ordinals *quarta/quinta/sesta/settima/ottava crociata*) and in-book search, run in the built-in browser on John's computer. Page images were viewed only for Cantù 1842 (pp. 121, 123) and the Versailles list in Cantù's 7th edition, t. III (pp. 1254–55). Everything else is OCR text or search snippets. John's computer went offline partway through; the 1840–69 results for *sesta* and *quinta crociata* and every 1870–1914 window were lost before they were read. Pomba 1848 and Rucca 1844 were then read through a web-fetch tool that returns a model's summary of the page (short quotes only). Nothing needed a login or a bot-check tick.

## 1. Headline

Italy had all three of the big nineteenth-century counts at once, and the modern eight was not the default before 1870 in what was read.

| Count | Slots | Italian witnesses |
|---|---|---|
| Modern eight | C 4, D 5, F 6, L1 7, L2 8 | **Lévi Alvarès in Italian 1845** (Florence), **Cantù 7th ed. 1851**, De Sanctis 1852 (Naples), Cantù *Storia degli Italiani* 1854, Metodo primer 1860 (L2 unnumbered "Ultima"), **Cantù 9th ed. 1863**, Cantù 10th ed. 1887 (snippet) |
| Frederick-fifth seven | C 4, F 5, L1 6, L2 7 (or Edward 7) | **Pomba *Nuova enciclopedia popolare* 1848** (and 1844, 1858; seventh = Edward), **Teatro universale 1845** (variant D+F 5, L1+L2 6, Edward 7), Rucca 1844 (Naples), Odescalchi 1854 (Milan, archiepiscopal press), Ploetz in Italian 1886 (prior row) |
| Moréri / Michaud slots | H6 or C 5, L1 7, L2 8 | Bertolotti 1824, the opera libretto *Il crociato in Egitto* 1824/26 (D 6), Moroni 1840, *Corso di storia e geografia* 1851 (H6 4, C 5), Henrion in Italian 1853 |
| Gibbon seven | D 5, L1 6, L2 7 | Gibbon in Italian 1823 (index), Rohrbacher in Italian 1859 |

Bold = read in more than snippets. Odd counts also turn up: Salzano 1845 (Dominican, Naples) has the Barons' Crusade seventh and Louis IX's first eighth; the *Annali del mondo* 1836 makes Louis IX's first the fifth; the *Relazioni* 1827 make the Fourth Crusade the sixth.

## 2. Cantù's switch

- **1842 (1st ed., vol. XI, Epoca XII; page images).** Cantù's own eight, not the modern one: C 4; **fifth = Innocent III's projected crusade of 1213–16**, treated with the Children's Crusade in the chapter "Quarta e quinta Crociata" (pp. 100–122); "Sesta Crociata" (p. 123) = Honorius III, Andrew II and Damietta; Frederick II unnumbered; L1 7, L2 8. The prior coding (Andrew II as D 5, Damietta as D 6) was wrong and is corrected (claim c00371 now points at the new event referent `innocent1213`).
- **1844 (3rd ed., Epoca XII parte 2).** Still "Settima e ottava" for Louis IX.
- **1850–51 (7th Turin ed.).** t. IV (1851) has the modern plan: Quarta crociata 1202–04; Crociata dei fanciulli unnumbered; "Quinta e sesta" 1218–29 (D and F); "Settima e ottava". So the switch falls between 1844 and 1851. The 8th edition (1856–57) and Epoca XII parte 1 of the 3rd were not reached, but neither can move it earlier than 1844.
- **The same edition, t. III (1850), reprints the Versailles Salles des Croisades list** with its own numbering (C + Andrew II 4, D + F + B 5, L1 6). Cantù's readers met two counts in one set.
- 9th ed. 1863 and 10th ed. 1887–90 keep the 1851 plan; *Storia degli Italiani* 1854 has D 5.

Cantù names no source for the switch in what was read. Michaud cannot be it, since Cantù's 1851 slots are not Michaud's. The Lévi Alvarès translation (Florence, 1845) is the only earlier Italian full eight found, but nothing links the two.

## 3. Translations: which scheme came in

- **Lévi Alvarès, *Elementi di storia generale*, vol. 2 (Florence: Ricordi e Jouhaud, 1845)**, a "libera traduzione italiana con note ed aggiunte" by the Piarist Eustachio Della Latta (title page image), has the full modern eight, although the French 1835 edition (prior row) has a seven with Frederick not counted. Either the translator, who announces additions, or a later French edition supplied it. This is the earliest dated Italian full modern eight found.
- Gibbon (1823) brought Gibbon's seven; Rohrbacher (1859) brought a seven of the Gibbon type at index level; Henrion (1853) and the Michaud translation (1831–32, prior row, not recoded) brought Michaud's slots; Koch (1831) and Sismondi's translator (1817) brought D 5.
- No Italian translation of Desmichels or Bouillet was found. This was not searched systematically.

So translation brought whatever count the source had. It did not carry the modern eight as such.

## 4. The Frederick-fifth seven and the Brockhaus count

*Corrected 13 Dec 2026 (session 2 page images and in-book search). The first version of this section dated Teatro universale to 1834 and coded Pomba's seventh as Tunis; both were wrong.*

- **Pomba's *Nuova enciclopedia popolare*** (Turin; 1844 printing by snippet, t. 4 1848 read, 1858 prior row) numbers C 4, Frederick II 5, Louis IX 6, and gives the seventh to **Edward's crusade**: "Questa settima od ultima crociata fu intrapresa dall'Inghilterra. Mentre Luigi era ancora a Tunisi, Edoardo …". Andrew II is "insignificante" and unnumbered. Coded C 4, F 5, L1 6, E 7, family `frederick_fifth_seven_variant`.
- **Teatro universale** is vol. 12, **1845** (archive.org's date is the series start; running heads read 1845 on the page image). Same text as Pomba, but D+F numbered together as the fifth "per secondar l'uso", L1+L2 the sixth, Edward the seventh "settima ed ultima". The D+F and L1+L2 bundles match the Penny Cyclopaedia of 1837, eight years earlier, not later. Its footnote reports a French six and an eight.
- The German name forms in this text ("Gualtieri Habenichts", "Emiko di Leiningen") point to a translated German or Anglo-German encyclopedia article. Not identified.
- Rucca (Naples, 1844) and Odescalchi (Milan, 1854) carry the plain seven with Tunis last in school books.
- **No Brockhaus D-fourth** turned up in Italian.

## 5. Desmichels: no threat

No Italian complete modern eight before 1823. The closest is Prezziner (Florence, 1821; prior row): C 4, D 5, F 6, L1 7, with 1270 unnumbered as the last. Sismondi's Italian translator (1817) has D 5 in a note and Orelli (1822) has C 5. As in the German findings, both halves of the eight were in Italian print before 1823, so the claim should read "first complete eight". Prezziner has the same shape as Koch's seven (L1 seventh and last) and is worth a page-image check.

## 6. Rates

None. The ordinal sweep finds only books that number, the post-1869 windows were not read, and no Italian frame was read in full.

## 7. Not reached (explicit list)

- archive.org full-text windows 1870–1914 (all ordinals) and 1840–69 for *quinta* and *sesta crociata* (results lost when the device went offline).
- Post-Unification school manuals and ministerial programmes (1860–1914).
- Boccardo's *Nuova enciclopedia italiana*; the Moroni *Crociate* volume in full; Pomba 1844 and 1858 in full.
- Cantù 8th ed. (1856–57); Epoca XII parte 1 of the 3rd ed.
- The Michaud Italian translation (prior row, not recoded); Bredow in Italian (1845); Ploetz Italian editions other than 1886.
- Google Books (API 429), SBN/OPAC and Wikisource (not tried after the device dropped).
- Page images for everything except Cantù 1842 and the Versailles list. Priority: Lévi Alvarès 1845, Teatro (now dated 1845), Prezziner 1821, Cantù 1851.

## 8. Decisions for John

1. **Cantù 1842 correction.** Fifth = Innocent III's projected crusade (new event referent), not Andrew II. Accept?
2. **The Versailles list in Cantù 1850.** Coded as its own work row (si-1850-cantu-vii-t3-versailles). Alternative: an alternative count inside the Cantù row.
3. **Teatro family code** (vol. 12, 1845; see section 4). `frederick_fifth_seven_variant` (same shape as Penny 1837), or `other`.
4. **Translations as Italian rows** with stemma lines (same as Strand H). Alternative: code under the source language.
5. **Session 2** for 1870–1914 and the school programmes. Needs John's computer online for the built-in browser.

**Decided 13 Dec 2026** (John deferred the calls; recorded in `docs/DECISIONS.md`): 1 accepted; 2 own row; 3 `frederick_fifth_seven_variant`; 4 Italian rows marked as translations with the source in `stemma.parent_text`; 5 session 2 run.

## 9. Next session

1. Re-run the lost full-text windows (1840–69 *quinta/sesta*; 1870–1914 all ordinals).
2. Page images for Lévi Alvarès 1845, Teatro (now dated 1845), Prezziner 1821, Cantù 1851.
3. Post-Unification programmes and the main school series (Paravia, Le Monnier, Sansoni), read as a frame so a rate can be given.
4. The French edition of Lévi Alvarès that the 1845 translation used.
