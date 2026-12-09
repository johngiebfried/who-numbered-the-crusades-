# Startup prompt: Strand F, Session 1 close-out and Session 2 (9 December 2026 handoff)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're continuing Strand F. Sessions 0 and 1 are on branch `strand-f-early-print-s0` (PR #10, stacked on #9). Work on that branch.

## Read first

1. `notes/findings/2026-12-09-strand-f-session-1b.md`, then `notes/findings/2026-12-08-strand-f-session-0-1.md`. In short: Lemaire's three *passaiges vniuersels* are in print by 1512 (Paris); the pope-keyed four with 1101 second by 1561 (*L'estat de l'Église*, which MDZ attributes to Jean de Hainault); Pasquier's six French voyages, with 1202–04 fourth, by 1596; Gretser has 1101 "altera" in 1605 and says "Numerent alij arbitratu suo"; Miraeus's 1609 *Origines* has no crusade chapter. The papal annals (Platina, Ciaconius, Baronius XI–XII, a Bzovius tome) number nothing.
2. `notes/strand-f-protocol.md` with Amendment 1; `notes/schema-oddities.md`.
3. `scripts/add_strand_f_2026_12_09.py` as the model for `scripts/add_strand_f_<date>.py` (rerunnable; dedupe key `(work_id, count, expedition_id, claim_type, ordinal, referent_text)`).
4. `scripts/browser/strand_f.js`, pasted into the tab (archive.org's CSP blocks eval). The `hits(id, q)` helper returns MDZ IIIF search-in-volume hits with canvas numbers; MDZ page images are `https://api.digitale-sammlungen.de/iiif/image/v2/<bsb id>_<5-digit canvas>/full/1000,/0/default.jpg`. For editions, call the MDZ search API from a digitale-sammlungen.de tab: `/api/search?query=Q&handler=simple-metadata&startPage=0&pageSize=N`.

## Do, in this order

1. **Session 1 close-out (short):**
   - Gretser, *De Cruce* t. III, book II ch. XII: put "Numerent alij arbitratu suo has sacrae militiae expeditiones" on the page image (archive.org `bub_gb_uioKe5JHEekC`, near text offset 0.483; the 1101 claim is at p. 33, leaf 252), and identify the "epitome Bellorum sacrorum" he cites.
   - The *Mer des histoires* (cited at the 1561 count): an edition before 1561 on the MDZ or archive.org, read for ordinals.
   - Panvinio's *Epitome pontificum* (1557); Bzovius t. XIII (1198–); Raynaldus, Spondanus, Génébrard, Stella if time allows (F2).
   - Sweep leads Bucelin 1664 and Coppenstein 1625 (both "altera expeditio"; after 1622, so code only if they number a series).
   - The *Estat de l'Église* before 1561 and its attribution: try MDZ and e-rara; if not reached, it stays on the author's list.
2. **Session 2 (protocol section 10): `f_turk` and `f_sources`,** tier 1 first, in frame order. Code each work under the current schema with `[Q:]`, `[R:]`, `[W:]` tags in the notes, with register, audience and confession coded from title and imprint before reading. Check every ordinal before 1622 on the page image.
3. **Close:** derive, validate (0 errors), findings note, research log, decisions, search log rows (negatives included), commit, push, update PR #10, sync the project docs (read each before overwriting).

Standing rules: US spelling; direct, prose-forward replies; date the edition read; write "attested in X", never "invented by X"; translations are not evidence for the original; quote early modern texts freely and modern scholarship only in short phrases; log every search; never pass a bot check; never commit the 2022 manuscript.
