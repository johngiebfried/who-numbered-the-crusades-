# Author-only checks in Chrome (gap item 1), 15 December 2026

Run in Claude in Chrome (John's browser). Script: `scripts/add_desmichels_page_check_2026_12_15.py`, built on the branch of PR #20.
Evidence images: project files `evidence/desmichels-1823/`, `evidence/mamerot-fr5594/`, `evidence/anquetil-1805/`.

## 1. Desmichels, *Tableau chronologique* (1823): confirmed on the page

Google Books ZcweZNLzfukC (Complutense copy, interleaved blank leaves). Title page: "Par M. C. Desmichels, professeur d'histoire au
collége royal de Henri IV. A Paris, chez Louis Colas, libraire, rue Dauphine, no. 32. 1823." Half-title verso lists the Colas series
including the *Tableau sommaire* by Trognon and Desmichels.

| Page | Heading |
|---|---|
| 61 | Chapitre XXII, De l'Orient et des croisades |
| 62 | Première croisade. [1096-1100] |
| 63 | Seconde croisade. [1147-1149] |
| 64 | Troisième croisade. [1189-1193]; Chapitre XXIII; Quatrième croisade. [1202-1204]. Chefs: Baudouin IX ... Boniface II |
| 65 | Cinquième croisade. [1217-1221]. Chefs: André II, de Hongrie, et Jean de Brienne; Sixième croisade. [1228-1229]. Chef: Frédéric II |
| 66 | Septième croisade. [1248-1254]; Huitième et dernière croisade. [1270]. C'est la seconde de Saint-Louis; then 1270-1291 (Edward, Acre) unnumbered |

The coded slots (C 4, D 5, F 6, L1 7, L2 8) are right. Changes: pages 63-66 to 62-66; claim locators now cite printed pages instead of
Google text-view leaf ids (the old locators put D-L2 at "pp. 64-66"); OCR "Cuat ième" corrected; E1 claim added. A manuscript
"3e Croisade" is written at the head of p. 65 in this copy (reader's note; not coded).

PR #20 (Choiseul-Daillecourt 1809) already demotes Desmichels to the earliest school or course text with the modern eight. This check
does not change that.

## 2. BnF G-31078 (Brunot-Labbe, *Questions*, 1822): blocked

Not digitized. Gallica site search finds only the *Bibliographie de la France* entry. Google Books has metadata-only records
(gKCqngEACAAJ, 1822, 44 pp.; PK7RQwAACAAJ and ZFUHPwAACAAJ, 1823), no preview. Still needs a BnF reproduction order or a reading-room
visit: the author's call.

## 3. Mamerot, *Passages d'oultremer*, BnF fr. 5594: a medieval ordinal

Gallica btv1b72000271 (Bourges, 1474-75; Jean Colombe), 593 views. Table of rubrics ff. 1r-4v = views f11-f16 ("Fin des chapitres"
on f16), read on IIIF images. Chapters are numbered i to iiii^xx viii.

- ch. xxxvi: "Le premier passage fait par les françois apres la conqueste de Jhrlm" (relative: the first after 1099)
- ch. xliii: "La tierce grant croisee qui fut faicte par Conrad empereur" — Conrad III's 1147 expedition is the third *grant croisée*
- unnumbered after that: Norwegian king's brother (xxxviii), Philip II and Richard "croisez" (lxiiii), the emperor Henry's "autre voyage"
  (lxvii), Frederick II "estant excommunié" (lxx), Theobald's "autre croisee" (lxxi), Louis IX "la premiere fois" (lxxiii) and
  "la seconde fois" (lxxviii), Louis of Bourbon (iiii^xx i), Hungary (iiii^xx iii)

So Mamerot counts great crusades at least to three, with the 1101 passage apparently second. It is not a full count and does not touch
the modern eight, but Strand F's result that no medieval text numbers the crusades needs this exception. The 1518 print's table
(sf-1518-mamerot-passages) has no ordinal. Coded as new row `sf-1474-mamerot-passages-fr5594` (enumerates partial, E2 3).

Not done: body of chs. xxxvi and xliii (to confirm what the first and second *grant croisée* are); the tables of fr. 4769
(btv1b9059240p) and fr. 2626 (btv1b9058866p).

## Overlap with items 2 and 3 (done in other threads)

- **Numeral sweep (PR #20).** My separate pass searched only numeral-plus-"croisade" forms (archive.org 1800-22: "5e croisade" 3,
  "6e"/"8e" 0, roman forms OCR noise only; Gallica "VIIIe croisade" earliest 1848, "8e croisade" earliest 1848-51, "8me" 1872) and
  found nothing. It missed Choiseul 1809, whose list reads "5e. André ...", not "5e croisade". PR #20's count-phrase route is the one
  that worked. One stray lead not coded: *Muséum de la jeunesse* (1809), p. 418, "Saint-Louis, ou la huitième croisade" (archive.org
  museumdelajeunes00gras, snippet only).
- **Anquetil 1805 (PR #19).** Independent second copy agrees: Google Books VkNAAAAAcAAJ (BSB), t. II, Garnery, An XIII-1805. Table des
  sommaires pp. 482-486: "Troisième croisade" (1187-89), "Quatrième croisade" (1205), "Cinquième croisade" (1248, p. 243, also the margin
  note), "Sixième croisade" (1269, Tunis, p. 300). Hénault six. No "huitième" for a crusade in the volume.

Claim ids after merging PR #20 and main (15 Dec): Desmichels E1 = c06124; Mamerot fr. 5594 = c06125 (E2 'tierce') and c06126-c06129 (unnumbered F, B, L1, L2).
