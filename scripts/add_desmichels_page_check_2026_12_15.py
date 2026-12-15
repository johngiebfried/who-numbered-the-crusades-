"""Author-only page checks (gap item 1), 15 December 2026.
Findings: notes/findings/2026-12-15-desmichels-page-check.md.

1. Desmichels, Tableau chronologique (1823): pp. 61-66 read on page images (Google Books ZcweZNLzfukC, Complutense copy) in
   Claude in Chrome. The row's slots are confirmed. Fixes: page range 62-66 (the First Crusade heading is on p. 62), claim locators
   moved from the text-view leaf ids to printed pages, OCR 'Cuat ième' corrected, an E1 claim added, verification upgraded.
2. BnF G-31078 (Brunot-Labbe, Questions, 1822): not digitized (Gallica, Google Books metadata-only). No row change.
3. Mamerot, Passages d'oultremer, BnF fr. 5594 (c. 1474-75): rubric table (ff. 1r-4v) read on Gallica page images. New row:
   one ordinal, 'La tierce grant croisee qui fut faicte par Conrad empereur' (ch. xliii). The 1518 print row is unchanged.

Built on the branch of PR #20 (french-numeral-sweep-1800-1822), which also edits the Desmichels row.
Rerunnable: rows already present are skipped; notes carry the [2026-12-15 P] tag. Then run derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 P]"
DM = "sb-1823-desmichels-tableau-chronologique"
MA = "sf-1474-mamerot-passages-fr5594"
GB = "Google Books page images (ZcweZNLzfukC) viewed in Claude in Chrome, 15 Dec 2026"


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


MAMEROT = dict(
    work_id=MA, label="Sébastien Mamerot, Les passages d'oultremer, BnF fr. 5594 (c. 1474-75), table of rubrics",
    author="Sébastien Mamerot", work="Les passages faiz oultremer par les François", edition="manuscript, BnF fr. 5594 (illuminated by Jean Colombe)",
    year_label="c. 1474-75", year_sort="1474", place_publisher="Bourges (manuscript)", pages="table of rubrics, ff. 1r-4v (Gallica views f11-f16)",
    language="French", tradition="France", genre="History", census_frame="f_sources", enumerates="partial",
    numbering_shorthand="E2 3 'tierce grant croisee' (Conrad); 'premier passage ... apres la conqueste' (ch. xxxvi); later passages unnumbered",
    highest_ordinal="3", organized_by="chapter rubrics", scheme_family="other", signature_match="no",
    quote="La tierce grant croisee qui fut faicte par Conrad empereur (ch. xliii); Le premier passage fait par les françois apres la conqueste de Jhrlm (ch. xxxvi)",
    how_verified="Gallica IIIF page images (btv1b72000271) viewed in Claude in Chrome, 15 Dec 2026; rubric table only, body not read",
    url="https://gallica.bnf.fr/ark:/12148/btv1b72000271", verification_level="contents", title_page_checked="no",
    title_page_note="Manuscript; no title page. Gallica record: Bourges, 1474-75",
    research_pass="strand_f",
    notes="A medieval ordinal on a crusade: Conrad III's expedition (1147) is the 'tierce grant croisee', which implies a count with 1096 first and probably the passage after the conquest (1101) second; that second is not named as such in the table. Everything after is unnumbered: Philip II and Richard 'croisez' (lxiiii), the emperor Henry's 'autre voyage' (lxvii), Frederick II's 'passaige' (lxx), Theobald's 'autre croisee' (lxxi), Louis IX 'la premiere fois' (lxxiii) and 'la seconde fois' (lxxviii), person-relative. So no full count, but Strand F's 'no medieval ordinal' result needs this exception. The 1518 print (sf-1518-mamerot-passages) has a shorter table with no ordinals. Body chapters xxxvi and xliii not read; fr. 4769 (btv1b9059240p) and fr. 2626 (btv1b9058866p) tables not checked.",
)

# (work, count, referent, type, ordinal, phrase, locator, extra)
CL = [
    (DM, "main", "E1", "ordinal", "1", "Première croisade. [1096-1100]", "p. 62 (page image)", {}),
    (MA, "main", "E2", "ordinal", "3", "La tierce grant croisee qui fut faicte par Conrad empereur", "table of rubrics, ch. xliii (Gallica f13, page image)", {}),
    (MA, "main", "F", "unnumbered", "", "Du passaige fait oultremer par le desloyal empereur Frederic estant excommunié", "table of rubrics, ch. lxx (page image)", {}),
    (MA, "main", "B", "unnumbered", "", "Autre croisee faicte en France dont Thiebault conte de Champaigne et Roy de Navarre fut chief", "table of rubrics, ch. lxxi (page image)", {}),
    (MA, "main", "L1", "unnumbered", "", "[Louis IX] la premiere fois", "table of rubrics, ch. lxxiii (page image)", {"notes": "person-relative ('the first time'), not a crusade ordinal"}),
    (MA, "main", "L2", "unnumbered", "", "[Louis IX] la seconde fois", "table of rubrics, ch. lxxviii (page image)", {"notes": "person-relative ('the second time'), not a crusade ordinal"}),
]

# Desmichels claim fixes: claim_id -> (locator, phrase or None)
FIX = {
    "c01175": ("p. 63 (page image)", None),
    "c01176": ("p. 64 (page image)", None),
    "c00187": ("p. 64, ch. XXIII (page image)", "Quatrième croisade. [1202-1204]. — Chefs: Baudouin IX, de Flandre; Boniface II, de Montferrat"),
    "c00188": ("p. 65 (page image)", None),
    "c00189": ("p. 65 (page image)", None),
    "c00190": ("p. 66 (page image)", None),
    "c00191": ("p. 66 (page image)", None),
    "c01177": ("p. 64 (page image)", None),
    "c01178": ("pp. 65-66 (page image), paragraph 1230-1245", None),
    "c01179": ("p. 66 (page image)", None),
}

LOG = [
    ("Google Books (Claude in Chrome, page viewer)", "Desmichels 1823 ZcweZNLzfukC pp. 61-66 and title page", "", "1", "1", "sb-1823-desmichels-tableau-chronologique (page check)"),
    ("Gallica (Claude in Chrome, site search)", '"Questions sur l\'histoire ancienne" Brunot-Labbe', "", "1", "1", "none (Bibliographie de la France only; G-31078 not digitized)"),
    ("Google Books (Claude in Chrome)", "Brunot-Labbe Questions 1822/1823", "", "3", "3", "none (gKCqngEACAAJ, PK7RQwAACAAJ, ZFUHPwAACAAJ: metadata only)"),
    ("Gallica (Claude in Chrome, IIIF)", "BnF fr. 5594 btv1b72000271 views f11-f16 (table of rubrics)", "", "1", "1", MA),
    ("Gallica (Claude in Chrome, site search)", '"VIIIe croisade" / "8e croisade" / "8me croisade", sorted by date', "1800-1900", "4 / 34 / 1 (19th c.)", "all", "none (earliest 1848 / 1848-51 / 1872)"),
    ("archive.org full text (fts)", '"huitième croisade" (1800-1822 rerun)', "1800-1822", "8", "all", "none (Anquetil 1817/18, Giroud 1820, Michaud 1822, Journal des savants 1816 known; Muséum de la jeunesse 1809 p. 418 'Saint-Louis, ou la huitième croisade' snippet, not coded)"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
if MA not in {w["work_id"] for w in works}:
    row = {c: "" for c in wcols}
    row.update(MAMEROT)
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == DM:
        w["pages"] = "62-66"
        w["how_verified"] = GB + "; title page, half-title verso and pp. 61-66; earlier: Google Books text layer"
        w["checked_on"] = TODAY
        add_note(w, "notes", "Page check: pp. 61-66 read on page images. Ch. XXII 'De l'Orient et des croisades' starts p. 61; Première p. 62, Seconde p. 63, Troisième and (ch. XXIII) Quatrième p. 64, Cinquième and Sixième p. 65, Septième and 'Huitième et dernière' p. 66; Edward 1270-91 unnumbered after it. Slots as coded. This copy has interleaved blank leaves and a manuscript '3e Croisade' at the head of p. 65.")
    if w["work_id"] == "sf-1518-mamerot-passages":
        add_note(w, "notes", f"The manuscript BnF fr. 5594 has a fuller rubric table with one ordinal ('La tierce grant croisee ... Conrad'): see {MA}.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
for c in claims:
    if c["claim_id"] in FIX:
        loc, ph = FIX[c["claim_id"]]
        c["locator"] = loc
        if ph:
            c["phrase"] = ph
            c["notes"] = ""
        c["checked_on"] = TODAY
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, count, ref, ctype, ordinal) in existing:
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    nxt += 1
write(DATA / "claims.csv", ccols, claims)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
