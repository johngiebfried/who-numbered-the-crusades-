# Strand N: names versus numbers. Protocol

Fixed 25 December 2026, before any count of names was made. Anything changed later goes under "Amendments", dated.
Version 0.9.0 is not changed. All new coding sits in `data/strand_n/`.

## The conjecture (John Giebfried, 23 December 2026)
"If you can't give it an easy name, then maybe that leans towards giving it a number."

It makes three claims that can fail separately:
- **A. Selection.** Crusades that are hard to name get numbers. Crusades with an easy name do not.
- **B. Displacement.** Where a name exists, it pushes the number out. (The rival: the two sit side by side.)
- **C. Order.** The want of a name comes before the number. If the number comes first and the name never forms, the arrow runs the other way, and the evidence is circular.

## What is a number, what is a name
- **Number:** an ordinal on the word for a crusade ("the Fourth Crusade", "4e croisade").
- **Name:** a crusade word joined to a non-ordinal identifier that picks out one expedition. Four classes:
  - `fixed`: attributive, usable as a title. Children's Crusade, Albigensian Crusade, Barons' Crusade, German Crusade, Kinderkreuzzug, Croisade des enfants.
  - `target`: place or enemy. Crusade against the Albigensians, croisade d'Egypte, crusade of Constantinople.
  - `leader`: Crusade of Frederick II, St Louis's crusade.
  - `people`: taking part, not already fixed. Crusade of the Germans.
- **Date label** ("Crusade of 1101"): recorded separately as `date`. It is not a name. It is what a historian writes when there is neither name nor number.
- A narrative phrase with no crusade word ("Frederick sailed for Acre") is neither.
- "Easy" is not judged by eye. It is measured in two ways, neither of which looks at numbers:
  1. **Nameability before the fact.** Three yes/no facts: a target that no earlier listed expedition had; one crowned commander who leads no other listed expedition; a body of participants of one distinctive kind. A crusade is nameable if at least one holds.
  2. **Agreement on the wording.** Among texts that give a crusade any non-ordinal name, the share that use the commonest one. High agreement = an easy name. This is the measure of "codability" used for colour words. It is taken over all texts, and again over texts that give that crusade no number.

## The cases
Expeditions of 1096-1291 that a modern reference work calls crusades (the English Wikipedia crusade box as recorded in `notes/findings/2026-11-wikipedia-scope.md`, which was not chosen for this test), with the First to Third kept apart because everyone numbers them.
East: People's 1096; 1101; Norwegian 1107-10; Bohemond 1107-08; Venetian 1122-24; Damascus 1129; Henry VI 1197; Fourth 1202-04; Children's 1212; Damietta 1217-21; Frederick II 1228-29; Barons' 1239-41; Shepherds' 1251; Louis IX 1248-54; Louis IX 1270; Edward 1271-72.
Not East: Wendish 1147; Livonian; Las Navas 1212; Albigensian 1209-29; Prussian; Stedinger 1234; Aragonese 1284-85.

## Evidence
1. **Claims** in v0.9.0: which expeditions have ever been numbered, how often, when.
2. **Full texts.** Every work in the dataset with a readable text on archive.org is fetched again and every crusade word taken with its context (English, French, German, Italian, Spanish). Names are matched by pattern, then checked by reading a random sample. Unit: the text (`units.csv`), with a check by series. Numbers come from the claims.
3. **Google Books Ngrams**, English, French, German, Italian: independent of how the corpus was built. For timing only.
4. **Targeted reading** for the earliest use found of each main name.

Limits known now: OCR misses words, so a name not found is "not found", never "absent". The corpus was built by looking for numbered crusades, so it cannot say how often books number; it can say what books that number do with each expedition. The cases are few, so tests across expeditions are weak whatever they show.

## Tests, and what counts against the conjecture
| Test | Supports | Counts against |
|---|---|---|
| N1. Nameability and numbering, across cases | Nameable cases are numbered less often than the rest, in the East alone as well as overall | No difference in the East, or the reverse |
| N2. Agreement on the wording | Agreement is lower for regularly numbered cases than for the unnumbered ones | No difference, or higher |
| N3. Inside texts | Texts that use a fixed or target name for a crusade number that crusade less often than other texts do | The same or more often. Names sit beside numbers |
| N4. Order | For the regularly numbered, no name is found in use before the number; for the unnumbered, the name is there from the start | A name was available before the number and the number won anyway; or an unnumbered crusade stayed nameless |
| N5. Loss of a number | When 1101 and Henry VI lose their numbers, a name is already in use | The number goes first and a nameless gap follows |
| N6. Rivals | Nameability sorts the cases at least as well as each rival | A rival sorts them better, and nameability adds nothing within it |

"Regularly numbered" = numbered in the main count of at least 20 texts in v0.9.0. N3 is stratified by expedition, and a text that does not number a crusade must call it something, so for leader and date wording the test is circular by construction; only `fixed` and `target` count.

**Rivals in N6**, coded from facts and not from numbers: destination (aimed at the Levant, Egypt or a base for reaching them); a crowned head on the campaign; answer to a disaster (loss of Edessa, Jerusalem 1187 or 1244) or a crowned head (Barker 1911); a separate event with a beginning and an end, not a phase of a longer war; a general papal call.

**Verdict.** The conjecture *holds* if N1, N2 and N4 all go its way. It *fails as a general rule* if N1 fails in the East and N4 finds names that were available and lost. Anything between is *partly right*, and the report says for which crusades.

The coder (Claude) knows the usual numbering, so the coding is not blind. No human has second-coded it.

## Amendments
25 December 2026, all after the first counts, so read them with that in mind:
1. **Three cases added** (Rognvald Kali 1151-53, the crusade of 1267, James I's Catalan crusade 1269). They are in the crusade box the list was meant to follow and had been left out by mistake. They weaken the best rival: before they were added, a papal call sorted all ten eastern crusades after 1147 correctly; it now sorts 11 of 13.
2. **Apposed names.** "The fourth crusade, under Baldwin" is a number with a description, not a name. Hits with an ordinal on the same crusade word are kept in the file, marked APPOSED, and not counted as names.
3. **"St Louis's crusade"** does not say which of two crusades is meant. It is counted apart (code LX) and is not credited to either.
4. **"East and called by a pope"** joins two of the rivals listed above. The pair was put together after looking.
5. **Targeted search** outside the dataset was tried on archive.org's full-text search and dropped: the service kept failing, and the catalogue dates of its early hits were wrong. First uses are therefore the earliest found in the scanned texts only.
6. The comparison of numbers' rise and fall in Google Books by whether a name exists is **exploratory**. It was not planned.
