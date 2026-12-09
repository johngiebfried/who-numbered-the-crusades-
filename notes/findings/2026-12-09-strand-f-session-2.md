# Findings, 9 December 2026 (second part): Strand F, Session 1 close-out and Session 2 (Turkish-war writing and source editions)

Branch `strand-f-early-print-s0` (PR #10). Script: `scripts/add_strand_f_2026_12_09b.py` (run after `add_strand_f_2026_12_09.py`; rerunnable). Browser code: `ordScan` and `mdzOrd` added to `scripts/browser/strand_f.js`. Reads are archive.org djvu text scanned for an ordinal within three words of a unit noun in six languages, or MDZ search-in-volume, unless the row says the page image was viewed. Every pre-1622 ordinal below was checked on the page image.

Record at close: 474 works (+38), 1,560 claims (+5), 18 chain edges (+7, one replaced); `validate.py` 0 errors, 268 warnings (unchanged). Most new rows are negatives, kept so the frame rates have denominators.

## 1. Headline: a Paris chronicle family beside the Genevan one

The count keyed to pontificates is not only Genevan. **Two Paris chronologies by Catholic churchmen carry the same slots:**

1. **Arnaud de Pontac, the posterior book of Génébrard's *Chronographia* (Paris: Martin le Jeune, 1567), leaf 145, image.** Under Innocent IV and the council of Lyon (1245): "Fuit etiam actum de recuperanda terra Sancta, D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis". **Louis IX's first crusade is the fifth expedition.** That is the slot the 1561 *Estat de l'Église* implies (1, 1101 2, the Second Crusade 3, the Third 4), with 1202–04 and Damietta left out. Pontac numbers nothing else that the OCR scan or the in-book search finds.
2. **Génébrard, *Chronographiae libri quatuor* (Paris: Michel Sonnius, 1580), books III–IV "augmented from Pontac", images.** P. 363 has "Bellum sacrum tertium Eugenij tempore, cui praefuerunt Conradus Imp. & Ludouicus Iunior" and "Illa fuit 3. expeditio contra Turcas. Tyri. lib. 16. cap. 18." P. 373 has "Quarti belli sacri auctor" (of the pope in the entry above) and "quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt". **The Second Crusade is third and the Third Crusade fourth, keyed to popes**: the 1561 slots, in a Catholic Paris chronicle nineteen years later. The second is not named. Pontac's Louis IX fifth is not found in the 1580 text at OCR level.

Their cited sources do not number: Platina (read on 8 December), Paolo Emilio, Gaguin, Biondo, Palmieri, Vincent, and William of Tyre (medieval). The chain ends with them (rule 2). Nothing shows Pontac or Génébrard reading the Genevan *Estat*. The pope-keyed count now has a Protestant witness (1561) and two Catholic ones (1567, 1580), all before Gretser (1605).

## 2. Session 1 closed

- **Gretser, on the image (p. 51, leaf 248):** "CAPVT XII. Altera expeditio Cruciata in terram sanctam. NVMERENT alij arbitratu suo has sacrae militiae expeditiones. Mihi minores percensere non propositum, nisi obiter; sed generales tantum, & publico populorum concursu celebratas". He counts only the *general* expeditions, "celebrated by a public concourse of peoples". That is the rank word of Amendment 1.3 (Lemaire's "vniuersel", Mayerne's "decret public"), stated as Gretser's rule for counting. His 1101 claim is on p. 55, not p. 33 (corrected).
- **F2, the papal histories:** the rest are negative. Panvinio's *Epitome* (1557) and *Chronicon* (1568), Raynaldus (a 1652 volume and the 1667 epitome), Spondanus (1623) and Stella (1505) have no numbered crusade. With Platina, Ciaconius, Baronius and Bzovius, no life of the popes or set of annals read numbers the crusades. The count keyed to popes lives in chronologies (Pontac, Génébrard), a church chronicle (1561) and Gretser.
- **Sources of the 1561 *Estat*:** the *Mer des histoires* (1488; 1550) and Nauclerus (1544) number nothing at OCR level. The *Mer des histoires* OCR is poor, so that negative is weak.
- **Sweep leads:** Bucelin 1664 ("Alteram expeditionem ... mittit Paschalis") and Coppenstein 1625 ("Instituta altera Expeditio Cruciata", 1101) are not coded: no first is set against them. Coppenstein may number Gregory VII's planned expedition "I." (OCR; image not checked).
- **Not found:** Bzovius t. XIII and the *Epitome bellorum sacrorum* (author's list).

## 3. Session 2: f_turk and f_sources, tier 1

**F3 (lists grew out of crusade and Turkish-war writing): not supported.**

- **Turkish-war writing, no numbered crusade:** Pius II (letters, the letter to Mehmed, *Commentarii*), Bessarion (Italian, 1594), Accolti (1532, 1549, 1623), the Lateran V acts (1520), Luther (1529, 1530; thin Fraktur text layer), Reusner (1595–96), Knolles (1603), Sansovino (1568, 1600, 1654), Giovio (1535, 1541), the *French Herald* (1611).
- **What they have instead:** Reusner has "Post primam illam Godefridi expeditionem"; Knolles has "the first expedition" of Louis IX (relative); Sansovino has "la gran crociata" of Pius II. The writing that urged new crusades did not count the old ones.

**F4 (source editions pass on medieval ordinals): no ordinal past the first.**

- **Editions read:** Robert the Monk (1533; German 1482), William of Tyre with Herold's continuation (1549, 1560, 1564), Reuber (1584), Paolo Emilio (1543, 1548), Jacques de Vitry (1597), Hayton (1529), Angeli's epics (1591, 1616), Duchat (1620), d'Outreman's *Constantinopolis Belgica* (1643).
- **What they have:** "prima expeditio" and "expeditio prior" only.

**One positive, after 1622:** Giovanni Francesco Negri, *Prima crociata* (Bologna 1658), puts *Crociata* in its title for the First Crusade and calls 1101 "la seconda CROCIATA" (OCR). This is an Italian count noun with ordinals in 1658, and 1101 is second, as in the pope-keyed count.

**Not reached:**
- Menichini (1597), Vitelleschi's *Memoriale ad passagium* (c. 1470), Boissières's *La croisade* (1583–84), Choppin's *Ieromachia* (1562).
- Mamerot's *Passaiges d'oultremer* (1518, 1525), d'Outreman's *Pierre l'Hermite* (1632/1645), the Italian Robert the Monk (1552), the French William of Tyre (1574).
- Bessarion's Latin orations (1471).

## 4. Revised picture (provisional)

- **Two families, now with clearer edges.**
  - *The pope-keyed expedition count* (1, 1101 2, E2 3, E3 4, L1 5) runs from the 1561 *Estat* (Protestant, Geneva) through Pontac 1567 and Génébrard 1580 (Catholic, Paris) to Gretser 1605, Miraeus (1609–22) and Negri 1658. All the witnesses are chronologies or chronicles organized by pontificate.
  - *The French-voyage count* (E3 3, C 4) runs Pasquier 1596 → Favyn 1620.
  - Lemaire's universal passages (1512) stand behind the first family's earliest witness.
- **Where counting happened.** It happened in chronologies, not in the papal annals, crusade propaganda or source editions. F2 survives only in the weak form (pontificate-keyed chronologies). F3 and F4 find nothing.
- **The rank rule is explicit by 1605.** Gretser counts the *general* expeditions only, Lemaire the *universal* passages, Mayerne the expedition made "par decret public & de Concile". Which expeditions count is a rule writers state, and it explains why 1202–04 and Damietta drop out of the early series (inference).

## 5. For the author to check by hand (added)

| Item | Why | Where |
|---|---|---|
| Pontac's *Chronographia*, any edition before 1567 or after, and whether the 1580 and 1585 editions keep "quintae expeditionis" | The Louis IX fifth, and whether Génébrard dropped it | archive.org, MDZ |
| Coppenstein 1625, "Expeditionem Ierosolymitanam I." under Gregory VII | A first expedition before Urban II? | archive.org 10004145bsb, offset 0.796 |
| Mamerot, Boissières, Choppin, Vitelleschi, Menichini, d'Outreman's *Pierre l'Hermite* | Tier-1 targets not found online | Gallica, USTC, BnF |

## 6. Next

Session 3: `f_calendar`, `f_orders` and `f_chronicle` (the chronicle frame now matters most, given Pontac and Génébrard), then Session 4 (medieval check, sweep triage) and Session 5 (analyses). Startup prompt: `notes/startup-prompt-strand-f-session-3.md`.
