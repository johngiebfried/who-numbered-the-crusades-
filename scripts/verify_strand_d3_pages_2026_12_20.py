"""Strand D3 page checks, 20 December 2026.
Findings: notes/findings/2026-12-19-strand-d3-english-1800-1850.md, section 7.

The five rows that carry the English dating (Koch tr. Crichton 1828, Riddle 1840, Talboys 1840, Desmichels tr. Jones 1841,
C. S. Henry's Guizot 1842) were read on archive.org page images (IIIF, from the container). All slots are confirmed.
Changes: title pages checked on the image, claim locators moved from OCR/year references to printed pages, two Desmichels-Jones
locators corrected (D p. 205, L2 p. 208), Talboys alt count gains D 5 (England column, 1218), the Guizot-Henry -> Desmichels
stemma edge becomes documented (Henry's table ends 'See Des Michels, Hist. du Moyen Age.'), and the Guizot edition is
the third American edition (title page, 1842), the first with Henry's notes.

Run after add_strand_d3_english_2026_12_19.py. Rerunnable (notes carry the [2026-12-20 D3P] tag; the new claim is skipped
if present). Then run make_datapackage.py, derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-20", "Claude", "[2026-12-20 D3P]"
FIRST_CLAIM, LAST_CLAIM = 8001, 8499
IIIF = "archive.org page images (IIIF) viewed 20 Dec 2026"

KC = "sd3-1828-koch-crichton-revolutions"
RI = "sd3-1840-riddle-ecclesiastical-chronology"
TB = "sd3-1840-talboys-chronological-tables"
DJ = "sd3-1841-desmichels-jones-manual"
GH = "sd3-1842-guizot-henry-general-history"
DESM = "sb-1827-desmichels-precis"

WORKS = {
    KC: dict(
        title_page_checked="yes",
        title_page_note="Title page image (leaf 13): 'FROM THE FRENCH OF C. W. KOCH. BY ANDREW CRICHTON. IN THREE VOLUMES. VOL. I. EDINBURGH: PRINTED FOR CONSTABLE AND CO. AND HURST, CHANCE AND CO. LONDON. 1828.' Constable's Miscellany vol. XXXIII",
        how_add=f"{IIIF}: title page and pp. 195-196 (leaves 207-208)",
        note="Page check: p. 195 'Six grand crusades succeeded to the first', 2nd to 6th with Andrew fifth and Frederick II sixth; p. 196 'The seventh and last grand crusade' (Louis IX, 1248). Slots as coded."),
    RI: dict(
        pages="258-275 (Fourth to Eighth Crusade entries)",
        title_page_checked="yes",
        title_page_note="Title page image (leaf 10): 'Ecclesiastical Chronology; or, Annals of the Christian Church ... By the Rev. J. E. Riddle, M.A. London: Longman, Orme, Brown, Green, and Longmans, Paternoster Row. 1840.' Verso: printed by A. Spottiswoode",
        how_add=f"{IIIF}: title page, pp. 258, 263, 266, 270, 275 (leaf = page + 19)",
        note="Page check: 1202 'THE FOURTH CRUSADE' p. 258; 1217 'THE FIFTH CRUSADE, under Andrew II.' p. 263; 1228 'THE SIXTH CRUSADE, under the Emperor Frederic II.' p. 266; 1248 'THE SEVENTH CRUSADE' p. 270; 1270 'EIGHTH (AND LAST) CRUSADE under Louis of France, and Prince (afterwards King) Edward of England' p. 275. Slots as coded; first to third entries not re-viewed."),
    TB: dict(
        pages="16-17 (Table VIII, thirteenth century)",
        title_page_checked="yes",
        title_page_note="Title page image (b33543045 leaf 7): 'Chronological Tables of Modern History ... Oxford: Printed and published by D. A. Talboys, and 113, Fleet Street, London. MDCCCXL.'",
        how_add=f"{IIIF}: title page (b33543045); Table VIII p. 16 England and France columns (b33543045 leaf 24); p. 17 Crusades column (b30449364 leaf 73, fold-out half not imaged in b33543045)",
        note="Page check: the Crusades ('Palestine, Syria, and Egypt') column on p. 17 has the headings THE FOURTH CRUSADE 1202, THE FIFTH CRUSADE 1217, 18 (Andrew II), THE SIXTH CRUSADE 1228 (Frederic II), THE SEVENTH CRUSADE 1248, EIGHTH AND LAST CRUSADE 1270. On p. 16 the England column has '1218 Many English and French nobles join THE FIFTH CRUSADE' and '1240 Richard, earl of Cornwall ... heads THE SIXTH CRUSADE', and the France column 'THE SEVENTH CRUSADE' (1248) and 'THE EIGHTH AND LAST CRUSADE' (1270): the alt count is D 5, B 6, L1 7, L2 8. The b33543045 scan photographs only part of each fold-out, so the Crusades column has to be read in the b30449364 copy (bound with Annales antiquitatis)."),
    DJ: dict(
        pages="198-208 (Part II, chs. I-II)",
        title_page_checked="yes",
        title_page_note="Title page image (leaf 6): 'A Manual of the History of the Middle Ages ... Translated from the French work of Des Michels, by T. G. Jones. London: D. Nutt, 158, Fleet Street. Whittaker and Co., Ave Maria Lane. 1841.' Verso: printed by John Wertheimer and Co.; Bodleian stamp 1954",
        how_add=f"{IIIF}: title page and pp. 198-208 (leaf = page + 1)",
        note="Page check: First Crusade p. 198, Second p. 200, Third p. 201, Fourth p. 202, ch. II 'Continuation and end of the Crusades' with Fifth p. 205, Sixth and Seventh p. 206, 'Eighth and last Crusade, 1270' p. 208 (not 207). Slots as coded."),
    GH: dict(
        edition="Third American, from the second English edition, with occasional notes by C. S. Henry (title page, 1842); Henry's notes first appear in this edition (preface to the third American edition); later printings 1843, 1846, 1850, 1876",
        title_page_checked="yes",
        title_page_note="Title page image (leaf 7): 'General History of Civilization in Europe ... by M. Guizot ... Third American, from the second English edition, with occasional notes, by C. S. Henry, D.D. ... New York: D. Appleton & Company, 200 Broadway. MDCCCXLII.'",
        how_add=f"{IIIF}: title page and pp. 189-192 (leaf = page + 4)",
        note="Page check: p. 189 'Eight crusades are enumerated', First and Second; p. 190 Third and Fourth; p. 191 Fifth (1217-1221), Sixth (Frederick II), Seventh (St Louis); p. 192 Eighth (1270, with Edward), ending '—See Des Michels, Hist. du Moyen Age.' Henry names his source: the Desmichels link is documented, and the French title suggests he worked from the French, not Jones's 1841 translation."),
}

# claim_id -> new locator
LOC = {
    "c08010": "vol. 1, p. 195 (page image)", "c08011": "vol. 1, p. 195 (page image)", "c08012": "vol. 1, p. 195 (page image)",
    "c08013": "vol. 1, p. 195 (page image)", "c08014": "vol. 1, p. 195 (page image)", "c08015": "vol. 1, p. 195 (page image)",
    "c08016": "vol. 1, p. 196 (page image)",
    "c08043": "p. 258, year 1202 (page image)", "c08044": "p. 263, year 1217 (page image)", "c08045": "p. 266, year 1228 (page image)",
    "c08046": "p. 270, year 1248 (page image)", "c08047": "p. 275, year 1270 (page image)", "c08048": "p. 275, year 1270 (page image)",
    "c08052": "p. 17, Crusades column i (page image, b30449364)", "c08053": "p. 17, Crusades column i (page image, b30449364)",
    "c08054": "p. 17, Crusades column i (page image, b30449364)", "c08055": "p. 17, Crusades column i (page image, b30449364)",
    "c08056": "p. 17, Crusades column i (page image, b30449364)",
    "c08057": "p. 16, England column e, 1240 (page image)", "c08058": "p. 16, France column f, 1248 (page image)",
    "c08059": "p. 16, France column f, 1270 (page image)", "c08060": "p. 16, England column e, 1270 (page image)",
    "c08061": "p. 198 (page image)", "c08062": "p. 200 (page image)", "c08063": "p. 201 (page image)", "c08064": "p. 202 (page image)",
    "c08065": "p. 205 (page image)", "c08066": "p. 206 (page image)", "c08067": "p. 206 (page image)",
    "c08068": "p. 208 (page image)", "c08069": "p. 208 (page image)",
    "c08070": "p. 189, note 20 (page image)", "c08071": "p. 189 (page image)", "c08072": "p. 189 (page image)",
    "c08073": "p. 190 (page image)", "c08074": "p. 190 (page image)", "c08075": "p. 191 (page image)", "c08076": "p. 191 (page image)",
    "c08077": "p. 191 (page image)", "c08078": "p. 192 (page image)", "c08079": "p. 192 (page image)",
}

NEW = (TB, "alt", "D", "ordinal", "5", "1218 Many English and French nobles join THE FIFTH CRUSADE", "p. 16, England column e, 1218 (page image)")


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def add_note(row, field, text):
    if TAG not in row.get(field, ""):
        row[field] = (row[field] + " | " if row.get(field) else "") + f"{TAG} {text}"


wcols, works = read(DATA / "works.csv")
for w in works:
    u = WORKS.get(w["work_id"])
    if not u:
        continue
    for k in ("pages", "edition", "title_page_checked", "title_page_note"):
        if k in u:
            w[k] = u[k]
    if IIIF not in w["how_verified"]:
        w["how_verified"] = w["how_verified"] + "; " + u["how_add"]
    if w["work_id"] == TB and "numbering_shorthand" in w and "D 5 (1218)" not in w["numbering_shorthand"]:
        w["numbering_shorthand"] = w["numbering_shorthand"].replace("England column: B 6", "England column: D 5 (1218), B 6")
    add_note(w, "notes", u["note"])
    w["checked_on"] = TODAY
write(DATA / "works.csv", wcols, works)

ccols, claims = read(DATA / "claims.csv")
for c in claims:
    if c["claim_id"] in LOC:
        c["locator"] = LOC[c["claim_id"]]
        c["checked_on"] = TODAY
wid, count, ref, ctype, ordinal, phrase, loc = NEW
if not any((c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"]) == (wid, count, ref, ctype, ordinal) for c in claims):
    ours = [int(c["claim_id"][1:]) for c in claims if FIRST_CLAIM <= int(c["claim_id"][1:]) <= LAST_CLAIM]
    n = max(ours) + 1
    assert n <= LAST_CLAIM
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{n:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
    claims.append(c)
write(DATA / "claims.csv", ccols, claims)

scols, stemma = read(DATA / "stemma.csv")
for s in stemma:
    if s["child_work_id"] == GH and s["parent_work_id"] == DESM and s["basis"] != "documented":
        s["basis"] = "documented"
        s["evidence"] = ("Henry's table (p. 192, page image) ends '—See Des Michels, Hist. du Moyen Age.'; layout (numbered crusades "
                         "alternating with numbered 'intervals') and slots match; wording independent of Jones 1841")
write(DATA / "stemma.csv", scols, stemma)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
LOG = [("archive.org page images (IIIF), container", "D3 page checks: Koch-Crichton, Riddle, Talboys, Desmichels-Jones, Guizot-Henry", "", "5", "5",
        f"{KC}; {RI}; {TB}; {DJ}; {GH} (page check)")]
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    wr = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            wr.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
