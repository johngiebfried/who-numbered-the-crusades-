"""Mamerot body chapters and the other two manuscripts (21 December 2026, expansive tier item 5).
Reads the chapter rubrics in the body of BnF fr. 5594 (ch. xxxvi, xliii) and the same rubrics in fr. 4769, and the
Godfrey explicit in fr. 2626. Updates sf-1474-mamerot-passages-fr5594 and adds sf-1474-mamerot-passages-fr4769 and
sf-1474-mamerot-passages-fr2626. Claims c09801-c09849 (fixed range). Run after add_desmichels_mamerot (15 Dec).
Findings: notes/findings/2026-12-21-mamerot-body.md. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-21", "Claude"
FIRST_ID, LAST_ID = 9801, 9849


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


M5 = "sf-1474-mamerot-passages-fr5594"
M4 = "sf-1474-mamerot-passages-fr4769"
M2 = "sf-1474-mamerot-passages-fr2626"
EXPLICIT = "Et ainsi fine le passaige dit de Godefroy second des grans passaiges doultre mer fais par lespeciale conduicte et esmeute des francois"

UPDATE_M5 = dict(
    pages="table of rubrics, ff. 1r-4v (Gallica views f11-f16); body rubrics ch. xxxvi (view f224) and ch. xliii (view f288)",
    numbering_shorthand="Two counts. Grant croisées: R0002 (1101) 2 'la seconde grant Croisee' (ch. xxxvi), E2 3 'tierce grant croisee' (ch. xliii), E1 1 implied; "
                        "passages: Godfrey's 'second des grans passaiges' (after Charlemagne's legendary passage); later expeditions unnumbered",
    highest_ordinal="3",
    quote="Le premier passaige fait par les françois apres la conqueste de Jhrlm. et la seconde grant Croisee (ch. xxxvi); La tierce grant croisee qui fut faicte par Conrad empereur (ch. xliii)",
    how_verified="Gallica IIIF page images (btv1b72000271) viewed in Claude in Chrome: rubric table 15 Dec 2026; body rubrics of chs. xxxvi and xliii and the explicit of the Godfrey chapters 21 Dec 2026",
    notes="A medieval ordinal on crusades, with two counts side by side. (1) Grant croisées: the body rubric of ch. xxxvi (view f224) calls the expedition of 1101 'le premier passaige fait par les françois apres la conqueste de Jhrlm. et la seconde grant Croisee', and ch. xliii (view f288; also the table) calls Conrad III's 'la tierce grant croisee'; so 1096 is the first croisée by implication (not stated). (2) Passages of the French: the explicit just before ch. xxxvi reads 'Et ainsi fine le passaige dit de Godefroy second des grans passaiges doultre mer fais par ... des francois'; the first is Charlemagne's legendary passage (chs. i-iiii). After Conrad nothing is numbered: Philip II and Richard 'croisez' (lxiiii), the emperor Henry's 'autre voyage' (lxvii), Frederick II's 'passaige' (lxx), Theobald's 'autre croisee' (lxxi), Louis IX 'la premiere fois' (lxxiii) and 'la seconde fois' (lxxviii), person-relative. The chapter text of xliii opens with Eugenius sending prelates to preach 'la croisee', no ordinal. fr. 4769 (sf-1474-mamerot-passages-fr4769) has the same rubrics; fr. 2626 (sf-1474-mamerot-passages-fr2626) leaves the rubrics blank but has the same explicit. The 1518 print (sf-1518-mamerot-passages) has a shorter table with no ordinals. So Strand F's 'no medieval ordinal' result has this exception: a count of the first three croisées including 1101, which is not the modern count past the First.",
)
W = [
    dict(work_id=M4, label="Sébastien Mamerot, Les passages d'oultremer, BnF fr. 4769 (late 15th c.), body rubrics",
         author="Sébastien Mamerot", work="Les passages faiz oultremer par les François", edition="manuscript, BnF fr. 4769 (270 ff.; not illuminated, spaces left for miniatures)",
         year_label="late 15th c.", year_sort="1480", place_publisher="France (manuscript)",
         pages="ch. xxxvi rubric f. 108v-109r (Gallica views f114-f115); ch. xliii rubric f. 140r (view f146)",
         language="French", tradition="France", genre="History", census_frame="f_sources", enumerates="partial",
         numbering_shorthand="R0002 (1101) 2 'la seconde grant croisee', E2 3 'tierce grant croisee' (same rubrics as fr. 5594)",
         highest_ordinal="3", organized_by="chapter rubrics", scheme_family="other", signature_match="no",
         quote="et la seconde grant croisee en laquelle estoit le duc daquitaine (ch. xxxvi); Comment la tierce grant croisee fut faite par conrad empereur dalmaigne et loys le maisne roy de france (ch. xliii)",
         how_verified="Gallica IIIF page images (btv1b9059240p, microfilm) viewed in Claude in Chrome, 21 Dec 2026; rubrics of chs. xxxv-xxxvi and xliii only",
         url="https://gallica.bnf.fr/ark:/12148/btv1b9059240p", verification_level="contents", title_page_checked="no",
         title_page_note="Manuscript; no title page and no table of rubrics at front or end. Date per Gallica record; year_sort 1480 is a placeholder for 'late 15th c.'",
         research_pass="strand_f",
         notes="A second copy of Mamerot with the rubrics written out (brown ink, chapter numbers at the end). Ch. xxxvi: '... et la seconde grant croisee en laquelle estoit le duc daquitaine conte de poitiers hues le maisne le duc de bourgongne estienne conte de blois ...' (f. 108v, view f114). Ch. xliii: 'Comment la tierce grant croisee fut faite par conrad empereur dalmaigne et loys le maisne roy de france ... xliii' (f. 140r, view f146). Same two counts as fr. 5594; nothing new past Conrad was looked for. Folio = view minus 6."),
    dict(work_id=M2, label="Sébastien Mamerot, Les passages d'oultremer, BnF fr. 2626 (late 15th c.), explicit of the Godfrey chapters",
         author="Sébastien Mamerot", work="Les passages faiz oultremer par les François", edition="manuscript, BnF fr. 2626 (rubrics not written in)",
         year_label="late 15th c.", year_sort="1480", place_publisher="France (manuscript)",
         pages="explicit of the Godfrey chapters (Gallica view f90)",
         language="French", tradition="France", genre="History", census_frame="f_sources", enumerates="partial",
         numbering_shorthand="Godfrey's passage 'second des grans passaiges' (passage count, after Charlemagne); rubrics left blank, so no croisée ordinals",
         highest_ordinal="2", organized_by="running text", scheme_family="other", signature_match="no",
         quote="le passaige ... de Godefroy second des grans passaiges doultremer fait par lespeciale conduitte et esmeulte des francoys",
         how_verified="Gallica IIIF page images (btv1b9058866p, microfilm) viewed in Claude in Chrome, 21 Dec 2026; views around f90 only",
         url="https://gallica.bnf.fr/ark:/12148/btv1b9058866p", verification_level="contents", title_page_checked="no",
         title_page_note="Manuscript; no title page and no table of rubrics at the front. year_sort 1480 is a placeholder for 'late 15th c.'",
         research_pass="strand_f",
         notes="The scribe left the rubric spaces empty: after the explicit the next chapter starts 'Baudouyn le premier de cellui nom roy de Jherusalem ...' with no rubric. So the copy carries only the passage count (Godfrey's second, after Charlemagne's), not the croisée ordinals of fr. 5594 and fr. 4769."),
]
CL = [
    (M5, "main", "R0002", "2", "Le premier passaige fait par les françois apres la conqueste de Jhrlm. et la seconde grant Croisee. en la quelle furent: Le duc daquitaine ...",
     "body rubric, ch. xxxvi (Gallica view f224, page image)", {"referent_text": "crusade of 1101 (William IX of Aquitaine, Hugh of Vermandois, Burgundy, Stephen of Blois)"}),
    (M5, "alt", "E1", "2", EXPLICIT, "explicit before ch. xxxvi (Gallica view f224, page image)",
     {"notes": "count of the French 'grans passaiges', with Charlemagne's legendary passage (chs. i-iiii) first; not a crusade count"}),
    (M4, "main", "R0002", "2", "et la seconde grant croisee en laquelle estoit le duc daquitaine conte de poitiers hues le maisne",
     "body rubric, ch. xxxvi, f. 108v (Gallica view f114, page image)", {"referent_text": "crusade of 1101"}),
    (M4, "main", "E2", "3", "Comment la tierce grant croisee fut faite par conrad empereur dalmaigne et loys le maisne roy de france",
     "body rubric, ch. xliii, f. 140r (Gallica view f146, page image)", {}),
    (M2, "alt", "E1", "2", "le passaige ... de Godefroy second des grans passaiges doultremer fait par lespeciale conduitte et esmeulte des francoys",
     "explicit of the Godfrey chapters (Gallica view f90, page image)",
     {"notes": "count of the French 'grans passaiges', with Charlemagne's legendary passage first; not a crusade count"}),
]
LOG = [
    ("Gallica (Claude in Chrome, IIIF)", "BnF fr. 5594 btv1b72000271 body: ch. xxxvi rubric and Godfrey explicit (view f224), ch. xliii rubric and opening (view f288)", "", "2", "2", M5),
    ("Gallica (Claude in Chrome, IIIF)", "BnF fr. 4769 btv1b9059240p: front and end (no table); rubrics chs. xxv, xxxv, xxxvi, xxxvii, xliii (views f93, f110, f114-f115, f120, f146)", "", "5", "5", M4),
    ("Gallica (Claude in Chrome, IIIF)", "BnF fr. 2626 btv1b9058866p: front (no table); Godfrey explicit and the next chapter (view f90)", "", "1", "1", M2),
]

wcols, works = read(DATA / "works.csv")
for w in works:
    if w["work_id"] == M5:
        w.update(UPDATE_M5)
        w["checked_on"] = TODAY
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

acols, wa = read(DATA / "work_agents.csv")
have = {(r["work_id"], r["agent_id"]) for r in wa}
for wid in (M5, M4, M2):
    if (wid, "mamerot-sebastien") not in have:
        wa.append(dict(work_id=wid, agent_id="mamerot-sebastien", role="author", attribution="stated", seq="1"))
write(DATA / "work_agents.csv", acols, wa)

ccols, claims = read(DATA / "claims.csv")
for c in claims:
    if c["claim_id"] == "c06125" and "f288" not in c["locator"]:
        c["locator"] = "table of rubrics, ch. xliii (Gallica f13, page image); body rubric, ch. xliii (view f288, page image)"
        c["checked_on"] = TODAY
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_ID
for wid, count, ref, ordinal, phrase, loc, extra in CL:
    if (wid, count, ref, "ordinal", ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    assert nxt <= LAST_ID, "claim id range exhausted"
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type="ordinal", ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
write(DATA / "claims.csv", ccols, claims)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
