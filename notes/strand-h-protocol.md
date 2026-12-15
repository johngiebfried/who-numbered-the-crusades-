# Strand H protocol: German diffusion and the Frederick-fifth seven, 1780–1914

Drafted 12 December 2026 with session 1. Strand G's protocol (`notes/strand-g-protocol.md`, on its own branch) and Strand E/F's apply where this one is silent. Coding is under data model v2 with the referents layer (`docs/CODEBOOK.md`). Changes go in the amendments list, dated.

## 1. Questions

1. Which counts did German reference works, school books and church histories use, edition by edition, from Hübner's heirs to 1914?
2. The Frederick-fifth seven (C 4, F 5, L1 6, L2 7): where does it first appear in German print, and how long does it last?
3. When did the modern eight (C 4, D 5, F 6, L1 7, L2 8) reach German print, and by translation from French or independently?
4. How do the German schemes relate to Moréri's eight, Koch's seven and Desmichels's eight?

## 2. Hypotheses and what sinks them

- **H1. Two German counts, by genre.** Reference works carry the D-fourth count (`german_six`: D 4, F 5, L1 6, 1202–04 not counted); school books carry the Frederick-fifth seven. Sinks it: a reference work before 1880 with C 4 and F 5, or a school book with D 4.
- **H2. The modern eight came in by translation.** Sinks it: a German original with the full eight before the first translation that carries it.
- **H3. Catholic first.** Catholic books adopt the modern slots first. Sinks it: a Protestant or lay adopter before the first Catholic one, or Catholic Frederick-fifth books in the same years (a rate cannot be computed at the N reached).
- **Threat list.** A German modern eight before 21 December 1822, or a statement that the eight was usual before then. Flag under its own heading and tell the coordinator.

## 3. Frames

`data/strand_h/frame.csv`. Census frames: `h_ref` (encyclopedias: Brockhaus, Pierer, Meyer, Herder, Ersch–Gruber, Rotteck–Welcker, Wetzer–Welte, small lexica), `h_school` (Grundrisse, Leitfäden, Lehrbücher, Tabellen, exam books), `h_church` (church histories), `h_scholar` (Wilken, Raumer, Kugler, Röhricht), `h_transl` (German translations and adaptations of French books), `strand_h_sweep` (rows found only through the ordinal sweep).

## 4. Sources and access

archive.org full-text search and in-book search (BSB/MDZ scans and Google scans), zeno.org, MDZ, Wikisource, Google Books. The workspace cannot reach these hosts. Session 1 read them through a web-fetch tool that returns a summary of the page, so quotes are short and come back through a model: treat them as OCR transcriptions to be checked on the image before print. Snippet-only rows are `verification_level=snippet` and never enter rates.

## 5. Coding

- `research_pass=strand_h`; work ids `sh-<year>-<slug>`; claim ids from `c02001` and reason ids from `r101` (to keep clear of the open Strand G pull request).
- Editions of one reference work are separate rows; stemma rows link them (`inferred` from shared sentences).
- Translations and adaptations are German rows (`genre` "History (translation)" or the book's own genre), with the original named in `stemma.parent_text` and a `[W:translation_of=...]` tag.
- Statements of custom ("gewöhnlich", "herkömmliche Zählung", "sogenannt") get `[Q:...]` tags on the claim and a row in `data/reasons/reasons.csv`.
- No adoption rates without a defined frame read in full. The ordinal sweep finds books that number; it cannot give the share of books that do.

## Amendments

**15 December 2026 (session 2; the author deferred the open calls to Claude).**
1. Brockhaus 1866 (D 4, F 5, L1 6, L2 7) stays `other` with `[R:family=german_six+L2 7]`. One row does not justify a new family; revisit if Brockhaus 12th–14th editions keep the Tunis seventh.
2. Koch: moot. Koch's seven is in the corpus from the French 1771 edition (`sb-1771-koch-tableau`) and 1807 (`sc-1807-koch-tableau-t1`). The German 1807 translation is coded as a translation row and adds nothing on Koch versus Schöll. Session-1 findings §4 ("sharpens the Koch–Schöll result") and decision 2 are withdrawn.
3. Translations stay German rows with a translation tag and a stemma line to the original (as in Strands I and J).
4. Merge order: done (PR 12, then PR 13, 12 December).
5. Session-2 ids: claims from `c06001`; no new reasons. Rows from 1910 onward stay in Strand J; Strand H keeps 1780–1914.
