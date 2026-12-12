# Startup prompt: Strand E, Session 2 (the canon), with the Session 1 loose ends

Supersedes `notes/startup-prompt-2026-12-05-strand-e-session-1.md`.

Repository `johngiebfried/who-numbered-the-crusades-`, branch `strand-e-eighteenth-century`, draft PR #9 against `data-model-v2`. Read first: `notes/strand-e-protocol.md` (frozen, with amendments), `notes/findings/2026-12-05-strand-e-session-1.md`, `docs/DECISIONS.md` (5 December entries), the Next list in `docs/RESEARCH_LOG.md`.

## Where things stand

- Session 1 is done, and so is the blind sweep for 1600–1750 (163 queries, five languages; `data/strand_e/sweep_hits.csv`). The oldest numbered series is Miraeus's ten (*Fasti Belgici et Burgundici*, Brussels 1622, pp. 412–416, all pages viewed). Besold (1636) copies and cites it. Fuller's table (1639) comes next. The stated total of eight first appears in 1694 (Corneille; the English Moréri). The modern fourth is attested in 1716 (Fleury's discourse) and 1746 (Hénault).
- All rows are written by `scripts/add_strand_e_2026_12_05.py`, which can be rerun. After any change, run `scripts/derive_from_claims.py` and `scripts/validate.py`; the check must show 0 errors.
- Browser helpers are in `scripts/browser/strand_e.js`: `fx`, `iaMeta`, `iaText`, `fts`, `inside`, `E.sweep`, `E.items`. Load them in an archive.org tab. For page images use IIIF `https://iiif.archive.org/iiif/{id}${leaf}/full/,1000/0/default.jpg`. The leaf is the `page` value that `inside()` returns. Where the in-book index is incomplete, find the leaf by text offset.

## Loose ends first (short)

1. Besold 1636 and Miraeus 1638 on the page. Then the 1609 *Origines equestrium* on the page, to confirm that it has no crusade chapter.
2. Fuller's list of authors: does he name Miraeus or Besold? (His text layer does not.)
3. Second coding of the origin rows: Miraeus 1622, Fuller, Moréri 1689, the English Moréri 1694, Corneille 1694. Have a fresh agent re-read the pages blind against the coded claims.

## Session 2: the canon (`e_canon`, tier 1 in full)

Read Gibbon's reading list first, then the rest of the frame (protocol section 8). For every work:

- Code `register` and `audience` from the title page and preface **before** reading the crusade pages.
- Every locus goes in `claim_loci.csv`, checked on the page image for every claim in this frame.
- Record an `unnumbered` claim for every post-Third expedition narrated, with its `naming_mode`.
- Every source named in the crusade chapters goes into `citations.csv`.

Standing rules:

- Date the edition read, never the work.
- Rows from translations say so.
- Write "attested in X", never "invented by X".
- Log every search, negatives included.
- Do not try to pass bot checks (Gallica, HathiTrust, Google search); log those sites as not reached.
- Use US spelling.

## Before Session 3

Catalog correction: VD17, VD18, ESTC and CCFr, by hand if they block scripted queries.

Usage counts by decade, 1650–1800, from the sweep hits and the derivatives in `sweep_hits.csv`.
