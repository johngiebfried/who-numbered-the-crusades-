# French numeral and count-phrase sweep, 1800–1822

15 December 2026, gap item 2. One session in Claude in Chrome, John's browser: archive.org full-text search, djvu text and IIIF page images. Gallica got one phrase check; its Cloudflare check interrupted form searches (see §4). The script is `scripts/add_french_numeral_sweep_2026_12_15.py`. It adds 7 works and 48 claims (c06024–c06071 after the rerun on main at 76fd114; numbered after the current maximum, so a parallel branch that also adds claims needs a rerun after merge), plus reason r401, one stemma row, 10 search-log rows and two Strand B frame updates (F26 and F30, both `not_reached` until now). Counts after both scripts (see §5) are 806 works and 2,349 claims, with 0 errors and 174 warnings (unchanged).

## 1. Result: Desmichels is not the first modern eight

**Choiseul-Daillecourt, *De l'influence des croisades sur l'état des peuples de l'Europe* (Paris: Tilliard frères, 1809).** This essay shared the Institut's prize of 1 July 1808 with Heeren. Note 12 of its "Preuves et éclaircissemens" (pp. 224–225) reads:

> Il y a des auteurs qui ne comptent que sept Croisades, ne faisant pas mention de celle d'André II, roi de Hongrie; d'autres en comptent huit:

The list follows, numbered in figures:

- 1e: 1095
- 2e: Conrad III and Louis VII, 1147
- 3e: Barbarossa, Philip Augustus and Richard, 1189
- **4e: 1202**, Innocent III, Boniface, Constantinople
- **5e: Andrew of Hungary takes the cross in 1217**, after Lateran IV
- **6e: Frederick II, 1228**, with the treaty that restores Jerusalem
- **7e: 1248**, Saint Louis in Asia, captured in 1250
- **8e: "et dernière Croisade, qui se termine par la mort de saint Louis"**

These are Desmichels's slots, C 4, D 5, F 6, L1 7 and L2 8, thirteen years earlier. **Verified on the page images:** title page (leaf 13) and pp. 224–225 (leaves 246–247) of the John Carter Brown copy, `delinfluencedesc00choi_0`. Four other archive.org copies exist.

Three points about it:

1. **Choiseul does not claim the eight as his own.** He reports two existing counts, a seven without Andrew and an eight with him, and names no authority for either. Someone before 1809 therefore already counted Andrew's expedition, which is the step that turns the dictionaries' eight into the modern one. Koch's 1771 slots (C 4, D 5, F 6, L1 7) plus a numbered Tunis eighth would give exactly this list. That is an inference; Choiseul names nobody.
2. **The list was read.** Peignot's *Précis historique … des pragmatiques* (Paris: Renouard, 1817), p. 5 n. 2 (page image viewed), quotes Choiseul by name, "Voici comment il les énumère", and copies all eight with glosses. That makes two French printings of the modern eight before Desmichels.
3. **Why the earlier sweeps missed it.** The ordinals are figures ("5e.", "6e."), the total is "en comptent huit" rather than "huit croisades", and the eight is in a note. This is the "numerals in a table or note" limit that Strand C's findings named.

**What changes in the argument.** The record no longer supports "Desmichels is the earliest complete modern eight" or "Desmichels invented the modern eight". What survives, as far as the record goes:

- Desmichels's *Tableau* (registered 21 December 1822) is the earliest **school or course** text with the eight.
- It is the first to set the eight out as the **headings of a course**.
- It is the channel through which the eight reached the answer books and the Université's teaching.

The question "what did Desmichels change?" becomes "did Desmichels take the eight from Choiseul (or Peignot), or from Choiseul's unnamed source?" Nothing yet links Desmichels to Choiseul: no shared wording ("Chefs" against "prit la croix"), and no citation found. Choiseul's wording also has no later copy on archive.org, 1809–1900, outside Peignot. The `sb-1823-desmichels-tableau-chronologique` note now says this.

## 2. The rest of the window: no other modern eight, but many counts

| Work | Count | Slots | Family |
|---|---|---|---|
| Gin, *Discours sur l'histoire universelle* (1802), contents | 7 | E3 3; "quatrième et cinquième croisades" on the Latin empire; L1 6, L2 7 "et dernière" | other (contents only) |
| Burel, *Élémens de géographie et d'histoire* (1804) | 8 | H6 4 ("Henri V"), C 5, D 6, L1 7, L2 8 | moreri_eight |
| Le Sage [Las Cases], *Atlas historique* (1808; 1814 the same) | 7 | C 4, D 5 (1218, with the Children's Crusade), L1 6, L2 7 last; F not listed | other |
| Choiseul-Daillecourt (1809) | 8; reports 7 | C 4, D 5, F 6, L1 7, L2 8 | **modern_eight** |
| Imer, *Introduction à l'étude de l'histoire universelle* (1811) | 6 | C 4, L1 5, L2 6 "et dernière" | other |
| Peignot (1817), copying Choiseul | 8 | as Choiseul | **modern_eight** |
| Nougaret, *Beautés et merveilles du christianisme* (1820) | 6 | L2 6 "et dernière" | other |

French usage 1800–1822 had at least four live counts: Moréri's eight (Burel), Choiseul's modern eight, two sevens (Le Sage drops F; Choiseul's "some authors" drop D), and a six that drops both D and F (Imer, Nougaret). Desmichels's choice in 1822 was a choice among these, not a first numbering.

**Incidental, not coded.** The *Biographie universelle* (Michaud, 1811) uses "5e. croisade" twice, in different articles by different hands. In one it is Jean de Brienne's crusade (D 5); in the other it is the crusade "sous Philippe-Auguste et Richard" (E3). Chantreau's *Science de l'histoire* (1803) numbers the Albigensian crusades. Marchangy's eight note (`sc-1817-marchangy-gaule-poetique`) is also in a volume archive.org dates 1813 and in an 1819 issue; that row's note now says so.

## 3. Searches (archive.org fts, 1800–1822 unless stated)

- **Numeral ordinals:** "4e … 8e croisade", "IVe … VIIIe croisade", "4me … 8me", "4.e", "8.e", "IV/V/VI/VIII croisade", "croisade IV/VIII", "1re/1ère/2e/3e croisade". These gave the Michaud 1822 and *Biographie universelle* 1811 incidentals and index noise. Nothing else.
- **Count phrases:** "8 / huit / sept / six / cinq croisades", "en comptent huit / sept", "croisades on en compte", "on distingue huit", "on compte ordinairement" (too broad to work through). These gave Choiseul, Peignot, Burel and Le Sage.
- **Slot phrases:** "et dernière croisade" (24 hits, all read as snippets) gave Imer, Gin and Nougaret, beside the known Anquetil and Koch. "5e André", "6e Frédéric", "5 André roi de Hongrie" and "6 Frédéric II" gave Choiseul copies only.
- **Diffusion of Choiseul's wording, 1800–1900:** "présence d'aucun souverain" and "ne faisant pas mention de celle d'André" found Choiseul and Peignot only.
- **Method notes:** the Chrome extension's output filter blocks some OCR snippets ("Cookie/query string data"). When it does, read that item through `fulltext/inside.php` or the page image rather than reshaping the output. IIIF images work as `iiif.archive.org/iiif/<id>%24<leaf>/<region>/<w>,/0/default.jpg`, with `$` encoded; inside.php's `page` is the leaf.

## 4. Not done

- **Gallica.** Direct sru URLs are blocked. The homepage form works, but the second search hit a Cloudflare verification page, which only John may pass. One phrase check ("ne faisant pas mention de celle d'Andre") returned 0. A Gallica pass for figures in tables ("5e. croisade", "8e. et dernière") still needs John to tick the checks in a batch.
- **Choiseul's source.** Read the essay text around note 12's call, and the other Institut entries of 1806–08 (Heeren's French translation, `sb-1808-heeren-villers`, codes no enumeration). Check whether Michaud's *Histoire des croisades* t. 1 (1812) or the *Biographie universelle* cites Choiseul's count.
- **Desmichels → Choiseul link.** Does the 1820 programme, the 1823 *Tableau* or the *Précis* cite Choiseul or Peignot? (Strand B read the *Tableau*: no authority cited.)
- **Page images** for Burel, Le Sage, Imer, Gin and Nougaret (OCR only).
- **Google Books and MDZ** numeral searches for 1800–1822 (archive.org only here).

## 5. Follow-up: learned French work before 1809

John's brief (15 Dec, evening): Choiseul's essay belongs to the Institut prize set that Ellenblum (*Crusader Castles and Modern Histories*) treats as the start of modern crusade historiography, so look for the numbering before it, in learned rather than school circles (historians, philosophes, the Revolution, the Egypt expedition). Script `scripts/add_pre1809_learned_2026_12_15.py` (run after the sweep script): 5 works, 16 claims (c06072–c06087), one inferred stemma row, 3 search-log rows, notes on two existing rows.

- **Likely model for Choiseul: Koch 1790.** C.-G. Koch, *Tableau des révolutions de l'Europe* (Lausanne/Strasbourg 1790), t. 2, chronological tables pp. 552–554 (second pagination; Google Books VFRcAAAAcAAJ, text layer): "1096 Premiere croisade … 1202 Quatrieme croisade, sous Boniface … 1217 Cinquieme croisade d'André II … 1228 Sixieme croisade de l'Empereur Frederic II … 1248 Septieme croisade de Louis IX". No 1270 row. That is Choiseul's 1–7, slot for slot, with the same leaders named; Choiseul adds Tunis as an 8th "et dernière". Row `sc-1790-koch-tableau-t2-tablettes`, family near_modern; stemma Choiseul → Koch 1790 marked **inferred** (no citation found). Koch's German 1771 and 1807 counts are already in Strand H; this is the French table, and it moves the C4 D5 F6 L1 7 sequence to 1790 in French print. Not read: Koch 1790 t. 1 narrative.
- **Reference works 1750–1808 are Moréri eights or Hénault sixes.** Moréri eight: Lacroix, *Dictionnaire historique des cultes religieux* (1772, "ordinairement" 8; H6 4, C 5, D 6), Berlié, *Essai chronologique* (1766, snippet: C 5, D 6), plus Burel 1804 (§2), Brézillac 1772 and Trévoux (already coded). Hénault six: Blair, *Tables chronologiques* French ed. (1795, snippet: L1 5), *Catéchisme sur la papauté* (1791: L2 "sixième et dernière"), plus Imer 1811, Fantin-Desodoards 1803 and Domairon 1801.
- **Erudite works number nothing.** *L'Art de vérifier les dates* (1750, 1770, 1783), Mailly, *L'Esprit des croisades* (1780, t. 1–3; t. 4 not located) and Heeren's prize essay in Villers's French (1808, whole volume: only the 2nd and 3rd numbered) have no slot ordinals.
- **Result.** No modern eight in French before Choiseul 1809. Koch's table is the closest antecedent, and the "d'autres en comptent huit" in note 12 stays unidentified. Who printed the "seven without Andrew" Choiseul reports is also open.
- **Still to search:** *Encyclopédie méthodique, Histoire* (Gaillard), art. "Croisades" (not on archive.org in fts); the French Gibbon (1777–95); Bérault-Bercastel; the Egypt circle (Savary, Volney, *Description de l'Égypte*); Dacier's 1810 *Rapport historique* on the prize; reviews of Choiseul in the *Annales des voyages* and elsewhere, 1809; Mailly t. 4. Gallica and Google Books date-limited search both stopped at bot checks (Cloudflare; Google "unusual traffic"), which only John may pass.

## 6. Second pass with Google Books and Gallica (15 Dec, evening)

John passed the bot checks, so this pass could search Google Books by date and Gallica by phrase. The script is `scripts/add_pre1809_prize_2026_12_15.py`, run after the §5 script. It adds 2 works and 17 claims (c06088–c06104). Totals are now 808 works and 2,366 claims, with 0 errors and 174 warnings.

- **An earlier prize essay, with a count.** The Brussels Academy set this question in 1776: the main expeditions of the Belgians "jusques & compris celle des Croisades", and their influence on customs and national character. The marquis du Chasteler won the prize in 1778 (*Mémoires sur les questions proposées par l'Académie … de Bruxelles*, vol. 2; Google Books RVwTAAAAQAAJ). His section headings run from PREMIERE to SIXIEME CROISADE:
  - the fourth is the German crusade of 1195–97;
  - the fifth is the Fourth Crusade (C);
  - the sixth is Damietta, "décidée au 4me. Concile de Latran", with Frederick II as its chief;
  - Louis IX's two crusades follow, unnumbered, under DERNIERES CROISADES.

  These are Moréri's slots 4–6. For the article this matters more than the count. A crowned academy essay on the crusades' effects, with numbered crusades, predates the Institut's 1806 question by thirty years. That bears on Ellenblum's starting point.
- ***Encyclopédie méthodique, Histoire* t. 2 (1786), art. "Croisades".** The article is signed "Article fourni", so Gaillard did not write it. It has Hénault's six, headed by French kings:
  - Première (1092, Philip I), Seconde, Troisième and Quatrième (1205) under Philip II;
  - Cinquième (1245) and Sixième (1269) under Saint Louis.

  The Barons' crusade of 1238 is a "Croisade particulière" and has no number. Damietta and Frederick II are not told as crusades. So the main learned French reference of the 1780s still used the six.
- **Google Books ordinal phrases, 1700–1808** ("huitième", "septième" and "cinquième croisade"). Besides the two rows above, these found only works already coded: Lenfant 1724/1731, the Fleury tables, Moréri, Velly, Condillac, Lacroix, Domairon and Panckoucke 1803. Google then returned 403 again.
- **Gallica phrase search, results sorted by date.**
  - "huitième croisade": before 1809 the hits are Corneille 1732, Moréri 1759 and Grillet 1788, all already coded. The next hit is from 1821.
  - "septième croisade": the hits are Corneille 1732 and Torchet de Boismêlé 1744, both coded. Later rows on that page did not load.
  - Document pages hit Cloudflare. Gallica OCR does not see numeral forms like "8e.", so this does not rule out tables.
- **Result.** There is still no modern eight before Choiseul 1809. The French learned record before 1809 is Moréri eights, Hénault sixes, Koch's 1790 seven (C4 D5 F6 L1 7) and du Chasteler's Moréri-slot six. Choiseul's eight looks like Koch's table with Tunis added. His "d'autres en comptent huit" fits the Moréri eight, which was common in dictionaries, but this is an inference.
- **Leads not reached.** From the Ellenblum notes (`notes/ellenblum-2007-historiography-notes.md` §7):
  - the Institut programme of 11 Apr 1806 and the report of 1 Jul 1808;
  - Dacier's 1810 *Rapport*;
  - Regenbogen's Latin entry (1809);
  - Heeren's German original (1808);
  - Schoepflin 1726;
  - Ameilhon's continuation of Le Beau, t. XXI–XXVII;
  - Jauna 1747;
  - the *Mémoires* of the Académie des inscriptions;
  - the Egypt circle;
  - Suard's French Robertson (1771).

  Mailly t. 4 is also unread. All of these need Google Books or Gallica document pages, and those need bot checks that only John can pass.

## 7. Third pass: academies, the French Pufendorf, the Consulate's lycée tables (15 Dec, night)

Script `scripts/add_pre1809_academies_2026_12_15.py` (run after the §6 script): 4 works, 19 claims (c06105–c06123). 812 works, 2,385 claims, 0 errors / 174 warnings.

- **Besançon Academy, 1767.** The question asked which princes and lords of Franche-Comté distinguished themselves in the crusades. Perreciot and Dom Sornet shared the first prize. Both texts are printed in *Mémoires et documents inédits … Franche-Comté* vol. 4 (1867), Google Books cpIEAAAAQAAJ. The lead came from the Ellenblum notes thread.
  - Perreciot numbers in his running text: E3 3; H6 4 ("presque composée que d'Allemands"); C 5; D 6 (1217); L1 7 ("presque composée que de Français"). These are Moréri's slots. No eighth was seen.
  - Sornet's extract has C 5 and a heading "Sixième, septième et huitième croisades". The heading may be the 1867 editors' work, and the slots under it were not read.
  - So two crowned academy essays, of 1767 and 1778, both number crusades with Moréri's slots. The prize-essay genre was counting crusades forty years before the Institut.
- **The French Pufendorf, t. 7 (Paris 1753).** Its index lists "Première" to "Septième Croisade". The fifth is Innocent III's crusade (C), the fourth is the German crusade, and the 6th and 7th are unidentified because the margin OCR is poor. These too are Moréri's slots.
- **Sérieys 1803.** His *Tables chronologiques … à l'usage du Prytanée français, adopté par le gouvernement pour l'enseignement des lycées* follows Hénault's six: C 4, L1 5, L2 6. The Barons' crusade of 1238 is unnumbered, and D and F have no row. This was the Consulate's official lycée chronology, 17 years before the 1820 programme's eight. archive.org fts for "cinquième/sixième croisade" (1700–1811) finds the same six in tables and geographies of 1797–1809 (not coded, listed in the row note).
- **Le Beau/Ameilhon.** No archive.org fts hit for a spelled-out ordinal in any *Bas-Empire* volume. A direct scan of the volumes stalled after 12 of 39. Still open.
- **Not found on archive.org:** Lemoine's 1808 *Discours* and Regenbogen's 1809 *Commentatio*.
- **Picture so far.** Before 1809 there were two learned French counts, and the modern eight is neither:
  - **Moréri slots** (H6 4, C 5, D 6, L1 7, L2 8): dictionaries, Pufendorf, the Besançon and Brussels prize essays, Condillac, Lacroix.
  - **Hénault's six** (C 4, L1 5, L2 6): Hénault, the *Encyclopédie méthodique* 1786, Revolutionary and Consulate school tables.

  Koch's sequence (C 4, D 5, F 6, L1 7 'septième et dernière') is not new in 1790: the corpus already has it in his first edition of 1771 (`sb-1771-koch-tableau`), and in 1807 and 1814. Before Koch, the only C 4 + D 5 found is the table of Maclaine's English Mosheim (1765), which also makes L1 a fifth. Late-18th-century followers of Koch's slots are Krause 1796 (Halle; C 4, D 5, F 6, L1 7) and Gibbon 1788 (C 4, D 5, L1 6, L2 7). Choiseul 1809 is Koch's sequence with Tunis added as the 8th. **Correction (15 Dec, late):** §5 and the summary above call the 1790 table Koch's; the sequence is Koch's from 1771.
