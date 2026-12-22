# Codebook

The machine-readable form of this codebook is `datapackage.json` (Frictionless Data Package: types, allowed values, keys, foreign keys); `python3 scripts/validate.py` checks the data against it. Where the two disagree, fix the schema and this file together.

Version 0.6, 2 December 2026: **data model v2** (design: `docs/design/data-model-v2.md`). `claims.csv` is the numbering record; the slot columns, `numberings.csv` and `numbering_profile.csv` are derived from it. New tables `agents.csv`, `work_agents.csv`, `stemma.csv`; `citations.csv` links to works or agents. `works.csv` loses `stated_count`, `stated_phrase`, `access`, `country`, `stemma_parent`, `parent_evidence`, gains `pub_country` and `title_page_note`; `title_page_checked` becomes a code. The D2 numbering codes move out of `strand_d2/attributes.csv`. Version 0.5, 28 November 2026 (evening): `nine_B7` added; the Strand D2 tables (`data/strand_d2/`) and their attribute fields described; reason kinds listed, with `attribution` and `explanation`; country code `CA`. Version 0.4, 28 November 2026: the strand tables merged into `works.csv`, which is now the single source (section "works.csv" rewritten); slot cells may hold two ordinals; `other` and `barons_sixth_variant` listed. Version 0.3, 27 November 2026: `german_seven` renamed `frederick_fifth_seven`, `gibbon_seven` added. Version 0.2 of 10 November (fields for the search protocol); version 0.1 of 8 November, with the Wikipedia section added the same day.

## The tables and how they connect

```
expeditions ──< claims >── works ──< work_agents >── agents
                              │                         │
                              ├──< citations >──────────┤   (cited_work_id or cited_agent_id)
                              ├──< stemma >─────────────┘   (parent_work_id or parent_agent_id)
                              ├── strand_d2/attributes (1:1)
                              └── numbering_profile, numberings, slot columns   (derived from claims)
```

A work is an edition read. A claim is one thing that edition says about the numbering. Everything else describes works (who made them, what they cite, what they copy) or is derived from claims. In graph terms works and agents are nodes and claims, citations, stemma links and authorship are edges.

## expeditions.csv

| Field | Meaning |
|---|---|
| `expedition_id` | Short code used everywhere else: E1, E2, E3, H6, C, CH, NAV, D, F, B, L1, L2, E |
| `label` | Plain name |
| `start`, `end` | Years |
| `leader_or_target` | For disambiguation |
| `modern_number` | Number in the modern one-to-eight sequence, if any |
| `notes` | Known splits and alternative counts |

Add new expeditions only when a work numbers them (for example the 1101 expeditions, or Peter I of Cyprus's attack on Alexandria in 1365).

Proposed additions from the Wikipedia sub-project (not yet added): `PEO` People's Crusade (1096), `C1101` Crusade of 1101, `ALX` Alexandria (1365; Spanish Wikipedia's "Décima cruzada"), `NIC` Nicopolis (1396), `VAR` Varna (1443–44). Only ALX is numbered anywhere so far.

## works.csv

The master table since 28 November 2026: one row per edition, translation or catalog read, from every strand, panel and frame. It replaced the legacy `works.csv` (85 rows) and six entry tables (`strand_a/entries.csv`, `strand_a/entries_de.csv`, `strand_b/entries.csv`, `strand_b/entries_de.csv`, `strand_d/entries_en.csv`, `panel/entries_fr.csv`), which are frozen in `data/archive/2026-11-28-pre-reconciliation/`. Built once by `scripts/reconcile_works.py`; edited by hand from then on.

| Field | Meaning |
|---|---|
| `work_id` | Stable id. Legacy rows keep `year-slug`; strand rows keep their entry id (`sa-`, `sa-de-`, `sb-`, `sb-de-`, `sr-`, `sd-`, `pn-fr-`, `ss-fr-`). New rows: the prefix of the frame they belong to, or `year-slug` if none. Never reused |
| `alt_ids` | Ids of rows merged into this one (same edition recorded twice), separated by `;` |
| `source_tables` | Which pre-merge tables the row came from (`works`, `strand_a/entries`, ...); `;`-separated |
| `label` | Short display title |
| `author` | As on the title page; translators and editors noted |
| `work` | Full title as read |
| `edition`, `place_publisher`, `volume`, `pages`, `headword` | Bibliographic detail of the edition read |
| `year_label` | Date as it should be shown, ranges and edition notes included |
| `year_sort` | Single year for sorting: first year of the edition read |
| `language` | Language of the text read, spelled out (French, German, English, ...) |
| `tradition` | Country or school of transmission (France, Germany, Britain, US, Germany (in English), Wikipedia, ...) |
| `genre` | Universal history, School, Reference, Popular history, Scholarship, Church history, Chronology, Syllabus, Catalog, ... |
| `census_frame` | Frame(s) the row belongs to (below); `;`-separated; blank for rows found outside any frame |
| `enumerates` | As in "Fields added 10 November 2026" below. Hand-coded; `validate.py` warns where it disagrees with the claims |
| `numbering_shorthand` | Display text in the key notation below; legacy rows keep their original free text. Not the record |
| `H6`, `C`, `D`, `F`, `B`, `L1`, `L2`, `E` | **Derived** from the ordinal claims of the `main` count by `scripts/derive_from_claims.py`; never edit them. Blank = no ordinal claim in the main count (the expedition may be unnumbered, absent, numbered only in another count, or not read: `claims.csv` says which). A cell holds two ordinals separated by `;` when the source gives one expedition two numbers in the same count (Cantù 1842, `D` = `5;6`) |
| `highest_ordinal` | Highest ordinal the work uses for any expedition, the First to Third included. Hand-coded; `validate.py` warns where it is below the highest claim |
| `organized_by`, `scheme_family`, `signature_match`, `differing_slots` | As below. `scheme_family` is a judgment about the whole count and stays hand-coded |
| `quote` | Original language, under 50 words. Book-level; claims carry their own `phrase` |
| `how_verified` | Edition, access route and place the numbers were read (v1 `access` merged here) |
| `url` | Where it was read |
| `verification_level` | `full_text`, `contents`, `snippet`, `paper_table`, `secondary`, `unverified` |
| `title_page_checked` | `yes` (page image viewed), `yes_ocr` (read in the text layer), `partly` (imprint or title only), `no` |
| `title_page_note` | What was seen, or where imprint and date come from instead |
| `research_pass` | Which pass added the row (review, citation, german, four-language, origin, strand_a, strand_b, strand_d, strand_d2, panel, strand_c, strand_e, strand_f, michaud_editions, strand_g, strand_h, strand_i) |
| `pub_country` | Country of the imprint read: England, Scotland, Ireland, Wales, US, Canada; `Britain` when the imprint does not say which. Replaces `country` (ISO-style) and `strand_d2/attributes.country_pub` |
| `channel` | Strand D: channel of transmission into English |
| `notes` | Free text. Merged rows prefix each source's note with its table, e.g. `[works]` |
| `checked_on` | Date of the last read |

**Merged rows.** Eleven editions were recorded in more than one table (Bouillet 1842 in three). The slot vector comes from the best-verified source. On a tie the strand row wins, but a value the other source had and the winner left blank is kept, because a blank in a strand row can mean "not recorded". Every disagreement is in `data/reconciliation/conflicts.csv`.

**Ledger.** `data/ledger/ledger_print.csv` is still hand-coded in `scripts/ledger_code_corpus.py`, with a richer cell vocabulary (`n` named, `x` excluded, `(7)` aside). `data/reconciliation/ledger_map.csv` maps each of its 78 rows to a `work_id` and lists slot disagreements. Its vocabulary now has counterparts in `claims.csv` (`unnumbered`, `absent`, count `aside`), so it can be generated from the claims; not yet done.

### Shorthand notation

Expedition code followed by the ordinal: `C 4, D 5, F 6, L1 7, L2 8`. A plus sign means two expeditions counted as one: `D+F 5`. Quotations follow in double quotes. Anything else is free text and goes to hand-coding.

An ordinal in parentheses is an alternative count the same source gives: German Wikipedia's navbox is `F 5 (6), L1 6 (7), L2 7 (8)`.

## claims.csv (the numbering record)

One row per assertion a work makes about the numbering of the crusades. Since 2 December 2026 this is the record; converted from v1 by `scripts/migrate_v2.py`. Add or correct claims here, then run `scripts/derive_from_claims.py`. New claims take the next free `claim_id`; ids are never reused.

| Field | Meaning |
|---|---|
| `claim_id` | `c00001` … Stable |
| `work_id` | The work (edition read) |
| `count` | `main` = the work's own count. `alt`, `alt2` = a parallel count printed in the same work (Chepmell 1857's nine in parentheses beside Gibbon's seven; Adams 1883's narrative against its tables). `reported` = a count the work attributes to others ("sometimes called the Ninth"). `aside` = an ordinal used once, outside the work's count (Howells 1896's "Ninth Crusade" for 1202–04) |
| `referent_id` | What the claim is about, from `referents.csv` (since 12 December 2026; was `expedition_id`). One of the thirteen expedition codes, or an R-code: an `author_defined` bundle (one claim for "the sixth" = D + F + B), an `event` with no standard code, a `unit` inside one expedition, or a `series` behind a bare total. Blank when the referent is not identified (then `referent_text`) and for totals whose series is not recorded |
| `claim_type` | `ordinal` (this expedition is the Nth); `unnumbered` (named in a numbered sequence, no number); `included` (told inside another expedition, named in `shared_with`, with no number of its own); `absent` (the account was read and the expedition is not there); `unread` (the entry for this ordinal exists but was not read: a known gap); `total` (the work says there were N crusades); `relative` (an ordinal counted inside a smaller frame than the series, such as one person's expeditions or one century's: Mosheim 1755's 'Primam ... Alteram' for C and D in saec. XIII; it fills no slot) |
| `ordinal` | Integer. Required for `ordinal`, `total` and `unread` |
| `label` | `last` when the work calls it the last crusade ("huitième et dernière", "the Ninth and last") |
| `shared_with` | For `included` claims, the container. For a claim on an `author_defined` referent, the expeditions it comprises, `;`-separated: a check column kept for one release, then dropped. Blank otherwise. A bundle is never coded as several claims tied by `shared_with` any more |
| `referent_text` | The referent in the coder's words. Required when `referent_id` is blank: not identified ("one of 'the last four expeditions' (after 1212), not identified") or unverified. Kept as a description on the rows converted to referents on 12 December |
| `phrase` | The wording as printed. Short; post-1930 works a few words only |
| `locator` | Page, section, entry or contents line |
| `evidence_scope` | `claim` = `phrase`/`locator` support this row. `work` = the row inherited the book-level evidence (`works.quote`, `pages`) at the v2 conversion; the gap is counted, not hidden |
| `verification_level` | As in works.csv, for this claim |
| `checked_on`, `coder` | Date; who coded it (blank = not recorded, all v1 rows) |
| `notes` | Free text; `v1 …` notes record what the conversion did |

Rules checked by `validate.py`: an `ordinal` claim needs `referent_id` or `referent_text`; `unnumbered`, `absent` and `included` claims need a standard `referent_id`; a `total` points at a `series` referent or at none, and only a total points at a series; `shared_with` on a bundle claim equals its `comprises` links, and appears elsewhere only on `included` claims; no expedition gets the same ordinal twice in one count once bundles are expanded; no duplicates.

## referents.csv and referent_links.csv (schema option 2, 12 December 2026)

What a claim can point at. Converted by `scripts/migrate_referents_2026_12_12.py`; edit by hand from now on. New referents take the next free R-code; ids are never reused.

| Field | Meaning |
|---|---|
| `referent_id` | The thirteen expedition codes (kind `standard`; dates must match `expeditions.csv`), or `R0001` … |
| `kind` | `standard`; `author_defined` (a grouping or split one author made: Moréri's sixth = D + F + B, Hübner 1697's fourth = F + L1); `event` (no standard code: 1101, the Albigensian crusade, the crusade projected at Lyon in 1274); `unit` (a part of one expedition: Barbarossa's and Richard and Philip's parts of the Third); `series` (the crusades behind a bare total: Jurieu's eight) |
| `label`, `start`, `end` | Plain name and years |
| `theatre` | `levant`, `egypt`, `constantinople`, `iberia`, `languedoc`, `tunis`, `aegean`, `balkans`. Blank for bundles (see their links) |
| `target` | `muslims`, `christians`, `heretics` (replaces the note tag `[R:target=...]`) |
| `defined_in` | The work that makes an `author_defined` or `series` referent. One author_defined referent per work, count and ordinal: two works with the same bundle get two referents |
| `notes` | |

`referent_links.csv`: `referent_id`, `relation`, `other_id`, `notes`. `comprises` (a bundle and the expeditions in it; at least two), `part_of` (a unit and its expedition; required for units), `overlaps` (partial overlap, no containment), `same_as` (an author_defined referent that turns out to equal a standard one).

How bundles reach the slot tables: a claim on an `author_defined` referent fills the slot of every standard expedition it `comprises`, with `shared_with` = the others (`scripts/referents_lib.py`, `expand`). Claims on events, units and series fill no slot. In SQL, the `claim_exp` view in `docs/QUERIES.md` does the same.

`reconciliation/claim_merges.csv`: the 129 claims retired when the bundles became single claims, with the claim that replaced each.

## numberings.csv and numbering_profile.csv (derived)

Both written by `scripts/derive_from_claims.py`; never edit them.

`numberings.csv`: one row per expedition numbered by an ordinal claim of the `main` count, all thirteen expeditions (v1 had only the eight slots), bundles expanded. `work_id`, `expedition_id`, `ordinal`, `shared_with` (`;`-separated), `source` (the `claim_id`), `referent_id` (the expedition itself, or the bundle that comprises it).

`numbering_profile.csv`: one row per work with claims. `fourth_identity`, `fifth_identity`, `edward_status`, `ninth_referent` with the values of the D2 protocol (rules 2 and 3, listed under Strand D2 below), computed by the rules in the script header; `counts` (which counts the work has), `highest_main_ordinal`, `stated_total`. Blank fourth or fifth = not read (the work was read only for the ninth, or an `unread` claim covers that ordinal); blank Edward = no claim on E.

## agents.csv and work_agents.csv

`agents.csv`: one row per person or organization. `agent_id` (slug, surname first), `name`, `kind` (`person`, `organization`), `wikidata` (QID, blank where no confident match; the matches and their evidence are in `data/archive/2026-12-pre-v2/wikidata_matches.csv`), `notes`.

`work_agents.csv`: `work_id`, `agent_id`, `role` (`author`, `editor`, `translator`, `reviser`, `continuator`, `compiler`), `attribution` (`stated` on the title page or in the text; `attributed` from a catalog, the earlier paper or inference), `seq` (order on the title page). `works.author` stays as transcribed.

## citations.csv

`citing_work_id`; exactly one of `cited_work_id` (when the record says which edition) and `cited_agent_id` (when it names only the author); `relation`; `relation_note` (the recorder's wording; all v1 wording is kept here); `evidence`; `confidence` (`documented`, `inferred`, `untested`).

`relation`: `cites` (formal citation, footnote, entry), `names` (mentioned, praised, assessed), `quotes`, `bibliography`, `reading_list`, `follows` (declares it follows or adopts: "chiefly based on", "nous avons adopté la division"), `copies` (shared wording or errors, undeclared), `abridges`, `reprints`, `revises`, `same_author`, `same_series`, `parallel` (same count, copying not shown).

## stemma.csv

Textual descent between reference entries and their copies. `child_work_id`; `parent_work_id` or `parent_agent_id` or, when no parent is identified, only `parent_text` ("unknown", "none: earliest witness read", "independent of Bouillet's text"); `parent_text` also names the part used ("frame", "opening"); `basis` (`documented`, `inferred`); `evidence`. A work with two parents has two rows.

## Wikipedia tables (data/wikipedia/)

Separate from works.csv: a Wikipedia page is a moving text, so its rows are revisions, not editions. Full field lists in `data/wikipedia/README.md` (not yet committed; see the research log).

| File | One row per |
|---|---|
| `yearly_counts.csv` | page and 1 July sample (revision in force), with `highest_ordinal`, `count_family`, `stated_count`, `numbering_shorthand`, `barons_named`, revision link |
| `article_creation.csv` | article or template: first revision, first real article revision, title at creation |
| `title_moves.csv` | page move, with `kind` (`rename_numbering`, `rename_other`, `capitalization`, `numeral_form`) |
| `ordinal_titles_2026.csv` | ordinal title in each language and what it is now |
| `key_edits.csv` | dated edit that changed a count, title or coverage |
| `count_statements.csv` | explicit count stated in the text, with sample range |

`count_family`: `nine`, `eight`, `german_seven`, `german_seven_bracketed`, `partial`. Here `german_seven` labels German Wikipedia's count (Damietta and Frederick II one fifth); the print family of the same shape is `frederick_fifth_seven`.

## Fields added 10 November 2026 (search protocol, step 1)

Added to `works.csv` and used in every new table. Existing rows get them as they are re-checked.

| Field | Meaning |
|---|---|
| `enumerates` | `yes` (numbers the crusades), `no` (names or narrates only), `partial` (one or two ordinals in passing) |
| `stated_count`, `stated_phrase` | Moved to `claims.csv` on 2 December 2026: a stated total is a `total` claim; the phrase that marks the top of a count is the `phrase` of that claim |
| `census_frame` | The closed frame the row belongs to: `strand_a_fr_en`, `strand_a_de`, `roots_1675_1771`, `strand_b_fr_1800_1842`, `strand_b_de_1780_1860`, `strand_c_sweep`, `strand_d_en`, `panel_1770_1930`, `school_series`, `d2_*` (Strand D2), and for Strand E `e_canon`, `e_chronology`, `e_school`, `e_reference`, `e_reference_gaps`, `e_pre1639`, `strand_e_sweep`; `strand_c_gallica` (the 12 Dec 2026 Gallica sweep); `michaud_editions` (Michaud's *Histoire des croisades* across its editions, 4 Dec 2026). Blank if found outside any frame |
| `scheme_family` | One of the codes below |
| `signature_match` | `modern`, `near_modern` (three or four of the five signature slots right) or `no` |
| `differing_slots` | For anything but `modern`, the signature slots that differ (fourth, fifth, sixth, seventh, eighth) |

### Signature (frozen; protocol section 2)

Modern eight = fourth 1202–04; fifth 1217–21 (Andrew of Hungary and/or Damietta); sixth Frederick II 1228–29 counted on its own; seventh Louis IX 1248–54; eighth Tunis 1270 and the last number. No number for Henry VI, the Barons' Crusade or Edward. Fourth = 1204 together with sixth = Frederick II separates it from every rival.

### scheme_family codes

| Code | Slots | Example |
|---|---|---|
| `modern_eight` | C 4, D 5, F 6, L1 7, L2 8 | Bouillet 1842 |
| `near_modern` | three or four signature slots right | Schöll 1830 (eighth unnumbered) |
| `moreri_eight` | H6 4, C 5, D+F(+B) 6, L1 7, L2 8 | Moréri, Trévoux, Chambers, EB2–8, Courtin |
| `moreri_eight_variant` | Moréri slots with a different sixth | Saint-Allais 1816 (sixth = 1217) |
| `nine_F7` | H6 4, C 5, D 6, F 7, L1 8, L2 9 | Rees c. 1808 |
| `nine_H6` | Henry VI fourth, running to nine | Cox 1874, EB9 |
| `nine_B7` | C 4, D 5, F 6, B 7, L1 8, L2 9 (the modern eight with the Barons' crusade seventh) | Universal Self-Instructor 1882, Gay's 1891 |
| `nine_E9` | C 4, D 5, F 6, L1 7, L2 8, E 9 (the modern eight with Lord Edward's crusade ninth on its own) | Columbia Encyclopedia 2nd ed. 1950, New Columbia 1975 (added 14 December 2026, Strand J session 2) |
| `barons_sixth` | C 4, D 5, B 6, L1 7, L2 8 | Proctor, American Cyclopaedia |
| `larousse_eight` | D 4, F 5, B 6, L1 7, L2 8 (C unnumbered) | Larousse 1869 |
| `german_six` | D 4, F 5, L1 6 | Brockhaus 1817/1819 (4th ed.), Americana 1830, Brockhaus 1837 |
| `gibbon_seven` | C 4, D 5, L1 6, L2 7 (F unnumbered) | Gibbon 1788, German Gibbon 1791, Herder 1792, Collin 1818 |
| `frederick_fifth_seven` | C 4, F 5, L1 6, L2 7; Andrew/Damietta named but unnumbered, or merged into the fifth (D+F 5) | Paris programme 1820, Fiedler 1834 (base form); *Handbuch für Schule und Haus* 1835 (merged form) |
| `frederick_fifth_seven_variant` | Frederick-fifth seven with other merges | Penny Cyclopaedia 1837 |
| `barons_sixth_variant` | Barons'-sixth count with other merges | Johnson's Universal Cyclopaedia 1893–99 |
| `other` | A scheme with no code; say what it is in `notes` | Stein atlas 1842 universal table (F 4, L1 5 "letzter"); Schneller 1810; Cammerer 1828 |
| `stated_only` | a total, no slots | Basnage's Furetière 1701, EB1 1771 |
| `none` | no ordinals beyond the first | Encyclopédie 1754, Haydn 1844 |

`frederick_fifth_seven` was `german_seven` until 27 November 2026. It was renamed because the scheme is attested in the official Paris programme of 1820, fourteen years before the earliest German witness found (Fiedler 1834). (Strand H, 15 December 2026: Frederick II as the fifth is older in German print, but inside `german_six`, with the 1217 expedition fourth and 1202–04 not counted: Brockhaus 1817–19, and a D-fourth already in 1813. The C-fourth form, `frederick_fifth_seven` proper, is still first in German at Fiedler 1834.) A partial row is placed here by C 4 with F 5 only when the work is not read further; Gregory 1790 (C 4, F 5, L1 6 in a chapter argument, Damietta absent from the text, Tunis unnumbered) was read in full and is coded `other`. It is named for its defining slot, as `nine_F7` is. The Wikipedia `count_family` labels `german_seven` and `german_seven_bracketed` are unchanged: they name the count German Wikipedia uses, not the print family.

A row that stops short of the full scheme takes a family code only when its numbered slots are diagnostic. F 5 with C 4 places a row in `frederick_fifth_seven` (Weber 1847–49, which stops at five). L1 6 alone does not, because `gibbon_seven` and `frederick_fifth_seven` share it.

## Strand A tables (data/strand_a/)

(Until 28 November 2026 each strand had its own entry table with the fields below; those rows are now in `works.csv`, and the fields carried over unchanged. The description is kept for the archived copies.)

`entries.csv`: one row per edition read of a dictionary or encyclopedia entry. Fields: `entry_id` (`sa-<year>-<slug>`), bibliographic fields, `headword`, `access` (how it was read), `url`, `verification_level`, `title_page_checked`, the fields above, one column per expedition code (`H6`, `C`, `D`, `F`, `B`, `L1`, `L2`, `E`) holding the ordinal, `highest_ordinal`, `organized_by` (dates, pontificates, numbered sections, chronological table, leaders), `stemma_parent`, `parent_evidence` (documented by shared wording, or inferred), `quote` (original language, under 50 words), `notes`, `checked_on`. Two expeditions with the same ordinal were counted as one.

`not_reached.csv`: works and editions in the frame not yet read, with the reason.

`data/search_log.csv`: one row per search (date, corpus, query, date filter, hits, hits examined, works added, searcher). Negative searches stay in.

## Strand D2 tables (data/strand_d2/)

English print 1800–1945. Protocol: `notes/strand-d2-protocol.md` (with its amendments). The D2 fields stay in their own 1:1 table rather than in `works.csv` (decided 2 December 2026: they are blank for half the corpus). Since v2 the four numbering codes are derived (`numbering_profile.csv`) and the country is `works.pub_country`.

`frame.csv`: the census frame. `frame_id` (R reference, S school, P popular, H scholarly, C church and national), `frame`, `country`, `genre`, `author`, `title`, `editions_targeted`, `existing_work_ids`, `status` (`to_read`, `read`, `partial`, `not_reached`, `merged`), `notes` (`added_during_reading` for targets found while reading).

`attributes.csv`: one row per English row of `works.csv`, keyed by `work_id`.

| Field | Values |
|---|---|
| `frame_id` | The frame target the row answers; blank if found outside the frame |
| `author_origin` | The author's country, where known |
| `read_scope` | `ninth_only` = read only for the ninth; blank otherwise |
| (derived) `fourth_identity` | In `numbering_profile.csv`. `H6`, `C`, `both`, `none`, `other`; blank if not read (protocol rule 2) |
| (derived) `fifth_identity` | `C`, `D`, `D+F`, `F`, `none`, `other` (including a fifth that is not identified); blank if not read |
| (derived) `edward_status` | `absent`, `named_unnumbered`, `inside_last`, `ninth_with_tunis`, `ninth_alone`, `other_number`, `last_unnumbered`; blank if no claim on E (protocol rule 3) |
| (derived) `ninth_referent` | `tunis`, `tunis+edward`, `edward`, `other` (the claims say what), blank |
| `gibbon_cited` | `none`, `footnote`, `bibliography`, `named_in_text`, `quoted`, `preface`, combinations joined by `;`, `unchecked` (protocol rule 5) |
| `gibbon_edition` | The edition cited, or `unspecified` |
| `gibbon_numbers` | Computed: `all`, `some` or `none` of the row's C, D, L1, L2 slots agree with Gibbon's (C 4, D 5, L1 6, L2 7); blank if the row has none of them |
| `sources_named` | Modern authorities named, `;`-separated (protocol rule 6) |
| `numbers_follow` | `moreri`, `michaud_mills`, `gibbon`, `german`, `french_school`, `modern`, `own`, `unclear`, then `;documented` or `;inferred` |
| `checked_on`, `notes` | Date; "derived from slots; not re-read in D2" marks the 44 derived legacy rows |

Derived tables, written by `scripts/d2_analyses.py` (do not edit): `fourth_by_decade.csv`, `fourth_pivot.csv` (decade by genre, with the H6 share of decided rows), `fourth_series.csv` (edition by edition for the main series), `gibbon_table.csv`, `edward_timeline.csv`, `edward_firsts.csv`, `conversation_edges.csv` (`numbers_vs_cited`: `agrees`, `partly agrees`, `disagrees`, `no shared slot`), `national.csv`.

Hand-built records: `census_archiveorg_titles.csv` (archive.org items titled crusade(s)/crusaders, 1800–1945, merged by work: `first_year`, `last_year`, `copies`, `author`, `title`, `identifier`, `kind`, `status`, `work_id`) and `ninth_crusade_hits_by_work.csv` (every "ninth crusade" item to 1945 grouped by work: `referent` = `L2+E`, `L2`, `L1`, `E`, `B`, `G10` (Gregory X's projected crusade), `post-1272`, `other`, `list`, `metaphor`, `modern`, `mixed`, `unclear`; `basis` = `context` (read around the phrase) or `classifier`).


## reasons/reasons.csv: kind

`statement_of_custom`, `correction`, `exclusion`, `inclusion_note`, `disclaimer`, `convenience`, `continuity`, `rejection`, `silent_inclusion`, `silent_exclusion`, `alternative_reckoning` (a work names another count beside its own: Chepmell 1857, Adams 1883), `attribution` (names the source of a count: Bouchitté 1836), `explanation` (explains why a count runs as it does: Barker 1911, Procter).

## Work note template (notes/works/<work_id>.md)

```
# <label>

- Edition checked:
- Link:
- Verification:

## Numbering
## Quotations
## Sources cited by the author
## Notes
```
