# Findings, 2 December 2026: the Strand C sweep and claim-level evidence

Branch `data-model-v2` (PR #8). Scripts: `scripts/pin_evidence_2026_12_02.py` (step 6), `scripts/add_strand_c_2026_12_02.py` (step 5). No lending copy was borrowed. Gallica was not reached (Cloudflare check; scripted queries refused), nor the Google Books API (429).

## 1. The sweep: nothing earlier than Desmichels

The question for Strand C was whether anyone printed the complete modern eight (C 4, D 5, F 6, L1 7, L2 8) before Desmichels's *Tableau chronologique*, registered on 21 December 1822. The stopping rule was two independent full-text corpora returning nothing earlier. Both have now been searched: archive.org (full-text search API) and the Munich Digitization Center (MDZ search API). Each was searched for every signature string ("sixth crusade," "eighth crusade," "eight crusades," and their equivalents) in French, English, German, Italian and Spanish, with long-s and OCR spellings, for 1750–1822. There were 305 archive.org items and about 100 MDZ items before 1823. Every one was triaged from its snippet, and 24 were read in the page text.

Neither corpus has a modern eight before Desmichels. He remains the earliest witness found. The result has three limits. OCR loses words, especially in long-s type. A count printed as numerals in a table escapes a phrase search. And the French national corpus (Gallica) is not one of the two.

## 2. What the sweep found instead

**Koch's middle was already in circulation.** Four works before 1823 number the fourth, fifth and sixth as the modern count does (1202–04, Damietta, Frederick II), the slots Koch printed in 1771. None numbers Tunis eighth.

- Krause (Halle, 1796), a handbook for schoolmasters, has C 4, D 5 and F 6. Both of Louis IX's crusades are called "seventh": the index lists "letzter (eigentlich siebender) Kreuzzug" for 1248 and "siebenter Kreuzzug (letzter)" for 1270. A footnote says the account so far follows Gibbon.
- Dippoldt's Danzig lectures (winter 1811; Berlin, 1812) have the same three slots and tell both Louis crusades without numbers.
- Vater's church-history tables (Halle, 1819) have D 5 and F 6, with Henry VI fourth.
- Prezziner's *Storia della chiesa* (Florence, 1821) has Koch's seven, and the 1270 crusade unnumbered and called the last.

Read against these, Desmichels's step looks small: he added an eighth for Tunis to Koch's seven. An eighth for 1270 was already standard, since it closes the Moréri eight. That the modern count joins Koch's middle to Moréri's end is an interpretation; the texts do not say so.

**The Moréri eight, and variants of it, ran to 1820.** It appears in the tables of Schlegel's Mosheim (1780; sixth = 1217), Sartori's Catholic church history (Augsburg, 1790; sixth = 1216), and a Naples *Cronologia delle crociate* (1792; sixth = 1213–1217). Giroud's *Beautés de l'histoire des croisades* (Paris, 1820) has the base form, with a sixth that "embraces twenty-five years." Marchangy (1817) gives eight with Tunis last and nothing else. A Spanish Butler (1791) puts a "sexta Cruzada" before Damietta; it was not added.

**Gregory 1790: Frederick fifth by omission, not the Paris seven.** George Gregory's *History of the Christian Church* (London, 1790; the same in 1795) heads a chapter "Fourth Crusade—Conquest of Constantinople … Fifth Crusade under Frederic II.—Sixth Crusade under Lewis IX." The headings alone fit `frederick_fifth_seven` by the codebook's rule (C 4 with F 5). The chapter text, read the same afternoon, numbers nothing. It never mentions Damietta or Andrew II; it moves straight from the 1202–04 expedition to "a new expedition" under Frederick II. Tunis is "a new expedition" too, and the account ends "Lewis was the last of the European princes who embarked in the holy war." Gregory's six is his narrative's sequence counted in the chapter argument. Damietta is not set aside or merged, as in the Paris programme; it is simply missing, and the 1270 crusade has no number. The row is coded `other`. The Paris programme of 1820 remains the earliest Frederick-fifth seven. The argument's wording turns up in no other pre-1823 archive.org item.

**Beck's ninth, 1790.** The record had Beck's *Entwurf* (Leipzig, 1790) as a Moréri eight, coded from the two slots a search highlight showed. Read in full, his count runs H6 4, C 5, D 6, F 7, B 8, with Louis IX ninth and Tunis under the ninth. It is now the earliest ninth in the record, before Rees (c. 1808) and Russell (1831), and its code is `other`. In 1802 Beck wrote that Frederick's crusade "is given as the fifth, or also the sixth," citing Gibbon (reason r43).

**Odd counts.** In the third volume of his *Loisirs* (1774), the chevalier d'Éon heads a section "SIXIEME CROISADE" for the Children's Crusade of 1212, the only count in the record that numbers it.

**Misdated items set aside.** Several archive.org items carry false early dates: the eleventh-edition Britannica appears as 1768, a twentieth-century Lemprière revision as 1788, the Religious Tract Society's *The Crusades* (c. 1847) as 1799/1800, and a Brussels Académie volume as 1772.

## 3. Reasons

- r43, Beck 1802: `alternative_reckoning`, F as fifth or sixth.
- r44, *Cronologia delle crociate* 1792: `alternative_reckoning`. The compiler says writers join the fifth to the sixth, and that he keeps them apart because he is writing a chronology.

## 4. Step 6: claim-level evidence

Claims with their own wording and locator rose from 131 to 325 of 1,275. The rest still inherit the book's quote.

Findings from the rereading:

- Russell (1831) has the whole Henry VI nine, 34 years before Perry. The 1830s H6 share in the D2 table is now 0.43.
- Edward is inside the eighth in Beale, Bouillet and the Brussels Desmichels.
- Henry VI is named but unnumbered in the 1824 *Manuel* and in Bouchitté.
- Furne's sixth is Frederick's crusade.
- Moréri's fourth to sixth and Bréhier's First to Third are now pinned.
- Desmichels's full name in the Google Books record is Chrysanthe-Ovide Des Michels.

Still not pinned: Barker, Gibbon, Saint-Allais and Chambers (no text layer), the *Complément* (MDZ), and the three Gallica items (Furetière 1701, the 1820 programme, the 1834 *Précis*).

## 5. Data

There are 12 new works (`census_frame` = `strand_c_sweep`, `research_pass` = `strand_c`), 79 new claims, 11 agents and two citations to Gibbon (Krause `follows`, Beck 1802 `cites`). Beck 1790 is corrected, and 5 search-log rows record the sweep and the Gregory check. Validation: 0 errors, 268 warnings.
