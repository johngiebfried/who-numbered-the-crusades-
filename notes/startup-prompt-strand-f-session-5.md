# Startup prompt: Strand F, Session 5 (9 December 2026 handoff)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're closing Strand F. Sessions 0–4 are on branch `strand-f-early-print-s0` (PR #10, stacked on #9). Work on that branch.

## Read first

1. `notes/findings/2026-12-09-strand-f-session-4.md`, then Sessions 3, 2, 1b and 0–1. In short: no single inventor. Before 1622 there are at least five counts with different slots: the pope-keyed one (Estat 1561, Pontac 1567, Génébrard 1580/1599, Gretser 1605, Miraeus 1622), the French voyages (Lemaire 1512, Pasquier 1596, Favyn 1620), Curione 1567 (1101 second), Lonicer 1578 (German, 1–5) and Bizzarri 1579 (Genoese, 1–8 "et ultima"). The medieval check is negative except for Louis IX's "primo/secundo passagio" rubrics.
2. `notes/strand-f-protocol.md` section 9 (analyses) and section 8 (blind control); `notes/schema-oddities.md` rows 24–30.
3. `scripts/add_strand_f_2026_12_09d.py` as the model.

## Do

1. **Close the open image checks first** (browser needed, archive.org tab with the helpers in `scripts/browser/strand_f.js`): Bizzarri III (`ARes05108`, leaf 607, p. 600), Lonicer leaf 272's page number, William of Tyre's six "prima expeditio" pages in Bongars 1611, and the unresolved sweep items (1539 English councils abridgement, Mornay 1612, Briani 1624, Knolles 1603).
2. **Analyses (protocol section 9):** slot tables by series (which expedition holds which number, per work); F1 verdict (Miraeus not first); F2 (papal origin, weak form); F3 (not supported); F4 (medieval inheritance: negative, one weak positive); F5 (confession) and F6 (count noun: *expeditio*, *voyage*, *passage*) on the coded claims; blind control if the protocol still calls for it.
3. **Decide the two flagged calls** in `docs/DECISIONS.md` (Limousin rubrics in or out of the slot tables; split-crusade coding), and whether the referents layer (schema option 2) happens before the strand closes.
4. **One-page verdict,** then derive, validate (0 errors; 269 warnings now), findings note, research log, decisions, search log, commit, push, PR comment, project-doc sync (read each doc before overwriting).

Standing rules: US spelling; direct, prose-forward replies; at real decision points give 2–3 options with trade-offs; date the edition read; "attested in X", never "invented by X"; translations are not evidence for the original; quote early modern texts freely and modern scholarship only in short phrases; log every search; every ordinal before 1622 on the page image; never pass a bot check; never commit the 2022 manuscript. Commit messages end with the attribution lines in the session reminder.
