"""Strand J, Austria pass (14 Dec 2026): Austrian school books and encyclopedias, for comparison with the German and French counts.

Sources: GEI-Digital (Georg Eckert Institute textbook library, collection Österreich), whole-book OCR text read through the viewer's
plaintext API in the built-in browser (verification_level=full_text; page images not viewed); archive.org (Österreichische
National-Encyklopädie). The browser went offline before the rest of the 65 GEI-Digital Austrian hits were read.
Run after add_strand_j_session2b_2026_12_14.py. Rerunnable. Then make_datapackage.py, derive_from_claims.py, validate.py.
Also retags sh-1903-weiss-weltgeschichte-5 (Graz: Styria) from Germany to Austria. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-14", "Claude", "[2026-12-14 JAT]"
IA = lambda i: f"https://archive.org/details/{i}"
GEI = lambda p: f"https://gei-digital.gei.de/viewer/image/{p}/1/"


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


ITEM = ("archive.org full-text search restricted to this item (lending copy; browser signed in to archive.org, 14 Dec 2026): "
        "hit snippets only, book not opened; imprint and date from archive.org metadata")
FTS = "archive.org full-text search hit snippet (14 Dec 2026), with a second search restricted to the item; book not opened; imprint and date from archive.org metadata"
TPN = "Imprint and date from archive.org metadata only"
LANG = {"at": ("German", "Austria"), "de": ("German", "Germany"), "fr": ("French", "France"), "en": ("English", "Britain"), "us": ("English", "US")}
S = "snippet"
FF7 = dict(scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth")
MOD = dict(scheme_family="modern_eight", signature_match="modern")


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN,
                verification_level=S, how_verified=ITEM)
    base.update(k)
    return base


GT = ("GEI-Digital whole-book OCR text (viewer plaintext API) read in the built-in browser, 14 Dec 2026; page images not viewed; "
      "imprint and date from the GEI-Digital record")
GTP = "Imprint and date from the GEI-Digital record only"


def A(wid, **k):
    return W(wid, "at", verification_level="full_text", how_verified=GT, title_page_note=GTP, **k)


WORKS = [
    W("sj-1835-oesterreichische-national-encyklopaedie", "at", label="Oesterreichische National-Encyklopädie, 6 vols. (Vienna, 1835-38), art. Leopold VI",
      author="Franz Gräffer, Johann Jakob Czikann (eds.)", work="Oesterreichische National-Encyklopädie", year_label="1835-38", year_sort="1835",
      place_publisher="Vienna", genre="Reference", census_frame="j_ref", enumerates="no", numbering_shorthand="D unnumbered (Leopold VI, 1217)",
      highest_ordinal="", organized_by="dictionary entry", url=IA("10010741bsb"), scheme_family="none", signature_match="no",
      notes="Item searches of all six volumes (10010741bsb-10010746bsb) for Kreuzzug with ordinals: none. Leopold VI 'unternahm 1217 einen Kreuzzug nach Palästina', unnumbered. The Vormärz Austrian national encyclopedia does not number crusades."),
    A("sj-1871-gindely-lehrbuch-2", label="Anton Gindely, Lehrbuch der allgemeinen Geschichte für die oberen Classen der Mittelschulen, vol. 2: Mittelalter (Prague: Tempsky, 1871)",
      author="Anton Gindely", work="Lehrbuch der allgemeinen Geschichte, Bd. 2", year_label="1871", year_sort="1871", volume="2", place_publisher="Prague: F. Tempsky",
      genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="F 5 (1228-29), L1 6 (1248), L2 7 (1270, Tunis)", highest_ordinal="7",
      organized_by="numbered section headings and Zeittafel", url=GEI("PPN1736154141"), **FF7,
      notes="OCR text: headings '[Der fünfte Kreuzzug 1228—1229.]', '[Der sechste Kreuzzug 1248.]', '[Der siebente Kreuzzug 1270.]'; Zeittafel '1228-9 Der fünfte Kreuzzug, unternommen von Friedrich II.' and '1270 Der siebente Kreuzzug; Ludwig IX stirbt vor Tunis'. Gindely was the standard author for Austrian Gymnasium history (Tempsky, approved for use in schools); the Frederick-fifth seven, as in Germany."),
    A("sj-1879-hannak-lehrbuch-mittelalter", label="Emanuel Hannak, Lehrbuch der Geschichte des Mittelalters für die oberen Classen der Mittelschulen (Vienna: Hölder, 1879)",
      author="Emanuel Hannak", work="Lehrbuch der Geschichte des Mittelalters", year_label="1879", year_sort="1879", place_publisher="Vienna: Alfred Hölder",
      genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="C 4 (1202-04), F 5 (1228-29)", highest_ordinal="5",
      organized_by="numbered sections", url=GEI("PPN173855340X"), **FF7,
      notes="OCR text: 'IV. Der vierte Kreuzzug (1202—1204)'; 'V. Der fünfte Kreuzzug (1228—1229)'. Hannak's books were the other main Austrian Gymnasium series (Hölder, Vienna). Later sections not read before the browser went offline; Hannak 1885 (PPN1736264206) not read."),
    A("sj-1912-rebhann-geschichte-mittelalter", label="Rebhann, Geschichte des Mittelalters (Vienna, 1912)", author="[Rebhann; first name to check]",
      work="Geschichte des Mittelalters", year_label="1912", year_sort="1912", place_publisher="Vienna", genre="School", census_frame="j_school",
      enumerates="partial", numbering_shorthand="total 'meist sieben'; a 'fünfte Kreuzzug' heading near Leopold VI 1215 (referent not settled)", highest_ordinal="5",
      organized_by="narrative with headings", url=GEI("PPN1736622560"), scheme_family="stated_only", signature_match="no",
      notes="OCR text: 'Von der Kreuzzüge hebt man meist sieben wegen ihrer größeren Bedeutung hervor'; a heading 'Der fünfte Kreuzzug' close to '1215 Herzog Leopold der Glorreiche'; a section 'König Ludwig IX. von Frankreich und die letzten Kreuzzüge'. If the fifth is the Damietta crusade, this is an Austrian seven that numbers Leopold's crusade (the Austrian duke's own); not settled, so no ordinal is coded. To check on the page."),
]

X = {}
CL = [
    ("sj-1835-oesterreichische-national-encyklopaedie", "main", "D", "unnumbered", "", "unternahm 1217 einen Kreuzzug nach Palästina", "art. Leopold VI, item search snippet", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug 1228—1229", "section heading, OCR text", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "L1", "ordinal", "6", "Der sechste Kreuzzug 1248", "section heading, OCR text", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "L2", "ordinal", "7", "1270 Der siebente Kreuzzug; Ludwig IX stirbt vor Tunis", "heading and Zeittafel, OCR text", X),
    ("sj-1879-hannak-lehrbuch-mittelalter", "main", "C", "ordinal", "4", "IV. Der vierte Kreuzzug (1202—1204)", "section heading, OCR text", X),
    ("sj-1879-hannak-lehrbuch-mittelalter", "main", "F", "ordinal", "5", "V. Der fünfte Kreuzzug (1228—1229)", "section heading, OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "reported", "", "total", "7", "hebt man meist sieben wegen ihrer größeren Bedeutung hervor", "OCR text", X),
]

REASONS = [
    ("sj-1912-rebhann-geschichte-mittelalter", "statement_of_custom", "total", "", "hebt man meist sieben wegen ihrer größeren Bedeutung hervor", "full_text",
     "Seven picked out 'because of their greater importance': the count is a selection, not a census."),
]

STEMMA = []

FRAME = [
    ("JS04", "j_school", "Austrian school books, 1817-1918 (GEI-Digital, collection Österreich)",
     "65 records with 'Kreuzzug' in the Austria collection; read: Gindely 1871, Hannak 1879, Rebhann 1912. Not read (browser offline): Gindely 1867, Hannak 1885, Mayer 1902, Zeehe 1906/1915, Weyrich 1910/1914, Woynar 1913, Villgrattner 1914, Raithel 1914/1915, Rusch 1916, Slanar 1918, Vormärz k.k. Gymnasien class books 1825-45, Bürgerschule and Volksschule readers",
     "1817-1918", "German", "school", "GEI-Digital (built-in browser)",
     "sj-1871-gindely-lehrbuch-2;sj-1879-hannak-lehrbuch-mittelalter;sj-1912-rebhann-geschichte-mittelalter",
     "partial", "Search counts in the collection: 'fünfte Kreuzzug' variants 14, 'siebente' 9, 'Kreuzzüge' with sieben/acht 23. Post-1945 Austrian school books not found on archive.org or GEI-Digital", "1", "sample"),
    ("JR04", "j_ref", "Austrian encyclopedias and national histories",
     "Oesterreichische National-Encyklopädie 1835-38; Mayer, Geschichte Österreichs 1900; Hantsch, Geschichte Österreichs 1959 (both unnumbered beyond 2-3; no rows); Weiß, Weltgeschichte (Graz, retagged)",
     "1835-1959", "German", "reference", "archive.org",
     "sj-1835-oesterreichische-national-encyklopaedie;sh-1903-weiss-weltgeschichte-5", "partial", "No post-1945 Austrian lexicon found in full text", "1", "sample"),
]
WA = [
    ("sj-1835-oesterreichische-national-encyklopaedie", "JR04", "reference", "general", "none_stated", "", "", "Snippet"),
    ("sj-1871-gindely-lehrbuch-2", "JS04", "school", "school", "none_stated", "Tempsky", "", "Full OCR text"),
    ("sj-1879-hannak-lehrbuch-mittelalter", "JS04", "school", "school", "none_stated", "Hölder", "", "Full OCR text"),
    ("sj-1912-rebhann-geschichte-mittelalter", "JS04", "school", "school", "none_stated", "", "", "Full OCR text"),
]

GC = "GEI-Digital full-text search, collection Österreich (built-in browser)"
LOG = [
    (GC, "Kreuzzug", "collection DC:oesterreich", "65", "3", "sj-1871-gindely-lehrbuch-2; sj-1879-hannak-lehrbuch-mittelalter; sj-1912-rebhann-geschichte-mittelalter"),
    ("archive.org full-text search restricted to one item (browser)", "Kreuzzug", "Oesterreichische National-Encyklopädie 6 vols.", "6", "6", "sj-1835-oesterreichische-national-encyklopaedie"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] in have:
        continue
    row = {c: "" for c in wcols}
    row.update({k: v for k, v in w.items() if k in wcols})
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == "sh-1903-weiss-weltgeschichte-5":
        add_note(w, "notes", "Retagged tradition Germany -> Austria: Weiß taught in Graz and Styria (Graz) published the work; it belongs with the Austrian comparison (Strand J, Austria pass). Coding unchanged.")
        w["tradition"] = "Austria"
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 4001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal)
    if k in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add(k)
write(DATA / "claims.csv", ccols, claims)

rc, reasons = read(DATA / "reasons" / "reasons.csv")
rhave = {(r["entry_id"], r["kind"], r["target"]) for r in reasons}
ids = {r["reason_id"] for r in reasons}
LC = {"German": "de", "French": "fr", "Italian": "it", "English": "en", "Spanish": "es", "Dutch": "nl"}
rn = 338
for wid, kind, target, exps, phrase, ver, note in REASONS:
    if (wid, kind, target) in rhave:
        continue
    while f"r{rn}" in ids:
        rn += 1
    w = WV[wid]
    reasons.append(dict(reason_id=f"r{rn}", year=w["year_sort"], work=w["work"], author=w["author"], language=LC.get(w["language"], ""), entry_id=wid, kind=kind, target=target,
                        expeditions_affected=exps, phrase=phrase, verification=ver, source="Strand J", notes=note))
    ids.add(f"r{rn}")
write(DATA / "reasons" / "reasons.csv", rc, reasons)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SJ = DATA / "strand_j"
fc, fr = read(SJ / "frame.csv")
fh = {r["frame_id"] for r in fr}
fr += [dict(zip(fc, r)) for r in FRAME if r[0] not in fh]
write(SJ / "frame.csv", fc, fr)
ac, ar = read(SJ / "work_attrs.csv")
ah = {r["work_id"] for r in ar}
ar += [dict(zip(ac, r)) for r in WA if r[0] not in ah]
write(SJ / "work_attrs.csv", ac, ar)

lcols, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
