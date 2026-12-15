# Frame and Fill: Toward a General Theory of Crusade Numbering

4 December 2026. Markdown copy of the analysis doc [Frame and Fill](https://claude.ai/artifact/FLnr8DKD79Y8ahuJaCs2Rs), which holds the six charts. First analysis pass after data collection; it reads branch `data-model-v2` (commit 0b1e96c) and builds on `state-of-research-2026-12-02.md`.

## The short version

Crusade numbering evolves as a fixed frame around a changing fill. The frame is the total and its two ends: eight crusades, from 1096 to Louis IX's death at Tunis, fixed by French dictionaries around 1700. The fill is which expeditions occupy slots four to seven, and it has changed completely while the frame stood still.

The database points to a small set of mechanisms behind that pattern. Variation comes from four operations (insert, delete, merge, split), and it concentrates at one hinge, the Sixth. Merges follow stories, not calendars; a scheme wins by being copied in school and reference books, not by being the best compromise; numbers travel by copying, not by citation.

The findings most likely to surprise:

1. **Eight is a container.** Nineteen different complete schemes add up to eight, and eight ends 80 of the 133 complete schemes in the record.
2. **Henry VI's crusade was never demoted, only deleted.** Of the 75 works that number it, 72 make it the Fourth; the other three count extra expeditions before it. That Fourth lasted 240 years in print, 1675 to 1915; the modern eight is 204 years old.
3. **The modern eight was a minority scheme at birth.** As a compromise among books printed before 1823 it ranks 52nd of 255 possible numberings. A simulated compiler drawing on random books of the period produces it 3 to 11 percent of the time.
4. **Citation is not transmission.** Lines of textual descent in the record agree on every shared slot 89 percent of the time; citations, 45 percent. Gibbon was cited everywhere, and his distinctive numbers were followed almost nowhere.
5. **Edward is an English number.** English works count his expedition in 37 of 98 numbering works (1788–1945); French works in 1 of 35, German in none of 18.
6. **Only English complains.** Every statement in the record that explains, excuses or rejects the numbering is in English (16 of 16). The French made the eight and never disowned it.

## Starting from the essay

The 2022 essay asked who made the one-to-eight sequence and answered Mombert, 1894, one of several English popular historians who reached it at once. The database has since moved that answer to Paris in December 1822 (Desmichels), built on a dictionary total of about 1700 and Koch's middle slots of 1771. This analysis takes that answer as given and asks the next question: what kind of process makes, spreads and preserves a numbering like this one?

Five ideas in the essay survive the change of answer, and the data can now test them.

- **"Simultaneous creation."** The essay proposed that compilers drawing on the same inconsistent sources converged on the eight independently. That is a claim about synthesis, and synthesis can be simulated. The simulation says it rarely lands on the modern eight, so something else made the eight common (Finding 5).
- **Popular authors over academics.** The moral holds once "popular" means genre rather than audience. Reference works and schoolbooks number; scholarship almost never does (Finding 7).
- **The two "primary problems."** The essay named Henry VI against 1202–04 for the Fourth, and the reach of the Fifth. Those are exactly where the data finds variation concentrated: a single switch and a hinge (Findings 2 and 3).
- **Stevenson's "no clear principle."** True of the fill and false of the frame. The total of eight is the most conserved element in the record (Finding 1).
- **Collaborative ventures keep their numbers.** The essay's last argument says the First to Fifth keep ordinals because no single leader can name them. Barker argued in 1911 that numbers went to crusades led by kings and emperors; the two theories point opposite ways, and each fits a different stage (Finding 10).

## The theory in one page

A crusade count has two parts that evolve at different speeds: a frame (a total, a first and a last) and a fill (the expeditions placed in the slots between). The frame is copied as a formula and changes rarely; the fill is rebuilt often, by a few simple operations. Ten propositions follow, each tied to a finding below.

1. **Frame before fill.** Totals and endpoints are fixed early and copied as formulas ("on compte huit croisades"), apart from the slots beneath them. A new fill has to fit an old frame.
2. **One switch shifts everything.** Ordinals are positional, so inserting or deleting one expedition renumbers every later one. Henry VI's crusade is that switch for the whole series.
3. **A hinge carries the variation.** Instability piles up where several insertion points overlap, between 1202 and 1241. In English and French that hinge is the Sixth; in German it is the Fifth.
4. **Units are stories.** Two expeditions merge when one narrative can carry both (same theater, a causal link), whatever the gap in years between them.
5. **Selection is replication.** A scheme spreads by being copied in genres that must enumerate: tables, school manuals, exam answers, dictionaries. It does not need to be a compromise; it needs a copying machine.
6. **Transmission is undeclared.** Numbers move along copying and translation, mostly unacknowledged, and barely along citation. The citation network of crusade historiography is the wrong map for the numbers.
7. **Numbers live in tables.** Genres that list number; genres that argue do not. Scholarship is where numbers go to die.
8. **Nations select at the margins.** Every tradition counts the core expeditions; whether a peripheral one such as Edward's gets counted follows national interest.
9. **Critique is a contact effect.** Complaints of arbitrariness arise where rival counts meet, and they arrive with standardization, not before it.
10. **Numbers become names.** An ordinal used as a title resists renumbering. Where one leader can name an expedition, the eponym competes with the number and wins among specialists.

The frame is kept by copying, not by every compiler. The two most copied lineages, Moréri's and the modern one, both keep eight by compensating one change with another; across distinct schemes, compensation is no more common than chance.

## The shape of variation

Variation in crusade numbering is narrow and patterned: one conserved total, one switch, one hinge, and merges that follow narrative rather than chronology.

### Finding 1. The frame outlives its contents

Eight is the most conserved element in the record, and what it contains is among the least. The 133 complete schemes in the record (a numbered Fourth, both Louis IX crusades placed, no gaps) fall into 41 distinct configurations. Nineteen of those total eight, and they carry 80 of the 133 works.

> Chart in the doc: Eight survives a complete change of contents (share of complete schemes ending at eight, by period). Source: works.csv and claims.csv, branch data-model-v2 · 133 complete schemes, 1689–2026.

Blue segments are schemes ending at eight, gray segments other totals; the figure beside each bar is the share ending at eight.

Stated totals tell the same story: 37 of the 46 works that state a total say eight, from Basnage's Furetière (1701) onward. The share of complete schemes ending at eight stayed between 52 and 69 percent in every period after 1770. Inside that share the contents turned over completely, from Henry VI eights to the modern eight.

The modern eight and the Moréri eight agree on their last three slots: Frederick II sixth, Louis IX seventh and eighth. The modern scheme is the dictionary frame with its front rebuilt by two operations that cancel out: delete Henry VI, split the long Sixth. In French the tail barely moves; the Seventh and the Eighth each have little more than one effective meaning.

Compensation holds the frame in the lineages that lasted, not in every book. Of 67 schemes that give Henry VI, the Barons or Edward a number of their own, 45 still end at eight. Counted once per distinct configuration, compensation is no more frequent than chance (p = 0.29): the frame survives because a few compensated schemes were copied, not because compilers followed a rule.

### Finding 2. Henry VI is a switch, not a slot

When a scheme numbers Henry VI's crusade, it makes it the Fourth: 72 of the 75 works that number it do so, and the three exceptions (Fuller, Lenfant, Cammerer) count extra early expeditions before it. No scheme moved it down the series; it was counted or it was deleted. Because ordinals are positional, that one switch renumbers everything after it, and the count must then merge two later expeditions to stay at eight or run on to nine.

The switch held a long time. The Henry VI Fourth runs from Maimbourg (1675) to Parker (1915), 240 years; the Moréri eight from 1689 to Haydn's last edition (1910), 221 years. The modern eight, dated from December 1822, is 204 years old and will match the Moréri eight's run in 2043.

Nobody argued the switch off. Of the English reference series traced edition by edition, only two ever changed their Fourth: the Britannica in 1910–11, and Swinton's Canadian revision of 1883, which went the other way. The Henry VI Fourth died when the series that carried it stopped being reprinted.

### Finding 3. The hinge sits at the Sixth

The Sixth is the least stable ordinal in the record. Measured as the effective number of things an ordinal refers to, the English Sixth carries 6.6, against 2.4 for the English Fourth. Pooling all languages, the Sixth is the least stable ordinal in every period from 1700 to 1945.

> Chart in the doc: Each tradition has a hinge: the Sixth in English and French, the Fifth in German (effective meanings of the Fourth to Eighth). Source: claims.csv, branch data-model-v2 · works numbering three or more post-Third expeditions, by language of the text.

A value of 1 means an ordinal always names the same thing; the blue bar in each panel is that tradition's hinge.

Each tradition has its own hinge. The French Sixth carries 3.2 meanings while the French Seventh and Eighth carry about one each; the German hinge is the Fifth (4.1), where Frederick II and Damietta compete. The English-language specialists' habit of stopping after the Fifth places their stop just before the English hinge.

The hinge shows in usage. In archive.org full text, "Sixth Crusade" fell from 0.88 mentions per "Fifth Crusade" in the 1840s to 0.56 in the 2010s, the only ordinal to lose ground against the Fifth. "Seventh Crusade" has outnumbered it in every decade since the 1970s.

> Chart in the doc: Since the 1840s the Sixth Crusade has lost ground and the Seventh has passed it (mentions per mention of the Fifth). Source: data/usage/archiveorg_ordinal_counts_en.csv · archive.org full-text item counts, 1840s–2010s.

Over the same span the Fourth rose from 2.15 to 3.84 mentions per Fifth and the Eighth from 0.32 to 0.39.

### Finding 4. Units are stories, not dates

Two pairs of expeditions are each seven years apart. Damietta and Frederick II's crusade share a number in 41 of the 108 schemes that number both; the Barons' Crusade and Louis IX's first share one in none of 51. Henry VI's crusade and the 1202–04 expedition, four years apart, share one in 2 of 63.

> Chart in the doc: Expeditions merge by story, not by date (merge rate against years between expeditions). Source: claims.csv, branch data-model-v2 · schemes numbering both expeditions of each consecutive pair.

If time decided merges, the points would fall from left to right; they do not.

The pairs that merge are joined by a campaign or a cause. Edward set out to join Louis at Tunis; Frederick's crusade answered the vow the Damietta army had waited on; Frederick's and the Barons' expeditions were both Holy Land campaigns that ended in treaties. The pairs that almost never merge went to different places: the Levant and Constantinople, Constantinople and Egypt, Palestine and Egypt.

Counting each distinct scheme once gives the same order (Damietta and Frederick 39 percent, Barons and Louis IX 0). Louis IX's own two crusades share a number in only 6 of 139 schemes. The unit that receives a number is an episode a narrator can tell as one story; a shared leader does not make one unit, and neither does a shared decade.

## How a scheme wins and spreads

A scheme spreads by being copied in books that must list, crosses borders by translation, and is judged arbitrary only where it meets a rival.

### Finding 5. The modern eight won by replication, not consensus

The modern eight was not the compromise of its age. Every merge-free way of numbering the eight post-Third expeditions (255 of them) was scored by how much it contradicts each book in a corpus. Against everything printed before 1823 the modern eight ranks 52nd; the best compromise is a dictionary-type eight with Henry VI fourth and Damietta sixth.

| Books scored | Modern eight's rank of 255, each book once | Each distinct scheme once | Best compromise, each book once |
| --- | --- | --- | --- |
| All works before 1823 (50) | 52 | 17 | H6 4, C 5, D 6, L1 7, L2 8 |
| Works other than dictionaries, 1750–1822 (31) | 6 | 2 | H6 4, C 5, D 6, L1 7, L2 8 |
| English works, 1788–1850 (34) | 1 | 4 | The modern eight |
| All works, 1823–1900 (203) | 1 | 1 | The modern eight |

A simulated compiler who reads two to five books of the period at random and adopts the numbering that contradicts them least produces the modern eight 3 to 5 percent of the time from all pre-1823 print. From the non-dictionary books alone the figure reaches 11 percent with five sources; from English books before 1851 it never passes 7 percent. Synthesis drifts toward the dictionary count, so the eight needed a body that copies: the Paris collèges, the exam manuals, Hachette's school list.

Two details sharpen the picture. English print before 1851 already had the modern eight at or near its center (first counting each book, fourth counting each distinct scheme), though no English book printed it until Greene's translation that year. And if merges are allowed, the best compromise among those English books is a scheme Stebbing actually printed in 1830: Henry VI and 1202–04 together as the Fourth, Damietta and Frederick together as the Fifth. Merging is how a compiler hedges between authorities.

### Finding 6. Numbers travel by copying, not citation

Lines of textual descent in the record keep the numbering; citations mostly do not.

> Chart in the doc: Numbers travel by copying, not by citation (agreement by kind of link). Source: citations.csv, stemma.csv and claims.csv, branch data-model-v2 · links between two works that both number at least one shared expedition.

The revision and follows bars rest on five links each; the contrast that carries the finding is descent against citation.

Gibbon is the clearest case: of 42 English works that name him, 16 match him on every shared slot, mostly the Fourth and Fifth that the modern eight shares anyway. Revision is where copying changes a count: Langer's 1940 revision of Ploetz replaced the German seven with the modern eight, and Barker's article replaced the Britannica's Henry VI nine with it. This answers the essay's puzzle about Mombert, Ludlow and Barker citing no source with their scheme: the numbers did not travel along the citation network.

### Finding 7. Numbers live in tables

Genre predicts numbering better than date or language. Reference works number three or more post-Third expeditions in 65 of 93 cases; scholarship in 2 of 23.

> Chart in the doc: Reference works number the crusades; scholarship almost never does (numbering rate by genre). Source: works.csv and claims.csv, branch data-model-v2 · genre as coded in works.csv; Strand B rows carry no genre code.

Genres are grouped from the codes in works.csv; the 21 works with no genre code or with a genre outside these groups are left out.

Inside a book the numbers sit in the tables and headings rather than the narrative: Haas and Beitelrock print the full seven only in their chronological tables, and the 1820 Paris program numbers in its outline. The modern eight was born in a chronological table (Desmichels's *Tableau chronologique*), took its middle from a textbook (Koch's *Tableau*) and its frame from a dictionary. Crusade scholarship received it and later disowned it.

### Finding 8. Nations select at the margins

Every tradition numbers the core expeditions in most of its works; which marginal expeditions get counted follows national interest. Works numbering three or more post-Third expeditions, 1788–1945:

| Expedition counted | English (98) | French (35) | German (18) |
| --- | --- | --- | --- |
| Edward's crusade | 37 (38%) | 1 (3%) | 0 |
| Henry VI's crusade | 39 (40%) | 12 (34%) | 3 (17%) |
| Barons' Crusade | 38 (39%) | 7 (20%) | 2 (11%) |

Edward is an English number, almost always inside the last number with Tunis ("Ninth Crusade, Louis IX. and Edward I."); alone, only once in this set before 1945. The pull is not a general patriotism of the count. German works number the German emperor Henry VI's crusade less often than English or French works do.

### Finding 9. Critique comes from contact

Every statement in the record that explains, excuses or rejects the numbering as a whole is in English. Statements in the reasons table (44), by kind and language:

| Kind of statement | English | French | German | Italian |
| --- | --- | --- | --- | --- |
| Reports custom, corrects, names a source, adds or drops one expedition | 15 | 10 | 2 | 1 |
| Explains, excuses or rejects the numbering as a whole | 16 | 0 | 0 | 0 |

Apart from Procter's explanation of 1842, these statements begin as English reference works settled the count: the *New International* (1902), Stevenson (1907), Bréhier (1908), Barker (1911). Bréhier printed the eight and called it arbitrary in the same paragraph; Barker canonized it and explained it. English was the language where five imported counts met; France had one count after 1842, and no French text in the record complains. The table oversamples English (31 of 44 statements), and French works after 1842 were not read for reasons, so this is a pattern to test, not a verdict.

### Finding 10. Numbers become names

Once an ordinal is a title it behaves like a proper name. Arabic Wikipedia moved its crusade titles from "a fourth crusade" to "the Fourth Crusade" between 2008 and 2018, one editor calling the number "a proper name that cannot be indefinite." Names then compete with numbers, and in every case where Wikipedia dropped an ordinal title, a single leader's name or a place took its place.

| Date | Edition | Expedition | Ordinal title dropped | Replaced by |
| --- | --- | --- | --- | --- |
| 2020-02-11 | Persian | Edward | Ninth Crusade | Edward I's crusade (reverted next day) |
| 2019-11-17 | English | Edward | Ninth Crusade | Lord Edward's crusade |
| 2010-09-30 | German | Edward | Eighth Crusade | Kreuzzug des Prinzen Eduard |
| 2007-02-22 | German | Frederick II | Fifth Crusade | Kreuzzug Friedrichs II. |
| 2007-02-22 | German | Damietta | (Fifth) Crusade | Kreuzzug von Damiette |

The single-leader expeditions took their leader's name; the one multi-leader expedition took a place. That fits the essay's argument that numbers survive where no single leader can name an expedition. Barker's rival rule of 1911 (numbers for crusades that followed a disaster and were led by kings, or that met conspicuous success or failure) echoes Procter's explanation of 1842. Both fit the counts their authors printed and explain them after the fact; the compilers who made the counts gave no reasons.

## Conjectures to test next

Six conjectures follow from the theory. Each comes with a test the project can run and a result that would sink it.

1. **Examinations fix numbers.** Each national standard crystallized when a school course or examination was standardized. Paris: the 1820 program and the 1821 order for a baccalauréat question table, then Desmichels's eight in December 1822. Prussia: the Abitur [regulation of 4 June 1834](https://www.archivportal-d.de/item/Q55ZRN5C7TN5EHCJVAU7KUISSIMOYQKZ) and Fiedler's tables for Gymnasien, the first German Frederick-fifth seven, the same year. Britain: the [Oxford and Cambridge Local Examinations](https://archivesearch.lib.cam.ac.uk/agents/corporate_entities/2574), first held in June and December 1858, and the first British modern eights (Beale, White), also 1858.
    - Test: read the prefaces of Fiedler, Beale and White for examinations; read the 1858 Locals' history syllabi and question papers for numbered crusades.
    - Against it: Beale wrote her book in the first half of 1858 after an [outcry over a rival schoolbook](https://mathshistory.st-andrews.ac.uk/DNB/Beale.pdf), not for the Locals. Mangnall's *Questions* (1814), the classic British question book, numbers nothing.
    - Sinks it: numbered questions or syllabi in Prussia and Britain that arrive a generation after the schemes.
2. **The copyright gate.** Wikipedia's numbering descends from the newest reference works it was free to paste. English Wikipedia's first surviving crusade list (28 October 2001) carries Bréhier's 1908 dates, and the *New Schaff-Herzog* was pasted beside it three weeks later. From 1998 to 2018 the [US public-domain line stood still at 1923](https://en.wikipedia.org/wiki/Copyright_Term_Extension_Act), so the generation that had just canonized the eight was the newest one available, while the *Cambridge Medieval History* (1926), Runciman, Setton and Mayer were not.
    - Test: find the pasted sources in each edition's founding revisions. Prediction: an edition drafted from a public-domain encyclopedia carries that encyclopedia's count; for Russian, Brockhaus–Efron (1890–1907) is the candidate to check.
    - Against it: Oman (1898), Previté-Orton (1916) and Paetow (1917) already stopped at the Fifth and were also free. The gate selects by genre as much as by date: Wikipedia copied encyclopedias, not monographs.
    - Sinks it: founding revisions drawn from post-1923 works, or first counts that match no public-domain reference work.
3. **The N+1 metaphor is a fossil of the public count.** A writer who calls a new venture "the Nth crusade" assumes readers count N−1. Every metaphor in the project's "ninth crusade" sweep assumes eight (the Crimean War 1855, the Palestine Exploration Fund 1867, Du Bois 1901, temperance, the NAACP), even while the Britannica's ninth edition counted nine. In 2002 Alexander Cockburn's ["The Tenth Crusade"](https://en.everybodywiki.com/Tenth_Crusade_(CounterPunch)) set the war on terror after nine medieval crusades ending in 1272, months before English Wikipedia added a Ninth; in December 2003 James Pinkerton counted eight and made the war on terror the Twelfth.
    - Test: sweep "eighth," "tenth" and "eleventh crusade" for metaphors by decade (the D2 sweep searched only "ninth"), and read the December 1917 Allenby cluster.
    - Sinks it: metaphorical ordinals that do not track the counts in contemporary schoolbooks and reference works.
4. **Specialists drop numbers at their hinge.** English-language specialists stop after the Fifth, just before their hinge; French historians, whose Seventh and Eighth barely vary, keep all eight (Balard, Richard). The German hinge is the Fifth, and German Wikipedia's 2007 renames removed exactly its two Fifths while keeping its Sixth and Seventh.
    - Test: read how far Mayer, Hehl and Jaspert, and the *Lexikon des Mittelalters* headings, number.
    - Sinks it: German specialists who number Frederick II's crusade or Damietta as a matter of course.
5. **Contact breeds critique.** Prediction: Bréhier's French book of 1907 does not call the numbering arbitrary, though his English article of 1908 does. French reference works after 1842 should carry no disclaimer, and the first German disclaimer should appear where the French eight met the German seven.
    - Test: read Bréhier 1907, the Larousse and *Grande encyclopédie* entries, and German encyclopedias after 1880.
    - Sinks it: a French disclaimer from a time when only one count circulated in French.
6. **The school world was ready for the eight.** Among non-dictionary books of 1750–1822 the modern eight is already second of 255 when each distinct scheme counts once. If it comes out first on a closed school-and-table frame, 1822 was the moment a center was recognized, not invented.
    - Test: close Strand B and run the table-form sweep, then rerun the consensus score on the closed frame.
    - Sinks it: the modern eight falling out of the top ranks on the closed frame.

## What this changes in the essay

The theory keeps the essay's moral and replaces its mechanism. Seven revisions follow.

1. **The thesis gains a second level.** The frame of eight was fixed by dictionary compilers around 1700; the fill was rebuilt in tables and schoolbooks until Desmichels's version of 1822 was copied through the French school system into reference works. Crusade historians made neither part. The title sentence itself stays on hold until the Desmichels pages are read.
2. **"Simultaneous creation" becomes replication.** Mombert, Ludlow and Barker share a scheme their bibliographies do not contain because numbers moved along uncited copying (Findings 5 and 6). The compiler simulation is the evidence that independent synthesis would rarely have produced it.
3. **Stevenson gets an answer.** "Chosen on no clear principle" is right about the fill and wrong about the frame: eight is older than every scheme it held, and it survived while they changed (Finding 1).
4. **The two "primary problems" become a switch and a hinge.** The Henry VI question is one positional switch that renumbers everything after it; the reach of the Fifth is the hinge where variation piles up. The English-language specialists' stop after the Fifth sits just before the English hinge (Findings 2 and 3).
5. **The closing argument gets its evidence.** Every Wikipedia de-numbering fits the collaborative-venture argument. Procter's 1842 explanation, echoed in Barker's 1911 footnote on crusades "dignified by numbers," belongs in the essay as the first theory of the numbering, written after the fact (Finding 10).
6. **The Ninth Crusade section gets a national frame.** Edward is counted almost only in English, usually inside the last number with Tunis (Finding 8). A count of nine ending in 1272 appears in Cockburn's 2002 column, months before Wikipedia's Ninth; which nine he meant needs the column itself.
7. **Wikipedia inherits as a reference work.** The essay's anomaly, "one place that still uses the one-to-eight/nine system," follows from genre: Wikipedia copied the 1908 encyclopedias, not the 1954 monographs (Finding 7; conjecture 2). The moral survives in sharper form: the numbers belong to the books that list.

## Methods, caveats and sources

Everything above comes from the repository's branch `data-model-v2` (commit 0b1e96c, 2 December 2026), read unchanged: `works.csv` (359 editions) and `claims.csv` (1,277 claims). Only main-count claims are used: 333 works carry them, 176 number three or more post-Third expeditions, and 133 are complete schemes (a Fourth, Louis IX's first crusade numbered, Tunis placed, no gaps). Other inputs are `citations.csv`, `stemma.csv`, `reasons/reasons.csv`, the archive.org usage counts and the Wikipedia tables.

**Measures.**

- Effective meanings of an ordinal: 2 raised to the Shannon entropy of what it refers to (an expedition, or a merged pair or triple).
- Merge rate: the share of schemes numbering two consecutive expeditions that give both the same ordinal.
- Consensus score: the mean share of each book's own statements (ordinals, explicit non-numbering, inclusions) that a candidate numbering contradicts. Candidates are all 3,280 monotone numberings of the eight post-Third expeditions, or the 255 without merges.
- Compiler simulation: 3,000 draws per setting, two to five sources each, ties split evenly.
- Compensation test: 20,000 random shuffles of insertions against deletions.
- Copying test: the share of recorded links (stemma records and citations) whose two works agree on every shared slot; a citation of an author is matched to that author's best-verified edition.

**Caveats.** The record is what the project read, not a sample of print. Its frames deliberately oversample reference series (Strand D2), English rows (200 of 359) dominate after 1850, 82 rows are snippet-level, and no row has had a second coder. Each finding was run twice, counting every book and counting each distinct scheme once; only the compensation test changes its verdict. Usage figures are archive.org document counts.

**Reproducibility.** The analysis scripts (Python: a shared loader plus one script per test) are saved in the Claude project as `analysis-scripts-2026-12-04.md`, not yet in the repository; they read the repository's files and change none of them.

**Sources outside the database.**

- [Reglement für die Prüfung der zu den Universitäten übergehenden Schüler vom 4. Juni 1834](https://www.archivportal-d.de/item/Q55ZRN5C7TN5EHCJVAU7KUISSIMOYQKZ), Geheimes Staatsarchiv Preußischer Kulturbesitz, via Archivportal-D
- [University of Oxford Delegacy of Local Examinations](https://archivesearch.lib.cam.ac.uk/agents/corporate_entities/2574): established 18 June 1857, first examinations in the week of 21 June 1858
- [University of Cambridge Local Examinations Syndicate](https://archivesearch.lib.cam.ac.uk/agents/corporate_entities/78): first examinations December 1858
- [Dorothea Beale, *Dictionary of National Biography*](https://mathshistory.st-andrews.ac.uk/DNB/Beale.pdf): the *Student's Text-Book* written in the first half of 1858, after an outcry over a new edition of Henry Ince's school textbook
- [Copyright Term Extension Act](https://en.wikipedia.org/wiki/Copyright_Term_Extension_Act): works of 1923 entered the US public domain on 1 January 2019
- ["Tenth Crusade (CounterPunch)"](https://en.everybodywiki.com/Tenth_Crusade_(CounterPunch)), a mirror of a deleted Wikipedia article: Cockburn's column (dated 7 September 2002 there, with a conflicting date in its own footnote) and Pinkerton's *Newsday* piece of 3 December 2003
