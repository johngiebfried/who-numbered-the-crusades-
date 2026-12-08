# Findings, 8 December 2026: Strand F, Session 0 (frame and sweep) and Session 1 (first part)

Branch `strand-f-early-print-s0`, stacked on `strand-e-eighteenth-century` (PR #9). Protocol: `notes/strand-f-protocol.md` with Amendment 1. Scripts: `scripts/build_strand_f_frame.py` (frame), `scripts/build_strand_f_sweep_hits.py` (sweep table), `scripts/add_strand_f_2026_12_08.py` (every row below), `scripts/browser/strand_f.js` (browser helpers). Reads are archive.org djvu text unless the row says the page image was viewed, and EEBO-TCP keyed text through EarlyPrint's BlackLab where it says so.

Record at close: 425 works (+13), 1,538 claims (+31), 96 citations (+3); `validate.py` 0 errors, 268 warnings (unchanged).

## 1. Headline

**Miraeus is not first (F1 holds).** Printed numbered series of three or more crusades exist a century before the *Fasti Belgici* (1622), in four independent lines, all confirmed on page images:

1. **Jean Lemaire de Belges, *Traicté de la différence des schismes et des conciles* (Lyon 1511; read in the 1533 *Promptuaire des conciles*, Lyon: Romain Morin).** He numbers the *passages vniuersels*: "le grand passage & le pmier vniuersel de Godeffroy de Bouillô" (Clermont, fol. XLVIII), "Et fut le second passage vniuersel" (Vézelay, fol. XXXI), "Et fut lors le troisiesme passage vniuersel" (Barbarossa, leaf 67). The heading at Vézelay calls it "la seconde croisee". The count is keyed to the councils that proclaimed each passage, and Lemaire cites Platina beside the second. He also says he has made "vng recueil sommaire ... de tous les aultres passaiges qui ont este depuis en vne autre oeuvre par moy compillee": a list of the later passages may survive in another of his works. The English translation (London 1539) keeps the count ("the seconde passage vnyuersall", "the thyrde generall viage").
2. **Jean Crespin, *L'estat de l'Église avec le discours des temps* (Geneva 1556; read in the 1581 edition).** Under Eugenius III (p. 295, image): "& fut le secod passage vniuersel, ce dit Iean le Maire. Mais ce fut la tierce expedition pour aller en Ierusalem. La premiere sous Vrbain II. la seconde sous Paschal l'an 1101." Later (OCR only): "la quatrieme expedition outre Mer" of Philip Augustus and Henry II. This is a count keyed to popes, with 1101 second and the Third Crusade fourth: **Miraeus's first four slots, in a Protestant Geneva chronicle**, which names and corrects Lemaire's count. The English translation (London 1602) has the same four.
3. **André Favyn, *Le théâtre d'honneur et de chevalerie* (Paris 1620).** "Le Second Voyage de la Terre Saincte fut fait par nostre Roy Louis le Ieune" (p. 1540, image); "Le quatriesme Voyage d'Outre-Mer, entrepris par les Paladins François, fut en l'Année Mil cent quatre vingts dixhuit" (p. 1548, image), with Thibaut of Champagne, Villehardouin, Dandolo and Constantinople. The third is not numbered in the French body text (p. 1543); the English of 1623 has "the Third Voyage". **The 1202–04 expedition is fourth in 1620**, ninety-six years before Fleury's discourse, which Strand E had as the earliest modern fourth.
4. **Étienne Pasquier, *Les recherches de la France*, livre VI ch. XXV (read in Paris 1633; Pasquier died 1615).** The chapter title is "Quel fruict nous rapportasmes des voyages d'outremer, que nos ancestres appelloient Croisade" (p. 532, image). It begins "Je trouve que nous fismes six voyages notables... Le premier sous le regne de Philippes I. le second sous Louys le Ieune, le tiers sous Philippes second, dit le Conquerant, le quart par Baudoüin Comte de Flandres, les 5. & 6. par sainct Louys." That is a French six, with 1202–04 fourth. It confirms the unverified prehistory row (Pasquier "six", from Tyerman). **Its date is the open question.** If the chapter is in the 1596–1621 editions, it is older than Miraeus.

Three more witnesses number one or two expeditions before 1622:
- **Curione, *Sarracenicae historiae* (Basel 1567), p. 124 (image):** "altera expeditio in Syriam facta est: profecti sunt Vuilhelmus Aquitaniae dux, Vgo Magnus... Stephanus Carnutum comes, qui ex priore expeditione domum reuersus erat". 1101 is the second, against the first; the English of 1575 adds "a thyrde Voyage".
- **Gretser, *De Cruce Christi* t. III (Ingolstadt 1605), p. 33 (image):** "altera haec expeditio Cruciata in terram sanctam miserrime dissipata" and "ex hac altera, eaque publica expeditione" (1101). Book II is "de Cruciatis in Palaestinam expeditionibus". Gretser is the source Miraeus sends readers to, and he already has Miraeus's unit (*expeditio Cruciata*) and Miraeus's 1101 second.
- **Mayerne Turquet, *Histoire générale d'Espagne* (Lyon 1587), in the English of 1612:** Lateran IV, "which was the fifth expedition made by publike decree and Councell" (Andrew II). The French is not yet read.

## 2. What this does to the hypotheses (provisional; Sessions 2–5 still to come)

- **F1 (Miraeus not first): holds.** Lemaire numbers three in 1511 (edition read 1533), Crespin four in 1556 (edition read 1581), Favyn reaches a fourth in 1620, Pasquier counts six before 1615 (edition read 1633).
- **F2 (papal origin): mixed.** Lemaire keys his passages to councils, and Crespin keys his expeditions to popes, with "sous Vrbain", "sous Paschal": that is Miraeus's form. But the papal *histories* do not number: Platina (1481) and Platina with Panvinio's continuation (1562) have no ordinal at OCR level. Ciaconius, Baronius and Bzovius are not yet read. The pope-keyed count appears in a council history and a Protestant chronicle of the church, not in a life of the popes.
- **F3 (precedent lists in crusade and Turkish-war writing): not yet tested** (f_turk is Session 2). Curione's Saracen history numbers one.
- **F4 (medieval inheritance): strengthened as a lead.** Lemaire's unit is the *passage vniuersel*, the French of *passagium generale*. The rank-word lead of Amendment 1.3 runs back to 1511: Lemaire's "vniuersel", Crespin's report of it, Gretser's "publica expeditio", Mayerne's "made by publike decree and Councell". Holinshed (1577) and the English Hayton (c. 1520) say "generall passage" without numbers. The medieval check (f_medieval) is untouched.
- **F5 (Catholic before Protestant): holds at the very start, then the lines cross.** Lemaire (Catholic, 1511) comes first; Crespin (Protestant, 1556) gives the first pope-keyed count with 1101; Pasquier and Favyn (Catholic, French) number French voyages. The Miraeus slots appear in a Protestant book sixty-six years before Miraeus.
- **F6 (count noun first): holds.** The ordinals attach to *passage*, *expedition* and *voyage*; "croisée" and "croisade" name the enterprise or its preaching (Lemaire's "seconde croisee" is a heading, beside the numbered passage). No ordinal attaches to a collective.

**Two families, not one.** The papal-expedition family (Crespin 1556 → Gretser 1605 → Miraeus 1622 → Besold, Fuller, Lenfant) counts 1101 second and keys the count to popes. The French-voyage family (Pasquier, Favyn, later Daniel's five and Hénault's six) counts the voyages France made and puts 1202–04 fourth. Lemaire's count of universal passages stands behind both: Crespin names it, and Favyn's and Pasquier's sequences follow its slots for the first three.

## 3. Session 0: frame, catalogs, sweep

**Frame (259 rows; `data/strand_f/frame.csv`).** Tier 1: f_papal 24, f_turk 12, f_sources 25, f_orders 12, f_calendar 7, f_chronicle 15, f_medieval 16, start nodes 12. Tier 2: 10 per frame (f_calendar 1); tier 3: 85. Catalog hits were screened twice by title (browser and builder); raw counts per query are in `data/search_log.csv`.

**Catalogs.** ISTC (JSON API in a cerl.org tab), USTC (page data), VD17 (K10plus SRU) and the BnF (SRU) were reached by script. VD16 and EDIT16 have no scriptable endpoint, and USTC carries their records. ESTC did not load. CCFr is a form only. GW: ISTC carries the GW numbers. EEBO-TCP at Michigan is behind Cloudflare (not passed); EarlyPrint's BlackLab was used instead. CAMENA and Corpus Corporum were not reached.

**Sweep (`data/strand_f/sweep_hits.csv`, 169 items).**
- *EarlyPrint (EEBO-TCP keyed text, 1450–1675):* 7 CQL families, 3,027 hits, 106 items in a crusade context. It found Lemaire 1539, Crespin 1602, Favyn 1623, Mayerne 1612 and Curione 1575.
- *DTA (keyed, to 1700):* 251 hits, no crusade ordinal.
- *archive.org full text (OCR control, 1450–1675):* 376 queries, 84 items in a crusade context. It found Curione 1567, Lonicer 1578 (Curione's text), Bucelin 1664 ("Alteram expeditionem contra Saracenos mittit Paschalis"), Coppenstein 1625 ("altera Expeditio Cruciata"), and the English Machiavelli ("a fifth Expedition to the Holy Land", 1675; not found in the Italian of 1532 by OCR).

Status: 89 untriaged, 42 other referents, 23 no crusade, 9 misdated, 5 known, 1 relative.

**The BnF catalog adds Mamerot**, *Les passaiges d'oultremer faitz par les Francoys* (Paris 1518; written c. 1474). It is not on archive.org and goes on the author's list.

## 4. Session 1 done and not done

Done:
- The originals of the sweep's leads on page images (Lemaire, Crespin, Favyn, Pasquier, Curione).
- Miraeus's chain, first hop: Gretser (numbers 1101 second), Divaeus (OCR negative), Robert of Torigni (medieval: rule 3, open), "Ioannes Scholasticus Santensis" (not identified).
- Platina 1481 and 1562 (negative at OCR level).

Not done (carried to the next session):
- Crespin's fourth on the image; Favyn's French third.
- The first editions: Lemaire 1511, Crespin 1556, and the edition in which Pasquier's chapter first appears.
- Mayerne's French.
- The 1609 *Origines* on the page (its OCR text is short and has no crusade ordinal).
- Ciaconius, Baronius XI–XII, Bzovius, Panvinio's Epitome.
- Hübner's and Schoonebeek's sources.
- Gretser's own sources (rule 2).
- Lemaire's other "recueil" of passages.
- Carion and Bullinger's "twelve": Carion 1532 and the 1592 *Chronicon* are negative at OCR level, and Bullinger's text is not identified.

## 5. For the author to check by hand

| Item | Why | Where |
|---|---|---|
| Pasquier, *Recherches* VI.25 in the 1596, 1607, 1611 and 1621 editions | Is the six older than Miraeus? | Gallica; MDZ |
| Lemaire, *Traicté* (Lyon 1511) | First edition of the three passages | Gallica (bot check) |
| Crespin, *L'estat de l'Église* (Geneva 1556) | First edition of the four expeditions with 1101 | Gallica, e-rara |
| Mamerot, *Les passaiges d'oultremer* (Paris 1518) | A French history organized by passages, written c. 1474 | Gallica |
| Lemaire's "recueil sommaire ... de tous les aultres passaiges" | A numbered list of the later passages? | Lemaire scholarship |
| "Ioannes Scholasticus Santensis" | Miraeus's source | Belgian hagiography |
| VD16 (Türck, Jerusalem, Heerfahrt, Meerfahrt, Creutz, Zug); EDIT16 (crociat, Terra Santa, Turco, passaggio); CCFr (croisade, guerre sainte, outremer); ESTC | Catalogs not reached by script | gateway-bayern.de; edit16.iccu.sbn.it; ccfr.bnf.fr; estc.ucr.edu |
| Bullinger's text behind "Carion and Bullinger, twelve" (Constable 2001, 17 n. 83) | Unconfirmed prior claim | Constable's note |
