# Strand G protocol: French diffusion of the modern eight, 1823–1914

Drafted 12 December 2026 (scoping pass, before the sweep). Strand E's and Strand F's protocols apply wherever this one is silent. Changes go in the amendments list at the end, dated. Coding is under data model v2 with the referents layer (`docs/CODEBOOK.md`; `docs/QUERIES.md`).

## 1. Question

How did the modern eight (C 4, D 5, F 6, L1 7, L2 8; Desmichels, *Tableau chronologique de l'histoire du moyen âge*, registered 21 Dec 1822, title page 1823) spread through French print to 1914? Which genres carried it, in what order, and where did it fail to take?

Already in hand (all `prior_known`): 1823–42 is seeded by Strand B (Desmichels 1823, 1827, 1834 and later editions; the 1824 *Manuel*; Bouchitté 1836; Delavigne, Ponelle; Bouillet 1842, the *Complément* 1842, Lebas 1842). Michaud's own eight is a different scheme (H6 fourth) and keeps its own line through 1849–1886. The 13 Nov 2026 panel (`pn-fr-`, `ss-fr-`) read 15 works from 1835 to 1935 and found: Bouillet 1863, Dezobry 1863, the *Grande encyclopédie* and the *Petit Larousse* 1906 have the eight; Larousse GDU 1869 has its own (D 4, F 5, B 6); Duruy 1876, Langlois 1901 and Lavisse 1913 do not enumerate. That panel was not a census and left the programmes and Catholic series unread.

## 2. Hypotheses and what sinks them

**G1. Exam-prep route.** The eight entered French print as cram-book content for the baccalauréat ès lettres (Desmichels 1823, the 1824 *Manuel*, Bouchitté 1836 naming Desmichels) and spread in that genre first.
- Sinks it: a French work outside the manual/textbook genres with the full eight before the earliest in-genre witness after Desmichels; or manuals of 1826–1850 that do not number (Ponelle 1826, 1829 already don't: report the rate, not the best case).

**G2. Hachette / Bouillet route.** Bouillet's *Dictionnaire universel d'histoire et de géographie* (Hachette, 1842) made the eight a reference-book fact, and the Hachette school list carried it down.
- Sinks it: Hachette school books of the 1840s–60s that do not number (Duruy 1876 is one such), or evidence that Bouillet copied from a named earlier source (his sources are the test: *Complément* 1842, Desmichels).

**G3. Confession.** Catholic publishers adopt the eight before Protestant and lay ones (extends Strand E/F confession tests).
- Sinks it: the earliest adopter in a confession-coded series is Protestant or lay, or adoption rates by confession are within sampling noise at the N available. Confession is coded from publisher and author, not from the text.

**G4. School series and "usual practice".** The 1842 Paris reference works (*Complément*, Bouillet) describe the eight as "l'usage le plus général". Series of school books by Hachette, Delalain, Belin, Colin, Mame, Poussielgue, Lecoffre fixed it between 1842 and 1880.
- Sinks it: series volumes of 1842–1880 that number differently or not at all in more than half of those read.

**G5. Disavowal (a lead, not a hypothesis).** French scholarship (Michaud's later editions, Mas Latrie, Riant, Luchaire, Langlois, Bréhier 1904) ignores or criticizes the numbers while manuals use them. Recorded as `unnumbered`/`aside` claims and a register split, not tested.

**Threat list.** Anything that touches "Desmichels first": a French modern eight before 21 Dec 1822, a work that claims the eight as already usual before Desmichels, a dated 1822 programme/question table with the eight. Flag in the findings file under its own heading, and message the coordinator.

## 3. Frames (built before reading)

Recorded in `data/strand_g/frame.csv` (same columns as Strand F's). Census frames, new values: `g_exam`, `g_ref`, `g_school`, `g_prog`, `g_scholar`, `g_catholic` (a cross-cut: series with Catholic publishers), `strand_g_citation`, `strand_g_sweep`.

| Frame | What | Seeds |
|---|---|---|
| `g_exam` | Bac ès lettres answer books, manuels, tableaux, 1823–1914 | Desmichels (all editions to 1860s), *Manuel des aspirants* (Delalain 1824+), Bouchitté 1836 and editions, Ponelle, Delavigne, Lefranc, Rendu, Ansart |
| `g_ref` | General encyclopedias and dictionaries | Bouillet (1842–1914 editions), Dezobry-Bachelet, Larousse GDU/Nouveau Larousse illustré/Petit Larousse, Lalanne, *Dictionnaire de la conversation*, Hoefer, *Grande encyclopédie* |
| `g_school` | Series for lycées, collèges, écoles, 1830–1914 | Duruy (several states), Lavisse, Gazier, Ducoudray, Poirson, Cayx, Drioux, Lefranc, Gagnol, Marcel, Mame/Poussielgue/Lecoffre/Tolra lists, Colin, Belin |
| `g_prog` | Official programmes and instructions | arrêtés 1830s–1890; 1852, 1865, 1880, 1890, 1902 programmes; Marchand's *Textes officiels* t. 1 |
| `g_scholar` | Histories and scholarship that do or do not number | Michaud editions, Mas Latrie, Riant, Luchaire, Heyd, Langlois, Bréhier, Lavisse–Rambaud *Histoire générale*, Michelet, Guizot, Sismondi |
| `g_catholic` | Catholic series and church histories | Rohrbacher, Darras, Poujoulat, Gagnol, Poussielgue, Lecoffre |

**Tiers.** Tier 1: every seed plus every catalog hit that is a series volume, manual or reference edition covering the Middle Ages, read at the crusade passage. Tier 2: seeded random 10 per frame (`random.Random(20261212)`) from remaining catalog hits. Tier 3 listed unread.

## 4. Sources and access

- **Gallica** via the built-in browser: John signs in and ticks Cloudflare boxes himself; I never tick them. Search only through Gallica's own forms (home box, advanced search by its in-site link). No direct `SRU` URLs, no scripted fetch. A `.texteBrut` page needs one tick; open several tabs and ask John to tick in a batch. IIIF page images need no tick and are the route for page checks and no-OCR books. See project memory `gallica-access.md`.
- **archive.org** (open full text only; no lending; John will sign in later for 20th-century lending). Browser-console helpers from `scripts/browser/` (`fts`, `adv`, `iaText`, `inside`, `scan`, `bg`). archive.org IIIF: use `/full/max/` or `pct:` crops.
- **HathiTrust** full-text search and `babel` page text for public-domain volumes, if it clears bot checks; else logged as not reached.
- **MDZ, Google Books, Persée, Wikisource** as available.
- The workspace container cannot reach these hosts; reading is done in the browser tab and results are pasted into scripts.

## 5. Coding

- Rows in `claims.csv` under the referents layer: `referent_id` is an expedition code, or an R-code for an `author_defined` bundle (Larousse GDU's, Michaud's), `event` (1101, Albigensian), `unit`, `series`. New R-codes take the next free number.
- `research_pass`: `strand_g`. `census_frame`: the frames above. Register values reuse the codebook; add `exam_manual` (answer book/crib), `school_series` stays `School`, `programme` for official programmes (request approval if the validator rejects).
- Scheme family: `modern_eight` where C 4, D 5, F 6, L1 7, L2 8 all hold; `moreri_eight`, `larousse_eight`, `michaud_eight`, `frederick_fifth_seven`, `other` as in the codebook. Partial counts (only the fourth) are `enumerates=partial` and coded as claims, not a scheme (13 Nov rule).
- **Edition discipline.** French school books are re-edited yearly. Read the first edition available and the last before 1914 as a minimum; a scheme change between editions makes separate work rows (schema-oddities 17). Stereotype reprints with new title-page dates are noted, not counted as independent witnesses.
- **Confession and series** go into `data/strand_g/work_attrs.csv` (`work_id, frame_id, register, audience, confession, series, publisher, prior_known, notes`), coded from title page, imprint and author before the crusade passage is read.
- **Evidence.** Date the edition read; claim-level `phrase` and `locator` for every ordinal claim; `evidence_scope=claim`; OCR-only claims marked `verification_level=full_text` with the access route in `how_verified`, page image viewed noted when it was. Title page checked or marked `no`.
- Snippet-only hits are coded at `verification_level=snippet` and reported as snippet-only; they do not enter rates.
- **Qualifiers** are written as `[Q:...] [R:...] [W:...]` tags in claim/work notes until option 1 is built.
- Every search, including negatives, goes in `data/search_log.csv`.

## 6. Analyses

1. First attestation of the modern eight, by genre, year and confession (G1–G3).
2. Adoption by decade among works that enumerate (rate with N; never a share of an unlisted panel).
3. Series stemma: first edition with the eight per long-running work (Bouillet, Dezobry, Duruy, Lavisse, Larousse), and where it changes.
4. The 1842 "usual practice" claim: does anything read before 1842 support it? (G4).
5. A one-page verdict: what Strand G does to the account of how the eight became French usage, and whether anything touches "Desmichels first".

## 7. Order of work

1. **Scoping and protocol (this file).**
2. **Session 1: frame and probes.** Build `frame.csv` from catalogs (BnF, Gallica advanced search, archive.org title search, HathiTrust). Probe each genre.
3. **Session 2: g_exam and g_ref.** Desmichels editions, Bouchitté and manual successors; Bouillet editions; the 1842 Paris reference works.
4. **Session 3: g_school and g_catholic.** Series by publisher.
5. **Session 4: g_prog and g_scholar.**
6. **Session 5: analyses, findings, PR.**

Each session ends with the session script (rerunnable), derive, validate, and a findings note in `notes/findings/`.

## Amendments



- 2026-12-19 (programmes pass): frame `g_prog` read from Marchand t. 1 on Persée (full text layer). Works prefix `sgp-` and claims c08501–c08999 reserved for this pass, kept apart from parallel threads. An implied total ("les quatre dernières croisades" after four numbered ones) is coded as unnumbered claims with `[Q:implied_total=8]` in the work notes, not as a `total` claim or a scheme family. Frame rows GP02 (BnF G-31078), GP03 (Tableau sommaire … histoire moderne, 2e éd., municipal copies) and GP04 (other official examinations) added.
