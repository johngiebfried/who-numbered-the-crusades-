# Decisions log

Newest first. Each entry: date, decision, reason.

## 2026-12-24 — Collection reopened for Spain only (the author's decision)

- **Strand L** covers Spanish-language works from 1500 to the present. It overrides the closing of 22 December for Spain only.
- **Kept apart from v0.9.0** in `data/strand_l/`, with its own ids (`sl-`, `lc`, `li`), so the frozen record does not change. Whether and how to merge it is open. (Claude's call, for the author to confirm.)

## 2026-12-22 — Data collection closed (the author's decision)

- **Collection stops here** and the repository goes to a separate project for the analysis. What is left is listed in `docs/HANDOVER.md`, section 5.
- **Version 0.9.0** is the frozen record the analysis starts from. 1.0.0 is kept for the release with the article, after a human has second-coded a subset. (Version number: Claude's call.)
- **Gin 1802 keeps two sixths** in its main count (D and L1), because the book uses the number twice. (Claude's call, for the author to confirm.)
- **Mercier's unnamed "quatrième croisade"** is coded as Henry VI's: it is the only expedition between the Third and Foulques de Neuilly's preaching. (Claude's call, for the author to confirm.)

## 2026-12-13 — Strand I session 1 calls (the author deferred them to Claude)

- **Cantù 1842.** Accepted: the fifth is Innocent III's projected crusade of 1213–16 (event referent R0118), not Andrew II. Page images pp. 121, 123.
- **Versailles list in Cantù 1850.** Kept as its own work row (`si-1850-cantu-vii-t3-versailles`), because it is a reprinted list with its own count, not Cantù's narrative.
- **Teatro universale (vol. 12, 1845; first dated 1834 in error).** `frederick_fifth_seven_variant` (D+F 5, L1+L2 6, Edward 7). Pomba 1848 recoded to the same family (C 4, F 5, L1 6, Edward 7).
- **Translations.** Italian rows, marked as translations (frame IT01 or work_attrs notes), source work named in `stemma.parent_text` (same as Strand H).

## 2026-12-12 — Referents layer built (schema option 2; the author's decision, option A: full build before the article)

- **Claims point at referents.** `claims.expedition_id` is renamed `referent_id`; new tables `referents.csv` and `referent_links.csv`. Spec: `notes/schema-rework-scope.md`, option 2. Script: `scripts/migrate_referents_2026_12_12.py`.
- **A bundle is one claim.** The 106 groups of claims tied by `shared_with` became one claim each on an `author_defined` referent that `comprises` the expeditions; 129 claims were retired (lowest id survives; `reconciliation/claim_merges.csv`). Evidence fields come from the best-evidenced member. One referent per work, count and ordinal, so "D + F as the sixth" in Mills and in the EB9 are two referents; a later `same_as` or shared definition is possible.
- **Slots are unchanged.** A claim on a bundle fills the slot of each comprised expedition, so `works.csv` slots, `numbering_profile.csv` and the Frame-and-Fill and Strand F analyses come out identical. `numberings.csv` differs only in the explained rows below and a new `referent_id` column.
- **Two exceptions, Claude's calls for the author to confirm.** The Gibbon Dublin index ("Fourth and fifth crusades, 138") is one entry giving two ordinals, not one ordinal for two expeditions: its `shared_with` is cleared (C 4 and D 5 stay). Schoonebeek 1697's sixth (Las Navas) gets the existing code NAV instead of `referent_text`, so it now has a `numberings.csv` row.
- **Events and units get R-codes** (1074, 1101, 1107, Barbarossa's and Richard and Philip's parts of the Third, the Albigensian crusade, Lyon 1274, Smyrna 1344, 1353). The 4 December rule that a split of one crusade gets no expedition code stands: units are `part_of` E3 and fill no slot. Unidentified and unverified referents keep `referent_text` and no referent.
- **Bare totals point at `series` referents** (Jurieu 1685, Trévoux 1704), with no links until a list is found.
- **Note tags.** `[R:comprises]`, `[R:target]` and `[R:slots=none]` are removed from the notes; the tables now hold them. `[Q:]` tags wait for option 1; `[W:]` tags (in `works.csv`) for option 3.
- **Session scripts before this date** (`add_*`) write the pre-referents layout and must not be rerun on the new tables.

## 2026-12-09 (sixth part) — Strand F, Session 6 (Claude's calls, for the author to confirm)

- **No new rows for Mamerot or the *Mer des histoires*.** Neither text was read, so neither gets a work row; their frame rows (FS33, FS34) stay `not_reached` with the reason in the notes.
- **Bot checks are not passed.** Gallica's Cloudflare challenge (403) ended that route; logged as not reached.
- **The 2016 English Mamerot was not borrowed.** It is lending-only on archive.org; borrowing is an account action left to the author.
- **Single-phrase queries only** for archive.org full text: the engine returns zero for two phrases joined, so earlier conjunction queries of this kind in other sessions should not be read as negatives without a check.

## 2026-12-09 (fifth part) — Strand F, Session 5 (Claude's calls, for the author to confirm)

- **F3 is called sunk with a stated caveat.** The protocol's denominator is works that contain a precedent list; that was not coded, so the 10% line is applied to `f_turk` tier-1 works read (1 of 11).
- **F6 is called holding in Latin and French and untestable in Italian.** Negri 1658 (*crociata*) is the only Italian count in the data; EDIT16 was not reached.
- **"Independent series" excludes translations and later printings of the same text** (Lemaire 1533, Crespin 1581/1602, Pasquier 1633, Génébrard 1599, Miraeus 1638, Hübner 1698, English translations). Dates are of the edition read; Lemaire's 1511 and Crespin's 1556 printings are not viewed.
- **Slot agreement is reported as resemblance, not transmission.** The suggestion that Moréri's eight descends from the Lemaire-Pasquier-Maimbourg line is withdrawn after the stemma recheck (slots 1–3 are universal; above the third no earlier series matches more than Henry VI fourth). Only the exclusion of Miraeus stands, labeled inference.
- **Sweep item A05310 (1539 councils abridgement) is the English Lemaire** and is marked `known`, not a new witness.
- **Tier 1 is closed as read, not as complete:** 24 items stay unread and are listed in the findings note and on the author's list.

## 2026-12-09 (fourth part) — Strand F, Session 4 (Claude's calls, for the author to confirm)

- **A split of one crusade gets no expedition code.** Bizzarri's 3 (Barbarossa) and 4 (Philip II and Richard I) are two halves of E3; both are coded with a blank `expedition_id` and a `referent_text`, so E3 is not double-counted in the slot tables. This is the 1101 convention.
- **The Limousin rubrics are coded as L1 1 and L2 2 under `f_medieval`**, with the note that they count Louis IX's crossings. Option: leave them out of the slot tables and keep them as a medieval note only (decide in Session 5).
- **Bizzarri III is coded with `image_checked = no`** rather than withheld, because the chapter's content and the neighbouring headings fix it; the note says why.
- **Lonicer's list is coded to Lonicer**, not to Aventinus, because only the continuation page carries the running head "Tractatus Iohannis Auentini". An edge to Aventinus is in the chains table, unresolved.
- **William of Tyre's "prima expeditio" is a note, not a claim** (relative first, pages not viewed).

## 2026-12-09 (third part) — Strand F, Session 3 (Claude's calls, for the author to confirm)

- **Génébrard 1599 gets its own row** beside 1580: it is the first edition read with all three ordinals, and it adds Pontac's fifth.
- **Coppenstein 1625 is coded after all:** the image shows "Expeditionem Ierosolymitanam I.", so his "altera" of 1101 is set against a first (the 8 December rule). The referent of the first is Gregory VII's planned expedition, recorded as `referent_text`.
- **Three weak negatives** (Funck 1561, Beuther 1552, Usuard 1515: one or no hit for any unit noun) are rows with the weakness in the note, and their frame rows are `partial`, not `read`.

## 2026-12-09 (second part) — Strand F, Sessions 1–2 (Claude's calls, for the author to confirm)

- **Pontac and Génébrard are separate rows** (1567 and 1580): the 1580 books III–IV are "augmented from Pontac", the numbers differ (L1 5 in 1567; E2 3 and E3 4 in 1580), and the 1567 ordinal is not found in 1580.
- **Génébrard's "Quarti belli sacri auctor" is kept in the claim note**, not coded as a second claim: it names the pope behind the fourth, the same slot as "quartam expeditionem".
- **Bucelin 1664 and Coppenstein 1625 are not coded** (rule of 8 December: "altera" only against a first). They are listed as `not_resolved` in the sweep table.
- **Negatives get rows for cited sources too** (`strand_f_citation`: Biondo, Gaguin, Palmieri, Fasciculus, Nauclerus, Sabellicus, Ursperg, Vincent, Mer des histoires), so that chain edges end at a work with `to_numbers = no`. The open edge to the *Mer des histoires* is replaced.
- **The ordinal scan is a screen, not a reading.** A volume with no hit is negative "at OCR level"; volumes with poor OCR (the *Mer des histoires*, Luther's Fraktur) are flagged as weak negatives.
- **Session 3 order changed:** `f_chronicle` before `f_orders` and `f_calendar`, because the count keyed to pontificates lives in chronologies.

## 2026-12-09 — Strand F, Session 1 continued (Claude's calls, for the author to confirm)

- **New rows for the earlier editions** (Lemaire 1512, *Estat* 1561, Pasquier 1596, Mayerne 1608) rather than notes on the later editions' rows: the editions are the evidence of date, and each has its own page images. The later rows get a cross-reference.
- **The 1561 *Estat de l'Église* goes under Jean de Hainault**, as MDZ catalogs it, with the attribution flagged as open; the 1581 row stays under Crespin. The count is attested in the 1561 text whoever compiled it.
- **Pasquier's six is coded with a `total` claim** (six "voyages notables") beside the six ordinals; the count is of French expeditions, and the note says so.
- **Mayerne's fifth is coded from a page that ends mid-word** ("expedition fai-"); the next page was not read.
- **Negatives get work rows** (`enumerates = no`) when they are frame targets or citation targets (Ciaconius, Baronius XII, Bzovius, Platina 1666, Miraeus 1609, Mennens, Micheli), so that the frame denominators count them.
- **Chain edges to unread sources** (the *Mer des histoires*, the *Epitome bellorum sacrorum*) are recorded with `to_numbers = open` and no stop rule.
- **Münster 1550 is closed as an OCR error** (the image reads "nouam"); the 8 December decision that left it uncoded stands.
- **The English Machiavelli's "fifth Expedition" is not coded:** a 1675 commentary on a projected crusade of c. 1320, outside the window's pre-1622 question and not in the Italian.

## 2026-12-08 — Strand F, Sessions 0–1 (Claude's calls, for the author to confirm)

- **Branch from `strand-e-eighteenth-century`:** `main` holds only PR #1, so the stack #2–#9 is unmerged.
- **Vocabulary in `make_datapackage.py`:** the Strand F frames, `strand_f_citation`, `strand_f_sweep`, pass `strand_f`, claim type `relative` (with `validate.py` rules), and the Strand F companion tables as validated resources, with the registers (`papal_history`, `propaganda`, `calendar`, `source_edition`) and naming mode `passagium`. The Strand E companion tables are left unregistered (their values include `pupils` and `ordinal+date`, outside the protocol's lists).
- **Frame columns:** Strand E's columns plus `ranks` (Amendment 1.3) and `catalog_ref`. Start nodes get frame value `start_node` (FN rows).
- **Catalog screen:** catalog hits enter the frame only after two title screens (browser and builder). Editions of one text are grouped in one row with the range in the title. Raw counts per query are in the search log; unscreened records are not kept.
- **Seeds added beyond the protocol's examples** (marked "Seed (added)"): Raynaldus, Spondanus, Stella, Illescas, Reusner, Knolles, Curione, Sansovino, Giovio, d'Outreman, Pantaleon, Eber, Beuther, Pasquier, Mézeray, Petavius, Calvisius, Franck, Dupleix.
- **Unverified prior claims made seeds:** `1550-carion-bullinger` (twelve) and `1590-etienne-pasquier` (six) were already in `works.csv` but not in the protocol's prior-known list. Both went into tier 1, and Pasquier was read in Session 1.
- **Sweep leads read in Session 1, ahead of Session 4's triage:** Lemaire, Crespin, Favyn, Pasquier and Curione number before 1622, so they are start nodes by protocol 6. Their originals were put on page images before the papal histories were finished.
- **Translations keep their own rows** (Lemaire 1539, Crespin 1602, Favyn 1623, Mayerne 1612) with `[W:translates=...]` in the notes. They are not evidence for the originals.
- **"altera expeditio" is coded as ordinal 2** only where the text sets it against a first (Curione "priore", Gretser "prima"). OCR "nonam" (Münster 1550) is not coded: it is probably "nouam".
- **Crespin's report of Lemaire's count** is a `reported` claim (E2 2, "ce dit Iean le Maire"), beside his own `main` count.

## 2026-12-05 (late) — Strand E closed; schema rework scoped

- **Strand E closed with option B** (the author's choice): gap-fill and page images, then close. The items still open are listed for the author in `notes/findings/2026-12-05-strand-e-close.md` §3.
- **One work row per edition when the numbers differ.** Hübner 1697 (four) and 1698 (five) are separate rows; so are the Dublin index and the text of Gibbon.
- **Maclaine's Mosheim (1765) is coded as a translation**, with its tables as the edition's own evidence; it is not evidence for Mosheim's Latin.
- **No split of the schema at 1900** (the author raised it; rejected on the evidence of the odd-cases list). The period can be a filter or a validation rule.
- **Schema rework order** (the author's decision): option 1, a claim-qualifier table, in a separate conversation; option 2, a referents layer, before Strand F coding; option 3, a witness layer, recorded as a future expansion. Scope: `notes/schema-rework-scope.md`. Startup prompt: `notes/startup-prompt-schema-rework-option-1.md`.

## 2026-12-05 (evening) — Strand E, Session 1 coding calls (Claude's, for the author to confirm)

- **Sweep finds go in `census_frame = strand_e_sweep`** and are excluded from the frame rates, as the amendment says; a sweep find that is also a frame target (Fleury's discourse, EC04; Hénault, ET08) takes the frame instead.
- **Moréri derivatives found by the sweep are not coded as works** (Collier 1701, the *Universal Dictionary* 1703, the *Dictionarium sacrum* 1704 and 1723, Moréri 1718–40): they repeat a scheme already in the record and are listed in `sweep_hits.csv` for the usage counts.
- **Uses with another referent** (Lenfant's crusades against the Hussites, Geddes's Ethiopian "fifth Croisade", de Coetlogon's Spanish "sixth Croisade") are logged in `sweep_hits.csv` as `other_referent`, not coded.
- **Lenfant's sixth** is coded C 6 and D 6 (`shared_with` each other): his text runs Innocent III's crusade from Zara through Lateran IV and "continued under Honorius III, then under Gregory IX". Frederick II and the Barons are not named and stay uncoded.
- **Rondet's index** keeps its `sr-1758` row and date; the archive.org copy's 1741 date is wrong (its title names the 36 volumes with Fabre's).
- **A translation's ordinal stays with the translation** (Jurieu 1687, English; *L'uomo di un libro* 1718 and the *Gran teatro storico* 1722, Italian): it is not evidence for the original.
- **A work found by following a citation** (Miraeus's *Fasti Belgici*, 1622, cited by Besold) goes in `strand_e_sweep` with the citation in its notes; the sweep did not find it directly.
- **Besold's citation of Miraeus's ten** is coded as a `reported` total of 10, since it is a count he attributes to another author; his own numbered paragraphs are his `main` count.
- **New tradition value `Southern Netherlands`** for Miraeus (Brussels, Antwerp), rather than forcing `Belgium/Netherlands (French-derived)`.

## 2026-12-05 — Strand E (taken by the author on Claude's recommendations)

- **New fields in companion tables** (`data/strand_e/claim_loci.csv`, `claim_attrs.csv`, `work_attrs.csv`, `divisions.csv`) for the life of the strand, not columns of `claims.csv` or `works.csv`. Reason: a claim can have several loci, which a column cannot hold cleanly.
- **Decision D relaxed for Strand E rows.** An `unnumbered` claim is recorded for every post-Third expedition a Strand E work narrates, with its naming mode. Reason: without it "no number" and "named instead" cannot be told apart, and the share of narrating works that number has no denominator.
- **Canon scope.** Crusade volumes plus the whole work's apparatus.
- **Commits.** Analysis scripts first on `strand-e-eighteenth-century`; Michaud rows once reopened for locators.
- **1801–1809.** Prize essays, Tytler 1801 and Pinnock 1800 as flagged closing witnesses; Millot's later editions to the next strand.
- **Pre-1639 check** added (Herold 1549, Du Préau 1573, Bongars 1611).
- **Frame size, option (b).** Tier 1 in full (76), a seeded random sample of 20 from tier 2, the other 55 listed as unread and excluded from every rate.
- **Session 1 reordered** to the origin questions (division test, Moréri 1674–94, Hofmann, Pufendorf, English Moréri, pre-1639), since they could move the origin of the frame before the genre questions are read against it.

## 2026-12-02 — Data model v2 (decisions A–E taken as recommended; the author left them to Claude's judgment)

- **The numbering record is `claims.csv`** (one row per assertion, with its own evidence). The slot columns, `numberings.csv` and `numbering_profile.csv` are derived and checked in CI. Reason: per-claim evidence, parallel counts, all thirteen expeditions, and "unnumbered", "absent" and "not read" as data instead of blanks. Supersedes "the slot columns are the record" (28 November) and the planned `status` values and `evidence.csv`.
- **A. Parallel counts as a `count` label** (`main`, `alt`, `alt2`, `reported`, `aside`), not a separate table. Converts to a table losslessly if parallel counts become an argument.
- **B. The four D2 numbering codes are derived** from claims by stated rules. Four hand values that broke the protocol's own definitions changed (Mackay, Cox 1887, Townsend, Myers; findings note section 5).
- **C. The remaining D2 attributes stay in their own 1:1 table**, not as `works.csv` columns: blank for half the corpus. Answers the question pending since 28 November.
- **D. `unnumbered` claims only where a book names an expedition inside a numbered sequence**, not for every mention.
- **E. Wikidata QIDs only** (no VIAF column). A match is kept only for a human whose lifespan fits the works, after review by name and description; doubtful matches stay blank.
- **Name forms.** An agent's name is the fullest form attested in the record or confirmed by its Wikidata item; initials are not expanded by guess ("C.-O. Desmichels", "Bullinger", "Streit").
- **Lossless conversion.** Every v1 value survives, in a controlled field or a note (`relation_note`, `title_page_note`, `v1 …` claim notes); v1 files frozen in `data/archive/2026-12-pre-v2/`; what could not be converted is listed in `unconverted.csv`.
- **v1 writer scripts are guarded** and exit with a message; `derive_numberings.py` is removed.

## 2026-11-30 — Schema and validation (provisional, for the author to confirm)

- **`datapackage.json` is the machine-readable codebook.** `docs/CODEBOOK.md` stays the prose version; a change to one is made in both.
- **Errors and warnings.** Structural rules (columns and their order, keys, types, the scheme, verification and enumerates vocabularies, slot patterns, foreign keys of the derived and extension tables) are errors and fail the check. Rules the data should meet but do not yet (genre for every row, citation targets as ids, `stemma_parent` as ids, a closed vocabulary for `title_page_checked`) are warnings (`x-warn`), so the check passes today and each debt is listed. A warning becomes an error once its debt is cleared.
- **Browser code is part of the record.** Code run in a browser tab is saved under `scripts/browser/` in the same session, with what is verbatim and what is reconstructed marked in the file.

## 2026-11-28 (evening) — Strand D2, English print 1800–1945 (provisional, for the author to confirm)

- **D2 fields stay out of `works.csv`.** `fourth_identity`, `fifth_identity`, `edward_status`, `ninth_referent`, `gibbon_cited`, `gibbon_edition`, `gibbon_numbers`, `sources_named`, `numbers_follow`, `country_pub` and `author_origin` live in `data/strand_d2/attributes.csv`, keyed by `work_id`, as the startup prompt asked. Whether they become columns is the author's call.
- **New family `nine_B7`** (C 4, D 5, F 6, B 7, L1 8, L2 9): the cheap-chronology nine (Universal Self-Instructor 1882, Gay's 1891). Reason: neither `nine_H6` nor `nine_F7` fits a nine without Henry VI whose seventh is the Barons' crusade.
- **New reason kind `explanation`** (Barker 1911 r29, Procter r31), and `alternative_reckoning` used for works that print another count beside their own (Chepmell r35, Adams r41).
- **Derived attributes for 44 legacy English rows**, flagged in `notes`, so the D2 tables cover every English row; they are not a re-reading.
- **Rows found through the ninth sweep are coded for the ninth only.** Their other attributes stay blank and count as `unknown` in the Fourth tables. A ninth naming Louis IX's first crusade or Gregory X's projected crusade is `ninth_referent` = `other`.
- **Corrections.** `1865-walter-c-perry` is George Gresley Perry's book (the 1840-dated copy merged into it); Stebbing 1830 corrected from vol. 2; Mackay's ten coded L1 9, L2+E 10; the 1923 Barker reprint's E cleared as in EB11; the EB9 and Barker conflicts in `reconciliation/conflicts.csv` resolved; Bloss's unsupported F cleared; Edinburgh imprints that name London first recoded to Scotland; Lingard's Dublin printing to Ireland.
- **Exclusions.** The DLI "New Columbia Encyclopedia" copies dated 1935 (the 1975 edition, from its CIP data) and a modern generated "Michaud abridged, 1839".
- **Reprints.** A reprint gets its own row only if its text differs or it is the copy read for a country (Toronto, Halifax, New York and Philadelphia printings have rows; plain reprints are listed in `notes`).

## 2026-11-28 — Answer books (provisional, for the author to confirm)

- **New reasons kind `attribution`.** A statement naming the source of a count or division ("Nous avons adopté la division des croisades indiquée dans le Précis ... de M. Desmichels", Bouchitté 1836, `r28`). It is not a reason for the count, but it is the strongest evidence of transmission, so it belongs in the same table.
- **Implied ordinals are not coded.** Delavigne states only "cinquième et sixième" and "les deux dernières"; his rows carry D 5 and F 6, with the implied C 4, L1 7, L2 8 described in `notes`. D 5 with F 6 is diagnostic, so the family code `modern_eight` is given (partial-row rule).

## 2026-11-28 — Reconciliation (provisional, for the author to confirm)

- **`works.csv` is the single source for print rows.** The legacy table and the six strand and panel entry tables are merged into it (220 rows from 232) and frozen in `data/archive/2026-11-28-pre-reconciliation/`. New rows go into `works.csv` directly. Reason: rows sat in seven tables with duplicates across frames, and the dataset could not be cited.
- **Ids are kept, never reissued.** Merged rows keep the legacy `work_id` (or the first strand id); the others go in `alt_ids`. `data/reconciliation/id_map.csv` resolves every old id.
- **The slot columns are the record; the shorthand is display.** `numberings.csv` is derived from the slots. A cell may hold two ordinals (`5;6`) when a source splits an expedition.
- **Merge rule.** The best-verified source wins the slot vector; on a tie the strand row wins, but the other row's values fill its blanks. Disagreements go to `data/reconciliation/conflicts.csv`. One old ordinal did not carry over (EB9, Edward in the ninth), pending a reading.
- **No guessed metadata.** Genre and tradition are filled only where the frame decides them; 66 rows wait in `data/reconciliation/hand_coding.csv`.
- **The ledger stays hand-coded for now**, mapped to `work_id` by `data/reconciliation/ledger_map.csv`, until `works.csv` can record "named" and "excluded".

## 2026-11-28 — German snippet rows (provisional, for the author to confirm)

- **One book, two counts: one row per table.** When tables in the same work number the crusades differently, each table gets its own row in the strand table, cross-referenced in `notes`. First case: Stein's *Neuer Atlas der ganzen Erde* (1842), split into `sb-de-1842-streit-atlas` (German table, F 5) and `sb-de-1842-stein-atlas-universal` (universal table, F 4, L1 5). Reason: a row records one scheme; averaging two would invent a third.
- **Partial-row rule applied.** The German-table row's family code is cleared because F 5 alone is shared by `frederick_fifth_seven`, `german_six` and `larousse_eight`.
- **The universal table coded `other`.** A five-count with Frederick II fourth and Louis IX fifth and last has no code; one witness does not justify a new family. `other` is still missing from the codebook (see the 27 November housekeeping note).

## 2026-11-27 — Author's decisions on the gaps-pass proposals; the 1820–23 window

- **Bouillet thesis line held (author).** The line "first attested in Bouillet (1842)" stays until the author has read Desmichels 1823, pp. 63–66, himself. It is then replaced by the Desmichels claim.
- **`german_seven` renamed `frederick_fifth_seven` (author).** The scheme is named for its defining slot, as `nine_F7` is. `merged_fifth_seven` was rejected because it misdescribes the 1820 witness, where Andrew is unnumbered and Frederick alone is fifth. The rename covers every print table (17 rows) and the codebook. The Wikipedia `count_family` labels are unchanged. Done by `scripts/add_window_2026_11_27.py`.
- **`gibbon_seven` added (author).** C 4, D 5, L1 6, L2 7, with F unnumbered.
- **Both protocol amendments adopted for all strands (author).** A statement of custom dates a count, not slots. A stable page link plus a viewed title page counts as the page image. The author saves PDFs of the bracket rows himself.
- **Family codes for partial rows (proposed, for the author to confirm).** A code is given only when the numbered slots are diagnostic. L1 6 alone is not diagnostic (see the codebook).
- **Reading of the 1820–23 window (provisional).** No Université text found prescribes the modern eight. The 1820 programme counts seven, and the 1821 baccalauréat question on the crusades numbers none (as printed in 1826). The eight first appears in Desmichels's *Tableau chronologique*, registered on 21 December 1822. The status is probable, pending BnF G-31078 (the 1822 question pamphlet). Details are in `notes/findings/2026-11-window-1820-23.md`.
- **G-31078 re-weighted (follow-up, same day).** The règlement of 13 March 1821 (R.L.R. t. 7) orders a question table but prints none, so the June 1822 Brunot-Labbe *Questions* is treated as probably the first printing of the official table, not one witness among several. The BnF order stays with the author: per-page PDF (€0.70 a page excl. VAT) or full PDF (€45), or reading at Tolbiac. Nothing was ordered and no terms were accepted.

## 2026-11-23 — Gaps pass (provisional, for the author to confirm)

- **Working thesis revised.** The modern eight is first attested complete in Desmichels, *Tableau chronologique de l'histoire du moyen âge* (1823), a textbook for the Paris collèges royaux, not in Bouillet (1842). The 2026-11-08 thesis line ("first attested in Bouillet") is superseded. Reason: full-text read of pp. 63–66 with the title page viewed; the 1820 official programme by the same author still counts seven.
- **Family name `german_seven` under review.** The scheme (C 4, F 5, L1 6, L2 7) is attested in Paris in 1820, earlier than any German witness found (1834). Options: (a) keep the name as a label of later prevalence; (b) rename to `merged_fifth_seven` and record the D-and-F merger variant as a subtype. Recommended: (b), after the German block is page-verified. No rename done.
- **New family code proposed: `gibbon_seven`** (C 4, D 5, L1 6, L2 7, F unnumbered), already used for Gibbon 1788 in Strand D; now also the German Gibbon (1791), Herder (1792), Collin (1818).
- **New tables.** `data/reasons/reasons.csv` holds explicit justifications, one row per statement, with `kind` (statement_of_custom, correction, exclusion, inclusion_note, disclaimer, convenience, continuity, rejection, silent_inclusion, silent_exclusion). `data/usage/` holds corpus counts; they are a proxy, not evidence of any single author's scheme.
- **Census frames added.** `roots_1675_1771` (pre-Koch histories, in `data/strand_b/entries.csv`) and `strand_b_de_1780_1860` (German schoolbooks, in `data/strand_b/entries_de.csv`).
- **Quotations from modern copyrighted works** in `reasons.csv` are kept to short phrases.

## 2026-11-10 — Search protocol frozen; Strand A coding (provisional, for the author to confirm)

- **Protocol.** Fable's search protocol is frozen as `docs/SEARCH_PROTOCOL.md`. Sections 2 (signature) and 6 (evidence rules) do not change for Q1; amendments are dated at the end of the file.
- **Proposed amendment, statements of custom.** A phrase such as "on compte généralement huit croisades" dates the custom of a count, not of a slot assignment. Reason: Bouillet's "généralement" descends from Courtin's "communément" (1824), which described the Moréri eight.
- **Proposed amendment, page images.** Until scans can be downloaded to the repository, a stable page link plus a viewed title page counts for Strand A rows. The author decides whether bracket rows need saved PDFs.
- **Separate table.** Strand A rows live in `data/strand_a/entries.csv`, one row per edition read, with slot columns per expedition code. They are not merged into `works.csv` until the reconciliation step.
- **Scheme names.** The old dictionary eight is called the `moreri_eight` after its earliest witness. Codes in `docs/CODEBOOK.md`.

## 2026-11-10 — Repository

- **Public from the start.** The author chose to push to a public repository rather than keep it private until release (this reverses the 2026-11-08 setup decision).
- **Name.** Created as `who-numbered-the-crusades-` (trailing hyphen); to be renamed `who-numbered-the-crusades`. GitHub redirects the old URL.
- **Not committed.** The 2022 manuscript (`Who Numbered the Crusades (Giebfried).docx`) stays in the Claude project only, since the repository is public.

## 2026-11-08 — Wikipedia sub-project method (provisional, for the author to confirm)

- **Editions.** English, German, French, Italian, Spanish, Dutch, Greek for the first pass, matching tiers 1–2 of the main survey.
- **Sampling.** Revision in force at 00:00 UTC on 1 July each year, 2001–2026, plus the day of retrieval. Key transitions pinned to the exact edit by binary search and checked against the parent revision.
- **Pages.** Main crusade article, the navigation box(es), and the English "List of Crusades". Each is a separate lane; templates and articles are not reconciled.
- **Two measures.** `highest_ordinal` (any ordinal the page uses, asides included) and `stated_count` (explicit statements) are kept side by side, since pages often contradict themselves.
- **Codes.** Wikipedia tables use the expedition codes plus proposed PEO, C1101, ALX, NIC, VAR (not yet added to `expeditions.csv`).
- **Open.** Which page is authoritative when they disagree, and how to code asides ("sometimes counted as the Ninth"). Options in `notes/findings/2026-11-wikipedia-numbering.md`.

## 2026-11-08 — Setup

- **Title.** *Who Numbered the Crusades?*, the original article title, for project, repository and article.
- **Venue.** *Digital Medievalist* from the start. The method and data are part of the argument.
- **Outputs.** Article, open dataset with DOI, interactive site on GitHub Pages.
- **Licenses.** CC BY 4.0 for data and text; MIT for code.
- **Repository.** New GitHub repository `who-numbered-the-crusades`, private until the first public release. (Superseded 2026-11-10: public.)
- **Workspace.** A dedicated Claude project, "Who Numbered the Crusades?", and the local folder `~/Documents/Who Numbered the Crusades?` as the working clone.
- **Scope.** Beginning of crusading through Gibbon as a single-narrative prehistory. Gibbon to 1945 as the core survey, with national chains after Gibbon. After 1945, notes only: modern scholarship, popular histories, catalogs, schools. As many languages as can be reached, down to Sweden and Portugal.
- **Sub-project.** Wikipedia numbering, 2001 to the present, as a flagged separate task.
- **Data model.** Works, expeditions, numberings, evidence, citations. Translations get their own rows. Every number carries a verification level.
- **Article thesis (working).** The modern eight is a nineteenth-century reference-book and schoolbook convention first attested in Bouillet (1842), not Mombert's invention.
