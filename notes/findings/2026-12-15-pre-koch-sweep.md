# Before Koch 1771: who first numbered the modern middle crusades?

15 December 2026, late evening, Claude in John's Chrome. This follows the French numeral sweep (`2026-12-15-french-numeral-sweep.md`, §5–7). John asked to push "who is first" back into the late 18th century. The script is `scripts/add_pre_koch_sweep_2026_12_15.py`. It adds 1 work, 1 claim (c06130) and 6 search-log rows.

## Result

- **Koch's sequence starts in 1771, not 1790.** Koch's first edition (*Tableau des révolutions de l'Europe*, 1771; `sb-1771-koch-tableau`, coded 5 Dec) already has C 4, D 5 (Andrew of Hungary), F 6 (Frederick II) and L1 7 "la septième enfin". The editions of 1790, 1807 and 1814 repeat it. Choiseul 1809 is this sequence with Tunis added as 8th.
- **Only one earlier source has D 5.** That is Maclaine's English Mosheim (1765), in its tables only. It has C 4 and D 5, but L1 is also 5 (`se-1765-maclaine-mosheim`). The tables are Maclaine's own, not Mosheim's. The 1765 title page says the translation is "accompanied with notes and chronological tables, by Archibald Maclaine". The Latin *Institutiones* does not print 4 and 5, but it does supply the sequence (see the next section).
- **Nothing else before Koch numbers Damietta 5th or Frederick II 6th:**
  - French spelled ordinals on archive.org, 1700–1811: D 5 appears only in Koch, and F 6 nowhere.
  - English "fifth crusade" before 1790 gives C 5 (Butler 1756, Keysler 1758), L1 5 (Nugent's Hénault 1762) and Maclaine.
  - Latin "quinta expeditio / cruciata" gives papal-call counts only (Torelli 1751).
  - Google Books "cinquième croisade" with André, 1700–1772, returns only Moréri, whose fifth is C. His entry runs on to Andrew without numbering him.
  - Pfeffel's *Nouvel abrégé chronologique … d'Allemagne* (1777) is Alsatian and Hénault-style, but numbers only the first crusade.
- **1808 learned journal.** Millin's *Magasin encyclopédique* (1808, p. 103) gives Tunis as "la sixième croisade, qui fut la dernière". That is Hénault's six, taken for granted in the year of the Institut prize. It was added as `sc-1808-magasin-encyclopedique-pagny`.

So the modern slots 4–7 have one identifiable origin in print: Koch, Strasbourg, 1771. Its only antecedent is Maclaine's 1765 C 4 / D 5. Choiseul adds the eighth in 1809, and Desmichels takes it into the schools in 1823.

## Koch's milieu and before (night pass)

John asked for Schöpflin, Pfeffel, Mosheim (Latin and German), Gatterer and anything else from the 1750s–70s. The script is `scripts/add_pre1771_milieu_2026_12_15.py`. It adds 4 works, 19 claims (c06131–c06149) and 9 search-log rows, and a note on the Maclaine row.

- **Mosheim counts the thirteenth century afresh.** The Latin *Institutiones* (Helmstedt 1755, MDZ page images) numbers the Second ("secundae expeditionis cruciatae") and the Third ("tertiam expeditionem sacram Fridericus I", margin "Tertia Expeditio cruciata", p. 445). In saec. XIII it starts again (pp. 492–493):
  - "Primam expeditionem Innocentius III. imperabat" (C);
  - "Alteram expeditionem sacram A. MCCXVII." (D; margin "Altera expeditio sacra");
  - then "Reliquarum expeditionum historia ordine exponitur": Frederick II, Theobald and Richard, "Ludovici IX. expeditio", all unnumbered.
- **The German translations say so outright.** Schlegel (vol. 2, 1772): "Den ersten Creutzzug befahl Innocentius III", "Den zweyten Creutzzug unternahmen im J. 1217", margin "Zweyter Creutzzug". Von Einem (part 4, 1772): "Der erste und andere Kreuzzug"; index (page image) "ordnet den ersten Kreuzzug im 12. [sic] Jahrhundert an 432".
- **What follows for 4–7.** Mosheim, the standard Protestant church-history textbook, tells C, D, F and L1 as separate expeditions in that order, and numbers C and D first and second of their century. Maclaine's English tables (1765) turn the two into a running "Fourth" and "Fifth" (his text renders "Alteram" as "Another sacred expedition"). Koch (Strasbourg, 1771) prints the full running 4–7. That Koch read Mosheim this way is a hypothesis, not shown: Koch cites no source, and Strasbourg taught church history from Mosheim like every Protestant faculty. Coded as `claim_type = relative` (schema oddity 25; codebook updated).
- **Pfeffel** (Schöpflin's pupil, like Koch): the *Abrégé chronologique … d'Allemagne* (1754) index numbers "Croisade première, seconde, troisième" and then names Henry VI's and Frederick II's crusades. The 1758, German 1761 and 1776–77 editions number only the first.
- **Negative:** Schöpflin (*Alsatia illustrata* 1751/1761, *Historia Zaringo-Badensis* 1763–66, *Opera oratoria* 1769) and Voltaire's *Annales de l'Empire* (Colmar 1753, printed under Schöpflin's eye) have no crusade ordinals. Gatterer (*Handbuch* 1761/1764, *Abriß* 1765, *Einleitung* 1771, *Versuch* 1792) and Schröckh (*Lehrbuch* 1777, *Weltgeschichte für Kinder* 1782–84) number only the first. Gatterer's *Synopsis* (1766) is on neither archive.org nor MDZ.
- **1771–1800 check:** archive.org fts hits for spelled French, English and German ordinals 5–8 are all already coded, except Hurd's *New Universal History of the Religious Rites* (London 1780), which has Moréri slots (H6 4, C 5), not coded.
- **Dacier's *Rapport* (1810)** has no crusade ordinal and does not mention the 1806–08 crusade prize. It notes Ameilhon's t. 25–26 of the *Bas-Empire* continuation. Ameilhon's own volumes are not on archive.org.

Revised picture: the modern middle slots come from reading Mosheim's sequence of separate thirteenth-century expeditions as a running count. Maclaine did it partly in 1765 (C 4, D 5, with a slip that also makes L1 5); Koch did it fully in 1771 (C 4, D 5, F 6, L1 7); Choiseul added Tunis as 8th in 1809; Desmichels took the eight into the schools in 1823.

## Still open

- Mosheim's earlier Latin forms (*Institutiones historiae ecclesiasticae Novi Testamenti*, 1726; 1737–41): does the saec. XIII restart already appear there?
- Maclaine's preface on his tables; Koch's own lectures or notes (Strasbourg).
- Gatterer's *Synopsis* (1766); Lemoine's *Discours* (1808; Gallica); Ameilhon's t. 22–24 (Gallica); Regenbogen (1809).
