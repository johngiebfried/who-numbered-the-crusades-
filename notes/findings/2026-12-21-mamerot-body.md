# Mamerot: body rubrics and the other two manuscripts (21 December 2026)

Expansive tier, item 5. Follows the 15 December table check (notes/findings/2026-12-15-desmichels-page-check.md, §3).
All readings from Gallica IIIF page images in Claude in Chrome. Script: scripts/add_mamerot_body_2026_12_21.py
(claims c09801–c09849 reserved; c09801–c09805 used).

## Result

Mamerot runs **two counts side by side**, and neither is the modern count.

1. **Grant croisées.** The body rubric of ch. xxxvi in fr. 5594 (view f224) reads "Le premier passaige fait par les
   françois apres la conqueste de Jhrlm. et la seconde grant Croisee. en la quelle furent: Le duc daquitaine …".
   So 1101 is the *second* croisée. Ch. xliii (view f288) confirms the table: "La tierce grant croisee qui fut faicte
   par Conrad empereur dalemaigne et loys le jeune Roy de france". The First Crusade is first by implication only.
2. **Passages of the French.** The explicit before ch. xxxvi: "Et ainsi fine le passaige dit de Godefroy second des
   grans passaiges doultre mer fais par lespeciale conduicte et esmeute des francois". The first is Charlemagne's
   legendary passage (chs. i–iiii).

After Conrad nothing is numbered (as in the table). The chapter text of xliii has no ordinal.

## The other manuscripts

- **fr. 4769** (btv1b9059240p, microfilm, no table at front or end; folio = view − 6). Rubrics written out in brown
  ink. Ch. xxxvi (f. 108v, views f114–f115): "… et la seconde grant croisee en laquelle estoit le duc daquitaine conte
  de poitiers hues le maisne le duc de bourgongne estienne conte de blois …". Ch. xliii (f. 140r, view f146):
  "Comment la tierce grant croisee fut faite par conrad empereur dalmaigne et loys le maisne roy de france … xliii".
  Same two counts.
- **fr. 2626** (btv1b9058866p, microfilm, no table). Rubric spaces left blank. The Godfrey explicit is there (view
  f90: "second des grans passaiges doultremer"), then "Baudouyn le premier de cellui nom roy de Jherusalem …" with
  no rubric. Only the passage count survives in this copy.

## Coding

- sf-1474-mamerot-passages-fr5594: adds R0002 (1101) ordinal 2 (main) and E1 ordinal 2 (alt: the passage count, a
  note says it is not a crusade count); c06125 locator now cites the body rubric too; notes rewritten.
- New rows sf-1474-mamerot-passages-fr4769 (R0002 2, E2 3) and sf-1474-mamerot-passages-fr2626 (E1 alt 2).
  year_sort 1480 is a placeholder for "late 15th c."
- Call (coordinator judgement): the passage count is coded as `alt` on E1 rather than left in notes, so it shows in
  the data; it should be excluded from any crusade-count analysis by its note.

## What it means for Strand F

The Strand F exception stands and is now sharper: a late-medieval French writer counts *croisées* 1 (1096),
2 (1101), 3 (Conrad), i.e. the 1101 expedition takes the slot later given to Conrad, and stops counting there.
This is the Miraeus/Biner pattern (1101 counted) two centuries early, not the Moréri or modern pattern.

## Not done

fr. 2626 at the Conrad chapter (rubric presumably blank too); Mamerot's body text past Conrad was not searched for
ordinals beyond the rubrics.
