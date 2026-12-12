# Data model v2: design note

> Since 12 December 2026 `expedition_id` is `referent_id` and bundles are single claims on author-defined referents (schema option 2). See `docs/CODEBOOK.md` and `docs/DECISIONS.md`.

Status: **built, 2 December 2026** (proposal of 30 November; decisions A–E taken as recommended, by the author's leave). Section 8 records where the build departs from the proposal. Findings of the conversion: `notes/findings/2026-12-data-model-v2.md`.

## 1. What is wrong with v1

`works.csv` does two jobs. It is the bibliography (one row per edition read), and through the eight slot columns (`H6 C D F B L1 L2 E`) it is also the record of what each book numbers. `numberings.csv` is derived from those slots. The audit of 30 November found four problems that follow from this.

1. **Evidence belongs to the book, not the claim.** `quote`, `pages`, `url` and `verification_level` describe the row. A book that numbers six expeditions has one quote, which usually supports one of the six. Of the 279 rows with any slot, 209 have a quote and 71 have pages. Nobody can tell from the data which numbers the quote supports and which were read elsewhere in the book.
2. **A book can carry only one count.** Chepmell (1857) prints Gibbon's seven with the nine-count in parentheses ("The Seventh (or Ninth) Crusade"). The slots hold the seven; the nine lives in `notes`. Cantù (1842) has `D = 5;6`, the only multi-valued cell, which is the same problem in a different form. Any book that reports another author's count alongside its own (Mosheim in Reid, r40) has the same issue.
3. **Only eight of the thirteen expeditions have a slot.** `expeditions.csv` has thirteen ids. The First, Second and Third, the Children's Crusade and Las Navas have no column, so claims about them (Orderic's "third expedition", the Children's Crusade counted as a crusade) sit in 22 rows of `numberings_unparsed.csv` as prose.
4. **The same fact is coded twice.** The Strand D2 attributes `fourth_identity`, `fifth_identity`, `edward_status` and `ninth_referent` restate what the slots say. They disagree in two rows: Chepmell (because of problem 2) and Myers's *General History* (1889), where D2 has the fifth as Damietta and the slots have no fifth. Myers needs a reread. Country is also coded twice (`works.country` as GB/US, `attributes.country_pub` as England/Scotland), and `access` and `how_verified` are identical in 157 rows.

Citations and the stemma have a separate problem. 61 of the 87 `citations.cited` values are names ("Gibbon", "Michaud", "Mills") rather than ids, and 18 `stemma_parent` values are prose ("Moréri family", "Voltaire (cited)"). The citation graph is mostly unlinked.

## 2. The new core: claims

A new table, `data/claims.csv`, becomes the record. One row is one assertion a book makes about the numbering.

| column | meaning |
|---|---|
| `claim_id` | stable id, `c00001` … |
| `work_id` | the book (FK to `works`) |
| `count` | which count inside the book: `main` by default; `alt` for a parallel or parenthetical count (Chepmell's nine); `reported` for a count the author attributes to someone else (Mosheim's "all authorities") |
| `expedition_id` | one of the 13 ids in `expeditions.csv`; blank only for `total` claims and for referents outside the list (then `referent_text` says what) |
| `claim_type` | `ordinal` (this expedition is the Nth), `unnumbered` (named, but given no number), `total` (the book says there were N crusades) |
| `ordinal` | integer, for `ordinal` and `total` claims |
| `shared_with` | another expedition id when one number covers two (Gilman's Henry VI and 1202 under one fourth) |
| `referent_text` | free text when the referent is not one of the 13 |
| `phrase` | the wording as printed, short ("The Seventh (or Ninth) Crusade"); post-1930 works get a few words only |
| `locator` | page, section or contents line |
| `evidence_scope` | `claim` if the phrase and locator support this row; `work` if the row inherited the book-level evidence at conversion |
| `verification_level` | as now: `full_text`, `snippet`, `contents`, `paper_table`, `secondary`, `unverified` |
| `checked_on`, `coder`, `notes` | |

What changes. Each number carries its own evidence, and the conversion marks every inherited piece of evidence as `evidence_scope = work`, so the gap is counted rather than hidden. Chepmell becomes two rows per expedition, `main` and `alt`, and Cantù becomes two rows for Damietta. All thirteen expeditions can be claimed, so most of the 22 unparsed rows become proper claims. `stated_count` and `stated_phrase` become `total` claims. Edward named but unnumbered, which D2 coded as `named_unnumbered`, becomes an `unnumbered` claim, so "absent" and "present without a number" are finally distinct in the record.

What is derived from claims, with CI checking that the files match:

- the eight slot columns in `works.csv` (from the `main` count only, so every existing query and the D2 analyses keep working);
- `numberings.csv`, kept for now as a compatibility view, retired once nothing reads it;
- `enumerates` and `highest_ordinal` (77 blanks and 3 warnings now; computed instead of hand-filled);
- the four D2 numbering attributes (`fourth_identity`, `fifth_identity`, `edward_status`, `ninth_referent`), which leave `attributes.csv` and become a derived table.

`scheme_family` stays hand-coded on `works`. It is a judgment about the whole count, not a claim the book makes.

## 3. People, citations and the stemma

**`data/agents.csv`.** One row per person or corporate author: `agent_id`, `name`, `display`, `wikidata`, `viaf`, `notes`. The ids are slugs (`gibbon-edward`). Authority ids get filled where they exist, which is most of the canonical authors. The table starts from the 265 distinct `author` strings, collapsed by hand where one person is spelled several ways.

**`data/work_agents.csv`.** `work_id`, `agent_id`, `role` (author, editor, translator, reviser), `order`. This replaces parsing `author` strings. Translators and continuators, such as Robson for Michaud, Reid for Mosheim and the editors of the Student's Gibbon, become queryable.

**`citations.csv`, revised.** `citing_work_id`, then exactly one of `cited_work_id` or `cited_agent_id`, then `relation` from a short controlled list (`cites`, `quotes`, `bibliography`, `reading_list`, `copies`, `names`, `same_author`, `same_series`), then `evidence` and `confidence`. "Gibbon" stops being a string and becomes either the 1788 row or `gibbon-edward`. Today's relation values (12 spellings for about 8 ideas) are mapped once.

**`data/stemma.csv`.** `child_work_id`, then one of `parent_work_id`, `parent_agent_id` or `parent_text`, then `basis` (what shows the dependence: copied wording, shared errors, stated source) and `confidence`. "unknown" and "root (earliest witness read)" become the absence of a row or a flag, not a parent. A book with two parents (Chambers' frame plus a Hume-style narrative) gets two rows, which the single column cannot do now.

Together with `claims`, these four tables are a property graph without further work. Works and agents are nodes; claims, citations, stemma links and authorship are edges. That is the export for option 8 (Neo4j) when you want it.

## 4. Smaller cleanups folded in

- **Country.** One field, `pub_country`, at the finer level (England, Scotland, Ireland, US, Canada, France …), on `works`. The ISO code is derived. `attributes.country_pub` and `works.country` are retired.
- **Access.** `how_verified` and `access` merge into `access`.
- **Status fields.** `title_page_checked` gets a controlled list (`yes`, `yes_ocr`, `no`, `metadata_only`) plus a note column for the explanations now packed into the value. The frame `status` values get the same treatment.
- **Relabels.** `research_pass` and `source_tables` stay as they are; they are provenance and harmless.

## 5. How the conversion runs

1. `scripts/migrate_v2.py`, run once and committed, reads v1 and writes v2. It is deterministic and logs every row it could not convert to `data/archive/2026-12-migration/unconverted.csv`.
2. Claims come from the slot columns (`count = main`), from Cantù's split cell, from the 22 unparsed rows where the prose maps cleanly to an expedition, and from `stated_count`. Chepmell's `alt` count and similar parallel counts come from the notes and quotes by hand. I expect fewer than ten books.
3. The v1 files go to `data/archive/2026-12-pre-v2/`. The `d2_block` scripts and the other writers that edit slot columns get a banner: they are history and do not rerun against v2.
4. `make_datapackage.py`, `validate.py`, `derive_numberings.py` (renamed `derive_from_claims.py`), `d2_analyses.py`, `QUERIES.md` and the codebook are updated in the same branch. CI must be green, and every D2 analysis table must come out byte-identical to v1 except where a known v1 error is fixed. Each such difference is listed.
5. Agents, citations and the stemma follow in a second commit, because they need hand matching. I propose the matches in a review CSV for you to check before they are written.

Cost: claims and the derivations take about one session. Agents, citations and the stemma take about another, most of it matching names by hand.

## 6. Decisions for you

**A. Parallel counts.** (1) `count = main / alt / reported` as above. (2) A separate `counts` table that names and describes each count in a book (for example, "Gibbon's seven" and "the nine in parentheses") and that claims point to. Option 2 is cleaner if parallel counts turn out to matter to the argument, which Chepmell and Mosheim suggest they might. Option 1 is enough if they stay a handful. *Recommendation: 1 now; it converts to 2 losslessly if needed.*

**B. D2 numbering attributes.** (1) Derive them from claims and drop the hand-coded columns, as above. (2) Keep them hand-coded and add a CI check that they agree with the claims. Option 2 keeps your coding as an independent check, at the cost of maintaining the same fact twice. *Recommendation: 1; the two contradictions above are the cost of option 2.*

**C. `works.csv` vs the remaining D2 attributes** (the decision pending since 28 November). After B, what is left in `attributes.csv` is Gibbon citation, sources named, author origin and `numbers_follow`, which apply only to the D2 rows. (1) Keep it as its own 1:1 table. (2) Fold those columns into `works.csv`. *Recommendation: 1; they are blank for half the corpus.*

**D. Granularity of unnumbered claims.** (1) Record `unnumbered` claims only where a book names an expedition in a numbered sequence without numbering it, the case that matters for Edward and the Barons' Crusade. (2) Record every expedition a book mentions. Option 2 is complete but triples the table and the reading time. *Recommendation: 1.*

**E. Authority ids.** (1) Wikidata QIDs only. (2) Wikidata plus VIAF. (3) Neither for now. *Recommendation: 1; Wikidata links to VIAF anyway.*

## 7. Open items found during the audit

- Myers, *General History* (1889): D2 says the fifth is Damietta; the slots have no fifth. Reread the 1906 or 1921 printing.
- Chepmell (1857): the parenthetical nine-count is not in the slots. Fixed by the conversion under decision A.

## 8. As built (2 December 2026)

Where the build differs from sections 2–6, and why.

- **`highest_ordinal` stays hand-coded.** It records the highest number a book uses for any expedition, the First to Third included, which the slots never held; for 24 rows it was the only numbering information. Where it is 1, 2 or 3 and the row had no slots, the conversion made a claim on E1, E2 or E3. `validate.py` warns when it is below the highest claim.
- **Two claim types and a count were added.** `unread` (an entry for this ordinal exists but was not read; Nuttall 1923's fifth and sixth) keeps "not read" distinct from "none". `count = aside` holds an ordinal used once, outside the book's count (Howells 1896), so a slip cannot overwrite a count. `alt2` was needed once (Adams 1883 has two alternatives of different origin).
- **`label = last`** carries "huitième et dernière", "the Ninth and last", and Edward's unnumbered "last crusade".
- **`stated_phrase` became claim evidence.** In 37 rows it was the phrase marking the top of the count; it is now the `phrase` of that claim. Only true totals became `total` claims; "8 (sections)" was a reading of the headings and survives as a note on the highest claim.
- **`enumerates` stays hand-coded**, checked against the claims, because "no" (read, numbers nothing) cannot be derived from an absence of claims.
- **`read_scope`** (D2 attributes) marks the ten books read only for the ninth, whose fourth and fifth are therefore blank rather than "none".
- **No VIAF column** (decision E1). 196 of 271 agents have a Wikidata QID; evidence in `data/archive/2026-12-pre-v2/wikidata_matches.csv`.
- **`coder` is blank for every v1 claim**: v1 did not record it. Claims made by hand in the conversion from v1 notes carry the v1 date; the Myers claims carry `Claude` and 2 December 2026.
- **Stemma negative findings are rows**, with only `parent_text` ("unknown", "independent of Bouillet's text"), so that "looked and found none" is kept apart from "not looked".
- **Citations keep the v1 wording** in `relation_note` beside the controlled `relation`.
- **The conversion ran before PRs #2–#7 were merged**, on top of the stack, at the author's instruction to start.
