# Strand K session 1: a sampling frame for rates (19 December 2026)

Protocol: `notes/strand-k-protocol.md`. Data: `data/strand_k/`. Script: `scripts/strand_k_rates.py` (rates), `scripts/browser/strand_k_draw.js` (school draw).

## 1. What was built

Two frames whose membership is fixed by rule before anything is read, so that denominators include books that do not number.

- **`k_ref`, the reference shelf.** 17 named reference series (French 8, German 4, British 5) × decade, 1800–1914. Each cell holds the edition in force at the decade's fifth year. 116 cells: 59 filled from rows already in the corpus (49 read, 10 proxy: the nearest read edition of the same series within five years, flagged), 46 `to_read`, the rest structural blanks (series not yet founded or closed). `data/strand_k/ref_panel.csv`.
- **`k_school`, a random draw of school books.** Universe: archive.org items with a general-history title phrase, by language and decade. Order: FNV-1a hash of `rk2026|<identifier>`. Eligibility: OCR text, three or more crusade mentions, school book (see the amendment), British imprint for English. K = 4 per cell, 36 cells. The design, queries and script are done; **the draw is not filled** (section 3).

No new works or claims were added, so `works.csv` and `claims.csv` are unchanged. Ids reserved for this strand: claims c07001–c07999, reasons r501–r599, referents R0150–R0169, works `rk-`.

## 2. What the reference shelf already shows (59 filled cells)

Rates from `data/strand_k/rates.csv`. A cell is one series in one decade, so a long-lived edition counts once per decade it stood on the shelf. That is the point of a shelf measure (what a reader would find), but the cells are not independent books, and N is small: treat these as descriptions of the panel, not estimates with tight intervals.

| Shelf | 1800–29 | 1830–59 | 1860–89 | 1890–1914 |
|---|---|---|---|---|
| French cells read (numbering) | 1 (1) | 6 (6) | 4 (4) | 6 (6) |
| French: modern eight | 0 | 2 | 2 | 5 |
| French: Henry VI fourth (Moréri type) | 1 | 4 | 0 | 0 |
| French: other (Larousse's eight) | 0 | 0 | 2 | 1 |
| German cells read (numbering) | 1 (1) | 3 (2) | 6 (4) | 5 (5) |
| German: German six | 1 | 2 | 3 | 0 |
| German: Frederick-fifth seven | 0 | 0 | 0 | 3 |
| German: other | 0 | 0 | 1 | 2 |
| British cells read (numbering) | 5 (5) | 6 (5) | 8 (8) | 8 (8) |
| British: Henry VI fourth | 3 | 3 | 5 | 5 |
| British: Frederick-fifth seven | 0 | 2 | 3 | 2 |
| British: modern eight | 0 | 0 | 0 | 1 |

Readings, all provisional on the 46 unread cells:

1. **French reference shelves did not carry the modern eight as the majority until the 1890s.** In 1830–59 the dictionaries on the shelf (Courtin, the *Dictionnaire de la conversation*) still had Henry VI fourth; Bouillet was the only modern-eight series. In 1860–89 Larousse's own eight (D 4, F 5, B 6) shared the shelf with Bouillet and Dezobry. Only with the *Grande Encyclopédie* and the *Petit Larousse* is the shelf mostly modern. This is the gap a school-book rate has to fill: if French school books were modern-eight by the 1840s (Strand G's impression) while the reference shelf was not, school and reference ran on different counts for half a century.
2. **No German reference series printed the modern eight before 1914.** The shelf moved from the German six (Brockhaus, Meyer, Pierer to the 1860s) to the Frederick-fifth seven (Meyer 1890, 1909). Herder 1854 numbers nothing.
3. **The British shelf kept Henry VI fourth to 1911.** The *Britannica* (to the 10th ed.) and Haydn carry it in every decade; Chambers's and the Penny carry the Frederick-fifth seven. The modern eight enters the British reference shelf with Barker's 11th-edition article in 1910–11, and nowhere earlier among these series.

## 3. Why the school draw is not filled

*Superseded 20 December: the draw was rerun and coded. See `notes/findings/2026-12-20-strand-k-session-2.md`.*

The draw ran in the desktop browser pane against archive.org (the cloud workspace cannot reach archive.org; the device shell has no network). Three versions of the draw rules were tried on 19 December before any book was coded (protocol amendments). Under the final rules the browser collected pre-screened items for all 36 cells, at about one archive.org item per second overall; the device connection closed before the draw finished, and the in-browser results were lost. Nothing from the draw is coded.

What the partial run showed, usefully:

- **The archive.org universe is mostly learned history.** Roughly one item in ten to fifteen with a general-history title passed the pre-screen, and in the French cells several of those were not school books on reading (Sismondi, Villemain, Henri Martin, Rey). French school books are thin on archive.org: a full French cell may need 100+ items examined, and some decades (1800–1819) may not reach K = 4. If they do not, the honest result is "N < 4" for that cell, and the French school rate rests on Gallica (which needs the author's Cloudflare ticks) or on the French programmes thread.
- **Pre-screen hits that pass coder screening** included Becker, *Die Weltgeschichte für die Jugend* (3rd ed., Stuttgart 1814, BSB 10034741bsb) and Lavisse, *Histoire de France, cours élémentaire* (1913). Not coded yet.

## 4. Next steps

1. Rerun `scripts/browser/strand_k_draw.js` in a browser on archive.org (one session, about an hour), screen the heads, code the kept books as `rk-` rows with claims from c07001, and fill `draw.csv`. Then rerun `strand_k_rates.py`.
2. Read the 46 `to_read` reference cells. The ones that move a reading: Brockhaus 8th, 9th, 13th, 14th (does the German six last to 1880?); Meyer 1st and 3rd; Bouillet 1880–1914 and Dezobry 1873–89 (French shelf share in 1860–89); *Nouveau Larousse illustré* (does Larousse drop its own eight?); Chambers's 1908–12; Haydn 1850s and 1870s; *English Cyclopaedia*.
3. Raise K once the first fill is done; the hash order says where to resume.
