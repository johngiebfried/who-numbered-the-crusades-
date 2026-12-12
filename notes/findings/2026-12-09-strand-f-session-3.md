# Findings, 9 December 2026 (third part): Strand F, Session 3 (chronicles, military orders, calendars)

Branch `strand-f-early-print-s0` (PR #10). Script: `scripts/add_strand_f_2026_12_09c.py` (run after `add_strand_f_2026_12_09b.py`; rerunnable). Method as in Session 2: an ordinal-near-unit-noun scan of archive.org djvu text (`ordScan`), MDZ search-in-volume (`mdzOrd`), and page images for every pre-1622 ordinal.

Record at close: 501 works (+27), 1,565 claims (+5); `validate.py` 0 errors, 268 warnings (unchanged).

## 1. Headline: the pope-keyed five in one book, 1599

**Génébrard's *Chronographia* in the Lyon edition of 1599 (Jean Pillehotte, "postrema editio ... ad annum 1599") has the series 3, 4, 5 in one volume, on the page images:**
- p. 616 (Eugene III): "Illa fuit tertia expeditio contra Turcas. Tyri. libro 16, cap. 18." and "Bellum ergo sacrum tertium Eugenij tempore";
- p. 632 (Clement III): "quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt";
- p. 646 (Innocent IV, the council of Lyon 1245): "D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis".

**What the 1599 edition merges.** Pontac's Louis IX fifth (Paris 1567) was not found in the 1580 edition at OCR level. The 1599 edition joins it to Génébrard's third and fourth, and writes the 1580 "3." out as "tertia". The second (1101) is still not named, but the slots imply it.

**Against Miraeus (1622):**
- *The same:* his first four (1 E1, 2 1101, 3 E2, 4 E3).
- *Where they part:* Miraeus inserts Henry VI, 1202–04, Damietta and Frederick II as 5–8. That pushes Louis IX's first crusade from fifth to ninth.
- *What it suggests (inference):* Miraeus kept the pope-keyed frame of the French chronologies and filled in the expeditions Génébrard's "general" count left out.

## 2. Coppenstein checked on the image

Coppenstein's *Saecularis index* (1625), p. 249 (copy 10004145bsb, leaf 258), has, under Gregory VII: "Papa adornat Expeditionem Ierosolymitanam I. contra Saracenos & Northmannos, inuitatque ad eam literis Principes Imperij". The 1101 expedition is then "altera Expeditio Cruciata" (OCR). Urban II's expedition is described but not numbered. So this count starts from Gregory VII's planned expedition of 1074. It is coded (1 for Gregory VII's plan, 2 for 1101). It comes after Miraeus and is unique in the record so far.

## 3. Session 3: tier 1 negative across the three frames

- **Chronicles (`f_chronicle`), no numbered crusade:**
  - Schedel (1493); Carion in German (1532), in Latin (1557) and the Melanchthon–Peucer *Chronica* (1569);
  - Gilles (1562); du Haillan (1572, 1615); Holinshed (1577, 1587); Stow (1580, 1592);
  - Franck (1531, 1539); Funck (1561, weak); Sleidan (French 1557); Calvisius (1620); Dupleix (1621, first volume); Pétau (1634); Mézeray (1646).

  The "twelve" credited to Carion and Bullinger is still not found.
- **Military orders (`f_orders`), no numbered crusade:** Bosio (1594, 1602, and the French of 1629), Pantaleon (1581), Sansovino's *Origine de' cavalieri* (1566, 1583), the Privilegia of the Hospitallers (1495), Brémond (1627), Mendo (1668). Not found: Dupuy's Templar treatises (1654), Schütz (1592), Fumée (1604).
- **Calendars (`f_calendar`), no numbered crusade:**
  - Baronius's *Martyrologium Romanum* (1586, 1589); Eber's *Calendarium historicum* (1550); Ferrari (1613);
  - Molanus's *Natales sanctorum Belgii* (1595: "ipsa expeditio Cruciata est vocata", no number);
  - du Saussay (1637: "expeditio altera S. Ludouici", relative); Beuther (1552, weak); Usuard (1515, weak).

  Molanus's Usuard (1568, 1583) is not found.

## 4. Where Strand F now stands (provisional)

- **Counting began in chronologies and chronicles organized by pontificate,** not in annals, crusade writing, source editions, orders or calendars. The read frames give the denominators:
  - every tier-1 papal history, Turkish-war text, source edition, order history and calendar is negative;
  - the positives are Lemaire's council history (1512), the *Estat* (1561), Pontac (1567), Génébrard (1580, 1599), Pasquier (1596), Gretser (1605), Mayerne (1608) and Favyn (1620).
- **The pope-keyed family:**
  - 1561 *Estat*, Geneva (1, 1101 2, 3, 4);
  - Pontac 1567, Paris (L1 5);
  - Génébrard 1580, Paris (3, 4);
  - Génébrard 1599, Lyon (3, 4, 5);
  - Gretser 1605, Ingolstadt (1101 "altera"; the "generales tantum" rule);
  - Miraeus 1622, Brussels (to 10, with Henry VI to Frederick II inserted).
- **The French-voyage family:** Pasquier 1596 → Favyn 1620.
- **F5:** the pope-keyed count crosses confessions early: Protestant Geneva in 1561, Catholic Paris and Lyon from 1567.

## 5. Next

Session 4 (protocol section 10):
- **the medieval check (`f_medieval`, 16 texts):** does any medieval text rank or number the *passagia generalia*, as Gretser's "generales" and Lemaire's "vniuersel" suggest?
- **then triage of the 84 untriaged sweep items.**

Session 5 then runs the analyses and the verdict. Startup prompt: `notes/startup-prompt-strand-f-session-4.md`.
