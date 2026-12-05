# Findings, 5 December 2026: Strand E, Session 1 (origin works and the blind sweep, 1600–1750)

Branch `strand-e-eighteenth-century` (draft PR #9). Scripts: `scripts/add_strand_e_2026_12_05.py` (every row below), `scripts/browser/strand_e.js` (reads and the sweep). Protocol: `notes/strand-e-protocol.md`, frozen this morning, with the afternoon amendment. Reads are archive.org djvu text unless the row says the page image was viewed. Gallica, HathiTrust and Google Books were not used (bot checks); they are logged as not reached.

## 1. Headline

**The oldest numbered series of the crusades is now Miraeus's ten (Brussels, 1622), not Fuller's table (1639).** Aubertus Miraeus, dean of Antwerp cathedral, put it into his *Fasti Belgici et Burgundici* under 15 July, the memorial of the taking of Jerusalem: "Sacras expeditiones, quas *Cruciatas* vocant ... PRIMA an. 1096 ... DECIMA an. 1268" (pp. 412–416, all five pages viewed, with marginal numerals "I. Expeditio Cruciata" to "X."). His ten are 1096, 1101, 1146, 1188, Henry VI (1195), Innocent III's crusade to Constantinople, Damietta (1217), Frederick II (1228), Louis IX (1245) and Tunis (1268). Each is tied to a pope and to the Belgian lords who went. The blind sweep found the list twice at second hand: in Besold's history of the kingdom of Jerusalem (Strasbourg, 1636), which copies it and cites it ("qui decem Cruciatas expeditiones recenset"), and in the second edition of Miraeus's own *Origines equestrium* (Cologne, 1638). Besold's citation led back to the *Fasti*. The first edition of the *Origines* (1609) has no crusade chapter in its text layer.

Four other results change the record of the first century of numbering.

1. **The total of eight is stated in 1694 in two languages**, five years after Moréri's numbered article: Corneille's *Dictionnaire des arts et des sciences* ("Il y a eu huit Croisades", p. 285, image) and the English Moréri ("There were Eight in all"). Moréri's article is new in the 1689 *Supplément*; the 1683 edition has none.
2. **The modern fourth (1202–04) is older than Koch by fifty-five years**: Fleury's discourse on the crusades (Brussels reprint, 1716), an Italian compendium of 1718 (*L'uomo di un libro*: "Innocenzo III impegna a ripigliare una quarta Crociata"), and Hénault's French six (2nd ed., 1746: C 4, L1 5, "Sixième & derniere Croisade" for Tunis; pp. 115 and 132, images). All three are Catholic, French or from French; all skip Henry VI rather than correct Moréri.
3. **There were at least five counts before 1750, and contemporaries knew they differed.** Miraeus's ten (1622), Fuller's thirteen plus one (1639), Moréri's eight (1689), Hübner's five "Haupt-Expeditiones" (1702) and Lenfant's eight by pope (1724). An English Roman history of 1706 says that Philip and Richard's expedition "is reckon'd by some Writers to make the Fourth Croisade", the earliest report of disagreement found. A Venetian *Gran teatro storico* (1722, translated from the French, itself from German) counts "Crociate capitali" in its margins: Richard and Philip fourth, Henry VI fifth, 1202–04 sixth, Damietta seventh, Louis IX eighth, Tunis "l'ultima".
4. **The Miraeus line ran into the eighteenth century.** Fuller's first five match Miraeus with the third split; Lenfant's first five (1101 second, Henry VI fifth) are Miraeus's; Calà (Naples, 1660) quotes "quinta expeditio" for Henry VI. Only Besold's borrowing is declared; the others are a match of slots, not a shown descent.

## 2. The origin works (Session 1 proper)

**Fuller, *Historie of the Holy Warre* (1639).** The numbers live in the right-hand column of the "Chronologicall Table": thirteen numbered voyages and "The last VOYAGE under Henry Duke of Mechlenburg". The third is split (4 Barbarossa, 5 Richard and Philip), 1101 is second, the Barons' Crusade is two (10, 11), the Children's Crusade is listed unnumbered (page images, leaves n309–n327). The narrative uses only "first voyage" and "third voyage". The books follow the kingdom of Jerusalem: `division_match` none.

**Maimbourg (1675–76; archive.org copies 1676–79).** Numbers first to fourth only, in the book summaries, the index and asides ("cette quatrième Croisade", Livre VII summary and p. 10, images); Henry VI is the fourth. The end of tome II reads "une nouvelle Croisade, qui fut encore suivie de trois autres" (an implied seven; not coded). The fourth begins at Livre VII: `division_match` some. Nalson's translation (1685) keeps the numbers.

**Moréri.** The 1689 *Supplément* has the first full numbered series in a French reference work, under centred headings PREMIERE to HUITIEME & DERNIERE CROISADE (p. 411, image). Its units are its own headings, so `division_match` all is true by construction and says little.

**English Moréri (London, 1694).** "There were Eight in all; the first in 1096" (leaves 385–386, images).

**Negatives.** Hofmann's *Lexicon universale* (1677, 1698); Pufendorf's *Einleitung* (1682; the English of 1695 adds "the first Expedition"); Herold (1549), Reineck (1584), Bongars (1611, "prima expeditio" only inside the medieval texts); German compendia 1736–71 (Freyer, Pütter, Gatterer, Büsching). Du Préau (1573) not found.

**Koch (1771).** No source is cited. His seven are those "entreprises en Orient", which is why Tunis is unnumbered (reason r03).

**Hübner.** *Kurtze Fragen* (1702 copy, pp. 600–601, images): "wenn man die Haupt-Expeditiones rechnen will, so sind ihrer Fünffe gewesen" (1099, 1147, 1189, Frederick II, Louis IX). His *Lexicon* (1708): "Man zehlet 8. Croisaden". The five has the shape of the universal table in Stein's atlas (1842): a candidate source, not shown.

## 3. The blind sweep, 1600–1750

Design (protocol amendment): ordinals 4–8 with every count noun and its OCR spellings, in French, English, German, Italian and Latin; archive.org full text; 163 queries, run without a list of expected authors; 114 returned nothing. archive.org's year field is unreliable (journal runs carry their first year; Fleury's t. XVIII is filed under 1691), so every hit was triaged from the item.

125 items in all, listed with a status in `data/strand_e/sweep_hits.csv`: 36 belong to coded rows (15 new or reread works), 20 are reprints or derivatives of a coded scheme (Moréri editions 1718–40, Collier, the *Universal Dictionary*, the *Dictionarium sacrum*, the Basel German Moréri of 1743), 29 are misdated nineteenth-century volumes, 36 use an ordinal for something else (Drake's voyages, Seleucid campaigns, imperial expeditions to Italy, Lenfant's crusades against the Hussites), 3 were not resolved.

**German.** "vierte" to "achte" with Kreuzzug, Creutzzug, Kreutzzug, Creuzzug and Kreuzfahrt return nothing for 1600–1750. *Correction (Session 2, same evening):* the query set lacked the hyphenated *Creutz-Zug* and the plural *Croisaden*. With them, German ordinals appear in Buddeus's *Lexicon* (1709, *Creutzfahrt*), Hübner's *Lexicon* (1708, *Croisaden*), a Hübner-method church-history catechism (1733, *Creutz-Zug*, Moréri's eight) and Desing's *Auxilia historica* (1747, *Creutz-Zug*, Hübner's five). See `notes/findings/2026-12-05-strand-e-session-2.md`.

**Latin.** The ordinal + *expeditio* hits are mostly other wars; the crusade hits are Miraeus, Besold and Calà. *Cruciata* with an ordinal does not occur; *Cruciatas expeditiones* is Miraeus's phrase.

## 4. What this does to the hypotheses

**H3 (origin by division) is sunk in its strong form.** The two oldest numbered series are a list inside a calendar entry (Miraeus 1622) and a column in a chronological table (Fuller 1639); neither follows a division of a narrative. Maimbourg's numbers partly track his books; Moréri's units are article headings.

**H4 (count noun first) holds.** Miraeus numbers *expeditiones* that he has just said are called *Cruciatae*; Fuller numbers voyages. In German the ordinals attach to *Zug* (Hübner 1702), *Croisaden* (1708), *Creutzfahrt* (1709) and *Creutz-Zug* (1733) in the same decades; the claim made here first, that no ordinal took *Kreuzzug* before 1750, was wrong (Session 2). No ordinal is attached to a collective.

**H2 (locus) gets an early lean toward lookup.** The first numbers sit in a calendar entry with marginal numerals, a chronological table, book summaries and index, article headings, and margins (the *Gran teatro*). Corneille, Lenfant, Fleury, Hermant and Besold number in running text. To be measured once the canon is coded.

**H6 (same author, two registers)** has one pair, Hübner, which numbers in both registers and differently. Fleury and his indexer split the same way across two hands: the argued discourse has the modern fourth, the index has Moréri's.

**Confession (amendment: Catholic before Protestant).** Supported at the origin: the first series is Catholic (Miraeus, Antwerp), copied by a convert (Besold, 1636), then taken up by Protestants (Fuller 1639, Lenfant 1724). The first stated eight is both (Corneille, Paris; the English Moréri, London; both 1694).

## 5. Open items

- Page images still to view: Besold §§ 3–7 (his citation of Miraeus, p. 95, is viewed); Miraeus 1638; the 1609 *Origines* on the page (its negative rests on OCR and its index).
- Moréri 1674 (first edition), Jurieu's French text (1686) and Hénault's first edition (1744) are not on archive.org.
- Whether Fuller knew Miraeus: his text layer names neither Miraeus nor Besold; his list of authors still to be checked on the page.
- Moréri derivatives and reprints in `sweep_hits.csv` go into the usage counts, not the scheme census.
- Catalog correction (VD17, VD18, ESTC, CCFr) before Session 3; second coding of the origin rows; Session 2 (the canon).
