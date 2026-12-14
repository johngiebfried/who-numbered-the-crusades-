# Validation report

`python3 scripts/validate.py` against `datapackage.json` (36 resources). **0 errors, 175 warnings.** Errors fail the check; warnings are known debts.

## Errors (0)

None.


## Warnings (175)

- **reasons.expeditions_affected: not in vocabulary**: 13. line 4 (r03): 'H6 dropped'; line 4 (r03): 'D and F split'; line 4 (r03): 'Tunis not numbered'; line 5 (r04): 'D named but unnumbered' …
- **strand_b_frame.first_year: pattern ^\d{4}$**: 14. line 4 (F03): 'before 1832'; line 6 (F05): 'unknown (in window, recalled)'; line 12 (F11): '1836 (this rev.)'; line 13 (F12): '1827 (recalled)' …
- **works.enumerates: required**: 73. line 2 (1140-orderic-vitalis) is blank; line 3 (1550-carion-bullinger) is blank; line 4 (1590-etienne-pasquier) is blank; line 7 (1675-louis-maimbourg) is blank …
- **works.enumerates: yes/partial but no ordinal claim**: 3. sa-1740-trevoux; se-1708-huebner-lexicon; sj-1912-rebhann-geschichte-mittelalter
- **works.genre: required**: 62. line 6 (sr-1674-moreri-1st) is blank; line 8 (sr-1686-maimbourg-croisades-2) is blank; line 24 (sr-1755-velly-histoire-france) is blank; line 30 (sb-1771-koch-tableau) is blank …
- **works.signature_match: not in vocabulary**: 9. line 178 (sd-1860-collier-great-events): 'yes'; line 292 (1907-david-s-schaff): 'partial'; line 311 (sd-1918-walker-hcc): 'partial'; line 333 (sd-1953-americana): 'yes' …
- **works.year_sort: required**: 1. line 348 (ss-fr-nd-dezobry-magdeleine) is blank
