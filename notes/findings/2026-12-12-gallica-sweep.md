# Findings, 12 December 2026: the Gallica sweep

Entered in the record on 12 December by `scripts/add_gallica_michaud_2026_12_12.py` (see the research log). One correction made at entry: Jurieu's *Préjugés légitimes* (1685) is not the French original of the English *Accomplishment of the Scripture Prophecies* (1687), which translates *L'accomplissement des prophéties* (1686); the two are linked as `same_author` only. Gallica was reached for the first time, through the built-in browser of the Claude desktop app, with John passing Cloudflare's check by hand. Gallica's own search forms work; a direct load of a search URL is blocked (403), and each document's text page (`.texteBrut`) asks for a human check that John ticked. Scripted queries were not tried again. This closes the gap that the 2 December findings named: Gallica was not one of the two corpora in the Strand C stopping rule.

## 1. Strand C: nothing earlier than Desmichels on Gallica

Searches, all 1700–1822, full text, through the advanced search form:

- "huitième croisade" (exact phrase): 6 documents.
- "cinquième croisade" AND "huitième croisade": 3.
- "cinquième croisade" AND huitième: 42, all triaged from snippets.
- "huit croisades" OR "huitième et dernière croisade": 6.

No document has the modern eight (C 4, D 5, F 6, L1 7, L2 8). Every eight found is the Moréri eight or a copy of it. **"Desmichels first" stands, now on three corpora.** The limits of 2 December still apply (OCR, numerals in tables), and the misses below are listed so they can be closed.

**The fifth crusade in the 42 hits.** The phrase sorts the pre-1823 French corpus into three groups.

- Fifth = 1202 (Moréri type, H6 4): Moréri 1718 and 1759, Corneille's *Dictionnaire des arts* 1732, *Dictionnaire de marine* 1744, Beauvais 1767, d'Éon 1774, *Le Maître d'histoire* 1776, Condillac *Cours d'étude* t. 9 1782 ("quatrième croisade" 1195 under Henry VI), Grillet 1788, Ségur *Histoire universelle* t. 9 1821–22 ("dans l'année 1202 on vit se former la cinquième croisade").
- Fifth = Louis IX 1248 (Hénault type): *Études convenables aux demoiselles* 1749, Hénault *Nouvel abrégé* 1749, Chabrol 1784, Émerigon 1783, *Encyclopédie méthodique* Histoire t. 2, *Principes de l'administration* 1787, Malisset 1803, Noël and Planche 1803, *Mélanges* (H.A.L.P.) 1808, Chantreau 1808, d'Aché 1809, Henry 1810, Goffaux 1807.
- Fifth = Damietta / Andrew II (Koch type): Koch 1807 and 1814, Sismondi 1807 and *Histoire des Français* VI; the Versailles *livrets* (1840s) fall outside the window.

**Read in full (texteBrut):**

- Grillet 1788 (bpt6k6580244g): C 5 1202, L1 7, L2 8. Moréri eight.
- Koch, *Tableau des révolutions de l'Europe* 1807 (bpt6k9822629g): "Quatrième grande croisade" for 1202–04, D 5 1217 under Andrew, F 6 1228, 1248 "septième et dernière croisade"; Tunis unnumbered. Koch seven. The 1814 edition (bpt6k1042961p) is the same ("septième et dernière grande croisade").
- Sismondi, *Républiques italiennes* t. 2 1807 (bpt6k49978c): C "quatrième"; D 5 "quelques historiens appellent cinquième croisade". The hedge matters: in 1807 he presents D 5 as one reckoning among several.
- Sismondi, *Histoire des Français* VI (bpt6k6140319p): C "quatrième croisade", D 5 "cinquième croisade" 1217–21. Gallica dates the set 1821–1844; vol. VI is probably 1823 (not checked). The volume reaches no slot past 5. Partial Koch.
- Goffaux, *Époques principales* 1807 (bpt6k9817174v): C 4, L1 5, L2 6. Hénault six.
- Condillac, *Cours d'étude* t. 9 1782 (bpt6k97619633): H6 4 (1195), C 5 (1201/02). Moréri type.
- Ségur, *Histoire universelle* t. 9 1821–22 (bpt6k98154852): C 5 1202. Moréri type. Nothing for Desmichels to fear in the last year before him.

**New family: the Albigensian-fifth seven (Méhégan 1766 → Masson 1804).**

- Méhégan, *Tableau de l'histoire moderne* t. 1 1766 (bpt6k9815761p). Running heads: "CINQUIEME CROISADE" for the crusade against the Patarins / Cathars (the Albigensian crusade), "SIXIEME" for Damietta under the cardinal legate, "SEPTIEME ET DERNIERE Croisade" for Louis IX.
- Masson, *Encyclopédie des enfans* 1804 (bd6t5772975r). The same scheme in Méhégan's words: fourth implied for 1202–04, fifth Albigensian, sixth Andrew / John of Brienne at Damietta, "la dernière … la septième" for Louis IX, both expeditions together.

Neither threatens Desmichels: Frederick II has no number and Tunis is folded into the seventh. But it is a second French tradition, besides Moréri and Hénault, that counts the crusade against heretics as a numbered crusade. Suggested code: `other`, with a note; or a new family `albigensian_fifth_seven` if a third witness turns up.

**Not read, flagged.** Three items in the "huit croisades" set gave no snippet and were not opened: Leveson, *Émile chrétien* t. 2 1764; *Dictionnaire historique-portatif des ordres religieux et militaires* 1769; *Étrennes du Parnasse* 1770–90. None appeared in the Damietta-fifth set, so they are presumed Moréri-family totals. Décembre-Alonnier's hit is misdated by Gallica (catalogued "18.."; it is a Second Empire work).

**Spelling variants not run:** "huitiéme croisade" (acute), "VIIIe croisade", "8e croisade". Phrase search on Gallica appears to fold accents, but this was not tested.

## 2. The Desmichels items

An author search for Desmichels (and Trognon) 1815–1830 returns 8 documents; the only relevant one is the 1820 *Tableau sommaire* programme (bpt6k65448935), already in the record. A title search for "questions sur l'histoire" OR "tableau sommaire", 1815–1830, returns only the same 1820 programme. So none of these is digitized on Gallica:

- BnF G-31078 (*Questions*, Brunot-Labbe, 1822);
- the October 1822 *Tableau sommaire … histoire moderne*;
- the 1823 *Tableau chronologique* itself.

They stay author-only items (BnF reading room, WorldCat / CCFr).

## 3. Mamerot, *Passages d'outremer*

Gallica has the 1518 print: *Les passages de oultremer…*, Paris, Michel Le Noir, rue Saint-Jacques at the Elephant (bpt6k15114982, 357 views). There is no OCR layer. I read the table of chapters on views f11–f19 (chapters i to about lxxxix).

The table numbers no passage. It moves from Godfrey (chs. 2–24) to barons who "se croisèrent de rechief" (ch. xxvi), Louis VII and the emperor (xxxv), Guy of Lusignan and Saladin, Gregory's call (xlii), Baldwin of Flanders (xliv), Louis IX in Cyprus, at Damietta and Mansourah (xlv–lix), Tunis ("retourna de rechief … Thunes", about ch. lvii), the Templars, the Pastoureaux, Philip VI's taking the cross (lxvii), then Spain, Hungary, Cyprus and Prussia, and Constantinople 1453 (lxxxviii). The Third Crusade (Philip and Richard) does not appear in the table as a chapter of its own.

Verdict: no ordinal numbering at table level. Not checked: the body text of the print, and the manuscript BnF fr. 5594 (whose rubrics might differ). The Strand F session 6 entry stands, with "table of the 1518 print checked, no ordinals" added.

## 4. Strand F gaps

A title search ("scismes" OR "estat de l'eglise", 1500–1570) finds on Gallica:

- Lemaire de Belges, *Traicté de la difference des scismes et des concilles*: bpt6k1086020 and bpt6k8717856w (the latter is the Lyon 1533 printing; the 1511 Lyon first edition is at the Bibliothèques virtuelles humanistes, not Gallica); *Promptuaire des conciles* (bpt6k1511474n, bpt6k8705972f, bpt6k8713161j); *Illustrations de Gaule* (bpt6k52229r, bpt6k8717919z).
- *Les Généalogies, faitz et gestes des sainctz Pères papes, empereurs et roys de France, contenant les hérésies, scismes…* (bpt6k8726357j). Not read.
- Crespin, *L'estat de l'Eglise*: only catalogue records, and the 1557 / 1558 / 1561 editions at e-rara.ch. The 1556 first edition is not on Gallica.
- "Le Zele que doibvent avoir [les princes] à l'estat de l'Eglise", a 16th-century manuscript item (btv1b8530351g).

The 1533 *Traicté* (bpt6k8717856w) was opened: its OCR of the gothic type is unusable, and it adds nothing to the 1512 page images already in the record. Du Chesne, Glen, Coulon and Bale were not reached.

## 4a. Other threads' Gallica items (added 12 Dec, morning)

**Hénault, *Nouvel abrégé chronologique*, 1st ed. (Paris: Prault père, 1744), bpt6k1040545k.** No OCR layer; read on IIIF page images. The six is already complete in 1744:

- p. 104 (1189–90): "Philippe & Richard s'embarquent aussi pour la troisiéme Croisade."
- p. 106 (1204–05): "Quatriéme Croisade; Thibaud Comte de Champagne, [Baudouin] Comte de Flandre … vont à Constantinople."
- p. 116 (1248): "Cinquiéme Croisade. S. Louis part pour la Terre sainte."
- p. 118 (1269–70): "Sixiéme & derniere Croisade. … retourne en Afrique … Tunis."

This moves the Hénault six from 1746 (the 2nd ed., which the record used) to **1744**. The chain Fleury → Hénault → Macquer → Millot → Koch stands, with Hénault's link now securely dated.

**Millot, *Élémens de l'histoire de France*, 1st ed. t. I (Paris: Durand neveu, 1768), bpt6k9801212z (texteBrut).** It has "une quatrieme croisade" with the margin "Quatrième croisade. 1202", on the same page as the quotation "(VI Disc. sur l'Hist. Eccl.)" from Fleury. It has "Cinquieme croisade" for Louis IX in 1248, and the Tunis crusade unnumbered ("Ainsi finirent ces croisades"). Millot's C 4 and L1 5 are in the first edition: the first date moves from 1771/73 to **1768**, and the Fleury citation sits beside the count from the start. Gallica dates this volume 1768. The record's "1767–69" for the first edition should be checked against the title page.

**Fleury, *Histoire ecclésiastique* t. XVIII, bpt6k9736929s.** The copy on Gallica is Paris, quai des Augustins, **1720**: a reissue, not the first Paris printing. The sixth discourse has "ce qui arriva cinquante ans après à la quatriéme Croisade … celle où les François entraînez par les Venitiens allèrent d'abord attaquer Zara", "la seconde Croisade", "la premiere Croisade", and "La dernière Croisade qui eut son exécution fut celle où mourut S. Louis". So: C 4, Tunis "dernière" unnumbered. The record's 1716 date (Brussels reprint) is still the earliest. The first Paris printing of t. XVIII is not on Gallica under this search. Two 1716 copies of the *Discours sur l'histoire ecclésiastique* are listed through Gallica but hosted at numelyo (Lyon), not read.

**Furetière, *Dictionnaire universel* 1690, t. I, f397 (bpt6k8720514m), page image.** CROISADE reads: "Entreprise d'une guerre sainte contre les [Infidelles, ou] contre les Heretiques. … Les François [la portoient] rouge, les Anglois blanche, les Flamands verte, les Allemands noire, & les Italiens jaune. La premiere [fut] concluë au Concile tenu à Clermont l'an 1097 [sic]. [sous] Urbain II." **No "On compte 8 Croisades".** The absence is confirmed on the image.

**Trévoux, *Dictionnaire universel françois et latin*, 1704 (bpt6k316297v, f551), page image.** CROISADE has Furetière's text with the count added: "On compte 8. Croisades. La premiere Croisade fut concluë au Concile tenu à Clermont l'an 1095. sous le Pape Urbain II." It then turns to Peter the Hermit and the use of crusades against heretics. **The total of eight is in Trévoux by 1704, but the one-sentence-per-slot list that Chambers translated in 1728 is not.** So the list was added between 1704 and 1728. The 1721 edition (on Gallica, vol. 2) was not reached.

**New: Jurieu, *Préjugés légitimes contre le papisme*, partie 2 (Amsterdam: H. Desbordes, 1685), bpt6k9609692c (texteBrut).** "Dans l'espace de deux cens ans on fit huit Croisades qui dépeuplerent l'Europe de tout ce qu'elle avoit de plus noble & de plus grand." This is the French original of the English Jurieu (1687) already in the record. It gives a **total of eight four years before Moréri's numbered article (1689 *Supplément*)**, and nine years before Corneille's "Il y a eu huit Croisades" (1694), which the record calls the first stated total. The count is a bare total in a Protestant polemic, with no list and no slots. Suggested coding: `reported` total 8, `enumerates = no`. It means the convention of eight was in circulation before Moréri printed his eight headings: Moréri may have given sections to a number that was already current. The page number was not recovered (texteBrut has no page markers). Gallica dates the volume 1685; the record's "1686" for the French text should be checked.

**Not reached:** Velly's "Cinquième Croisade. 1244"; Moréri 1674 (first edition); Trévoux 1721; Strand F's Du Chesne, Glen, Coulon and Bale; Bongars, Mornay and Knolles image checks; a Strand C table-form sweep.

## 5. How to use Gallica from here (for later sessions)

- Use the built-in browser of the Claude desktop app. John logs in and ticks Cloudflare's box; Claude never does.
- Search through the site's forms (homepage box, or advanced search reached by an in-site link). Typing an `sru?` URL in the address bar gets a 403.
- Results lazy-load: scroll the results panel with the mouse. At most 30 render per page.
- Each document's `.texteBrut` page needs one human check per load. Open several in tabs at once and ask John to tick them in a batch.
- In-page scripted `fetch()` is refused by the session's safety classifier. Don't retry it.
- **IIIF page images load with no check at all**: `https://gallica.bnf.fr/iiif/ark:/12148/<id>/f<n>/<region>/<size>/0/native.jpg` (region `full` or `pct:x,y,w,h`), and the manifest at `.../iiif/ark:/12148/<id>/manifest.json` gives page labels per view. For books with no OCR, or to check a page, use this; it needs no tick from John.
