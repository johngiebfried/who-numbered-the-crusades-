# Strand F protocol: before Miraeus, c. 1450–1675 (with a medieval check)

Drafted and frozen 5 December 2026, with the author's decisions in section 11. Changes from now on go in the amendments list at the end, dated. Strand E's protocol (`notes/strand-e-protocol.md`) applies wherever this one is silent.

## 1. Question

Is Miraeus's ten (*Fasti Belgici et Burgundici*, Brussels 1622) the first printed numbered series of the crusades? If it is not, where did printed counts begin, in which kinds of books, and did they come from late medieval numbering?

Strand E found Miraeus through a citation (Besold 1636), not by ordinal search. Ordinal search gets worse before about 1620: Latin, Gothic type and abbreviations make the OCR poor, and the unit noun is not yet settled. This strand therefore does not rely on blind search. It reads a frame of the genres that had a reason to list past crusades in order. It follows citations backward from every witness that numbers. It runs a blind sweep only on corpora of keyed text, as a control.

## 2. What was known before drafting

These results are in hand and are flagged `prior_known`:

- **Miraeus 1622**: ten numbered *Cruciatae expeditiones*, keyed to popes, with 1101 second and Henry VI fifth. The 1638 *Origines equestrium* repeats it. The 1609 first edition has no crusade chapter in its text layer (OCR and index only).
- **Besold 1636**: copies Miraeus and cites him.
- **Fuller 1639**: Miraeus's slots with the third split.
- **Calà 1660**: quotes "quinta expeditio" for Henry VI.
- **Negatives:** Herold 1549, Reineck 1584 and Bongars 1611 number nothing outside their medieval texts. Du Préau 1573 was not found. Hofmann 1677 and Pufendorf 1682 are negative.
- **The Strand E sweep, 1600–1750**: no crusade ordinal with *Cruciata*; Latin ordinals with *expeditio* are mostly other wars.

## 3. Hypotheses and what sinks them

**F1. Miraeus is not first.** A printed numbered series of three or more crusades exists before 1622.
- Sinks it: the whole tier 1 frame read and every citation chain closed (section 6), with no numbered series before 1622.

**F2. Papal origin.** The earliest counts are organized by pontificate and appear first in papal histories, curial writing or crusade bulls. Miraeus's "sub Innocentio III", "sub Honorio III" form suggests this.
- Sinks it: the earliest witness before 1622 is not keyed to popes, or the papal-history genre (frame `f_papal`) numbers at a lower rate than any other genre.

**F3. Precedent lists.** Crusade and Turkish-war writing of 1453–1600 lists earlier crusades as precedents. Ordinals appear where such lists are made.
- Sinks it: the precedent lists in `f_turk` number in fewer than 10% of the works that contain a list, and the first ordinals turn up in another genre.

**F4. Medieval inheritance.** Late medieval writers already numbered *passagia*, and print took the habit from them.
- Sinks it: none of the texts in the medieval check (`f_medieval`) numbers three or more expeditions. Or the earliest printed count matches no medieval count in its slots.

**F5. Confession.** This continues the Strand E amendment: Catholic numbering comes before Protestant.
- Sinks it: an earliest Protestant witness older than the earliest Catholic one.

**F6. Count noun.** Ordinals attach to a unit noun for one expedition (*expeditio*, *passagium*, *profectio*, *Zug*, *Heerfahrt*, *voyage*, *passaggio*) before *cruciata* or *croisade* is used as a count noun. No ordinal attaches to the enterprise as a whole (*bellum sacrum*, *Gesta Dei*).
- Sinks it: ordinals attached to a collective in more than 10% of ordinal claims; or *cruciata* or *croisade* numbered before any other unit noun in the same language.

Rates are descriptive and are read with their N.

## 4. Frames

The frames are built from catalogs **before** any reading. Each frame has seeds (known titles) and catalog queries. All are recorded in `data/strand_f/frame.csv`, with the same columns as Strand E's frame.

| Frame | What | Seeds (examples, not exhaustive) |
|---|---|---|
| `f_papal` | Lives and chronicles of the popes; church annals | Platina (1479 and later editions), Panvinio's continuations, Ciaconius (1601), Baronius's *Annales* (to 1198), Bzovius's continuation (1616–), Genebrard's *Chronographia* |
| `f_turk` | Crusade and Turkish-war writing that recites earlier crusades: orations, bulls, exhortations, *Türkenbüchlein* | Pius II's orations and *Ezechielis* bull (1463), Bessarion, Accolti's *De bello a Christianis contra barbaros gesto*, the Lateran V crusade texts, *Türkenschriften* of 1520–1600 (VD16) |
| `f_sources` | Printed editions, translations and collections of the crusade narratives, and "holy war" histories | Robert the Monk (1472 on), William of Tyre (Basel 1549; Pantaleon's German 1574), Reuber (1584), Bongars (1611), Paolo Emilio, Gretser's *De Cruce* (1598–1605; Miraeus refers readers to it) |
| `f_orders` | Histories and statutes of the military orders | Bosio's history of the Hospitallers (1594–1602), Hospitaller statute editions, Templar and Teutonic histories, Mendo, Favyn (1620) |
| `f_calendar` | Calendars, fasti, martyrologies and festival books with a memorial of the taking of Jerusalem | Molanus's Usuard (1568), Baronius's *Martyrologium* (1586), Belgian and French *fasti*, Ferrarius |
| `f_chronicle` | Universal and national chronicles, especially those with chronological tables | Schedel (1493), Nauclerus, Carion and Melanchthon, Funck, Sleidan's *Four Empires*, Gilles, du Haillan, Holinshed, Stow |
| `f_medieval` | Medieval check, c. 1290–1450 (section 7) | Sanudo's *Secreta*, Giovanni Villani, Pipino, Hayton, Burchard, Fidenzio of Padua, Pierre Dubois, Philippe de Mézières |

Catalog queries, logged in `data/search_log.csv` with hit counts:

- **ISTC and the Gesamtkatalog der Wiegendrucke**, for incunabula: by seed author and by title words (*Hierosolym*, *Terra Sancta*, *Turc*, *cruciat*, *passag*, *expeditio*, *pontific*).
- **USTC**, for 1450–1650: the same title words plus *bellum sacrum*, *recuperatio*, *Saracen*, *crois*, *crociat*, *voyage*, *Türck*. Its subject classes are used for history and religion.
- **VD16 and VD17**: *Türck*, *Jerusalem*, *Heerfahrt*, *Meerfahrt*, *Creutz*, *Zug*.
- **EDIT16**: *crociat*, *Terra Santa*, *Turco*, *passaggio*.
- **ESTC, the CCFr and the BnF catalog**, as they can be reached.

Catalogs that block scripted queries are logged as not reached. They go on the author's list for manual searching; no bot checks are passed.

**Tiers.** Tier 1 contains every seed plus every catalog hit whose title or contents promise a list of crusades or a chapter on the holy war; it is read in full. Tier 2 is a seeded random sample of 10 per frame (`random.Random(20261206)`) from the remaining catalog hits. Tier 3 is listed and unread, as in Strand E.

## 5. Coding

All rows go into `claims.csv` under data model v2, with the Strand E companion tables (`claim_loci`, `claim_attrs`, `work_attrs`, `divisions`) in `data/strand_f/`.

- `census_frame`: the frame values above. `strand_f_citation` is for works reached only by following a citation; `strand_f_sweep` is for works found only by the keyed-corpus sweep. Neither counts in the frame rates.
- `research_pass`: `strand_f`.
- New `register` values: `papal_history`, `propaganda` (orations, bulls, exhortations), `calendar`, `source_edition`. Existing values are kept where they fit.
- `naming_mode` adds `passagium` for a passage named only as a *passagium generale* or *particulare* with a date or a leader.
- **Every ordinal claim before 1622 is checked on the page image.** Gothic type and abbreviations make OCR unreliable. OCR alone may find a claim but cannot confirm one.
- **Person-relative ordinals** ("secunda eius expeditio" of Louis IX, Fleury's "seconde croisade de saint Louis") are coded with a new `claim_type` value, `relative`. They do not count as numbering the crusades.
- **The army waves of the First Crusade** ("prima ... quinta expeditio" under Peter, Walter, Gottschalk) are coded as `other_referent`, not as crusade ordinals.
- **Lists without ordinals** (a dated or papal sequence of crusades with no numbers) are recorded with `unnumbered` claims and `naming_mode`. They are the denominator for F3 and the raw material a later author could have numbered.

Strand E's evidence rules hold: date the edition read; write "attested in X", never "invented by X"; translations say so; log every search, negatives included.

## 6. Citation chains: rules and stopping

**Start nodes.** Every witness up to 1700 that numbers three or more crusades. Today these are Miraeus 1622, Besold 1636, Fuller 1639, Maimbourg 1675, Moréri 1689 and Lenfant 1724, the last for his early sources.

**Step.** Every source a start node names in or near its crusade passage goes into `citations.csv`, with the phrase. Each cited source that is in print is read at its crusade passage. If it numbers, it becomes a node in turn.

**Stopping rules:**

1. A branch ends at a source that does not number and lists no crusades in order.
2. If a source was cited for the list itself ("Gretserum ... consulat", "qui decem Cruciatas ... recenset") and does not number, its own sources are still checked one hop further.
3. A medieval source ends the print chain and passes to `f_medieval`.
4. A source that cannot be found online is logged as `not_reached`, and its branch stays open on the author's list.

**Output.** `data/strand_f/chains.csv`: one row per edge, with `from_work`, `to_work`, `cited_phrase`, `to_numbers` (yes/no/not_reached) and `hop`. The chain is a stemma of the count, separate from the citation table's other uses.

## 7. Medieval check (`f_medieval`)

A small closed frame of about 15 texts from c. 1290–1450 that plan, recount or compare crusades. These are the recovery treatises and some chronicles; each is read in a modern edition or in its first printed edition.

The question is only whether any of them numbers three or more expeditions, and with which unit noun: *passagium*, *passaggio*, *viagium*, *expeditio*. A positive result goes to F4 and to a comparison of slots with the first printed counts. Manuscripts are out of scope: this check stays a stated limit, not a census.

## 8. Blind control: keyed-text corpora

These corpora are typed rather than OCR'd, so the sweep can use full patterns:

- EEBO-TCP, through EarlyPrint or the TCP files, for English to 1700.
- CAMENA and Corpus Corporum, for neo-Latin.
- The Deutsches Textarchiv, for German.
- MDZ full text and archive.org full text, for 1450–1650, as an OCR control. Every hit there is checked on the page image.

Query families:

- Ordinals 2–10 combined with each unit noun, in Latin, German, Italian, French and English.
- A date-anchored pattern: the year 1101 within 40 characters of *secund-*, *alter-*, *second-*, *ander-* or *zweit-* (the signature of the Miraeus family).
- The year 1195 near *quint-*, *fünft-* or *fifth*.

The sweep runs before the frame is read, without a list of expected authors, like the Strand E sweep. Its hits are triaged into `data/strand_f/sweep_hits.csv`.

## 9. Analyses

1. **Earliest attestation** of a numbered series, by genre and language, with the frame denominators (F1, F2, F3).
2. **The chain stemma** of the Miraeus family, and of any other family found, with slot agreement along each edge (F1, F4).
3. **Rates of numbering** by frame among works that list crusades (F2, F3).
4. **Unit-noun timeline**, extending Strand E's analysis 4 back to 1450 (F6).
5. **Confession** of the earliest witnesses (F5).
6. **A one-page verdict**: what Strand F changes in the account of where counting began.

## 10. Order of work

1. **Session 0, the frame.** Seeds and catalog queries, written to `frame.csv`. Run the keyed-corpus sweep in the background. The author handles any catalogs that block scripts.
2. **Session 1, the leads in hand.**
   - Close Miraeus's chain: Gretser's *De Cruce*, Divaeus, Robert of Mons, and the "Ioannes Scholasticus Santensis" he names.
   - Read the papal histories: Platina, Panvinio, Ciaconius, Bzovius.
   - Put the 1609 *Origines* on the page.
3. **Session 2.** `f_turk` and `f_sources`.
4. **Session 3.** `f_calendar`, `f_orders` and `f_chronicle`.
5. **Session 4.** The medieval check, then sweep triage.
6. **Session 5.** Analyses and the findings note.

## 11. Decisions of 5 December 2026 (author)

1. **Window:** 1450–1675. Strand E takes over at 1675.
2. **Medieval check:** a closed frame of about 15 texts (section 7).
3. **Catalogs:** Claude builds the frame from the seeds and from every catalog that can be reached. Catalogs that block scripted queries go on a list of queries for the author, and the gaps are stated in the frame.
4. **Tier 2:** 10 per frame.
5. **Vocabulary approved:**
   - the `relative` claim type;
   - the registers `papal_history`, `propaganda`, `calendar` and `source_edition`;
   - the naming mode `passagium`.
6. **The schema is not redesigned yet.** The author expects early print to force a redesign of the project schema, but more cases come first. Until then, every case the schema handles badly goes into `notes/schema-oddities.md`, with the work, the problem and the workaround used.

## Amendments

**1. 8 December 2026: what Strand E's close adds (before Session 0).**

1. **More known results.** These are added to section 2 and flagged `prior_known`:
   - Hübner, *Kurtze Fragen aus der Politischen Historia*, Theil I, first edition (Leipzig: Göze, 1697), pp. 597–598: four "Haupt-Expeditiones". The fourth is Frederick II's, "welchen hernach ... Ludovicus IX. weiter fortsetzte". The Gleditsch edition of 1698 counts five.
   - Schoonebeek, *Historie van alle ridderlyke en krygs-orders* (Amsterdam 1697) has the 1101 expedition before Louis VII's "derde kruisvaart" (Miraeus's start) and counts to an eleventh, with Las Navas sixth.
   - Mézeray's *Abrégé* (1676) calls 1101 "une seconde croisade".
   - Daniel's "cinq grandes Croisades, où la France eut toujours plus de part" (1722 and 1729 editions read) is a count of a subset.
   - The Italian *Gran teatro storico* (1722) adds "capitale" to the margins of the French *Grand théâtre historique* (Leiden 1703), which translates a German original that has not been identified.
2. **More start nodes (section 6).** Hübner 1697 and Schoonebeek 1697 are added. Both number three or more crusades and are older than 1700. Schoonebeek is in the Miraeus family by the 1101 signature. Hübner's sources are unknown, and his "Haupt-" ranking is the lead.
3. **Rank words as a lead for F4 and F6.** Three counts from 1636–1697 rank their series: Besold's "quarta expeditio generalis", Hübner's "Haupt-Expeditiones" (counted against the lesser fleets "fast kein Jahr"), and later the Italian "crociate capitali". The late medieval distinction between *passagium generale* and *passagium particulare* is a possible ancestor. Each frame records whether a work ranks expeditions, and the sweep (section 8) adds a family of rank words: *generalis*, *general-*, *Haupt-*, *principal*, *capital*, *grand*, *magn-* within 30 characters of a unit noun. This is a lead, not a new hypothesis. F4 and F6 stand as written.
4. **Edition changes.** Hübner's count changed between 1697 and 1698. Where a frame work had more than one edition before 1675, read the first and the last edition before 1675 at the crusade passage, as a minimum. Each edition with different numbers gets its own work row (schema-oddities 17).
5. **Access, as learned in Strand E.**
   - The MDZ (Bavarian State Library) can be reached by script. Its holdings cover much of VD16 and VD17.
     - IIIF manifests: `https://api.digitale-sammlungen.de/iiif/presentation/v2/bsbNNNNNNNN/manifest`. The metadata gives the date and extent.
     - Search inside a volume: `https://api.digitale-sammlungen.de/iiif/services/search/v1/bsbNNNNNNNN?q=...`. It returns canvas numbers and context.
     - Page images: `https://api.digitale-sammlungen.de/iiif/image/v2/bsbNNNNNNNN_NNNNN/full/,1600/0/default.jpg`.
     - The site search (`www.digitale-sammlungen.de/en/search?query=...`) works in the browser pane after a few seconds' load.
     - Many MDZ volumes are mirrored on archive.org as `NNNNNNNNbsb`.
   - archive.org IIIF refuses requests above 100% scale. Use `/full/max/`, a width no larger than the original, or a `pct:` crop. Its in-volume full-text index (`inside`) is incomplete on many items. Find the leaf by text offset (position ÷ text length × image count), then check the images on either side.
   - For OCR of long s and Fraktur, write regexes with `.` in place of s/ſ/f and of accented vowels (`.ech.te`, `Cinqui.me`), and collapse whitespace before matching.
   - Gallica, HathiTrust and Google Books are behind bot checks. Log them as not reached and put the query on the author's list.
   - The browser helpers are in `scripts/browser/strand_e.js` and `strand_e_session2.js` (`adv`, `fts`, `iaMeta`, `iaText`, `inside`, `scan`, `bg`). Long jobs go through `bg()`, because a call over about 45 seconds times out.
6. **Schema sequencing.** The schema rework is scoped in `notes/schema-rework-scope.md`: option 1 is claim qualifiers, option 2 is referents. Session 0 codes no claims and can run on the current schema. If the reworked schema is not on the branch when Session 1 starts, code under the current schema with a rerunnable session script, as in Strand E. Write every qualifier, author-defined grouping and edition link into the claim notes in a fixed form (`[Q:rank=Haupt]`, `[R:comprises=F+L1]`, `[W:revises=<work_id>]`) so that the migration can parse them. Add each new kind of problem to `notes/schema-oddities.md`.
7. **Branch.** Pull requests #2–#9 form a stack that has not been merged into `main`. The `strand-f-early-print` branch predates the close of Strand E and is superseded. Branch `strand-f-early-print-s0` from `strand-e-eighteenth-century`, or from `main` if the stack has been merged by then.
