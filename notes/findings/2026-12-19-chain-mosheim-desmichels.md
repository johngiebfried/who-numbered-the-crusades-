# The chain from Mosheim to Desmichels: what is now shown, and what is still inferred

19 December 2026, Claude, in the Claude desktop browser (archive.org, Google Books full view). This follows the pre-Koch sweep (`2026-12-15-pre-koch-sweep.md`) and the French numeral sweep (`2026-12-15-french-numeral-sweep.md`, §§5–7). The script is `scripts/add_chain_evidence_2026_12_19.py`, run after `add_pre1771_milieu_2026_12_15.py`. It adds 2 works, 14 claims (c09001–c09014, a fixed range kept apart from parallel branches), 3 citations, 1 stemma row, 2 agents and 5 search-log rows. It also adds notes to three rows: Choiseul, Desmichels 1823 and Le Beau. Totals: 821 works, 2,431 claims, 0 errors, 174 warnings. Page images are in the project files, under `evidence/chain-mosheim-desmichels/`.

## The chain, link by link

| Link | Status before | Status now | Evidence |
|---|---|---|---|
| Mosheim 1755 → Maclaine 1765 | translation (documented); tables are Maclaine's | unchanged | PR 25 |
| Maclaine 1765 → Koch 1771 | hypothesis | dead end (21 Dec): no intermediate text or carrier; see 2026-12-21-maclaine-koch-gap.md | PR 41 |
| Koch → Choiseul 1809 | inferred (same slots, same leaders) | **Choiseul used Koch's book** (documented). The list itself is still uncited | Preuves n. 167 (p. 292) and n. 199 (p. 302), page images |
| Choiseul → Desmichels 1823 | none | **inferred, with two supports**. Desmichels cites Choiseul by c. 1840 | Précis 7th ed., p. 232 n. 1, page image |

## 1. Choiseul's unnamed source

- **Choiseul read Koch.** I read the djvu text of all three archive.org copies for the names of possible sources, then checked the hits on page images. The *Preuves et éclaircissemens* cite Koch twice:
  - note 167, p. 292, on the Hanse: "Voyez Koch, *Tableau des révolutions du moyen âge*, Ve. période";
  - note 199, p. 302, on gunpowder: "(cité par Koch)", then "Voyez Koch, *Tableau des révolutions du moyen âge*, Ve. période. On trouve dans cet ouvrage des détails précieux …".

  The title form "du moyen âge" is the one used by the 1790 edition (`sc-1790-koch-tableau-t2-tablettes`). Koch's fifth period is the age of the crusades. These two notes are now in `citations.csv` as `cites`, documented.
- **Note 12 still cites nothing.** The stemma row Choiseul → Koch 1790 stays `inferred`. Its evidence now records that Choiseul had the book in hand. That is as close as the text gets: same slots (1–7), same leaders (Boniface, Andrew II 1217, Frederick II 1228, Louis 1248), and a book he cites twice for other matters.
- **Choiseul cites none of the other candidates.** There is no Mosheim, Maclaine, Moréri, Heeren, Mailly, Velly or Anquetil. Hénault is cited once, on a point that has nothing to do with the crusades. Ameilhon is cited once (note 89, *Bas-Empire* liv. CIV–CV, on the Catalan Company).
- **Who printed "seven without Andrew"?** A seven that leaves Andrew out and keeps Frederick II is the Frederick-fifth seven (C 4, F 5, L1 6, L2 7). Nothing found before 1809 prints it. The nearest is Gregory 1790 in English (C 4, F 5, L1 6). Its first French witness in the corpus is Desmichels and Trognon's official *Tableau sommaire* (1820). Choiseul's "d'autres en comptent huit" is the list he then prints. So the "others" may be no more than Koch plus Tunis. The Moréri eight (H6 4) is not the eight he lists.

## 2. Lemoine's 1808 Discours: a second entry in the same contest with C 4 and D 5

`sc-1808-lemoine-discours-croisades`: Lemoine, *Discours qui a obtenu la première mention honorable* (Paris 1808). It is in full view on Google Books (NmwPAAAAQAAJ). I read the whole text layer and checked pp. 29–30 on page images.

- His survey runs:
  - "la seconde" (E2);
  - "Celle qui suivit" (E3, which he numbers elsewhere: "la troisième croisade", c. p. 100);
  - "la quatrième" (1204, Zara and Constantinople);
  - "On rattache la cinquième à Jean de Brienne; mais plusieurs autres remplissent à peu près la première moitié du treizième siècle".
- Frederick II is named but not numbered, and so are Louis IX's two expeditions. There is no total.
- **What this means.** A year before Choiseul printed his eight, another entry in the same Institut contest had C 4 and D 5. Lemoine's fifth is Damietta under John of Brienne. Choiseul's is Andrew's expedition of 1217. Desmichels's 1823 fifth has both ("Chefs: André II, de Hongrie, et Jean de Brienne"). So the modern 4–5 was already the learned usage around the 1806–08 prize, and not only Koch's.

## 3. Reviews of Choiseul, 1809–10

I found these through the Google Books data feed and read them in full view:

- *Journal général de la littérature de France*, 1810, nos 2–3: two articles (pp. c. 55–59 and 83–86). They summarize the argument and dispute his praise of the Teutonic Order.
- *Mélanges de philosophie, d'histoire, de morale et de littérature*, t. VIII (1810), pp. 145 ff. This is the paper's third piece on the contest. It reviewed Lemoine first, then Heeren (t. VI, p. 145).
- *Göttingische gelehrte Anzeigen*, 1810, c. pp. 729–735. The review is unsigned, in the Göttingen house that also published Heeren.
- *Morgenblatt für gebildete Stände*, 1809, p. 429 (a notice), and the *Bibliotheek van theologische letterkunde*, 1810 (a listing).

- *Nouvelles politiques, nationales et étrangères*, 1810 (Google Books jhH4ymLRyoIC, read 20 Dec): a two-part review, "Premier article" in the issue of Tuesday 23 October 1810 and a second article about a week later. It praises the notes in general ("pas la partie la moins intéressante") and disputes his view of the mendicant orders.
- The Institut's own report: *Moniteur* 1808, p. 726 (MDZ bsb10487403), on the séance publique of Friday 1 July 1808. The prize was shared by no. 4 (Choiseul-Daillecourt) and no. 10 (Heeren); honourable mentions went to no. 6 (Lemoine) and no. 9 (Le Prévost d'Iray). It gives entry numbers and epigraphs only, with no summary of the essays. The *Moniteur* also reviewed Lemoine (Peuchet, pp. 1058–59, late September 1808), with no count.

None of them mentions note 12 or any count. **Result:** the eight drew no comment in 1809–10. It sat in the apparatus, as Ellenblum's thesis would predict.

## 4. Ameilhon (and Le Beau)

- Ameilhon's own volumes (t. XXII–XXVII, 1781–1811) begin after the crusades. The archive.org djvu text of the Saint-Martin reprint (vols 14–22, 1824–36) has no ordinal past "première" and "seconde croisade" outside Le Beau's text.
- Le Beau's t. XX (1776), already coded as `se-1776-lebeau-bas-empire`, has Moréri's slots: "une nouvelle Croisade, que l'on compte ordinairement pour la quatrième" (H6, p. 273), with "Maimbourg hist. des Crois. l. 7" in the margin, and "Cinquième Croisade" for C. I checked p. 273 on a page image.
- Choiseul cites Ameilhon only for the Catalans. **So Ameilhon is not a source for the modern slots.** The *Bas-Empire* gives Choiseul Maimbourg's count, which he did not follow.

## 5. Desmichels and Choiseul

- **Direct, but late.** The 7th edition of the *Précis de l'histoire et de la géographie du moyen âge* (Colas and Hachette; archive.org dates it 1840) adds chapter bibliographies. The note to "§ II. Résultats des croisades" (p. 232 n. 1, page image) reads: "Michaud, tome V, chap. 18; — Heeren, *Influence des Croisades*; — Choiseul d'Aillecourt, *Considérations sur l'influence des Croisades*; — Voltaire, *Essai sur les Mœurs*." It is coded as row `sg-1840-desmichels-precis-7e`, with a `bibliography` citation.
- **For 1823: inferred.** I added a stemma row from Desmichels 1823 to Choiseul, marked `inferred`, on three grounds:
  1. The slots are the same, and so are the named leaders: Andrew of the fifth, and Frederick II's in 1228.
  2. Desmichels switched counts between 1820 and 1823. The 1820 *Tableau sommaire* (with Trognon) has the seven without Andrew, naming Andrew's expedition without numbering it. The 1823 *Tableau* has the eight with him. These are exactly the two counts that Choiseul's note 12 sets side by side. This is the strongest circumstantial point.
  3. Desmichels names Choiseul's book by c. 1840.

  Against it: the 1823 *Tableau* and the 1835 Brussels *Précis* cite nothing, and "huitième et dernière" is the usual formula for a last crusade (Hénault's "sixième et dernière" is the same formula).

## 6. Second pass (20 December): Koch's sources, Marchangy, Michelet

This pass ran through WebFetch to archive.org, because the desktop browser was offline.

- **Koch 1771 names no Mosheim.** I read the whole djvu text (`tableaudesrvolu07kochgoog`).
  - The *Avertissement* and notes cite Orosius, Jordanes, Procopius, Lazius, Vertot, Baronius, Pagi, Marca, Leibniz, Giannone and Muratori.
  - The crusade notes cite Maimbourg and the *Gesta Dei per Francos*.
  - The count is stated flatly: "On en compte proprement sept de ces expéditions, entreprises en Orient". No source is given.
  - So the Maclaine → Koch link still has no textual support. Koch cites Maimbourg, whose fourth is Henry VI's crusade, and does not follow him.
- **Marchangy took his eight from Choiseul.** *La Gaule poétique*, t. 5 (archive.org copy dated 1813) cites "Choiseul d'Aillecourt, *Infl. des Crois.*" at least five times, by page. Its footnote, "On compte huit Croisades; la première eut lieu en 1095, la huitième se termina par la mort de saint Louis", repeats Choiseul's note 12, which also has 1095 and also ends the eighth with "qui se termine par la mort de saint Louis". I added a `cites` citation (documented) and an `inferred` stemma row. This means a total of eight, derived from Choiseul, was in a popular Restoration book from 1813, ten years before Desmichels. The slots stayed in Choiseul (and Peignot 1817).
- **Michelet read Choiseul.** Michelet's *Écrits de jeunesse: Journal 1820–1823* lists "Choiseul d'Aillecourt, *Influence des Croisades*" and Heeren among his readings. Only an fts snippet of a lending copy was available, so I have not seen the date of the entry. Michelet was then a young history teacher in the Paris collèges, the milieu Desmichels taught in. This is context, not proof of what Desmichels used. Not coded.
- **Reviews.** The *Annales des voyages* (1809) reviews Heeren and notes that Choiseul "vient de publier". There is no count in that snippet.

**Revised chain.** Choiseul's printed eight had three French readers before 1823: Marchangy (1813, the total only), Peignot (1817, the full list, attributed) and Michelet (read, 1820–23). Desmichels moved from Choiseul's "seven" (1820) to his "eight" (1823) inside that circle. The 1823 link is still inferred, but it is no longer isolated.

## 7. The fourth entrant: Le Prévost d'Iray (21 December)

The *Moniteur* report names four entrants. The fourth is no. 9 (honourable mention), Chrétien-Siméon Le Prévost d'Iray, censeur des études at the Lycée impérial. He won the Institut's prizes of 1805 (George Syncellus) and 1807 (Roman Egypt, printed 1816), and he shared the 1810 prize on the historians of Alexius Comnenus with Wilken (*Histoire de la Classe*, Mémoires de l'Académie, 1833). I found no printed crusade memoir. It is not in Brunet's *Manuel*, the BnF catalogue, or Dantès 1875. The manuscript may survive in the Institut's archives.

His school book does survive: *Tableau comparatif de l'histoire moderne* (1804), "adopté comme classique ou élémentaire par le gouvernement, pour les lycées" (Gallica bpt6k6529733j; row `sc-1804-leprevost-diray-tableau-histoire-moderne`). From the page images:

- p. 2: "la quatrième croisade, dont la prise de Constantinople est la suite, en 1204" (C 4);
- p. 34: "André II, en 1217, est, avec Jean de Brienne, à la tête de la sixième croisade" (D 6).

The two numbers do not fit one series. The D 6 is Moréri's slot and the C 4 is not. Still, a government lycée chart had C 4 in 1804, beside Sérieys 1803 (C 4, L1 5). The C 4 was already in French school use before 1809. What Choiseul added was the run D 5, F 6, L1 7, L2 8.

**Closed (21 December, expansive tier item 4).** A last check finds no printed crusade memoir by Le Prévost d'Iray.
- archive.org has his plays (*Les troubadours*, 1797/1801; *Alphonse et Léonore*, 1798) and *Poésies fugitives* (1826), and nothing on the crusades.
- A full-text search for his name with "croisades" gives no hits.
- The Institut's own history (Mémoires, t. VII, 1833) confirms the three prizes: 1805 Syncellus, 1807 Roman Egypt, and 1810 shared with Wilken.
- The *Moniteur* index for 1799–1814 lists a prize to him at p. 648 and nothing on a crusade essay.

So the 1808 no. 9 entry survives, if at all, only as a manuscript in the Institut's archives (a reading-room item). The 1804 *Tableau comparatif* row stays as coded.

## Still open

- Maclaine → Koch. Does Koch's 1771 preface or Strasbourg teaching name Mosheim or Maclaine? This needs the 1771 front matter and Koch's lecture notes, if they survive.
- Choiseul's prize manuscript (Institut archives, 1808). It may differ from the 1809 print. Choiseul says he revised the text before publishing.
- Desmichels's 1820–23 working library. The 1822 *Tableau sommaire* and BnF G-31078 are still the author-only items.
- Regenbogen 1809. Dacier's 1810 *Rapport* was negative (PR 25), and the Institut's 1 July 1808 report (*Moniteur* p. 726) names entries without summarizing them. The fourth named entrant, Le Prévost d'Iray (no. 9), is unread; his memoir may never have been printed.

## Note on a lead from the English 1800–1850 thread (PR 28)

That thread reports that Talboys's Oxford tables (c. 1840) and Riddle (1840) build on Vater's German tables, and that Crichton's Edinburgh translation (1828) was the first Koch in English. Both are downstream of this chain: they are later than Choiseul 1809 and Desmichels 1823. Vater's tables are already in the corpus as `sc-1819-vater-tafeln`, with H6 4, D 5, F 6. That row is later than Choiseul and is not the modern eight, so it cannot be Choiseul's source. It matters only for the English branch.
