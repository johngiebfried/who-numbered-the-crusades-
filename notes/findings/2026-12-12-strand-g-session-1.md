# Strand G, session 1: French diffusion of the modern eight, 1823–1914

12 December 2026. Scoping, protocol (`notes/strand-g-protocol.md`) and a first sweep. Script: `scripts/add_strand_g_2026_12_12.py`. New: 18 works (13 first pass, 2 in the follow-up, 3 in the archive.org series pass: Lefranc 1850, Chevallier 1859, Grégoire–Gaillard 1895), 2 Bouillet rows upgraded from snippet to full text, 87 claims, 2 stemma rows, `data/strand_g/` (frame of 23 seeds, work attributes). Record: 1,604 claims, 0 errors, 177 warnings (none new).

**Read in full text** (archive.org djvu text, read in the browser; imprints from archive.org metadata; no page images viewed this session): Encyclopédie catholique t. 9 (1840), Desmichels *Précis* (Brussels, 1847), Dantier (Dezobry, 1852), Bouillet 1847, 1851, 1854, Buisson *Dictionnaire de pédagogie* (1887), Raffy (1890), Malet (1900), Vaublanc *Tables* (1828). **Contents or index level only:** Darras t. 43 table (1875), Anquetil 1817 tables and indexes. **Snippet only:** Huré and Picard (1864), Le Bas (1847), both Gallica search results. Gallica texteBrut was not opened, so John was not asked for ticks.

## 1. Flag first: Anquetil's tables and indexes (threatens a narrow reading of "Desmichels first")

The Janet et Cotelle issue of Anquetil's *Histoire de France* (1817; Anquetil d. 1806, first edition 1805, not read) prints ordinals for the crusades in its tables and indexes, though its narrative numbers none (Louis IX's first crusade is "sa première croisade", person-relative):

- t. 2, *Table chronologique*: "1187-89 Troisième croisade", "1204 Quatrième croisade, 116", "1269 Huitième et dernière croisade, 195".
- t. 2 index, Louis IX: "Fait voeu de prendre la croix pour la sixième croisade, 163".
- An index volume's CROISADES entry runs "La troisième, 159 = La cinquième, 167 = Contre les Albigeois, 174 = Sixième croisade, 233 = La septième croisade, 234 = Huitième et dernière croisade, 281".

So in 1817, in a mass-market French history, **C is fourth and Tunis is "huitième et dernière"**: the two ends of Desmichels's list. It is not a modern eight: Louis IX's first crusade is the sixth, D and F carry no clear number, the indexes (several hands) contradict each other ("sixième croisade, 286" after "huitième, 281"), and Strand C's ordinal-word sweep missed it because the ordinals are table and index headings. The claim "Desmichels is the earliest complete modern eight" survives on this evidence. The claim "Tunis was first called the eighth by Desmichels" does not, and neither does any sentence implying French print before 1823 had only dictionary eights. Coded `sg-1817-anquetil-histoire-de-france` at contents level, with the unidentified fifth and seventh as `referent_text` claims. **Follow-up, same day:** the same table headings (Troisième, Quatrième, "Huitième et dernière croisade") are in a 1821 issue (archive.org `bub_gb_jpjOrYsfyiQC`, different pagination: p. 209, p. 343) and the 1822 issue, so they are not an artefact of the 1817 issue's indexers. The 1805 first edition and the 1813 Garnery/Fautin issue's volume 2 are not on archive.org (the 1813 item is a later volume with no crusade ordinals). Before anything is printed: read the 1805 edition's table and the page images of the index (archive.org `histoiredefranc05anqugoog`, `histoiredefranc02anqu`), and ask whether Desmichels's 1820 programme drew on Anquetil's tables. The 1828 Vaublanc *Tables* (written "pour servir de suite à l'Histoire de France de m. Anquetil") have a different set (H6 fourth, L1 seventh, L2 eighth), so the Anquetil family forked, and the Moréri-type eight outlived Desmichels in French tables.

Nothing else found threatens Desmichels: archive.org full text, 1700–1822, gives 8 hits for "huitième croisade" and 16 for "huitième et dernière croisade". These are Anquetil (1817–22 issues), Moréri 1740/1759 (Edward or the Venetians' war, the old Moréri eight), Michaud 1822 and a few incidental uses. The 1823–29 window has 2 and 1 hits (Courtin's *Encyclopédie moderne* 1826, Vaublanc 1828).

## 2. What the sweep and reads show

Phrase counts (archive.org items with the phrase, French, 1823–1914, nine windows): "quatrième croisade" 3,393; "cinquième" 1,141; "sixième" 784; "septième" 651; "huitième croisade" 324; "huitième et dernière croisade" 77; "neuvième" 70. Counts are items, not works (multi-volume sets, scans and reissues repeat). The "huitième" curve is flat from the 1840s (53, 37, 42, 39, 55, 20, 67 per window): the term enters in the 1830s–40s and does not grow. **No rates are given**: the hit pool is dominated by regional history, periodicals and genealogy, and the classifier used to triage 165 candidate books is a keyword heuristic, good for finding but not for coding. Only the 13 works above were read at claim level.

**G1, exam-prep route: supported, not proved.** The eight appears outside exam manuals first as Desmichels's own wording. The Catholic *Encyclopédie catholique* (Desbarres, vol. 9 dated 1840) has his list almost verbatim ("Huitième et dernière croisade, 1270. — Chefs : saint Louis, Charles d'Anjou, le prince Édouard d'Angleterre"), two years before Bouillet. Dantier (Dezobry, 1852) uses his heading formula ("Quatrième croisade (1202-1204). Chefs : …; sous le pontificat de …"). Desmichels's *Précis* is reprinted in Brussels in 1847 unchanged. Buisson's state teacher-training dictionary (Hachette, 1887) and Raffy's cram book *Répétitions écrites* (1890) carry the eight in its modern form. Not tested: whether manuals other than Desmichels's line number it, because the 1824 *Manuel* and Bouchitté 1836 are already in the corpus and the later editions were not read. The 1826 and 1829 Ponelle answers that number only the fourth show that manuals did not all copy.

**G2, Hachette/Bouillet route: weakened.** Hachette was already co-publisher of Desmichels's *Précis* in 1834 (4th ed., "L. Colas and L. Hachette"), eight years before Bouillet. Bouillet's text is stable in 1842, 1847, 1851 and 1854 (the same passage: "La cinquième croisade, entreprise sous le pontificat d'Honorius III (1217)"; the seventh appears only as a parenthetical "(7e)" in 1851, OCR "7*", unchecked). The Hachette school list is not uniform: Malet's school history (1900) has the full eight in running text; Duruy's *Histoire de France* (1876) and Lavisse's cours élémentaire (1913) do not enumerate. So Hachette carried the eight in reference books and some textbooks, and the route was through a house that already published Desmichels, not through Bouillet as origin. Bouillet's own source remains unknown.

**G3, Catholic before Protestant: not testable yet.** The earliest adopter outside the Desmichels line (Encyclopédie catholique 1840) is Catholic, and Darras's Catholic church history indexes the eight in 1875, but Desmichels, Bouillet, Dantier and Buisson are lay or state books. N is too small and the Protestant side is empty (Protestant publishers, Lichtenberger, Pressensé and Reuss were not reached). Do not state a confession result.

**G4, school series and "usual practice": partly supported.** By 1842 at least Desmichels (several editions), the 1824 *Manuel*, Bouchitté, Ansart, the Encyclopédie catholique and Bouillet had the eight, which makes the *Complément*'s "l'usage le plus général" a fair report of the Paris market. The series after 1842 are mostly unread (Duruy, Lavisse–Rambaud, Gazier, Ducoudray, Mame, Poussielgue, Colin, Belin).

**Counter-patterns, recorded.** Michaud's own eight (H6 fourth) runs to the 1886 abridgement; the *Dictionnaire de la conversation* (1832–35, Michaud's) stays on it; Larousse's GDU (1866–69) keeps its own; Vaublanc 1828 keeps Moréri's slots; Le Bas's *France. Dictionnaire encyclopédique* (1840–45) names a "sixième croisade" at Damietta and a "huitième" at Tunis (Michaud-type, not coded: the article was not located). The modern eight was dominant, not exclusive, to the end of the window.

**Follow-up reads, same day.** Lavisse–Rambaud *Histoire générale* t. 2 (Colin, 1893) has the modern eight in its crusades chapter ("cinquième croisade" 1217, "sixième croisade" for Frederick, "septième croisade (1248)", "Les septième et huitième croisades"). Loriquet–Gazeau's Catholic *Histoire ecclésiastique* (Mame, 1881) has it too, with a merged heading "Cinquième et sixième croisade. Frédéric II"; the same Loriquet title had the Moréri eight (Henry VI fourth) in 1815, so one Catholic series changed scheme between 1815 and 1881. Duruy's French 1861 *Histoire du moyen âge* (Hachette) was already coded with the full eight. Bouillet 1867 t. 1 has the headword article: "On compte généralement 8 croisades", with abbreviated ordinals ("La 4e croisade, de 1202 à 1204"); coded as a total plus C 4, the rest of the article not extracted. Bouillet 1858, 1869 and 1908 gave no hits and are unresolved.

**Gallica check (same day).** Gallica holds no Anquetil *Histoire de France* dated 1800–1816 (author search 1800–1830 returns one Anquetil set, a 1825 issue, ark bpt6k73790v, which would add nothing to the 1805 question). The 1805 first edition is therefore not reachable on Gallica; it needs the BnF catalogue or another library. No official programme was located as a stand-alone Gallica document: the title search for programmes returns textbooks "conformes aux programmes", so the programmes themselves are best taken from Marchand's *Textes officiels* t. 1.

## 3. Method notes for the next session

- archive.org full-text search from the browser console works for French phrases and year windows; ~10 s per query, 100 hits per page. `iaText` of a 1–8 MB volume takes 3–10 s; 165 volumes take about 20 minutes with 8 parallel workers.
- Do not print `adv` results for broad creators (Duruy, Lavisse, Gazier): hundreds of rows per query.
- A hit list's identifiers must be kept whole: truncating them at 22 characters broke a lookup.
- Gallica site search works without a bot check and returns passage snippets with page-level text for printed books; texteBrut was not needed for the seeds above. Result 3 of the "huitième et dernière croisade" + Desmichels query (Huré and Picard 1864) shows the eight in a military manual.
- The classifier assigns referents by keyword in a 300-character window and mislabels, for example, Frederick II passages that mention Damietta. Use only to triage.

## 4. Not done (and where it stands)

- **Programmes (`g_prog`)**: not reached. Marchand's *Textes officiels* t. 1 is not online in full; 1852, 1865, 1880, 1890, 1902 programmes need Gallica or a library.
- **Series**: Duruy (French 1861 on archive.org), Lavisse–Rambaud *Histoire générale* t. 2–3, Gazier, Ducoudray, Lorin 1881 (Catholic), Gagnol, Lecoffre/Mame/Poussielgue lists, Larousse *Nouveau* 1898 (Croisades article not located; a "cinquième et sixième croisade" passage at Damietta suggests a Larousse variant), Trousset 1885 (scheme unresolved), Dezobry 1869 (shows a sixth at Damietta; not resolved), Bouillet 1858, 1867, 1869, 1878, 1893, 1908.
- **Michaud's later editions** are prior_known; the question of why the Michaud scheme persisted beside the modern eight is untouched.
- **Rates**: none computed. A sound denominator needs the Tier-1 seeds read first.
- **Page images**: none viewed. Every claim here is OCR text; Anquetil, Bouillet's "(7e)" and Darras's sixth especially need the image.
- **For John (optional, one batch):** Gallica texteBrut ticks for Le Bas 1847 t. 2, Huré and Picard 1864 and the Anquetil 1805 first edition, if they exist there. I have not asked.

## 5. Next session

1. Anquetil 1805 first edition and index pages (the flag above).
2. Series: Duruy 1861 French, Lavisse–Rambaud, Lorin 1881, Gagnol, Larousse 1898 Croisades.
3. Hachette's school list 1840–1880 and the Bouillet editions 1858–1908.
4. Programmes, via Gallica.
5. Then the analyses in protocol section 6.

## Addendum: archive.org series pass (full text, OCR only)

- Lefranc (Lecoffre, Catholic) 1850 carries the modern eight; the same series had H6-fourth in 1837 (contents level). Second same-series scheme change after Loriquet 1815 to 1881.
- Chevallier 1859 and Grégoire–Gaillard 1895 (Delagrave) carry the modern eight.
- Ducoudray, Histoire sommaire 1886 (Hachette): one passing line ("la septième et la huitième croisade furent exclusivement françaises"). Not coded. Blanchet 1904 (Belin): passing mentions only. Ducoudray 1888 gave no hits.
- Still unresolved: Bouillet 1858/1869/1908, Larousse Nouveau 1898 Croisades article, Rohrbacher, Gagnol, Poussielgue lists.
