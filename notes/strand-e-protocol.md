# Strand E protocol: genre and locus, 1675–1800

Drafted 4 December 2026; frozen 5 December 2026 with the author's approval. Changes from now on go in the amendments list at the end, dated. Startup prompt: `claude/startup-prompt-2026-12-04-eighteenth-century.md` (project). Frame: `data/strand_e/frame.csv`.

## 1. Question

In 1675–1800, which kinds of books carried crusade ordinals, where inside those books did the ordinals sit, and did the high-register histories share them? The working thesis (Frame and Fill, Finding 7, sharpened by the Michaud survey): numbers are a reference convention, addresses for lookup; histories that argue treat units as definitions and number idiosyncratically or not at all.

## 2. What was known before freezing

These results were in hand before the hypotheses were written, so they cannot count as blind confirmations. They are coded like everything else but flagged `prior_known` in the work attributes, and every analysis is reported with and without them.

- Velly 1755: "Cinquième Croisade. 1244" in the margin (H2).
- Rondet's index to Fleury (1758): "Sixième croisade" at Damietta (H2, H6).
- Koch 1771: the count printed in a tabular compendium (H2, H5).
- Gregory 1790: chapter argument numbers, chapter text does not (H2).
- Haas 1844, Beitelrock 1853 (tables number, narratives stop at the Third) and Michaud 1849 (apparatus against body text): outside the window, the comparison cases.
- Maimbourg 1686: second part opens with "cette quatrième Croisade" (H3).
- The 39 existing rows for 1675–1799 and their scheme codes.

## 3. Hypotheses and what sinks them

Rates are descriptive. With 20–30 works per register no significance test will carry weight; the result is the table, read with its N.

**H1. Register.** High-register works (`high_narrative`, `erudite`, `philosophical`) number less often, and less consistently with one another, than `reference`, `chronology_table`, `school` and `lecture_compendium` works.
- Measure: among works that narrate at least three post-Third expeditions, the share that numbers at least three; the number of distinct schemes per register; mean slot distance from the Moréri eight and from Koch.
- Sinks it: the high-register rate within 15 percentage points of the reference rate, and their numbering works converging on one scheme (one configuration carrying at least half of them).

**H2. Locus.** Ordinals cluster in lookup loci (`running_head`, `book_title`, `summary`, `margin`, `table`, `index`, `toc`) rather than `narrative`; where loci in one work disagree, the lookup loci match the reference tradition (Moréri) more closely than the narrative does.
- Measure: share of ordinal claims by locus group, overall and by register; for each work with both lookup and narrative claims, slot-by-slot agreement, and each locus group's distance from the Moréri eight.
- Sinks it: half or more of all ordinal claims in `narrative` or `note`; or, in works where the loci disagree, the lookup loci further from Moréri than the narrative in a majority of cases.

**H3. Origin by division.** The first ordinals came from dividing one continuous history into books or chapters. In Maimbourg, Moréri and their successors each numbered unit begins at a division of the text.
- Measure: `division_match` per work, from a side-by-side list of divisions and numbered units (analysis 3).
- Sinks it: numbered units in Maimbourg or Moréri that start mid-book or span book divisions; or a numbered series older than any narrative it could come from.
- Pre-1639 check: frame `e_pre1639` (Herold 1549, Du Préau 1573, Bongars 1611) is read in Session 1. It is a check, not a census; sixteenth-century print outside these three stays a stated limit.

**H4. The count noun.** Ordinals follow the establishment of a count noun for one expedition (*croisade*, *crusade*, *Kreuzzug*, *voyage*, *passage*, *expeditio*).
- Measure: per language, the earliest dated plural or numbered use of each unit noun against the earliest ordinal; every ordinal claim carries its `unit_term`.
- Reformulated from the startup prompt: a noun that takes an ordinal is a count noun by definition, so "ordinals attached to collective words" can hardly occur. The sharper test is order of attestation.
- Sinks it: in any language, ordinals attested before the unit noun appears in the plural or with a numeral; or ordinals attached to a collective (*la guerre sainte*, *the Holy Warre*, *bellum sacrum* as the whole enterprise) in more than 10% of ordinal claims.

**H5. The Enlightenment middle.** University compendia (`lecture_compendium`) number at the reference rate while claiming scholarly authority, and they are where single-slot corrections (Koch's "proprement sept") come from.
- Sinks it: compendia numbering at or below the rate of the high-register works; or corrections in the reasons table coming no more often from compendia than from other registers.

**H6. Same author, different register.** An author writing in two registers numbers in the lookup register and not in the argued one.
- Sinks it: among pairs where at least one member numbers, half or more number the same way in both members, or number only in the argued member.

## 4. Coding rules

### 4.1 Which claims

All claims go into `claims.csv` under data model v2, one claim per statement, each with its own `phrase` and `locator` (`evidence_scope = claim`). No Strand E claim inherits book-level evidence.

**Departure from decision D (approved 5 December 2026).** For Strand E works, an `unnumbered` claim is recorded for every post-Third expedition the work narrates, not only for those inside a numbered sequence, with `naming_mode` saying how it is named instead. Without this, "no number" and "named instead" cannot be told apart, and H1's denominator (works that narrate) cannot be computed. The scope is limited to Strand E rows.

### 4.2 Locus

One claim can have several loci. A running head that repeats the chapter title is one claim with two loci, not two claims. Loci therefore live in a long table, one row per claim and locus.

| Locus | Rule |
|---|---|
| `running_head` | Page header. Each distinct running-head text counts once per claim, however many pages repeat it |
| `book_title` | Heading of a book, chapter or section, including a numbered section inside a dictionary entry or an annalistic year heading |
| `summary` | Argument, *sommaire*, chapter abstract printed before or after a chapter |
| `margin` | Marginal note or shoulder note |
| `table` | Chronological, synoptic or genealogical table, inside the book or as a separate part |
| `index` | Alphabetical index or table of matters |
| `toc` | Table of contents |
| `narrative` | Running text of the body, including asides. A heading outranks an aside, but every aside is still a claim with this locus |
| `note` | Footnote or endnote |
| `preface` | Preface, introduction, dedication, avertissement |

Lookup group: `running_head`, `book_title`, `summary`, `margin`, `table`, `index`, `toc`. Argued group: `narrative`, `note`, `preface`. A claim found in both groups counts in both for H2's agreement test and once, under its highest-ranked locus in the order of the table, for the share-by-locus count.

Every locus is checked on the page image (`image_checked = yes`) for every claim in `e_canon`, and for at least one claim per work in the other frames. OCR alone gives `image_checked = no`, and the locus is then provisional.

### 4.3 Unit term and naming mode

- `unit_term`: the noun the ordinal or the name attaches to, in the text's own spelling and number ("Croisade", "Voyage", "passage", "Kreutzzug", "expeditio sacra"). Blank where the ordinal stands alone ("la sixième").
- `naming_mode`: `ordinal`, `ordinal+name` ("la septième croisade, de saint Louis"), `leader_name` ("la croisade de saint Louis"), `place` ("l'expédition de Damiette"), `date`, `pope` ("sous Innocent III"), `description` ("An army of children going to the Holy warre"; added 5 December 2026). An `unnumbered` claim takes the mode by which the expedition is named instead.

### 4.4 Work-level codes

Coded from the title page, preface, format and table of contents **before** the crusade pages are read, so that register is not inferred from numbering.

- `register`: `high_narrative`, `erudite`, `philosophical`, `lecture_compendium`, `school`, `chronology_table`, `reference`, `church_manual`, `popular`. One value per work; a mixed case takes the value of the book's main body and a note.
- `audience`: `scholars`, `general`, `court`, `college`, `university`, `children`, `clergy`, from the preface and title page; several values allowed, `;`-separated; `unstated` if neither says.
- `division_match`: for works with book or chapter divisions and at least two numbered units: `all`, `some`, `none`; otherwise `n/a`.
- `loci_agree`: for works with ordinals in both groups: `yes`, `no`, `partly`; the disagreeing phrases quoted in `notes`.
- `narrates_post3`: how many of the eight post-Third expeditions the work narrates (H1 denominator).
- `prior_known`: `yes` for the works in section 2.

Register and audience are coded for all 39 existing rows of 1675–1799 as well as the frame, since the analyses need every row.

### 4.5 Reasons and citations

Every explanation, excuse, statement of custom or correction goes into `reasons/reasons.csv`. Every source a work names in its crusade chapter goes into `citations.csv` with its evidence. A statement of custom dates a count, not its slots.

### 4.6 Evidence

Date the edition read, never the work; read the first edition and each edition whose text changed. Rows coded from a translation say so and are not evidence for the original. `stated_count` stays apart from slots. Write "attested in X," never "invented by X." Every search, negatives included, goes into `data/search_log.csv`; sites refused by a bot check are logged as not reached, not retried.

### 4.7 Frames and tiers

Six frames in `data/strand_e/frame.csv`: `e_canon`, `e_chronology`, `e_school`, `e_reference` (general and historical dictionaries outside the Moréri–Trévoux–Chambers chain, added 5 December from a title-only catalog pass on archive.org), `e_reference_gaps` and `e_pre1639`. The column `read_plan` decides what is read:

- `full` (tier 1, 76 targets): crusade passages and the whole work's apparatus (contents, index, tables, running-head pages), read in full.
- `sample` (20 targets): a random draw from the 75 tier 2 targets (Python `random.Random(20261205).sample` over the sorted frame ids). Crusade passages read; locus checked on one claim per work.
- `listed_unread` (55 targets): stay in the frame as known and unread. They count in no rate; every rate is reported over what was read, with the unread listed.

Every target that is read gets a row in `works.csv`, including those that number nothing. A target not found online gets status `not_reached` in the frame, not a guess.

Biographical dictionaries (Ladvocat, Chaudon, Feller) have no crusade headword. They are read under Louis IX, Frederick II, Richard I and Andrew II, and coded as reference works whose units sit inside entries about people.

## 5. Companion tables (decided 5 December 2026: companion tables for the life of the strand)

| File | Key | Fields |
|---|---|---|
| `data/strand_e/claim_loci.csv` | `claim_id`, `locus` | `page`, `image_checked`, `image_url` |
| `data/strand_e/claim_attrs.csv` | `claim_id` | `unit_term`, `naming_mode` |
| `data/strand_e/work_attrs.csv` | `work_id` | `frame_id`, `register`, `audience`, `confession`, `division_match`, `loci_agree`, `narrates_post3`, `prior_known`, `notes` |
| `data/strand_e/divisions.csv` | `work_id`, `seq` | `division_label` (as printed), `division_start` (page), `numbered_unit` (claim id or blank) |

The long `claim_loci` table is the main reason to keep the companion form even if the other fields become columns: a claim can have several loci.

## 6. Analyses (startup prompt section 7)

1. Register × numbering: `a2_descriptives.py` extended with the `register` field (H1, H5).
2. Locus: share of ordinal claims by locus group and register; within-work agreement table; Michaud 1849 as the nineteenth-century comparison (H2).
3. Division test: one table per work, divisions beside numbered units (H3).
4. Unit words: timeline of `unit_term` by language against first ordinals (H4).
5. Pairs and compendia (H6, H5).
6. A one-page verdict on Finding 7 and conjecture 6.

## 7. Decisions of 5 December 2026

1. The new fields stay in companion tables (section 5) for the life of the strand.
2. The canon is read in its crusade volumes plus the whole work's apparatus.
3. The 4 December analysis scripts are committed to `analysis/` as the branch's first commit. The Michaud rows follow once the Michaud items are reopened for locators (the findings note of 4 December has phrases but no page locators).
4. 1801–1809 works (the prize essays, Tytler 1801, Pinnock 1800) stay as flagged closing witnesses; Millot's later editions go to the next strand.
5. Decision D is relaxed for Strand E rows as in section 4.1.
6. The pre-1639 check is added (`e_pre1639`).
7. Frame option (b): tier 1 in full plus a seeded sample of 20 from tier 2.

## 8. Order of work

1. **Session 1, origin first.** Fuller (1639, 1651) and Maimbourg (1675–76, 1686) for the division test; Moréri 1674–94 on page images; Hofmann's *Lexicon universale* (1677); Pufendorf's *Einleitung* (1682 and the first edition reached); the English Moréri (1694); Herold, Du Préau and Bongars. Before reading: code register and audience for the 39 existing rows of 1675–1799 and set up the companion tables. These works decide H3 and whether the origin of the frame moves before Moréri.
2. **Session 2.** The canon, Gibbon's reading list first.
3. **Session 3.** Chronologies, the *Art de vérifier les dates*, the reference gaps and `e_reference` tier 1.
4. **Session 4.** Schools and compendia, the same-author pairs, the tier 2 sample.
5. **Session 5.** The analyses in section 6, a findings note, and proposed changes to Frame and Fill.

## Amendments

- 2026-12-05. `e_reference` (32 targets), 39 more `e_school` targets and a few chronologies added from a title-only archive.org catalog pass (12 searches in `data/search_log.csv`); reading tiers added. No text was read before the freeze.
- 2026-12-05. `e_pre1639` added and the reading plan set (section 4.7); Session 1 reordered to the origin questions (section 8).
- 2026-12-05 (later, approved by the author). Added to Sessions 1–2:
  1. **Blind ordinal sweep, 1600–1750.** Every crusade ordinal from the fourth up, in French, English, German, Italian and Latin with period spellings, in archive.org full text. Every hit is triaged from its snippet and read in context where it names a crusade; hits are saved to `data/strand_e/sweep_hits.csv`. The sweep is a control on the frame: a numbered crusade in a work outside the frame enters the record with `census_frame = strand_e_sweep`.
  2. **Koch's sources.** Koch's own references in the *Tableau* (1771), and the German compendia of 1740–70 in the frame, read for a C 4, D 5, F 6 sequence before 1771.
  3. **Confession.** `work_attrs.csv` gains `confession` (`catholic`, `protestant`, `none_stated`, `unknown`), coded with register from the title page, imprint and author, before reading. Prediction carried from the search protocol (5.5): inside one language, Catholic books number earlier than Protestant ones. It sinks if the earliest numbering works in German and English are Protestant.
  4. **Catalog correction** (before Session 3): VD17, VD18, ESTC and CCFr for the frame's genres, to correct the archive.org bias of the 5 December catalog pass.
  5. **Second coding** of any row that moves the origin of the frame before Moréri, before the claim enters the article.
  6. **Usage counts** of crusade ordinals by decade, 1650–1800, as for 1840 onward.
- 2026-12-05 (evening, approved by the author). After Session 1, three targeted threads and a sweep extension run alongside Sessions 2–4. Works they add from outside the frame take `census_frame = strand_e_thread` and count in no frame rate.
  1. **Thread A, the modern fourth 1716–1771.** Who besides Fleury (1716) and Hénault (1746) makes 1202–04 the fourth and leaves Henry VI unnumbered, and does that line reach Koch? Canon targets first (Fleury's *Histoire ecclésiastique*, Mézeray, Daniel, Velly, Voltaire); then Choisy, Millot and the Jesuit school histories.
  2. **Thread B, Moréri's eight in other languages.** Buddeus (1709), the Basel *Lexicon* (1726 onward), Zedler, the Italian and Spanish Moréris, and Dutch reference works where reachable.
  3. **Thread C, the German "Haupt" line.** Identify the German original of the *Gran teatro storico* (1722) and its French intermediary, and read their crusade chapters. Hübner's *Kurtze Fragen* in its first edition (1697) and later editions. The source of the Stein atlas table (1842).
  4. **Sweep extension.** The Strand E sweep design in Spanish, Dutch and Portuguese for 1600–1800 (Strand C covered none of them fully).
  Session 2 reads the canon in this order: the thread A works first, then the rest of Gibbon's reading list.
