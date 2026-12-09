# Startup prompt: Strand F, Session 4 (9 December 2026 handoff)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're continuing Strand F. Sessions 0–3 are on branch `strand-f-early-print-s0` (PR #10, stacked on #9). Work on that branch.

## Read first

1. `notes/findings/2026-12-09-strand-f-session-3.md`, then the Session 2, 1b and 0–1 notes. In short:
   - **Counting began in chronologies organized by pontificate.** The 1561 *Estat de l'Église* has 1, 1101 2, the Second Crusade 3, the Third 4. Pontac (1567) has Louis IX's first crusade as fifth. Génébrard has 3 and 4 in 1580, and 3, 4, 5 in the Lyon edition of 1599. Gretser (1605) counts only the "generales" expeditions. Miraeus (1622) inserts Henry VI to Frederick II as 5–8.
   - **The French-voyage count** is Pasquier 1596 → Favyn 1620.
   - **Lemaire's "passaiges vniuersels"** are in print by 1512.
   - **Negative in every tier-1 frame:** the papal annals, Turkish-war writing, source editions, orders and calendars.
2. `notes/strand-f-protocol.md` with Amendment 1 (section 7, the medieval check); `notes/schema-oddities.md`.
3. `scripts/add_strand_f_2026_12_09c.py` as the model; `scripts/browser/strand_f.js` (`ordScan`, `mdzOrd`, `hits`, `inside`); paste into an archive.org tab.

## Do, in this order

1. **Session 4a, the medieval check (`f_medieval`, FM01–FM16).** Read for:
   - numbered *passagia*;
   - the ranking of *passagium generale* against *particulare*;
   - any count of earlier expeditions.

   The texts: Martinus Polonus, Fidenzio, Llull, Dubois, Hayton, Guillaume Adam, Sanudo (in Bongars II), Pipino, Tolomeo of Lucca, Bernard Gui, Villani, Brocardus, Paulinus's *De passagiis*, Dandolo, Mézières and Jean Germain. Use the editions in the frame (MGH, RIS, RHC, Bongars on archive.org). A medieval ordinal is coded with `census_frame = f_medieval`. Protocol 6, rule 3 then ends that chain.
2. **Session 4b, sweep triage:** the 84 untriaged items in `data/strand_f/sweep_hits.csv` (raw lists in `data/strand_f/sweep_raw/`). Read each in context; set the status; code any pre-1675 numbered series.
3. **Close:** derive, validate (0 errors), findings note, research log, decisions, search log, commit, push, update PR #10, sync the project docs (read each before overwriting). Write the Session 5 startup prompt (analyses and the verdict, protocol section 9).

Standing rules: US spelling; direct, prose-forward replies; date the edition read; write "attested in X", never "invented by X"; translations are not evidence for the original; quote early modern texts freely and modern scholarship only in short phrases; log every search; every ordinal before 1622 on the page image; never pass a bot check; never commit the 2022 manuscript.
