# Strand J protocol: numbering 1910–1960 (EN, FR, DE, IT, plus cheap extras)

Drafted 14 December 2026 with session 1. Strands G, H and I (`notes/strand-g-protocol.md`, `notes/strand-h-protocol.md`, `notes/strand-i-protocol.md`) apply where this one is silent. Coding is under data model v2 with the referents layer (`docs/CODEBOOK.md`). Changes go in the amendments list, dated.

## 1. Questions

1. After 1914, how did the modern eight (C 4, D 5, F 6, L1 7, L2 8) fare against the Frederick-fifth seven, the Brockhaus D-fourth count and Moréri's eight?
2. Which standard reference works, school texts and syntheses carried which count, 1905–1965?
3. Who first treats the modern eight as a settled convention, and who calls it a convention to be rejected?

## 2. Hypotheses and what sinks them

- **J1. France settled on the modern eight before 1914 and called it a convention.** Sinks it: a French reference work or school text of 1910–60 with a different count as its main count.
- **J2. German general reference stayed with the Frederick-fifth seven to 1960; German scholars used D 5.** Sinks it: a German encyclopedia of the period with the full modern eight as its main count.
- **J3. English reference settled on the modern eight through Britannica; school and church books kept other counts.** Sinks it: Britannica 11th/14th changing count, or a majority of school texts on one count.
- **J4. Italian usage stayed mixed.** Sinks it: Treccani and the school texts agree on one count.
- **Threat list.** Anything pre-1823 that bears on Desmichels. None expected in this period; flag under its own heading if met.

## 3. Frames

`data/strand_j/frame.csv`. `j_ref` (encyclopedias), `j_school` (school texts and programmes), `j_church` (church histories), `j_scholar` (syntheses), `j_transl` (translations), `strand_j_sweep` (rows found only through the ordinal sweep). All frames are partial in session 1: no rates.

## 4. Sources and access

archive.org, read in the Claude desktop app's built-in browser with John's account signed in. Full-text search (`/services/search/beta/page_production/?service_backend=fts`) across 1905–1965 for ordinals and totals in each language, then the same search filtered to one identifier (`filter_map={"identifier":{"<id>":"inc"}}`) to read a lending copy by snippets. In-book search and djvu text fail for lending copies, so lending rows are `verification_level=snippet`; open copies (DLI, uoft, dbc.wroc.pl) are read in text and coded `full_text`. Enciclopedia Italiana read at treccani.it.

## 5. Coding

- `research_pass=strand_j`; work ids `sj-<year>-<slug>`; claim ids from `c04001`; reason ids from `r301`; new referents from `R0122`.
- Encyclopedia printings are separate rows when the printing date matters (EB14 1938, 1950).
- A work that prints two counts side by side (Meyers 1939) gets the main count as `count=main` and the second as `count=alt`.
- Author-defined bundles are R-code referents (Treccani's D+F fifth = R0122).
- Statements of custom ("il est d'usage", "man zählt üblicherweise", "conventional number") are reasons of kind `statement_of_custom`; outright rejections are `rejection`.

## Amendments

### 14 December 2026, session 2 (1960–2001)

- Scope extended to 2001 at John's request ("up to 9/11"). Same frames (`JR02`, `JK02`, `JS02` added), same id series; Spanish rows allowed as cheap extras.
- New family `nine_E9` (modern eight + Edward 1271–72 ninth). Per-work bundle referents R0123–R0124 and event referent R0125.
- After the browser went offline, item reads use WebFetch to archive.org fts filtered to one identifier with short queries. Rows read that way are `snippet`, and the notes say when the coding rests on a summarized result.
- "1 + 7" phrasings ("sept croisades suivantes") are not coded as totals.
- Metaphorical ninth/tenth crusades (Napoleon, Gulf War) are not coded.
- Second pass (same day): German lexica, school books and the remaining reference works, script `add_strand_j_session2b_2026_12_14.py`, frames JR03 and JS03. Rows are added only where an ordinal was found; textbooks that number only the first four are noted in the frame, not coded.
