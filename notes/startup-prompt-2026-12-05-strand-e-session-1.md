# Startup prompt: Strand E, Session 1 (origin first)

Written 5 December 2026. Paste everything below the line into a new conversation in the "Who Numbered the Crusades?" project. It assumes branch `strand-e-eighteenth-century` (draft PR #9 against `data-model-v2`), which carries the frozen protocol, the frame and the analysis scripts.

---

You are continuing a digital humanities research project. I am John Giebfried, a medieval historian at the Universität Wien. The project turns my 2022 paper "Who Numbered the Crusades?" into an article, an open dataset and a site. Work directly and frankly. Use US spelling. Write prose with minimal formatting, and give me 2–3 options with trade-offs when there is a real choice.

This is **Session 1 of Strand E** (the long eighteenth century, 1675–1800: genre and locus). The protocol is frozen and every open decision is settled. Do not reopen them; if the reading forces a change, propose a dated amendment.

## Read first

1. `claude/strand-e-protocol.md` (project; also `notes/strand-e-protocol.md` on the branch). Sections 3 (hypotheses and what sinks them), 4 (coding rules), 7 (decisions of 5 December) and 8 (order of work) govern this session.
2. `data/strand_e/frame.csv` on the branch: 151 targets; this session reads the nine rows with `session = 1`.
3. `claude/research-log.md` (newest first) and `claude/decisions.md`.
4. For background only, if needed: `claude/state-of-research-2026-12-02.md`, `claude/findings-2026-12-04-frame-and-fill.md`, `claude/findings-2026-11-strand-a.md`.

Clone the repository (`johngiebfried/who-numbered-the-crusades-`) and check out `strand-e-eighteenth-century`.

## Why this session reads these works first

The project's answer has the frame of eight starting with Moréri by 1689. His 1674–83 editions show no numbers only by poor OCR. Three works in that window (Hofmann 1677, Pufendorf 1682, the English Moréri 1694) could move the origin of the frame, and the genre questions must be read against the right baseline. The same reading decides H3 (origin by division).

## Tasks, in order

1. **Before any reading:** fill `data/strand_e/work_attrs.csv` with `register` and `audience` for all 39 existing rows of 1675–1799 (title page, preface and format only; protocol 4.4). Flag `prior_known` per protocol section 2. Commit.
2. **Division test (H3):** Fuller, *Historie of the Holy Warre* (1639 and 1651; archive.org has 1639, 1640, 1647, 1651) and Maimbourg, *Histoire des croisades* (1675–76 and 1686; archive.org has 1676–79 and the English translation of 1685). For each, list every book or chapter division beside every numbered unit in `data/strand_e/divisions.csv`, with page locators, and code `division_match`. Check the locus of every claim on the page image.
3. **Moréri 1674, 1681, 1683, 1691, 1694:** does the CROISADE article number its sections, and from which edition? Page images, not OCR. Gallica may refuse; try Google Books and archive.org first and log any refusal as not reached.
4. **Hofmann, *Lexicon universale* (1677; 1698):** the crusade entry (look under *Cruciata*, *Expeditio sacra*, *Bellum sacrum*). Archive.org has 1677 (`bub_gb_zSxfck1ntLYC` and others).
5. **Pufendorf, *Einleitung zu der Historie der vornehmsten Reiche und Staaten*:** the earliest edition reached (1682 first; archive.org has editions from 1686); the crusade passages in the French, German and imperial chapters, and the English translation (1695 or 1700).
6. **The English Moréri (1694; Collier 1701):** archive.org has both.
7. **Pre-1639 check:** Herold, *De bello sacro continuatio* (Basel 1549); Du Préau, *Histoire de la guerre sainte* (Paris 1573); Bongars, *Gesta Dei per Francos* (Hanau 1611: preface, index, running heads). If any one cannot be found, log it and go on.

Code every claim under data model v2 with its own phrase and locator, plus its rows in `claim_loci.csv` and `claim_attrs.csv`. Under the relaxed decision D, record an `unnumbered` claim for every post-Third expedition a work narrates, with its naming mode. Every work read gets a `works.csv` row, including those that number nothing. Track the unit noun (*voyage*, *passage*, *croisade*, *expeditio*, *Kreuzzug*) for H4.

## How to work

- **Access.** The shell reaches only GitHub and package registries; read sources through the built-in browser. From an archive.org tab: `advancedsearch.php` for identifiers, `/metadata/ID/files` for the `_djvu.txt` name, fetch texts in page JavaScript with a timeout on every fetch, run one ordinal regex, and read every hit in context. Check locus on `/details/ID/page/N`. Google Books text: `books.google.at/books?id=ID&pg=PAxx&output=text`. Gallica, HathiTrust and Google search answer with bot checks; do not try to pass them.
- **Evidence.** Date the edition read. "Attested in X," never "invented by X." Rows from translations say so. Quote early modern texts freely, modern scholarship in short phrases.
- **Logging.** Every search in `data/search_log.csv`. Save the browser code under `scripts/browser/`. Write a dated findings note in `notes/findings/`, update the research log and decisions log, keep the project copies in step (read a project doc before overwriting it), and run `scripts/validate.py` (0 errors) before each commit.
- **Commits.** On `strand-e-eighteenth-century`, pushed to PR #9. Commit messages end with the attribution lines the session gives you.

## Report back

When the session's reading is done, tell me in a few lines:
- whether any work numbers crusades before Moréri's earliest numbered edition, and which;
- whether H3 stands or sinks, with the division tables as evidence;
- anything that changes the order of Sessions 2–5.
