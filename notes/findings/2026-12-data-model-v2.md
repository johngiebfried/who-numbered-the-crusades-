# Findings, 2 December 2026: data model v2

Branch `data-model-v2` (PR #8, on top of #7). Design: `docs/design/data-model-v2.md`, with the decisions taken as recommended (A1–E1). Scripts: `scripts/migrate_v2.py`, `scripts/migrate_v2_agents.py` (one-time), `scripts/derive_from_claims.py` (every run). No lending copy was borrowed.

## 1. What changed

The numbering record is now `data/claims.csv`: 1,174 claims, one per thing a work says about the numbering. Before, the record was eight slot columns in `works.csv`; they are now derived from the claims, with `numberings.csv` (all thirteen expeditions now) and `numbering_profile.csv` (the four D2 codes, computed by rule). People, authorship, citations and the stemma link by id (`agents.csv`, `work_agents.csv`, `citations.csv`, `stemma.csv`). The v1 files are frozen in `data/archive/2026-12-pre-v2/`.

| | v1 | v2 |
|---|---|---|
| Numbering record | 8 slot columns, one count per book | 1,174 claims; counts `main` (1,156), `alt`/`alt2` (13), `reported` (2), `aside` (3) |
| Claim types | ordinals only | ordinal 1,071; total 44; unnumbered 39; absent 17; unread 2; included 1 |
| Expeditions that can be numbered | 8 | 13, plus `referent_text` for anything else |
| Evidence | per book | per claim; 131 claims carry their own wording, 1,043 inherit the book's |
| Citation targets resolving to an id | 26 of 87 | 87 of 87 (27 to works, 60 to people) |
| Stemma parents resolving | free text in 18 of 73 | every row: parent work, parent person, or a recorded negative finding |
| People | strings in `author` | 271 agents, 196 with reviewed Wikidata QIDs; 354 authorship rows with role |
| Validation | 0 errors, 276 warnings | 0 errors, 268 warnings; all 18 resources valid in Frictionless |

## 2. The evidence gap, counted

89% of claims rest on book-level evidence inherited at the conversion (`evidence_scope = work`). That was always true; v1 could not show it. By verification level: full text 107 of 930 with their own wording, snippet 21 of 177, contents 1 of 43. Raising the share is reading work, not data work: each time a book is reopened, its claims get their phrase and locator.

## 3. Parallel counts, asides and referents now in the record

- **Parallel counts printed in one book.** Chepmell 1857 (Gibbon's seven with the nine in parentheses: H6 4, C 5, D 6, L1 8, L2 9); Adams 1883 (narrative heads H6 4, C 5; the table's alternative D 6); Townsend 1862 (the CRUSADES entry's nine against C 4, L1 7, L2 8 "and last" in other entries); Stevenson 1907 (index: L1 7 or 8); *Great Events* 1904 (the introduction's count, and a headnote's H6 4, which v1 had mixed into the same slots).
- **Asides.** Howells 1896 (1202–04 "the Ninth Crusade"), G. A. Smith 1894 and W. C. Taylor 1858 (a ninth in the text that their tables do not use).
- **Referents outside the thirteen.** The projected crusade of Lyons 1274 (Colquhoun 1851, Beazley 1890), Smyrna 1344 and 1353 (Anderson 1944), Bohemond's 1107 expedition (Orderic), the crusade of 1101 and the Albigensian crusade (the 1831 *Americana* table, which now has its whole count: First, 1101, Second, Third = 1189, Fifth = 1202–04, Albigensian sixth, Andrew seventh, Frederick eighth, Thibaut ninth, Louis IX "last").
- **Unidentified ordinals.** Sargent 1849 and West 1915 mention a Fifth without saying which expedition; Lenfant 1724's contents list a sixth to eighth that v1 never identified; Avendaño 1846's fourth to eighth are unverified.

## 4. Myers reread: not a stop at the Fifth

Myers, *General History for Colleges and High Schools* (1889), read in the 1906 revised edition (archive.org generalhistoryfo0000myer, §§570, 579) and the 1921 printing (generalhistory00myer, §450). He writes that "historians usually enumerate eight" expeditions "as worthy of special narration" (r42), numbers the Fourth (1202–04), and groups "the Fifth, Sixth, Seventh, and Eighth" as the "Minor Crusades" without identifying any of them. "Damietta" does not occur in either text. The D2 coding (fifth = Damietta) was an inference, and Myers was wrongly listed with Oman as numbering only to the Fifth. Corrected in the D2 findings note and the interim conclusions. Whether the 1889 first edition has the same sentence is not checked.

## 5. Recodings that follow from the protocol's own rules

Generating the D2 codes from the claims reproduced the hand coding in every row but four. In each the hand value broke the protocol's definition:

- **Mackay 1841**, Edward: `other_number` → `inside_last`. Tunis and Edward share the tenth, the last number; rule 3 calls that `inside_last`.
- **G. W. Cox 1887**, Edward: `ninth_with_tunis` → `ninth_alone`. The passage names only Edward; the hand value imported Cox's 1874 count. The D2 findings note already listed him under "Edward alone".
- **Townsend 1862**, fourth: `both` → `C`. The CRUSADES entry calls 1202–04 the fifth without naming a fourth, which rule 2 codes `other`, not Henry VI; the CONSTANTINOPLE entry calls it the fourth. Effect: the 1860s H6 share in `fourth_pivot.csv` falls from 0.56 to 0.44 (reference works 0.75 to 0.50). The range quoted in the D2 findings (0.33–0.56 for the 1830s to 1860s) still holds; the 0.56 is the 1840s.
- **Myers 1889**, fifth: `D` → `other` (section 4).

Nuttall 1923's blank fifth is kept as "not read" by an explicit `unread` claim: the fifth and sixth entries exist but were not captured.

## 6. Left for review

`data/archive/2026-12-pre-v2/unconverted.csv`: Kugler 1880 ("a scheme of his own", nothing recorded); Harbottle 1904 (two entries from different counts, L1 5 and L2 9, nothing to say which is the book's own; left in `main`); Mackay 1841 (v1 says contents and text disagree without saying where). The validator also flags Trévoux 1740 and Bouillet 1847 and 1851, which number the crusades but whose numbers were never recorded, and the *New American Cyclopaedia* 1859 (`enumerates = no` with a "second crusade").

## 7. Not reached

The 5,628 hit-level rows of the 28 November archive.org sweeps: the browser tab had closed. The counts remain reproducible by rerunning `scripts/browser/archiveorg_d2.js`, against an index that has moved since.

## 8. Searches

Three rows in `data/search_log.csv`: the Myers reread, the Wikidata lookups (260 names; matches kept only for a human whose lifespan fits the works, then reviewed; six rejected on review, among them the father for Ambroise Rendu *fils*), and the lost tab.
