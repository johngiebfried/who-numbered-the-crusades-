# Startup prompt: Strand F, Session 1 continued (8 December 2026 handoff)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're continuing Strand F, Session 1. Session 0 and the first part of Session 1 are on branch `strand-f-early-print-s0` (PR stacked on #9). Work on that branch.

## Read first

1. `notes/findings/2026-12-08-strand-f-session-0-1.md`. **F1 holds:** Lemaire de Belges (1511) numbers three universal passages, Crespin (1556) four papal expeditions with 1101 second, Favyn (1620) and Pasquier (died 1615) number French voyages with 1202–04 fourth.
2. `notes/strand-f-protocol.md` with Amendment 1; `notes/schema-oddities.md` (rows 19–23 are new).
3. `scripts/add_strand_f_2026_12_08.py` as the model; add `scripts/add_strand_f_<date>.py`.
4. `scripts/browser/strand_f.js`. It must be pasted into the tab: archive.org's CSP blocks eval. IIIF crops such as `/pct:0,38,100,24/800,/0/default.jpg` make text legible in the browser pane.

## Do, in this order

1. **Confirm on the page:**
   - Crespin 1581, "la quatrieme expedition outre Mer" (text offset 0.556, about leaf 368–370 of `bim_early-english-books-1641-1700_jean-crespin_1581`).
   - Favyn 1620: whether the French has a "troisiesme Voyage" (around leaves 634–637 of `bub_gb_0c0ipp13AsoC`, and the "Sommaire estat des voyages" at leaf 619).
2. **First editions:**
   - Pasquier, *Recherches de la France*: which edition first has livre VI ch. XXV ("six voyages notables")? Try the MDZ for the 1596, 1607, 1611 and 1621 editions. This dates the six against Miraeus.
   - Lemaire 1511 or 1512; Crespin 1556 or 1564. Try the MDZ and e-rara.
3. **Mayerne Turquet's French** (1635 on archive.org: `bub_gb_lQiQOMHn70wC`; the 1587 first edition if reachable): the "cinquiesme expedition" and the four before it.
4. **The rest of Session 1 as the startup prompt for Sessions 0–1 set it:**
   - the 1609 *Origines* on the page (`ita-bnc-mag-00001167-001`);
   - Ciaconius 1601, Baronius XI–XII, Bzovius (F2);
   - Hübner's and Schoonebeek's named sources;
   - Gretser's own sources (protocol 6, rule 2);
   - Robert of Torigni (rule 3).
5. **Sweep leads still untriaged:**
   - Münster 1550 "nonam expeditionem" (probably "nouam"): check the image.
   - Machiavelli's "fifth Expedition" (Italian 1532 `bub_gb_TSqCvux9XFQC`; English 1595).
   - Bucelin 1664; Coppenstein 1625.
6. **Close:** derive, validate (0 errors), findings note, research log, decisions, commit, push, update the PR, sync the project docs.

Standing rules as before: US spelling; date the edition read; "attested in X"; translations are not evidence for the original; log every search; no bot checks passed.
