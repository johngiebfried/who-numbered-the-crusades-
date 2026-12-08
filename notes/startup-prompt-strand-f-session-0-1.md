# Startup prompt: Strand F, Sessions 0 and 1 (before Miraeus, 1450–1675)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're starting Strand F: printed crusade numbering before Miraeus (1622), going back to the beginning of print, with a small medieval check. This conversation runs **Session 0 (the frame and the background sweep)** and then **Session 1 (the leads in hand)**, in the order the protocol gives. If usage runs short, stop at a clean point between the two and write a handoff note.

## Repo and branch

- The repo is `who-numbered-the-crusades-`. It is public, so never commit the 2022 manuscript.
- Pull requests #2–#9 form a stack that has not been merged into `main`. Branch `strand-f-early-print-s0` from `strand-e-eighteenth-century`, or from `main` if the stack has been merged since.
- The old `strand-f-early-print` branch is superseded; don't build on it.
- The record at start: 412 works, 1,507 claims, 48 reasons, 93 citations. `scripts/validate.py` shows 0 errors and 268 warnings.

## Read first, in this order

1. `notes/strand-f-protocol.md`, frozen. Its sections 1–11 are the method, and **Amendment 1 (8 December)** adds the start nodes, the rank-word lead, the rule on editions, the access notes, the schema sequencing and the branch. Follow the amendment where it differs from the body.
2. `notes/findings/2026-12-05-strand-e-close.md`, for what Strand E established and the author's list of blocked items.
3. `notes/findings/2026-12-05-strand-e-session-1.md`, the Miraeus and Besold sections only.
4. `notes/schema-oddities.md` (18 entries) and `notes/schema-rework-scope.md`, the sections "Where things stand" and option 2 only.
5. `notes/strand-e-protocol.md`, which applies wherever the Strand F protocol is silent.
6. The scripts: `scripts/add_strand_e_2026_12_05.py` as the model for the session script; `scripts/make_datapackage.py` for the vocabularies; and the browser helpers in `scripts/browser/`.

## Session 0: the frame (no claims coded)

1. **Directory.** Create `data/strand_f/` with `frame.csv` (same columns as Strand E's), `sweep_hits.csv`, `chains.csv` (section 6 of the protocol), and empty `claim_loci`, `claim_attrs`, `work_attrs` and `divisions`.
2. **Vocabulary.** In `make_datapackage.py`, add:
   - the frames `f_papal`, `f_turk`, `f_sources`, `f_orders`, `f_calendar`, `f_chronicle` and `f_medieval`;
   - `strand_f_citation` and `strand_f_sweep`;
   - the research pass `strand_f`;
   - the registers `papal_history`, `propaganda`, `calendar` and `source_edition`;
   - the naming mode `passagium`;
   - the claim type `relative`.

   Validate before going on.
3. **Seeds.** Enter every seed in section 4, and every start node in section 6 plus Amendment 1 (Hübner 1697, Schoonebeek 1697), into `frame.csv`. Add a `ranks` column (yes/no/unknown) for the rank-word lead.
4. **Catalog queries,** in the order of section 4: ISTC and GW, USTC, VD16 and VD17 (try the MDZ first, since much of VD16 and VD17 is there), EDIT16, ESTC, CCFr and the BnF. Log every query with its hit count in `data/search_log.csv`, negatives included. Any catalog behind a bot check is logged as not reached and goes on the author's list, with the exact query to run by hand. Don't pass bot checks.
5. **Tiers.** Tier 1: every seed, plus every hit whose title or contents promise a list of crusades or a holy-war chapter. Tier 2: a seeded sample of 10 per frame (`random.Random(20261206)`). Tier 3: the rest, listed and unread.
6. **The medieval frame** (`f_medieval`): about 15 texts from c. 1290–1450, chosen now, with the edition each will be read in.
7. **The background sweep** (section 8 of the protocol, with Amendment 1's rank-word family). Start it while the frame is built, on the keyed corpora first: EEBO-TCP or EarlyPrint, CAMENA or Corpus Corporum, and the DTA. Then run the MDZ and archive.org full text as the OCR control. Use no list of expected authors, and triage the hits into `sweep_hits.csv`.
8. **Commit, then show the author:**
   - the frame counts by frame and tier;
   - the list of blocked catalogs;
   - the first sweep hits, untriaged.

## Session 1: the leads in hand

Code claims through a rerunnable session script, `scripts/add_strand_f_<date>.py`, following the Strand E pattern.

1. **Close Miraeus's chain.** Follow it to Gretser's *De Cruce* (1598–1605), Divaeus, Robert of Mons (Robert de Torigni) and the "Ioannes Scholasticus Santensis" he names. Put the 1609 first edition of the *Origines* on the page image to confirm that it has no crusade chapter. Write each edge into `chains.csv` with its `hop` and `to_numbers`.
2. **The papal histories.** Read Platina (the 1479 first edition and one later continued edition), Panvinio's continuations, Ciaconius (1601), Baronius's *Annales* to 1198 and Bzovius (1616–). Test F2 directly: is any count keyed to pontificates before Miraeus?
3. **The new start nodes.** For Hübner 1697 and Schoonebeek 1697, record the sources each names near the crusade passage, and follow them by the section 6 rules. Hübner's "Haupt-Expeditiones" may have a Latin or Dutch source.
4. **The page-image rule.** Every ordinal claim dated before 1622 is checked on the page image (protocol section 5). OCR can find a claim but cannot confirm one. Use the IIIF and offset methods in Amendment 1.
5. **Schema.** If the qualifier and referent rework is not yet on the branch, code under the current schema. Write qualifiers, author-defined groupings and edition links into the notes in the fixed tags of Amendment 1 (`[Q:...]`, `[R:...]`, `[W:...]`), and add each new kind of problem to `notes/schema-oddities.md`.
6. **Close the session.** Run `derive_from_claims.py` and then `validate.py`, which must show 0 errors. Write a findings note, `notes/findings/<date>-strand-f-session-0-1.md`, that states what each source says, not only what was searched. Update `docs/RESEARCH_LOG.md` and `docs/DECISIONS.md`, commit, push, and open a PR stacked on #9. Sync the project docs, and read each project doc before overwriting it.

## Standing rules

- **Writing.** US spelling; direct, prose-forward responses. At real decision points, give 2–3 options with trade-offs. Don't stop to ask on a step the protocol already settles.
- **Evidence.**
  - Date the edition read.
  - Write "attested in X", never "invented by X".
  - Flag translations as translations; they are not evidence for the original.
  - Quote early modern texts freely; quote modern scholarship only in short phrases.
  - Log every search, negatives included.
- **Git.** Commit messages end with the Co-Authored-By and Claude-Session lines. PR bodies end with the Claude Code line and the session URL.
- **Usage.** Long browser jobs go through `bg()`. Prefer text and search APIs to screenshots, and take screenshots only to confirm a claim on the page.
