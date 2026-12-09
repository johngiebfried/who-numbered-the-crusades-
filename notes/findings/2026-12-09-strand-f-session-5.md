# Strand F, Session 5: analyses and verdict

9 December 2026. Branch `strand-f-early-print-s0` (PR #10). Code `analysis/strand_f_analyses.py` (reads `data/`, writes `data/strand_f/analysis/`); gap-fill script `scripts/add_strand_f_2026_12_09e.py`. Record: 517 works, 1,580 claims; validate 0 errors, 269 warnings.

## Verdict (one page)

**Miraeus's ten (1622) is not the first printed numbered series, and it is not the origin of the numbers the modern eight descends from.** Before 1622 I read six independent printed series, each with three or more ordinals, on page images:

| Year read | Work | Count | Slots (E1, E2, E3, ...) |
|---|---|---|---|
| 1512 | Lemaire de Belges, *Traictié* (Paris; first printing 1511, not viewed) | three *passaiges vniuersels* | 1, 2, 3 |
| 1561 | *L'estat de l'Église* (Crespin; Jean de Hainault in MDZ) | four *expeditions*, keyed to popes, 1101 second | 1, 3, 4 (1101 = 2) |
| 1578 | Lonicer, *Chronicorum Turcicorum* | five, German series | 1, 2, 3 (Barbarossa), Henry VI 4, 1218 5 |
| 1579 | Bizzarri, *Senatus populique Genuensis historiae* | eight, "et ultima" | 1, 2, 3+4 (Third Crusade split), Henry VI 5, 1217 6, Frederick II 7, Louis IX 8 |
| 1596 | Pasquier, *Recherches* | six French *voyages* | 1, 2, 3, 1202 4, Louis IX 5 and 6 |
| 1620 | Favyn, *Théâtre d'honneur* | *voyages*, partial | 1, 2, 1202 4 |

Lemaire's 1511/12 count is 110 years older than Miraeus. Miraeus (1622) adds what is new in him: the extension to ten, with Henry VI fifth and both Louis IX crusades at nine and ten. His first four slots (E1 1, 1101 2, E2 3, E3 4) are the *Estat*'s of 1561, 61 years earlier, and Crespin sets his count against Lemaire's: "ce dit Iean le Maire. Mais ce fut la tierce expedition" (p. 295 of the 1581 printing; image). No document yet ties Miraeus to Crespin (Gretser's 1101 comes from William of Tyre); the link is slot agreement and a shared 1101.

What follows for the project (inference, labeled as such; revised after the stemma recheck, 9 December afternoon): Moréri's eight (1689) shares 1 of 8 slots with Miraeus and 0 of 6 above the third, so Miraeus is excluded as its source. The earlier "4 of 4" with Maimbourg and Hermant was weak: slots 1–3 are the same in every count, and both stop at Henry VI fourth, so that pair agrees on one discriminating slot only. Above the third, no series read before 1689 shares more than one slot with Moréri (Maimbourg and Lonicer match on Henry VI fourth; Bizzarri matches on D sixth). Pasquier's C 4, L1 5, L2 6 matches none of Moréri's 5, 7, 8. Hermant (1699) postdates Moréri and can only be a parallel. What survives: Moréri's Henry-VI-fourth has precedent (Lonicer 1578, Maimbourg 1675–76), but his slots 5–8 are not found in any earlier counted series I have read. The Strand E stemma has no edge to or from any pre-1689 work, so nothing in it conflicts; Moréri 1689 is a root there because Moréri 1674 is not on archive.org. Slot agreement is resemblance, not transmission.

## Hypotheses

- **F1, Miraeus not first: holds.** Six independent series before 1622, in four traditions (French, German-imperial, Genoese, church-manual). Tier 1 is not closed: 24 items are unread (below), which can add series, not remove them.
- **F2, papal origin: sunk in its strong form.** The earliest series (Lemaire) is not keyed to popes; the pope-keyed family starts in 1561 in a church manual. Papal histories proper number nothing: Platina (1481, 1530, 1540, 1562 and the Panvinio edition), Ciaconius, Baronius XI–XII, Bzovius, Raynaldus, Spondanus, Illescas (weak). The frame `f_papal` numbers in 1 of 13 tier-1 works read (Génébrard, a chronology table that follows the *Estat*): 8%, not the lowest of the genres (calendars 0 of 7, chronicles 1 of 15). Weak form stands: one pope-keyed family exists (Crespin 1561, Génébrard 1580/1599, Gretser 1605, Miraeus 1622, Besold, Fuller).
- **F3, precedent lists in Turkish-war writing: sunk, with a caveat.** `f_turk` numbers in 1 of 11 tier-1 works read (Curione, 1567; Lonicer 1578 is a tier-3 find, 2 of 12 with it) and the first ordinals are in a church-history book (1511), not there. The protocol's denominator is works that contain a precedent list; I did not code that, so the 10% line is applied to works read.
- **F4, medieval inheritance: sunk.** None of the 12 medieval texts read numbers three or more expeditions (4 not reached, Sanudo weak). The only medieval ordinals are the Limousin rubrics for Louis IX's two crossings. Lemaire's "universal passage" may rename the medieval *passagium generale* (17 hits in Hayton); that is a lead on the word, not a medieval count.
- **F5, confession: holds, weakly.** The earliest independent series is Catholic (Lemaire 1511/12), the earliest Protestant one 1556/1561 (Crespin). After 1560 both confessions number (Catholic: Pontac, Génébrard, Pasquier, Favyn, Gretser; Protestant: Crespin, Curione, Lonicer). Bizzarri's confession is unknown. This tests who counted first, not why.
- **F6, count noun: holds in Latin and French; Italian untestable.** 66 ordinal claims carry a unit term; none attaches to a collective (*bellum sacrum*, *Gesta Dei*). Counted nouns: *passage vniuersel* (1511–1561), *expeditio* / *expedition* (1561–1605, 1622), *voyage* (1596, 1620). *Cruciata* is first attached as "expeditio Cruciata" (Gretser 1605), and *croisade* as the counted noun comes after 1676. Italian: Negri 1658 uses *crociata*, and no earlier Italian count is in the data (EDIT16 not reached), so the sink condition cannot be tested on N=1.

## Slot table, independent series (ordinal held by each expedition)

| Work | E1 | E2 | E3 | H6 | C | D | F | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| Lemaire 1512 | 1 | 2 | 3 | | | | | | |
| Crespin 1561 (1101 = 2) | 1 | 3 | 4 | | | | | | |
| Lonicer 1578 | 1 | 2 | (Barbarossa 3) | 4 | | 5 | | | |
| Bizzarri 1579 | 1 | 2 | 3 and 4 (split) | 5 | | 6 | 7 | 8 | |
| Pasquier 1596 | 1 | 2 | 3 | | 4 | | | 5 | 6 |
| Favyn 1620 | 1 | 2 | | | 4 | | | | |
| Miraeus 1622 (1101 = 2) | 1 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Maimbourg 1676 | 1 | 2 | 3 | 4 | | | | | |
| Moréri 1689 | 1 | 2 | 3 | 4 | 5 | 6 | | 7 | 8 |
| Hübner 1697 | 1 | 2 | 3 | | | | 4 | 4 | |
(The code writes the full table, `a2_pairwise_slot_agreement.csv`, and the per-genre rates, `a3_rates_by_frame.csv`.)

## Gap-fill this session

Illescas (1578, 1613, 1652; weak, OCR) and Platina 1530 and 1540 read at OCR level: negative. Du Chesne 1616, Glen 1615, Coulon 1656 and Bale 1561 are not on archive.org. The 1539 English "abridgement of the general councils" in the sweep is the English Lemaire, already coded (not a separate witness). Browser image checks of the day before: Bizzarri III, Lonicer leaf 272, Briani 1624 ("vna cruciata").

## Limits

- Tier 1 is not read in full: 24 items unread (7 papal to read, 4 papal not found, 9 `f_sources`, 3 `f_orders`, 1 `f_turk` not reached) (Mamerot, Boissières, Choppin, d'Outreman, Dupuy, Schütz, Fumée); VD16, EDIT16, ESTC, CCFr, Gallica not reached.
- Lemaire's 1511 printing and Crespin's 1556 are known only through later printings; earlier printings may hold the count or not.
- Open image checks: William of Tyre's six "prima expeditio" pages (Bongars 1611), Mornay 1612 "third ... voiage", Knolles 1603.
- Rates are descriptive and small (N 7 to 17 per frame), and the frame was seeded with knowledge of some of the results.
- Slot agreement is a measure of resemblance, not of copying.

## For the author

ISTC/GW and the Lyon 1511 Lemaire; VD16 for Lonicer's source and Aventinus; EDIT16 for Bizzarri and the Italian count; Gallica for Du Chesne, Glen, Coulon, Bale; MGH SS 22 for Martinus Polonus; Thomas's *De passagiis*. The question whether the referents layer (schema option 2) happens before the article is still open; the split Third Crusade (Bizzarri) and 1101 need it.

## Addendum (9 December, afternoon): Bongars 1611 image check, not completed

- Item `GestaDeiPerFrancosSiveOrientaliuT1et2` has roughly 1,600–1,650 leaves (probe: leaves up to 1600 returned 200, 1650+ did not; the IIIF server also returns intermittent 500s, so the count is approximate).
- The archive.org full-text search returns nothing on this item (degraded long-s OCR). The djvu text has no page breaks, so leaf numbers can only be estimated from text offset.
- Fuzzy scan of the OCR finds six "prima expeditio" locations, at these fractions of the text: 0.138 (rubric "primus expeditionis Hierosolymitanae vrbis"), 0.254 ("dux Godefridus prima expeditione"), 0.525 ("primam expeditionem secutus"), 0.531 ("in prima venerat expeditione"), 0.536 ("contra primam expeditionem"), 0.608 ("tanti fuit meriti in prima expeditione"). Estimated leaves: about 225, 410, 845, 855, 862, 980 (each plus or minus 40).
- Page images were not viewed: full-size and 50% requests for leaves 410 and 411 returned HTTP 500, though 80-pixel thumbnails of other leaves returned 200. Retry later, or try the PDF or the jp2 tar route.
- Status: still unverified on the page image. All six are medieval text inside Tyre, so the verdict is unaffected: this is not Bongars's own count.
- Mornay 1612 and Knolles 1603 were not reached this round.
