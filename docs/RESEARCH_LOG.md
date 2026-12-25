# Research log

Newest first. Findings in detail go in `notes/findings/`.

## 2026-12-22 — Data collection closed; version 0.9.0

`docs/HANDOVER.md`, `notes/findings/2026-12-22-handover-checks.md`. Script `scripts/add_handover_checks_2026_12_22.py`. PRs 38-47 merged. 1,003 works, 3,114 claims, 0 errors, 173 warnings.

1. **Mercier 1802 and Gin 1802** both count Henry VI as the fourth, so neither is Choiseul's "seven without Andrew".
2. **Koch 1771** read on page images: First Crusade 1096, not 1095.
3. 100 claims of 1750-1845 given wording and locator; no ordinal changed.
4. README, plan, interim conclusions and essay outline corrected: Choiseul-Daillecourt 1809 is the first print found with the modern eight, Desmichels 1823 the first school text.

## 2026-12-13 to 2026-12-22 — Sessions reported only in `notes/findings/`

This log was not kept in these days. In date order:

- **13-14 December:** Strand I session 2 (Italy 1870-1914); Strand J (1910-2001, with Austria).
- **15 December:** Desmichels page check; Anquetil 1805 (six, not eight); **French numeral sweep, which found Choiseul-Daillecourt 1809**; pre-Koch sweep; Strand H session 2; Ellenblum notes.
- **19-20 December:** chain from Mosheim to Desmichels; English 1800-1850 (Strand D3); French programmes 1820-1880; school and reference rates (Strand K); verification sample with blind second coding by Claude.
- **21-22 December:** Strand K gap fill, Italy and US; Restoration periodicals; Maclaine-Koch gap (dead end); Mamerot's rubrics; Gallica press search and leftovers; Wikipedia sub-project closed.

## 2026-12-12 — Gallica sweep and Michaud's editions entered; warnings triaged

`notes/findings/2026-12-12-gallica-sweep.md`, `notes/findings/2026-12-04-michaud-editions.md`. Scripts `scripts/add_gallica_michaud_2026_12_12.py` and `scripts/fix_warnings_2026_12_12.py`. 19 new works, 66 new claims; 536 works, 1,646 claims; 0 errors, 179 warnings (from 269).

1. **Gallica (Strand C):** Grillet 1788, Condillac 1782, Ségur 1821–22 (Moréri type); Koch 1807 and 1814 (Koch seven); Sismondi 1807 (D 5 *reported*) and *Histoire des Français* VI (C 4, D 5; volume date 1823? unchecked); Goffaux 1807 (Hénault six); Méhégan 1766 and Masson 1804, the Albigensian-fifth seven (new; `other`). "Desmichels first" holds on Gallica too.
2. **Strand E redates:** Hénault's six is in the 1744 first edition; Millot's C 4, L1 5 and the Fleury quotation are in the 1768 first edition; Gallica's Fleury t. XVIII is a 1720 Paris reissue (1716 Brussels stays earliest). Trévoux 1704 has the total of eight but not the list (added 1704–28). Furetière 1690 confirmed on the image: no total.
3. **Jurieu 1685** (*Préjugés légitimes*): a bare total of eight, four years before Moréri's article. Coded `total` 8, main count, `[R:slots=none]`. The sweep note called it the original of the English Jurieu (1687); it is a different book, corrected.
4. **Mamerot 1518** (Le Noir print): table of chapters on page images, no ordinals. Negative row; FS33 partial.
5. **Michaud:** rows for the 1822 first edition (H6 4, C 5, D+F+B 6, L1 7, L2 8; leaf locators in vols. 4 and 7), the 1849 Furne–Jouvet apparatus (H6 4, C 5, CH+D 6, F+B 7, L1+L2+E 8; body text as `alt`) and the German translation of 1831 (H6 4, C 5). Locators added to the Robson 1852 and Mame 1886 claims. `1811-joseph-francois-michaud`'s F 7 is not supported by any Michaud text (noted on the row and claim; not deleted).
6. **Warnings:** mechanical fixes only (title_page_checked blank → `no`, 74; off-vocabulary genres mapped, 11; highest_ordinal text, 3; tradition, 1; enumerates, 1). Left, needing judgement: `enumerates` blank (76), `genre` blank (62), `signature_match` 'yes'/'partial' (9), `enumerates` yes/partial with only a total (4: Trévoux 1740, Bouillet 1847, 1851, Hübner 1708), Dezobry n.d. `year_sort` (1); and two structural ones (reasons.expeditions_affected free text, 13; strand_b_frame.first_year free text, 14).

## 2026-12-09 (sixth part) — Strand F, Session 6 (medieval vocabulary lead)

`notes/findings/2026-12-09-strand-f-session-6.md`. Script `scripts/add_strand_f_2026_12_09f.py` (logs and frame notes only). No new works or claims.

1. **Nothing reached, nothing ruled out.** Mamerot's *Passages d'outremer* (1473–74; 88 chapters; Le Noir 1518 partial print) is not on archive.org or MDZ and Gallica sits behind a bot check (not passed). The *Mer des histoires* copies on archive.org have unusable OCR, so the zero ordinal hits mean nothing; the weak negative stands.
2. **Single-phrase full-text searches, 1100–1700:** *passagium generale* occurs only as an English legal term (Bracton 1569, Coke, Launoy), with no ordinal; *primum passagium* (Sozzini 1525) is a ship passage; no *secundum/tertium/quartum passagium*; no French *premier/second passage d'outremer*. Multi-phrase queries return zero on this engine.
3. **Vocabulary fit, from catalogs only:** the French tradition's unit is *passages faits par les François*, as in Lemaire. Not evidence of numbering.
4. **Treatises and Burgundian tracts not reached:** Thomas's *De passagiis*, Llull, Dandolo, Mézières not online.

## 2026-12-09 (fifth part) — Strand F, Session 5 (analyses and verdict)

`notes/findings/2026-12-09-strand-f-session-5.md`. Code `analysis/strand_f_analyses.py`; script `scripts/add_strand_f_2026_12_09e.py`. 3 new negative rows; 517 works, 1,580 claims.

1. **Verdict:** Miraeus (1622) is not first. Six independent series are read on images before 1622: Lemaire 1512 (three *passaiges vniuersels*), the *Estat de l'Église* 1561 (four, 1101 second), Lonicer 1578 (five), Bizzarri 1579 (eight), Pasquier 1596 (six French voyages), Favyn 1620. Miraeus's first four slots are the *Estat*'s; his extension to ten with Henry VI fifth is new.
2. **F1 holds; F2 sunk (strong form); F3 sunk with a denominator caveat; F4 sunk; F5 holds weakly; F6 holds in Latin and French, Italian untestable.**
3. **Inference, flagged (revised after stemma recheck):** Moréri's eight shares 0 of 6 slots above the third with Miraeus, so Miraeus is not its source. The earlier agreement with Maimbourg and Hermant was only slots 1–3 plus Henry VI fourth; Moréri's slots 5–8 match no earlier series read. Hermant (1699) postdates Moréri.
4. **Gap-fill:** Illescas (weak) and Platina 1530 and 1540 negative; Du Chesne, Glen, Coulon, Bale not on archive.org. 24 tier-1 items stay unread.

## 2026-12-09 (fourth part) — Strand F, Session 4 (medieval check, sweep triage)

`notes/findings/2026-12-09-strand-f-session-4.md`. Script `scripts/add_strand_f_2026_12_09d.py`. 13 new rows, 15 claims, 3 chain edges; 84 sweep items triaged.

1. **Medieval check negative:** no crusade count in Polonus, Fidenzio, Dubois, Hayton, Adam, Brocardus, Pipino, Tolomeo, Gui, Villani, Germain; Sanudo weak. Only the Limousin rubrics "De primo/secundo passagio" (Louis IX's crossings, RHGF XXI pp. 766, 775). Llull, Paulinus, Dandolo, Mézières not reached.
2. **Lonicer 1578** (German list, 1-5, running head "Tractatus Iohannis Auentini") and **Bizzarri 1579** (eight chapters, "De VIII. et vltima"): two more independent counts before 1622, with different slots.
3. Lauro's "nonam expeditionem" is Bizzarri's "nouam". Browser disconnected before Bizzarri III (leaf 607) could be viewed.

## 2026-12-09 (third part) — Strand F, Session 3 (chronicles, military orders, calendars)

`notes/findings/2026-12-09-strand-f-session-3.md`. Script `scripts/add_strand_f_2026_12_09c.py`. 27 new rows (25 negatives), 5 claims.

1. **Génébrard, Lyon 1599:** "tertia expeditio" (Second Crusade), "quartam expeditionem" (Third), and Pontac's Louis IX "quintae expeditionis", all in one book (images, pp. 616, 632, 646). Miraeus's first four slots match; he inserts Henry VI to Frederick II as 5–8.
2. **Coppenstein 1625 checked on the image:** "Expeditionem Ierosolymitanam I." of Gregory VII's planned expedition (1074), with 1101 "altera"; coded.
3. **Session 3, tier 1, negative throughout:** the chronicles (Schedel, Carion, Gilles, du Haillan, Holinshed, Stow, Franck, Calvisius, Dupleix, Pétau, Mézeray), the order histories (Bosio, Pantaleon, Sansovino, Mendo) and the calendars (Baronius's *Martyrologium*, Eber, Ferrari, Molanus, du Saussay).

## 2026-12-09 (second part) — Strand F, Session 1 closed and Session 2 (Turkish-war writing, source editions)

`notes/findings/2026-12-09-strand-f-session-2.md`. Script `scripts/add_strand_f_2026_12_09b.py`. 38 new rows (35 negatives), 5 claims, 7 chain edges.

1. **The pope-keyed count in Catholic Paris chronologies:** Pontac's *Chronographia* (1567) makes Louis IX's first crusade "quintae expeditionis" (image); Génébrard's (1580) has the Second Crusade "3. expeditio" and the Third "quartam expeditionem" (images). The slots are those of the 1561 *Estat*; their cited sources (Platina, Emilio, Gaguin, Biondo, Palmieri, Vincent) number nothing.
2. **Gretser on the image:** "Numerent alij arbitratu suo ... sed generales tantum" (p. 51): he counts only the general expeditions. His 1101 page corrected to p. 55.
3. **F2:** Panvinio, Raynaldus, Spondanus and Stella negative; no papal history or annal numbers.
4. **Session 2 (F3, F4):** the Turkish-war writing (Pius II, Bessarion, Accolti, Lateran V, Luther, Reusner, Knolles, Sansovino, Giovio) and the source editions (Robert the Monk, William of Tyre, Herold, Reuber, Emilio, Vitry, Hayton) have no ordinal past the first. Negri's *Prima crociata* (1658) calls 1101 "la seconda Crociata".
5. **Not reached:** Mamerot, Boissières, Choppin, Vitelleschi, Menichini, d'Outreman's *Pierre l'Hermite*, Bzovius t. XIII, the *Epitome bellorum sacrorum*.

## 2026-12-09 — Strand F, Session 1 continued: earliest editions, papal annals, the start nodes' sources

`notes/findings/2026-12-09-strand-f-session-1b.md`. Branch `strand-f-early-print-s0` (PR #10). Eleven new rows, 17 claims, 4 chain edges.

1. **Earlier in print:** Lemaire's three *passaiges vniuersels* in the Paris edition of 1512 (images); the pope-keyed four with 1101 second in the 1561 *Estat de l'Église* (images; MDZ attributes it to Jean de Hainault); **Pasquier's six French voyages, 1202–04 fourth, in the 1596 *Recherches* (livre V ch. XII, image), twenty-six years before Miraeus.** Mayerne's "cinquiesme expedition" in the French of 1608 (image); Favyn's French numbers the first, not the third.
2. **F2:** Ciaconius 1601, Baronius XI–XII, a Bzovius tome (1627) with his 1617 epitome, and Platina 1666 number nothing. The pope-keyed count is in a church chronicle and in Gretser, not in the papal histories.
3. **Miraeus's chain:** the 1609 *Origines* has no crusade chapter, so his ten first appear between 1609 and 1622. Gretser's 1101 source is William of Tyre (rule 3) with an unidentified *Epitome bellorum sacrorum*; Gretser writes "Numerent alij arbitratu suo" (OCR). The 1561 chronicle cites the *Mer des histoires* at its count (open).
4. **Hübner and Schoonebeek** name no source at their counts. Münster's "nonam expeditionem" is "nouam" on the image; the English Machiavelli's "fifth Expedition" is a 1675 commentary.

## 2026-12-08 — Strand F, Session 0 (frame and sweep) and Session 1 (first part): Miraeus is not first

`notes/findings/2026-12-08-strand-f-session-0-1.md`. Branch `strand-f-early-print-s0`. Thirteen new rows, 31 claims, 7 chain edges.

1. **Frame:** 259 rows (seeds, 12 start nodes, a 16-text medieval check, screened ISTC/USTC/VD17/BnF hits); tiers seeded 20261206. VD16, EDIT16, ESTC, CCFr and EEBO-TCP at Michigan were not reached by script (author's list).
2. **Sweep:** EarlyPrint (EEBO-TCP keyed text) and the DTA first, archive.org OCR as control; 169 items in `data/strand_f/sweep_hits.csv`.
3. **F1 holds.** Lemaire de Belges numbers three *passages vniuersels* (1511; read 1533, images). Crespin numbers four expeditions keyed to popes, 1101 second (Geneva 1556; read 1581, image). Favyn has the 1202–04 expedition as the fourth French voyage (Paris 1620, images). Pasquier counts six French voyages, 1202–04 fourth (read 1633, image; first edition of the chapter unknown).
4. **Miraeus's chain, first hop:** Gretser's *De Cruce* (1605) already has "altera haec expeditio Cruciata" for 1101. Platina (1481; 1562 with Panvinio) numbers nothing at OCR level.
5. **Two families:** a papal-expedition count with 1101 second (Crespin → Gretser → Miraeus) and a French-voyage count with 1202–04 fourth (Pasquier, Favyn → Daniel, Hénault), both with Lemaire's universal passages behind them.

## 2026-12-05 (late evening) — Strand E, Session 2 begun: threads A–C, sweep extension

`notes/findings/2026-12-05-strand-e-session-2.md`. Twenty new rows, three citations.

1. **Thread A, the modern fourth:** Fleury 1716 → Hénault 1746 → Macquer 1751 ("Quatrième Croisade", 1202) → Millot (English 1771, French 1773: C 4, L1 5). On the page of his fourth Millot quotes Fleury's sixth discourse. Daniel's *Histoire de France* (1722, 1729) counts the "cinq grandes Croisades" France led (E1–E3, L1 4, L2 5); Hénault's six is that five plus 1202–04.
2. **Thread B:** Moréri's eight in German by 1709 (Buddeus, *Creutzfahrt*) and in a Hübner-method catechism of 1733 (*Creutz-Zug*). This corrects Session 1: German ordinals with *Kreuzzug* exist before 1750.
3. **Thread C:** Desing's *Auxilia historica* (1747) has Hübner's five (F 4, L1 5). "Crociata Capitale" in the *Gran teatro* is the Italian translator's word; the French *Grand théâtre* (1703) has plain "Croisade".
4. **Sweep extension (es/nl/pt):** Schoonebeek 1697 counts to an eleventh (Las Navas sixth, Tunis eleventh). Smids 1711 splits the Third. Butler in Spanish (1791) makes Damietta sixth.
5. **Negatives:** Voltaire 1752 and Mézeray's *Histoire de France* have no ordinals. Velly's "Cinquième Croisade" margin is not found in the 1758–61 copies (flagged).

## 2026-12-05 (afternoon and evening) — Strand E, Session 1: origin works and the blind sweep

Branch `strand-e-eighteenth-century` (PR #9). Details: `notes/findings/2026-12-05-strand-e-session-1.md`.

1. **The oldest numbered series is Miraeus's ten (Brussels, 1622)**, in the *Fasti Belgici et Burgundici* under 15 July: "Sacras expeditiones, quas Cruciatas vocant ... PRIMA an. 1096 ... DECIMA an. 1268" (pages viewed). Found through Besold (1636), who copies and cites it, and Miraeus's *Origines equestrium* (2nd ed., 1638). Fuller's table (1639) is second; its first five are Miraeus's with the third split.
2. **The total of eight is stated in 1694, in French and English** (Corneille's *Dictionnaire des arts et des sciences*; the English Moréri). Moréri's numbered article is new in the 1689 *Supplément*.
3. **The modern fourth (1202–04) is attested in 1716** (Fleury's discourse), 1718 (an Italian compendium) and 1746 (Hénault's French six, C 4, L1 5, L2 6), long before Koch (1771). Rondet's index to Fleury (1758) follows Moréri instead.
4. **Other counts.** Lenfant (1724) has an eight by pope; Hübner's school book counts five (1702), his Lexicon eight (1708); a Venetian *Gran teatro storico* (1722) counts "Crociate capitali" to an eighth. An English Roman history of 1706 reports that "some Writers" make Richard and Philip the fourth.
5. **Hypotheses.** H3 (origin by division) is sunk in its strong form: the oldest series are a calendar list and a table column. H4 holds (no German ordinal with Kreuzzug before 1750). The confession prediction holds at the origin (Catholic Miraeus, then Besold, then Protestant Fuller).
6. **Sweep.** 163 queries in five languages, 1600–1750: 125 items, all triaged (`data/strand_e/sweep_hits.csv`); 17 new or reread rows. Image checks for Lenfant, Hénault, Corneille, the *Gran teatro* and Miraeus.
7. **Not reached or not found:** Moréri 1674, Jurieu's French text (1686), Hénault's first edition (1744); Gallica, HathiTrust and Google Books not used.

Next: Miraeus's remaining pages and Besold on the page; whether Fuller knew Miraeus; catalog correction before Session 3; second coding of the origin rows; usage counts; Session 2 (the canon).

## 2026-12-05 — Strand E opened: protocol frozen, frames built, scripts committed

Branch `strand-e-eighteenth-century`. `notes/strand-e-protocol.md` (frozen), `data/strand_e/frame.csv`, `analysis/`.

1. **Protocol.** Six hypotheses on register, locus, origin by division, the count noun, the university compendia and same-author pairs, each with a stated result that would sink it. Register and audience are coded from the title page and preface before the crusade pages are read. Loci go in a long companion table (one claim can have several). Results known before the freeze (Velly's margin, Rondet's index, Koch's table, Gregory's chapter argument, Maimbourg's "quatrième Croisade") are flagged and reported with and without.
2. **Frames.** 151 targets in six frames: canon 32, chronologies 21, schools and compendia 60, reference 32, reference gaps 3, pre-1639 check 3. Tier 1 (76) read in full; a seeded sample of 20 from tier 2; 55 listed and unread. A title-only archive.org catalog pass (12 searches) added the reference frame and 39 textbooks; nothing was read before the freeze. New targets that bear on the origin of the frame: Hofmann's *Lexicon universale* (1677), Pufendorf's *Einleitung* (1682), the English Moréri (1694), Buddeus (1709), the Basel *Lexicon* (1726–29), Zedler (1733).
3. **Corrections to the startup prompt.** Fabre's continuation of Fleury begins after 1414 and covers no crusade of 1095–1291; Bossuet's *Discours* stops at Charlemagne. Hypothesis 4 is restated as an order-of-attestation test.
4. **Analysis scripts** of 4 December committed to `analysis/`; rerun on 0b1e96c, the figures match the report.
5. **Michaud rows** not yet entered: the 4 December note gives phrases without page locators; they go in when the items are reopened.

## 2026-12-04 (evening) — Michaud's editions

`claude/findings-2026-12-04-michaud-editions.md` (project only). 78 archive.org full texts (French 1812–1886, English 1852–1973, German 1831–32) searched through the built-in browser for every ordinal plus *croisade/crusade/Kreuzzug*; hits from the Fourth up read in context.

1. **Michaud never took the modern eight.** Henry VI is the Fourth in every edition, abridgment and translation; no Ninth anywhere. His own count (1822 running heads and bibliography; abridged 1838–1886; Robson 1852–1900) is the Moréri type: Damietta, Frederick II and Thibaut in one Sixth, Louis IX seventh and eighth.
2. **A third eight in 1849.** The Furne–Jouvet "nouvelle édition" rebuilt the fill in its summaries and index (Children's Crusade and Damietta 6, Frederick II and Thibaut 7, both Louis IX crusades and Edward 8) and kept Henry VI fourth, while the body text still calls the Sixth a thirty-year crusade.
3. **Database:** recheck the 1811 Michaud row (Frederick seventh); new rows listed in the note.

## 2026-12-04 — Analysis phase begun: Frame and Fill

`claude/findings-2026-12-04-frame-and-fill.md` (project only), the Markdown copy of the Claude doc [Frame and Fill](https://claude.ai/artifact/FLnr8DKD79Y8ahuJaCs2Rs), which holds the six charts. Scripts now in `analysis/` (committed 5 December); they read branch `data-model-v2` at 0b1e96c and change nothing.

1. **Frame and fill.** Eight is the most conserved element in the record and its contents among the least: 19 of the 41 distinct complete configurations total eight and carry 80 of the 133 complete schemes; 37 of 46 stated totals say eight.
2. **Switch and hinge.** Henry VI is Fourth in 72 of the 75 works that number him: deleted, never demoted. The Sixth is the least stable ordinal in English (6.6 effective meanings) and French; the German hinge is the Fifth.
3. **Merges follow stories.** Damietta and Frederick II share a number in 41 of 108 schemes, the Barons' Crusade and Louis IX's first in none of 51, at the same seven-year gap.
4. **"Simultaneous creation" fails as synthesis.** As a compromise among pre-1823 print the modern eight ranks 52nd of 255 merge-free numberings; simulated compilers produce it 3 to 11 percent of the time. It spread by replication in school and reference books.
5. **Copying, not citation.** Stemma links agree on every shared slot 89 percent of the time, citations 45 percent.
6. **Genre, nation, critique.** Reference works number in 65 of 93 cases, scholarship in 2 of 23. Edward is counted in 37 of 98 English numbering works (1788–1945), 1 of 35 French, none of 18 German. All 16 statements that explain, excuse or reject the numbering as a whole are in English.
7. **Compensation is not a rule.** Significant counting works (p < 0.0001), not counting distinct configurations (p = 0.29): the frame survived because a few compensated schemes were copied.
8. **Six conjectures** with tests and falsifiers in the findings note; tests added to Next.

## 2026-12-02 (close of phase) — State of the research

`notes/state-of-research-2026-12-02.md`: end of the first phase; the answer, findings by grade, what could still change it, next directions, and an annex on the data structures and improvements. Strand C hit lists saved to `data/strand_c/` (626 query-item rows from archive.org and MDZ).

## 2026-12-02 (evening) — Strand C sweep done; step 6 largely done

`notes/findings/2026-12-strand-c-and-evidence.md`. Scripts `scripts/pin_evidence_2026_12_02.py`, `scripts/add_strand_c_2026_12_02.py`.

1. **No modern eight before Desmichels** in two full-text corpora, archive.org and MDZ, searched for every signature string in five languages, 1750–1822 (about 400 pre-1823 items triaged, 24 read). Gallica and the Google Books API not reached.
2. **Koch's slots 4–6 before 1823**, never with Tunis eighth: Krause 1796 (both Louis crusades "seventh"), Dippoldt 1812, Vater 1819, Prezziner 1821.
3. **Corrections and new early witnesses:** Beck 1790 runs to a ninth (B 8, Louis IX 9), the earliest ninth in the record; Gregory 1790 (London) heads C 4, F 5, L1 6, but his text omits Damietta and leaves Tunis unnumbered, so it is a six by omission, not an early Paris seven (coded `other`); Moréri variants in Schlegel's Mosheim 1780, Sartori 1790, the Naples *Cronologia* 1792, Giroud 1820; d'Éon 1774 numbers the Children's Crusade sixth. Reasons r43 (Beck 1802), r44 (*Cronologia*).
4. **Step 6:** 325 of 1,275 claims carry their own wording and locator. Russell 1831 has the full Henry VI nine.
5. **Not borrowed:** no lending copy.

## 2026-12-02 (afternoon) — Step 6 begun: claim-level evidence; step 5 not started

Desmichels 1823 (Google Books text layer, pp. 63-66) and Koch 1771 (archive.org djvu text) pinned claim by claim in `scripts/pin_evidence_2026_12_02.py`; the Desmichels pages also add Henry VI absent, Thibaut unnumbered and Edward unnumbered after the "dernière", the negative half of the signature. Google Books metadata gives the author as Chrysanthe-Ovide Des Michels. Gallica not reached (Cloudflare check). The browser host disconnected before the other 32 bracket works and the Strand C sweep; 145 of 1,180 claims now carry their own evidence.

## 2026-12-02 — Data model v2 built; Myers reread

`notes/findings/2026-12-data-model-v2.md`. Branch `data-model-v2` (PR #8). Scripts `scripts/migrate_v2.py`, `scripts/migrate_v2_agents.py`, `scripts/derive_from_claims.py`.

1. **Claims are the record.** 1,174 claims (ordinal, unnumbered, included, absent, unread, total) in five kinds of count; slots, `numberings.csv` and the D2 numbering codes derived. Only 131 claims carry their own wording; the rest inherit the book's quote.
2. **Linked people and citations.** 271 agents (196 with reviewed Wikidata QIDs), 354 authorship rows; all 87 citations and 73 stemma rows resolve to a work, a person, or a recorded negative finding.
3. **Myers reread** (1906, 1921): eight stated as custom (r42), the Fifth to Eighth grouped as "Minor Crusades" and not identified. Not a stop at the Fifth; corrected in the D2 findings and the interim conclusions.
4. **Four D2 codes corrected by the protocol's own rules** (Mackay, Cox 1887, Townsend, Myers); the 1860s H6 share in `fourth_pivot.csv` is 0.44, not 0.56.
5. **Not reached:** the 5,628 hit-level rows in the 28 November browser tab (closed).
6. **Not borrowed:** no lending copy.

## 2026-11-30 (afternoon) — Data model v2: design note

Committed the `datapackage.json` generator (`scripts/make_datapackage.py`); CI now checks that the JSON matches it. Audited the numbering record for the redesign and wrote `docs/design/data-model-v2.md` (proposal, not yet converted). Findings: evidence is recorded per book, not per number (209 of 279 numbering rows have a quote, 71 have pages); only one multi-valued slot cell (Cantù 1842); five of the thirteen expeditions have no slot; the D2 numbering attributes duplicate the slots and contradict them in two rows. Chepmell (1857) prints Gibbon's seven with the nine in parentheses, and the slots hold only the seven. Myers, *General History* (1889): D2 has the fifth as Damietta, the slots have no fifth; needs a reread. Country is coded twice (`works.country`, `attributes.country_pub`); `access` and `how_verified` are identical in 157 rows. The browser tools were unavailable this session, so the 5,628 tab-4 hits are still not saved.

## 2026-11-30 — Opening the black box: browser code, schema and validation, a start page

Branch `data-infrastructure`.

1. **Browser code preserved.** `scripts/browser/archiveorg_d2.js` holds the JavaScript that produced the archive.org counts of 28 November (helpers, classifiers and queries verbatim from the session tab; drivers and exporters reconstructed). Run on the 5,628 hits still in the tab, the exporters reproduce the three `data/usage/archiveorg_d2_*.csv` tables byte for byte. The check found one labeling error: the eighth-crusade rows of `archiveorg_d2_referents_by_decade.csv` came from the plain query "eighth crusade", not "eighth crusade" AND Edward (corrected). It also showed that two Boolean queries had returned nothing. The hit-level rows are still only in the tab.
2. **Schema.** `datapackage.json` (Frictionless Data Package) describes 13 tables: types, vocabularies, keys, foreign keys. `scripts/validate.py` checks them: 0 errors, 276 warnings (`data/validation_report.md`). The largest debts: 77 rows without `enumerates`, 64 without genre, 61 citation targets that are names rather than ids, 18 `stemma_parent` values in words. A GitHub workflow runs the check.
3. **Start page.** `README.md` rewritten as the entry point (it still named Bouillet as the answer); `docs/QUERIES.md` gives tested DuckDB recipes; superseded briefs moved to `docs/archive/`.

## 2026-11-28 (evening) — Strand D2: English print 1800–1945

`notes/findings/2026-11-strand-d2-english.md`. Branch `strand-d2-english`. Scripts `scripts/d2_lib.py`, `d2_block1_2026_11_28.py` … `d2_block6_2026_11_28.py`, `d2_block4_legacy_attrs_2026_11_28.py`, `d2_analyses.py`. Tables in `data/strand_d2/` and `data/usage/archiveorg_d2_*.csv`.

1. **Size.** 124 new rows; 184 English rows of 1788–1945 with D2 attributes (140 read, 44 derived); frame of 160 targets, 97 read; reasons r29–r41; a title census of 72 works; every "ninth crusade" hit to 1945 grouped by work (87 groups).
2. **The Fourth.** 1202–04 is the majority fourth in every decade of English full text. The Henry VI fourth lived in a few series and died with them; only the Britannica (1910–11, Barker) and Swinton (1883, the other way) changed. Barker canonized the outcome after the decline.
3. **Gibbon.** Cited in 42 rows, followed fully in his distinctive slots by a handful (Chepmell, the Student's Gibbon, Gilbert); editors' notes say nothing on the numbering.
4. **The Ninth.** Six referents before 1945. Tunis with Edward from Russell (1831) to the county atlases (1936); an Edward-alone ninth from 1857 (Masonic lore), in Lupton, G. W. Cox, the EETS *Godeffroy* and Parry. The modern split (Tunis eighth, Edward ninth) not found before 1945.
5. **The paper.** Stevenson was not the first to number only five (Oman 1898, Myers 1889); Mombert was not first with the eight (Greene 1851, White and Beale 1858); the Crimean War explains reprinting, not numbering.
6. **Not borrowed.** No lending copy was borrowed in this session.

## 2026-11-28 — Interim conclusions

`notes/interim-conclusions-2026-11-28.md`: where the project stands. Prior literature, the 2022 paper and its scorecard, the contested slots and rival schemes, the process and the protocol, the size of the database, fifteen graded conclusions, the open points, and the expansion plan. Start here.

## 2026-11-28 — The answer books (D1): one names Desmichels

`notes/findings/2026-11-answer-books.md`. Four rows added to `works.csv` (first edit under the reconciled model), one citation, one reason (`r28`). Script: `scripts/add_answer_books_2026_11_28.py`.

1. **Bouchitté et al., *Manuel des aspirants* (Hachette, 1836)**: question XIV under numbered headings to "8e et dernière croisade", the full modern eight, with a footnote (p. 158, image viewed): "Nous avons adopté la division des croisades indiquée dans le Précis d'histoire du moyen-âge de M. Desmichels." The first explicit attribution of the modern eight to a source.
2. **Delavigne 1829 and 1835**: "les cinquième et sixième croisades" for 1217–1228, "les deux dernières" for Louis IX; the modern sequence in his own words.
3. **Ponelle 1829**: numbers nothing, as in 1826.
4. **Tally**: four of six answer books (1824–36) use the modern slots, two number nothing, none uses an older count. D1 is answered: the exam asked, the cram books numbered, and the numbers were Desmichels's.
5. **Flagged**: Bouchitté's manual, Desmichels's *Précis* (by 1834) and Bouillet (1842) were all Hachette books.

## 2026-11-28 — Reconciliation: one master table

`notes/findings/2026-11-reconciliation.md`. Scripts: `scripts/reconcile_works.py`, a rewritten `scripts/derive_numberings.py`, `scripts/export_frame.py`; `data/README.md` and `scripts/README.md` added.

1. **One table.** `data/works.csv` now holds 220 rows from 232 (legacy works, strands A, B and D, the French panel). Eleven editions recorded twice or three times were merged. Old tables archived; every old id resolves through `data/reconciliation/id_map.csv`.
2. **Nothing lost but one flagged cell.** All ordinals carried over except EB9's Edward-in-the-ninth (legacy paper table vs. strand D full text). Barker 1911's Edward is kept but flagged. Cantù 1842's two D ordinals are now one cell, `5;6`.
3. **Five legacy rows parsed.** Fuller, Mills, the Greek syllabus, Stevenson and Setton get slots from their own shorthand, as the ledger had them.
4. **Ledger mapped.** All 78 ledger rows map to a `work_id`; one cell disagrees (EB9).
5. **Queues.** 18 rows without slots (`numberings_unparsed.csv`), 66 rows without genre (`reconciliation/hand_coding.csv`).

## 2026-11-28 — The German snippet rows verified

Browser, archive.org djvu text (`notes/findings/2026-11-german-snippet-rows.md`). Five rows updated, one added, five search-log rows. Script: `scripts/verify_german_snippets_2026_11_28.py`.

1. **Four full sevens.** Haas 1844, Beitelrock 1853, Dietsch 1854 and Kurts 1860 have C 4, F 5, L1 6, L2 7 at full text. Beitelrock's family code is confirmed, not cleared. Kurts's sixth needs the page image.
2. **The atlas is split.** Stein's *Neuer Atlas der ganzen Erde* (Hinrichs, 1842; filed under Streit) has a German table with Frederick II fifth and a universal table with Frederick II fourth and Louis IX's 1248 crusade "fünfter u. letzter"; 1202–04 is left as the capture of Constantinople. Same wording in the 1849 table. The German-table row loses its family code (F 5 alone is not diagnostic); the universal table is a new row coded `other`.
3. **Pattern (inference).** Haas and Beitelrock number all seven only in their chronological tables; their narratives stop at the third. The numbers lived in the tables, as in the French case.

## 2026-11-27 (follow-up) — Marchand, the *Recueil*, the catalogs, the BnF order

Same day, browser (`notes/findings/2026-11-window-1820-23.md`, section A2). Eleven search-log rows; two not-reached rows rewritten. Script: `scripts/add_followup_2026_11_27.py`.

1. **Marchand t. 1 read.** The circular of 4 July 1820 sends the four Colas programme cahiers and hopes they will grow into "livres élémentaires." The statute of 4 September 1821 gives troisième the Middle Ages (art. 172) and seconde "l'histoire moderne proprement dite" (art. 176), which accounts for both Desmichels's separate medieval table and the retitled October 1822 *Tableau sommaire*. Marchand prints no question table and does not mention Desmichels.
2. **The règlement of 13 March 1821 read** in the *Recueil de lois et règlemens*, t. 7 (Google Books --Ek8YYtTQ4C). Art. 6 orders a question table to be drawn up; none is printed. Brunot-Labbe's *Questions* of June 1822 (G-31078) is therefore probably the table's first printing, which raises its weight.
3. **The 1822 *Tableau sommaire … histoire moderne*: no copy** in the BnF, SUDOC, BVB, K10plus, SWB, Jisc or BNE. WorldCat, CCFr, HathiTrust and Emmanuelle not reached.
4. **BnF prices for G-31078:** per-page PDF €0.70 a page excl. VAT, full PDF €45. Not ordered; the author decides.

## 2026-11-27 — The 1820–23 window (A) and the verification pass (B)

One browser session (`notes/findings/2026-11-window-1820-23.md`). New rows: Hubert 1826 (the baccalauréat question table) and Ponelle 1826 in `data/strand_b/entries.csv`, and Weber 1847 in `data/strand_b/entries_de.csv`. Ten rows were updated, and 4 not-reached rows and 30 search-log rows were added. Script: `scripts/add_window_2026_11_27.py`.

1. **The 1820 outline was an official programme.** It was registered in April 1820 (*Bibliographie de la France* no. 1350) beside two companions titled "Programme" for French and ancient history. All three are in-4, printed by Fain for Colas. The course runs from 395 into the eighteenth century.
2. **The exam did not number the crusades.** The baccalauréat question table was in force under the règlement of 13 March 1821. It made "Histoire du Moyen Age" its own section, and its question 14 asks for a "Précis historique des croisades" without ordinals. This is the table as printed in Hubert 1826, p. 16, page image viewed. The history questions were printed by Brunot-Labbe, "libraire de l'Université," in June 1822. That printing (BnF G-31078) is not digitized and still unread.
3. **Date of the eight.** Desmichels's *Tableau chronologique* was registered on 21 December 1822 (*Bibliographie de la France* N° 51, no. 5716). The 1823 on its title page is a post-date, which explains Larousse's "1822." The title page has no authorization line. The *Revue encyclopédique* (1823) calls the Colas series works the Université "a commandées."
4. **The October 1822 revision.** Desmichels and Trognon's revised outline, "autorisé par le conseil royal," was retitled for "histoire moderne" (no. 4729). No copy found.
5. **Verification.** The *Complément* 1842 is now full text, with title page and page image viewed. Koch 1771 and the 1824 *Manuel* have their title page images viewed, Broughton 1756 its half-title. Bréhier 1908 was checked against the Appleton printing.
6. **The German block, read at full text.** Fiedler 1834 has the full Frederick-fifth seven, and the *Handbuch* 1835 (a Catholic book) the merged form. Uschold 1839 and Weber 1847–49 stop at five, and their rows were corrected.
7. **Codes.** `german_seven` was renamed `frederick_fifth_seven` and `gibbon_seven` added; both protocol amendments were adopted for all strands.

## 2026-11-23 — Gaps pass: the merger found in Desmichels (1820–23)

Worked the ten gaps from the conclusions audit in one browser session (`notes/findings/2026-11-gaps-pass.md`). New rows: 15 French (`data/strand_b/entries.csv`), 20 German schoolbooks (`data/strand_b/entries_de.csv`, new), Broughton 1756 (`data/strand_a/entries_de.csv`), 4 English (`data/strand_d/entries_en.csv`). New tables: `data/reasons/reasons.csv` and `data/usage/archiveorg_ordinal_counts_en.csv`. Script: `scripts/add_gaps_2026_11_23.py`.

1. **A1 closed to a three-year window.** The official Paris history programme of 1820 (Desmichels and Trognon, *Tableau sommaire du cours d'histoire générale*, Commission d'instruction publique) counts seven with Frederick II fifth. Desmichels's *Tableau chronologique de l'histoire du moyen âge* (Colas, 1823; title page viewed) has the complete modern eight. The 1824 baccalauréat *Manuel* copies it; his *Précis* carries it to 1834 (Colas and Hachette) and Brussels 1835. Bouillet (1842) inherits it.
2. **A2 narrowed.** Maimbourg (1686) has Henry VI fourth. Moréri 1674–83 shows no numbered crusades by OCR. Broughton (1742; German 1756) carries Moréri's eight into English and German. Koch's "proprement sept" reads as a correction of Moréri.
3. **B3 built.** 27 explicit justifications, 1701–2001. Before 1900: custom or silent change, with single-slot objections. After 1900: the whole scheme disowned ("arbitrary," "conventional," "lacks all consistency").
4. **B4 revised.** Usage counts show no fall at five in general print; "Sixth Crusade" weakens slowly, "Seventh" strengthens. The stop at five is a specialists' habit.
5. **C6 surprise.** The "German seven" is attested in Paris in 1820, fourteen years before the earliest German witness found (Fiedler 1834). Earlier German usage is Moréri type or Gibbon type.
6. **D8 answered.** Edward alone as Ninth: Scott-Giles 1979, Toropov 2002. Earlier English ninths are Tunis (Russell 1831, Perry 1840).
7. **Open.** C5, C7 (Cantù), D9 for the German block, D10.

## 2026-11-10 — Strand A: the dictionary stemma, French and English

Protocol step 1 done: signature and evidence rules frozen in `docs/SEARCH_PROTOCOL.md`, new fields in `docs/CODEBOOK.md`. Step 2 done for French and English (`notes/findings/2026-11-strand-a.md`, project copy `claude/findings-2026-11-strand-a.md`; data in `data/strand_a/` and `data/search_log.csv`; 34 entries, 25 at full text).

1. **The Moréri eight.** Every French and English reference entry of 1689–1838 that numbers all eight uses Moréri's scheme: Henry VI fourth (1195), 1202–04 fifth (dated 1198), a sixth from 1213 to 1244, Louis IX seventh and eighth. Basnage's Furetière (1701) adds the formula "On compte 8. Croisades"; Trévoux condenses Moréri's sections under it; Chambers (1728) translates Trévoux; Britannica keeps it in the 2nd, 3rd and 8th editions (1778, 1797, 1854); Courtin's *Encyclopédie moderne* (1824) recasts it by pontificate ("On compte communément huit croisades"); Furne's *Biographie universelle* (1838) abridges Courtin. The *Encyclopédie* (1754) numbers nothing.
2. **Bouillet reported the swap; he did not make it.** His 1842 entry (title page checked) abridges Courtin/Furne and changes two things: it drops Celestine III/Henry VI and splits Honorius III/Gregory IX into a fifth and a sixth. "Généralement" is Courtin's "communément", which described the old eight. Le Bas's *France: dictionnaire encyclopédique*, t. 6 (Didot, 1842, title page checked) has the modern eight in a different text. Outside the frame, Schöll's *Cours d'histoire des états européens* (1830) already numbers 1202–04 fourth, 1217 fifth, 1228 sixth, 1248 seventh.
3. **Other branches.** Rees's *Cyclopaedia* (vol. 10, c. 1808) counts nine with Frederick II seventh, before Mills. The *Encyclopaedia Americana* (1830) carries the German six from Brockhaus. The *Penny Cyclopaedia* (1837) has a German-type seven. Larousse (1869) has a third eight: Andrew II fourth "plus généralement", Frederick II fifth, Barons' sixth.
4. **Diffusion leads.** Bouillet's text reused in Picot's English school reader (1846), de Bormans's Belgian tables (1853) and a Brussels adaptation (1852–53).

## 2026-11-10 — Repository created and first commit

GitHub repository created (public) and the project's work committed: skeleton and v0.1 dataset (85 works), docs, the search protocol (`docs/SEARCH_PROTOCOL.md`), the essay outline (`paper/essay-outline.md`), and all findings notes (November review, second review, four Wikipedia notes).

Not yet in the repository: `data/wikipedia/`, `data/ledger/`, the ledger and scroll-story pages in `site/`, and the scripts that built them. Those were produced in earlier sessions whose working files did not reach the local folder or the project. The Wikipedia tables can be regenerated through the MediaWiki API ("the extraction reruns in a few minutes"); the scroll story exists as a Claude dashboard (https://claude.ai/artifact/NHzfxkeMeY3BocN1EEZZi8).

## 2026-11-09 (late) — Second review and search protocol

Second-round fact-check and strategy (`notes/findings/2026-11-second-review.md`): "eight" is an eighteenth-century dictionary total (EB1 1771; Saint-Allais 1816), so the question becomes who dropped Henry VI and seated Frederick II inside an existing eight, c. 1816–42; Bréhier's *Catholic Encyclopedia* list (1908) matches the oldest English Wikipedia version; prior literature to cite (Murray 2006, Cetro); errata in the 2022 paper. Search protocol for the origin and diffusion questions (`docs/SEARCH_PROTOCOL.md`).

## 2026-11-09 (evening) — Scope of the side boxes, and the final scroll story

1. **What counts as a crusade, English and German** (`notes/findings/2026-11-wikipedia-scope.md`). English box 12 links (2004) → 107 (April 2025) → 64; Reconquista in four times; early modern wars six times; Holy Land section today 19 entries, 8 numbered. German 16 → 22, one chronological line. No title, redirect, lead or alias in either language ever numbers 1197, 1101, People's, Children's or a late crusade.
2. **Twenty-two languages** (`notes/findings/2026-11-wikipedia-scope-languages.md`; matrix `data/wikipedia/scope/box_membership_matrix.tsv`, not yet committed). Spanish is not the Reconquista edition, Catalan is; Danish began as a Baltic box, Finnish removed the crusades to Finland; Arabic and Persian include Europe's internal crusades; Czech numbers four crusades against the Hussites; editions often leave out their own (Polish, Russian, Hungarian, Portuguese, Finnish). English is the exporter.
3. **The 2001 article and 9/11** (`notes/findings/2026-11-wikipedia-2001-and-911.md`). Oldest surviving version 28 October 2001 (Alan Millar): eight crusades, no sources, a crusade/jihad "symmetry" paragraph. 19 November 2001 the pasted Schaff-Herzog text added the German seven to the same page until April 2002. No edit spike after 9/11; 9/11 never named in July samples 2002–12. It shows up in the Tenth (English 2005–10, Arabic 2009–, Spanish → Alexandria).
4. **Final scroll story: "Nine, then eight: How Wikipedia Numbered the Crusades"** (Claude dashboard, https://claude.ai/artifact/NHzfxkeMeY3BocN1EEZZi8; standalone copy planned for `site/wikipedia-story/standalone.html`). Opening (2001 facsimile, two counts, 9/11, edits, 2004 box), Act I numbers (counts by language, rename, pageviews), Act II the English box (link counts, contested entries, Holy Land section), Act III 22 languages (grid by kind, tours, absences), Coda the Tenth. Five public-domain Commons images.

## 2026-11-09 (later) — Visualizations: the ledger and the scroll story

Built the two pieces chosen from the three visualization schemes (ledger first, scroll story on top; the transmission network is on hold until the citation data can carry it).

1. **One table under both.** `data/ledger/ledger.csv`: 78 print works and catalogs hand-coded from the Claude Doc's "Numbering corpus" tab into expedition columns (H6 to E), plus 37 runs of Wikipedia navigation boxes in 15 languages. Cell codes: number, `n` named, `x` not counted, `(7)` variant; the same number in adjacent columns = counted as one. Built by `scripts/ledger_code_corpus.py` and `scripts/build_ledger.py` (not yet committed).
2. **Crusade Numbering Ledger** (Claude dashboard): every source by every expedition, colored against the modern list, filters by tradition, click a row for its note. Earliest full modern list: Bouillet (1842).
3. **The Life of a Number** (Claude dashboard, scroll story): four chapters on a sticky timeline, one lane per tradition: the Ninth, Damietta and Frederick II as rival Fifths, the Barons' Crusade, and how many crusades.
4. Standalone copies planned for GitHub Pages in `site/ledger.html` and `site/story.html`.
5. **Mills (1820), from the corpus row:** Henry VI 4, 1202–04 5, Damietta and Frederick 6, Barons' 7, Louis IX 8, Tunis and Edward "the Last Crusade". Nine expeditions, the ninth named, not numbered. Consistent with the deleted Wikipedia claim that the nine was "used in 1820 by Charles Mills", but the number nine itself is not in the row as recorded.

## 2026-11-09 — Wikipedia, second pass

Pageviews, article leads, Wikidata, GND, talk archives, and nine more languages (findings note section "Second pass").

1. **Readership.** English is 52% of views across the ten editions (2016–25), Spanish 14, German 9, French 8. The "Ninth Crusade" redirect still drew a third of traffic to Edward's crusade in 2025. "Most-read reference" is untestable; "read millions of times a year" is safe.
2. **Leads.** English Eighth said "sometimes counted as the Seventh" 2005–22; Greek translated it the year English dropped it. German leads since 2011 call the one-to-nine count that of "französische und englische Literatur".
3. **New languages.** Nine in pt (complete 2005), cs, tr, ru. Polish counts seven by omitting Frederick II. Swedish stops at the Third, Hungarian at the Fifth. No Tenth anywhere.
4. **Wikidata.** Ordinals only First to Sixth; follows/followed-by chain Sixth → Barons' (2015) → Seventh, then nothing. Edward's label still "Ninth Crusade".
5. **Talk archives.** English "Crusades" credited the nine to Charles Mills (1820) until the GA review deleted it, 15 October 2019. German QS 19 February 2007 cited Mayer, Setton, LexMA, Riley-Smith (1999).
6. **GND** keeps German and English numbers together as variants of dated headings. **LoC** blocked by a bot check; not attempted further.

## 2026-11-08 (evening) — Wikipedia: Arabic, Persian, Hebrew

1. **Arabic** counted eight 2004–10 (navbox until 4 December 2013, the last box in the set to move to nine). Titles moved from indefinite to definite ("اسم علم", proper name). Live article on a "Tenth Crusade" (2009) as a metaphor for the war on terror.
2. **Persian** Fifth to Ninth created 11–15 March 2016 by one editor; navbox's Ninth linked to English. Ninth renamed "Edward I's crusade" 11 February 2020, after the English rename, and restored the next day.
3. **Hebrew** navbox heads its list "the nine great crusades" (2009–); main article thematic, links First to Sixth only. Ninth article (2010) before Eighth (2015). Barons' article 28 December 2025.
4. None of the three has its own count; all follow the western scheme.

## 2026-11-08 — Wikipedia sub-project, first pass

Pulled the MediaWiki histories of the main crusade article, navigation boxes and seventeen crusade articles in English, German, French, Italian, Spanish, Dutch and Greek (`notes/findings/2026-11-wikipedia-numbering.md`).

1. **Barons' Crusade.** English article created 12 February 2016, no earlier page or redirect; first named in the English main article 1 May 2013. French 2008, German 2010, Spanish 2018, Italian 2022, Dutch 2023, Greek 2026. Never numbered.
2. **Nine, then eight, in English.** Ninth in the main article from 13 April 2003; "Ninth Crusade" article 2004–19; renamed "Lord Edward's crusade" 17 November 2019 and dropped from the navbox the same day; out of the main article December 2021.
3. **German seven.** Double count 2004–07 ("Fünfter (Sechster) Kreuzzug"); since April 2007 "insgesamt sieben … offizielle Kreuzzüge", Damietta and Frederick II one Fifth; navbox still brackets the modern count. 2010 talk page calls one-to-nine the "englische" count.
4. **Transmission.** Dutch Ninth added 21 May 2003 by Andre Engels, who had split the English article in October 2002. Greek numbering passage translated from English.
5. **Spanish Tenth.** "Décima cruzada" redirects to Alexandria 1365 (2018).

Checks: 13 pinned transitions verified against parent revisions; 6 random cells re-extracted.

## 2026-11-08 — Setup and the November review

Work done in one long session before the project existed (see `notes/findings/2026-11-review.md`):

1. **Fact-check of the 2022 submission.** The Mombert (1894) origin fails; Duruy (1861) and Myers (1885) have the modern eight; numbering is early modern (Fuller 1639, Maimbourg 1675–76). No 1894–1951 "golden age" in Ngram data.
2. **Citation pass.** Myers cites Michaud as a principal authority and Gibbon as a lesser one. The pre-1885 American eight runs through Mills and Proctor.
3. **German pass.** German encyclopedias count six (1830s–60s), schoolbooks seven with Frederick II fifth. Röhricht's Fifth is Damietta, as in Gibbon. GND uses dated headings.
4. **Four-language pass.** Italian, Spanish, Greek, Dutch. Greek writers call 1204 the Fourth Crusade from at least 1845. Dutch splits: northern schoolbooks follow the German seven, French-derived and Catholic books the French eight. The Reconquista never enters the series.
5. **Origin check.** Bouillet (Hachette, 1842) is the earliest modern eight found. Cantù's first edition (1842–44) has a different eight and switched to Bouillet's list by 1851. Lefranc (1834) and Lévi Alvarès (1835) show French school counts still unsettled.

Setup: repository skeleton, licenses, codebook, plan, 85 works migrated into `data/works.csv`, 235 derived numbering rows, 15 citation edges.

## Next

- [x] Strand E, Session 1 (origin first) and the blind sweep 1600–1750 (5 December: Miraeus 1622 the oldest series; eight stated 1694; modern fourth 1716; `notes/findings/2026-12-05-strand-e-session-1.md`)
- [ ] Strand E: Besold 1636 and Miraeus 1638 on the page; the 1609 *Origines* on the page; Fuller's list of authors (did he know Miraeus?)
- [ ] Strand E: catalog correction (VD17, VD18, ESTC, CCFr) before Session 3; second coding of the origin rows; usage counts by decade 1650–1800
- [ ] Strand E, Session 2: the canon (frame `e_canon`) — begun 5 December (thread A works); Gibbon's reading list next
- [ ] Strand E threads: page images for Millot, Macquer, Buddeus, Desing, Schoonebeek, the *Grand théâtre*; the German original of the *Grand théâtre*; Hübner 1697
- [ ] Enter the Michaud rows of 4 December with page locators
- [ ] Frame and Fill conjectures 1, 3 and 5 (reading): prefaces of Fiedler 1834, Beale 1858 and White 1858, and the 1858 Locals syllabi and papers; "eighth", "tenth" and "eleventh crusade" metaphor sweeps by decade; Bréhier 1907, Larousse, the *Grande encyclopédie*, German encyclopedias after 1880
- [ ] Frame and Fill conjectures 2 and 4: the founding revisions of each Wikipedia edition (Russian against Brockhaus–Efron); how far Mayer, Hehl, Jaspert and the *LexMA* headings number
- [ ] Frame and Fill conjecture 6: rerun the consensus score (`analysis/a1b_median_variants.py`) on the closed Strand B frame
- [x] Commit the analysis scripts to `analysis/` (5 December)
- [ ] Review list of 2 December: Kugler 1880 (scheme not recorded), Harbottle 1904 (which count is main), Mackay 1841 (where contents and text disagree), numbers of Trévoux 1740 and Bouillet 1847/1851, *New American* 1859 `enumerates`
- [ ] Step 6, remainder: Barker, Gibbon, Saint-Allais, Chambers (no text layer), the *Complément* (MDZ), the Gallica items (Furetière 1701, the 1820 programme, the 1834 *Précis*); Caillot H6; Courtin C 5, D 6, B 6, L1
- [x] Step 5, Strand C blind sweep 1750-1822 in archive.org and MDZ (2 December)
- [ ] Strand C in Gallica when its bot check is gone; d'Éon 1774 after the sixth
- [x] Gregory 1790 chapter text: is Tunis seventh? (2 December: no; Tunis unnumbered, Damietta absent; recoded `other`)
- [ ] Rerun the D2 archive.org sweeps (`scripts/browser/archiveorg_d2.js`) and save the hit-level rows this time

- [ ] Rename the repository to drop the trailing hyphen
- [ ] Regenerate and commit `data/wikipedia/`, `data/ledger/`, their scripts, and standalone `site/` pages
- [x] Dictionary chain at full text (search protocol, Strand A), French and English: 34 entries, `data/strand_a/` (10 November)
- [ ] Strand A gaps: Trévoux 1704, 1721, 1732 page images; Moréri 1674–94; *Encyclopédie des gens du monde* t. 7 (1836); d'Harmonville (1842); EB4–7; title pages for Courtin 1824 and Furne 1838; Furetière 1690 page image
- [ ] Strand A, German: Brockhaus, Pierer, Meyer, Ersch-Gruber
- [ ] Compare Wikipedia rev 349190657 with Bréhier (1908) word for word
- [x] Read Murray (2006): vol. 1, p. xxxv, 22 December 2026
- [ ] Read Cetro; rewrite the paper's opening claim
- [ ] Strand B, in this order: Schöll, *Cours d'histoire des états européens* t. 3 (1830); Le Bas's source in *L'Univers*; Lefranc 1838 and 1841; Université programmes and baccalauréat lists 1830–42; *Annuaire du Bureau des longitudes* (1802)
- [ ] Cantù editions 1844–51: which one switched (1842 vol. 11 confirmed Damietta sixth, 2026-11-23)
- [x] Université history programmes 1821–22; any 1822 printing of Desmichels's *Tableau chronologique* (27 November: 1820 programme set, 1821 question table, registration 21 Dec 1822; no separate 1822 printing)
- [ ] BnF (author): *Questions sur l'histoire ancienne … moderne* (Brunot-Labbe, 1822, G-31078, probably the first printing of the official table; 1823, 16-G-434): does the crusade question number them? Per-page PDF €0.70/page excl. VAT, full PDF €45
- [ ] Find a copy of Trognon and Desmichels, *Tableau sommaire pour servir à l'enseignement de l'histoire moderne*, 2e éd. (Colas, 1822): not in BnF, SUDOC, BVB, K10plus, SWB, Jisc, BNE (27 November); left: WorldCat and a manual CCFr search (author), then Bibliothèque Diderot or MUNAÉ
- [x] Marchand, *Textes officiels* t. 1: règlement 13 March 1821, statute 4 Sept 1821 (27 November; no question table printed)
- [x] Page-verify the German schoolbook block (Fiedler 1834, *Handbuch* 1835, Uschold 1839, Weber 1849) (27 November; Uschold and Weber corrected)
- [x] Verify the remaining German snippet rows (Streit 1842, Haas 1844, Beitelrock 1853, Dietsch 1854, Kurts 1860) (28 November: four full sevens; the Stein/Streit atlas split into two rows)
- [ ] Kurts 1860: check the sixth on the page image (MDZ 10348116)
- [ ] Stein atlas universal table (F 4, L1 5 "letzter"): find its source in earlier editions or Wagner's tables
- [x] D1 lead: question-14 answer books 1826–36 (28 November: Bouchitté 1836 cites Desmichels for its division; Delavigne uses the modern slots; Ponelle numbers nothing)
- [ ] Which edition of Desmichels's *Précis* Bouchitté followed; Bouchitté 1838 and later answer books
- [ ] Did Bouillet take the eight from Hachette's own school list (Desmichels's *Précis*, Bouchitté 1836)?
- [x] Do not re-run `scripts/build_strand_a.py` (28 November: retired with the strand tables; it now fails if run)
- [ ] German school histories 1800–33: a Frederick-fifth before 1820?
- [ ] Avendaño (1846): contents of the fourth to sixth
- [ ] How the eight reached English: translations of Bouillet, Cantù, Duruy; British school texts 1850–1900 (lead: Picot, *Historical Narrations in French*, 1846, reuses Bouillet's paragraph). D2: Greene 1851 (from Rendu), White and Beale 1858 (sources unknown)
- [ ] D2 leftovers: case-insensitive headword pass on Johnson's 1876/1881, Chambers's 1888/1923, New International 1917, Americana 1904, Everyman's; the December 1917 "ninth crusade" newspaper cluster; Irish school books; EB 1938/1944 and Lamb (lending copies)
- [x] Decide whether the D2 attribute fields become `works.csv` columns (2 December: no, own 1:1 table; numbering codes derived)
- [x] Approve or amend data model v2 (`docs/design/data-model-v2.md`, decisions A–E), then convert (2 December: built)
- [x] Reread Myers, *General History* (1889 text; 1906 or 1921 printing): is the Fifth identified? (2 December: no; eight stated, Fifth to Eighth unidentified, r42)
- [x] Charles Mills, *History of the Crusades* (1820): does he call his count nine anywhere? (28 November, D2: no; L1 8 and Tunis-Edward as the unnumbered last; the ninth is Russell's, 1831)
- [x] Hand-code the 22 rows in `data/numberings_unparsed.csv` (2 December: converted to claims; Kugler 1880 left for a reread)
- [ ] Raise claim-level evidence (`evidence_scope = claim`, 131 of 1,174 on 2 December): add phrase and locator whenever a book is reopened (replaces the planned `evidence.csv`)
- [ ] Split the grouped Dutch row into separate works
- [x] Reconcile the ledger and the strand tables with `data/works.csv` / `numberings.csv` (28 November: `works.csv` is the single source; ledger mapped, not yet generated from it)
- [x] EB9 (1877) and EB11 (1911): is Edward inside the last number? (28 November, D2: EB9 yes, in the ninth with Tunis; EB11 no, named and excluded)
- [ ] Genre for 66 rows (`data/reconciliation/hand_coding.csv`)
- [ ] Generate the ledger from `claims.csv` (the status values now exist as claim types and counts)
- [x] EB9 and Newman: record the middle cells of their nine (28 November, D2: both H6 4, C 5, D+F 6, B 7, L1 8, L2+E 9)
- [ ] Wikipedia: decide the two coding questions (options in the findings note)
- [ ] LCSH headings for the crusades, by hand
- [ ] Add codes PEO, C1101, ALX, NIC, VAR to `expeditions.csv` if approved

### 2026-12-05 (late): Gibbon's reading list, first pass
Coded Le Beau 1776–81 (H6 as "ordinairement la quatrième", C fifth), the Dublin 1788 Gibbon index, and negative rows for Vertot, de Guignes, Hume, Robertson, Mailly. Reasons r45–r48. Frame statuses updated. 407 works, 1486 claims, 0 errors. Mosheim, Schröckh, Fleury HE t. XIII–XV, Hübner 1697 still not reached.

### 2026-12-05 (late): Strand E closed (option B)
Gap-fill: Hübner 1697 first edition (MDZ) counts four Haupt-Expeditiones, the 1698 edition five; Maclaine's Mosheim (1765) tables have C 4, D 5 and a second fifth for Louis IX; Schröckh XXV (1797) numbers to three; Fleury HE t. XIII–XVI negative; Gibbon's index entries are the same in the London quarto 1788 and octavo 1790. Page images confirmed for Macquer, Millot, Buddeus (1709 already has H6 4 and C 5), Desing (Num. 152; third dated 1160), Schoonebeek (6th and 7th on p. 166), Grand théâtre (t. III p. 321). Closing note, schema-oddities 15 revised and 17–18 added, schema rework scoped (options 1–2; witness layer as future expansion), startup prompt for option 1. 412 works, 1507 claims, 0 errors.

### 2026-12-12: Strand G session 1 (French diffusion 1823–1914)
Protocol `notes/strand-g-protocol.md`; frame and work attributes in `data/strand_g/`; script `scripts/add_strand_g_2026_12_12.py`. archive.org phrase sweep by decade, 13 works coded (Encyclopédie catholique 1840 carries Desmichels's list verbatim; Dantier 1852, Buisson 1887, Raffy 1890, Malet 1900; Bouillet 1847/1851/1854 upgraded), 1,577 claims, 0 errors. Flag: Anquetil's 1817 tables and indexes number the fourth (1204) and "huitième et dernière croisade" (Tunis) before Desmichels, without a modern eight; 1805 first edition unread. Findings: `notes/findings/2026-12-12-strand-g-session-1.md`.

### 2026-12-12: Strand H session 1 (German diffusion and the Frederick-fifth seven, 1780–1914)
Protocol `notes/strand-h-protocol.md`; frame and work attributes in `data/strand_h/`; script `scripts/add_strand_h_2026_12_12.py`. archive.org ordinal sweep (fünfte to achte Kreuzzug, "und letzten" forms) and in-book search, read through a summarizing fetch tool; 27 works (16 full text, 11 snippet), 89 claims, 1,606 claims in all, 0 errors. German print kept two counts to 1914: the Brockhaus D-fourth (1833–66) and the Frederick-fifth seven (schools from 1834; Meyers 1890 and 1909; Jäger 1894 "herkömmliche Zählung"; Weiß 1903 calls the 6-7-8 numbering obsolete). The modern eight entered by a French adaptation (Braconnier–Schwab 1847), then Ritter 1851, Assmann 1859, Röhricht 1891 (D 5), Herder 1905 ("gew. 6 bis 8"). Koch's seven is in German in 1807 (D 5, L1 "siebenten und letzten"), before Schöll's 1823 revision. Findings: `notes/findings/2026-12-12-strand-h-session-1.md`.

### 2026-12-12: Strand I session 1 (Italian diffusion, 1800–1914)
Protocol `notes/strand-i-protocol.md`; frame and work attributes in `data/strand_i/`; script `scripts/add_strand_i_2026_12_12.py`. archive.org ordinal sweep 1800–1869 and in-book search in the built-in browser (page images for Cantù 1842 and the Versailles list only), then a summarizing fetch tool after the browser device went offline; 1870–1914 not swept. 28 works, 82 claims, 1,775 claims in all, 0 errors. Cantù switched to the modern eight between the 3rd ed. (1844) and the 7th (1851); his 1842 fifth is Innocent III's projected crusade (prior coding corrected). Frederick-fifth seven in Pomba 1844/1848 (seventh = Edward), Teatro universale 1845 (D+F 5, L1+L2 6, Edward 7; first dated 1834 in error, corrected 13 Dec), Rucca 1844, Odescalchi 1854. Earliest Italian full modern eight: Lévi Alvarès in Italian (Florence, 1845, trans. Della Latta). No Italian complete eight before 1823 (Prezziner 1821 nearest). Findings: `notes/findings/2026-12-12-strand-i-session-1.md`.

### 2026-12-13: Strand I session 2 (Italy 1870–1914, programmes, page-image checks)
Script `scripts/add_strand_i_2026_12_13.py`. archive.org ordinal sweeps 1870–1914 and the lost 1840–69 windows, totals sweep ("otto/sette crociate"), in-book search, IIIF page images. 21 works, 58 claims, 1,833 claims in all, 0 errors. Official programmes: technical schools 1860–61 "le sette crociate"; Naval Academy exam 1896 "otto crociate principali" (both page images). Modern eight usual in 1873–1906 books found (Rovighi, Casagrandi, Bragagnolo/Paravia 1894, Almanacco 1896), but the Frederick-fifth seven persists in Boccardo's encyclopedia 1878 (Pomba's text, Edward seventh) and Zalla's school manual 1890; Moréri's eight in Ceccaroni's Catholic dictionary 1897. Session 1 corrected: Teatro universale is 1845; Pomba's seventh is Edward; Lévi Alvarès translation is Florence, trans. Della Latta. Findings: `notes/findings/2026-12-13-strand-i-session-2.md`.

### 2026-12-15: Strand H session 2 (early Brockhaus; German counts 1783–1833; calls)
Script `scripts/add_strand_h_2026_12_15.py` (after the session-1 script). 12 works, 23 claims (c06001+). Brockhaus has D 4, F 5, L1 6 (`german_six`) by 1817–19 (4th ed. 1819 read in full text), before the Paris programme of 1820; a D-fourth in 1813. No German C 4 + F 5 before Fiedler 1834. An older Frederick-fourth count runs 1783–1833. Koch paragraph of session 1 withdrawn (Koch 1771 already in corpus). Calls recorded as protocol amendments. Findings `notes/findings/2026-12-15-strand-h-session-2.md`.

### 2026-12-25: Strand M (Venice and the Fourth Crusade, 1204 to the present)
Collected at John's request after v0.9.0, kept in `data/strand_m/` and not merged. Protocol `notes/strand-m-protocol.md`; findings `notes/findings/2026-12-25-venice-fourth-crusade.md`; analysis `analysis/strand_m_analysis.py`. 96 works, 31 other counts, a frame of 60 text versions. No Venetian text found numbers the expedition before Foscarini 1752 (as Fifth); "Fourth" from Buttura 1816. Every row checked against its source; no human second coding.

### 2026-12-25: Strand M, second pass (every crusade in Venetian books)
At John's request. New table `data/strand_m/all_crusades.csv`; five works added, Bellomo moved to the Venetian layer and dated 1840. Earliest Venetian numbers found: First 1752, Second 1755, Third 1785, Louis IX as Seventh 1837 and Eighth 1840. Complete lists: Bellomo 1840 (older French count), Musatti 1881 (modern, Third to Eighth), city magazine 1928 (modern). Fifth onward still varies in 1938 and 2008. No number found for the Barons or Edward.
