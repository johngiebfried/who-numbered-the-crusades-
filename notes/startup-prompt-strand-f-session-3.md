# Startup prompt: Strand F, Session 3 (9 December 2026 handoff)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're continuing Strand F. Sessions 0–2 are on branch `strand-f-early-print-s0` (PR #10, stacked on #9). Work on that branch.

## Read first

1. `notes/findings/2026-12-09-strand-f-session-2.md`, then `2026-12-09-strand-f-session-1b.md` and `2026-12-08-strand-f-session-0-1.md`. In short:
   - **The pope-keyed count** (1, 1101 2, the Second Crusade 3, the Third 4, Louis IX 5) is in the 1561 *Estat de l'Église* (Geneva), Pontac's *Chronographia* (Paris 1567; Louis IX "quintae expeditionis") and Génébrard's (Paris 1580; "3. expeditio", "quartam expeditionem"). Then Gretser (1605), who counts only the "generales" expeditions, then Miraeus.
   - **The French-voyage count** is in Pasquier 1596 and Favyn 1620.
   - **Lemaire's universal passages** are in print by 1512.
   - **Negative so far:** the papal annals, the Turkish-war writing and the source editions number nothing.
2. `notes/strand-f-protocol.md` with Amendment 1; `notes/schema-oddities.md`.
3. `scripts/add_strand_f_2026_12_09b.py` as the model for `scripts/add_strand_f_<date>.py`.
4. `scripts/browser/strand_f.js`: paste into an archive.org tab (CSP blocks eval). `ordScan(id, ['la','fr',...])` scans a djvu text for ordinals near unit nouns; `mdzOrd(id, lang)` does the same through MDZ search-in-volume; `inside(id, q)` gives leaves; page images are `https://iiif.archive.org/iiif/<id>$<leaf>/full/1000,/0/default.jpg` (crop with `pct:x,y,w,h/1400,`).

## Do, in this order

1. **Session 3 (protocol section 10): `f_chronicle`, `f_orders`, `f_calendar`, tier 1 first, in that order.** The chronicle frame matters most now, because the pope-keyed count lives in chronologies. Read for:
   - the 1101 second;
   - Louis IX's first crusade as fifth;
   - the rank rule ("generalis", "publica", "vniuersel").

   Add any chronologies Pontac and Génébrard drew on that are not yet in the frame.
2. **Three checks:**
   - Pontac's "quintae expeditionis" in the 1580 and 1585 Génébrard;
   - Coppenstein's "Expeditionem Ierosolymitanam I." on the image;
   - the Miraeus *Fasti* page against Pontac and Génébrard (do his first five slots match?).
3. **Close:** derive, validate (0 errors), findings note, research log, decisions, search log (negatives included), commit, push, update PR #10, sync the project docs (read each before overwriting).

Standing rules: US spelling; direct, prose-forward replies; date the edition read; write "attested in X", never "invented by X"; translations are not evidence for the original; quote early modern texts freely and modern scholarship only in short phrases; log every search; every ordinal before 1622 on the page image; never pass a bot check; never commit the 2022 manuscript.
