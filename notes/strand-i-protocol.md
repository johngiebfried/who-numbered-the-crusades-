# Strand I protocol: Italian diffusion, 1800–1914

Drafted 12 December 2026 with session 1. Strands G and H (`notes/strand-g-protocol.md`, `notes/strand-h-protocol.md`) apply where this one is silent. Coding is under data model v2 with the referents layer (`docs/CODEBOOK.md`). Changes go in the amendments list, dated.

## 1. Questions

1. When and why did Cesare Cantù's *Storia universale* change its count between editions?
2. Which counts did Italian school manuals, encyclopedias and church histories use from 1800 to 1914?
3. Which schemes came into Italian through translations of French and German works?
4. How does Italian usage relate to Desmichels's eight, the Brockhaus D-fourth count and the Frederick-fifth seven?

## 2. Hypotheses and what sinks them

- **I1. Cantù brought the modern eight into Italian general history.** Sinks it: an Italian general history with the full eight before Cantù's switch.
- **I2. The modern eight came in by translation from French.** Sinks it: an Italian original with the full eight before the first translation that has it.
- **I3. The Frederick-fifth seven has an Italian line independent of German school books.** Sinks it: every Italian witness traces to a German source.
- **Threat list.** An Italian complete modern eight before 21 December 1822, or a statement that the eight was usual before then. Flag under its own heading and tell the coordinator.

## 3. Frames

`data/strand_i/frame.csv`. Census frames: `i_ref` (encyclopedias and dictionaries: Pomba, Moroni, Teatro universale), `i_school` (catechisms, manuals, chronological tables, programmes), `i_church` (church histories), `i_scholar` (Cantù and general histories), `i_transl` (Italian translations of French, German and English books), `strand_i_sweep` (rows found only through the ordinal sweep).

## 4. Sources and access

archive.org advanced search, full-text search and in-book search (`fulltext/inside.php`), read in the Claude desktop app's built-in browser on John's computer, plus page images at `archive.org/download/<id>/page/n<leaf>_w900.jpg`. After that computer went offline, the same in-book search was read through a web-fetch tool that returns a model's summary of the page. The workspace itself cannot reach archive.org; the Google Books API returns 429. Snippet-only rows are `verification_level=snippet` and never enter rates.

## 5. Coding

- `research_pass=strand_i`; work ids `si-<year>-<slug>`; claim ids from `c03001`; reason ids from `r201`.
- Editions of one work are separate rows; stemma rows link them.
- Translations are Italian rows with the original named in `stemma.parent_text` (as in Strand H).
- Author-defined bundles (D+F, D+F+B, L1+L2) are R-code referents with `comprises` links; Innocent III's projected crusade of 1213–16 is an `event` referent.
- No adoption rates without a defined frame read in full.

## Amendments

- 13 Dec 2026 (session 2): frames `IS03` (official programmes), `IS04` (school manuals 1870–1914) and `IR06` (Boccardo, Ceccaroni) added. Page images through archive.org IIIF (`iiif.archive.org/iiif/<id>$<leaf>/<region>/<size>/0/default.jpg`; note the jp2 index can differ by one from the BookReader `n` leaf) and MDZ IIIF. Totals sweeps ("otto/sette crociate") added to find programmes. archive.org item dates for serials give the series start; check the volume.
