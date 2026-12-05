# Schema oddities: cases the data model handles badly

A running list for the schema redesign the author expects once early print is better known (decision of 5 December 2026). One entry per kind of problem, with its cases and the workaround now in use. No redesign until the list has settled.

| # | Problem | Cases | Workaround now |
|---|---|---|---|
| 1 | One ordinal covers several expeditions, and its edges are vague | Lenfant 1724: Innocent III's crusade "continued under Honorius III, then Gregory IX", "C'est la Sixième"; Moréri's sixth (1213–1244) | Claims on C and D with `shared_with`; F and B left uncoded, with a note |
| 2 | Ordinal relative to a person, not to the series | Besold 1636: Louis IX's "secundam eius expeditionem"; Fleury's "Seconde croisade de saint Louis" | Not coded, or noted in the work's notes; Strand F adds claim type `relative` |
| 3 | The same book's margin and text disagree | *Gran teatro storico* 1722: the margin says "La quarta Crociata Capitale" for Richard and Philip, while the text closes the same part with "questa terza Crociata Capitale" | Both coded; the locus table holds the margin, a claim note holds the text |
| 4 | Ranked or qualified series ("capital", "Haupt-", "generalis") | Hübner 1702, "Haupt-Expeditiones"; *Gran teatro* 1722, "Crociate capitali"; Besold 1636, "Quarta expeditio generalis" | Coded as ordinary ordinals; the qualifier is kept only in the phrase |
| 5 | An author reports another author's count | Besold reports Miraeus's ten; Echard 1706 reports "some Writers" | `count = reported`, with no link to the work reported |
| 6 | Numbered units inside one expedition | The First Crusade's armies numbered "prima ... quinta" (*Gran teatro*, leaf 203) | Not coded |
| 7 | A referent with no expedition code | The crusade of 1101 (Miraeus, Besold, Fuller, Lenfant); Richard and Philip split off from Barbarossa | `expedition_id` blank plus `referent_text` (codes C1101 and others were proposed 8 November, not adopted) |
| 8 | A book whose date and edition are a composite | Fleury's crusade discourse: Paris first printing undated here, read in the Brussels 1716 reprint and the Paris 1747 *Discours* | One row dated by the copy read, with a note |
| 9 | A translation of a translation | *Gran teatro storico* (Italian, from French, from German) | One row; the chain is in the notes |
| 10 | A work found through a citation rather than a frame or a sweep | Miraeus 1622 | `census_frame = strand_e_sweep`, with the citation in the notes; Strand F adds `strand_f_citation` |
| 11 | One work's series mixes theatres of war | Daniel 1729, t. III index: "Quatriéme [Croisade] contre les Albigeois" after three Levant crusades | Claim under `count = alt`, `expedition_id` blank, `referent_text` names the Albigensian crusade |
| 12 | A count of a subset, stated as a total ("the five great crusades in which France had the larger part") | Daniel 1722 and 1729 | `claim_type = total` with a note; no field records the scope of the total |
| 13 | A prior-known claim that cannot be found again | Velly "Cinquième Croisade. 1244" (Google Books snippet, edition and page unknown) | Claim kept, flagged unconfirmed in the work's notes |
| 14 | Translation is not a citation relation | *Gran teatro storico* 1722 from the French 1703 | `relation = follows` with "translates" in the note |
| 15 | The numbers sit only in the apparatus (summaries, margins, index), not in the prose | Gibbon's seven in his General Index (London 1788, reprinted Dublin 1788 and London 1790); Le Beau's in the sommaires; Maclaine's Mosheim in the chronological tables | `locus = index`, `summary` or `table`; a separate work row for the Dublin index, kept although the index is not a Dublin addition |
| 16 | The author states a custom rather than his own count | Le Beau 1776: "que l'on compte ordinairement pour la quatrième" | Coded as his ordinal; the custom is kept in `reasons.csv` (r45) |
| 17 | One author's count changes between editions | Hübner, *Kurtze Fragen*, Theil I: four Haupt-Expeditiones in 1697 (Louis IX continues the fourth), five in 1698 | One work row per edition; no link between them except the notes |
| 18 | The same ordinal twice in one series | Maclaine's Mosheim (1765), tables: 'A Fifth Crusade' (Damietta) and 'The Fifth Crusade undertaken by Lewis IX' | Two claims with ordinal 5 and a note; nothing flags the duplicate |
