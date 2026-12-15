"""Strand J, Austria 1918-2001 (14 Dec 2026): Austrian national histories, a school workbook and lexica after 1918.

Sources: archive.org (global full-text search 1918-2001 for crusade ordinals and Austrian terms, then item searches of the
items with Austrian imprints; hit snippets: verification_level=snippet) and the Österreich-Lexikon text on austria-forum.org
(AEIOU), read by WebFetch. GEI-Digital's Austria collection ends in 1918. ÖNB ANNO newspapers list ~40 hits for crusade
ordinals 1918-1955 but the pages sit behind a Cloudflare check (not ticked; logged only).
Run after add_strand_j_austria_2026_12_14.py. Rerunnable. Then make_datapackage.py, derive_from_claims.py, validate.py. MIT License.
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
    W("sj-1947-gsteu-geschichte-oesterreichs", "at", label="Hermann Gsteu, Geschichte Österreichs (Innsbruck: Tyrolia, 1947)", author="Hermann Gsteu",
      work="Geschichte Österreichs", year_label="1947", year_sort="1947", place_publisher="Innsbruck: Tyrolia", genre="History", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="E1 1, E2 2; D unnumbered (Damiette)", highest_ordinal="2", organized_by="narrative", url=IA("bwb_P9-EDN-570"),
      scheme_family="", signature_match="no",
      notes="Item snippets: 'Schon beim ersten Kreuzzug zur Zeit Leopolds III.'; 'Beim zweiten Kreuzzug zählte man Heinrich Jasomirgott'; '[the crusaders] wurden endlich schlüssig ... die Stadt Damiette zu erobern' (Leopold VI section, unnumbered). No hit for fünfte/sechste/siebente."),
    W("sj-1959-hantsch-geschichte-oesterreichs", "at", label="Hugo Hantsch, Die Geschichte Österreichs, vol. 1 (Graz: Styria, 1959 printing)", author="Hugo Hantsch",
      work="Die Geschichte Österreichs", year_label="1959", year_sort="1959", volume="1", place_publisher="Graz: Styria", genre="History", census_frame="j_ref",
      enumerates="no", numbering_shorthand="no ordinals; D unnumbered (Leopold VI 'vor Damiette')", highest_ordinal="", organized_by="narrative",
      url=IA("diegeschichteost0000hant"), scheme_family="none", signature_match="no",
      notes="Item snippets: 'Auf dem Kreuzzug von 1147'; Leopold VI fought 'vor Damiette in Ägypten'. No ordinal hits (fünfte, sechste, siebente, 5.). The standard national history names crusades by year and place."),
    W("sj-1984-bruce-lexikon-der-schlachten", "at", label="George Bruce, Lexikon der Schlachten (Graz: Styria, 1984; German translation)", author="George Bruce",
      work="Lexikon der Schlachten", year_label="1984", year_sort="1984", place_publisher="Graz, Vienna, Cologne: Styria", genre="Reference", census_frame="j_ref",
      enumerates="yes", numbering_shorthand="C 4, D 5 (1219-21, Damiette), F unnumbered ('im Anschluß an den fünften Kreuzzug'), L1 6 (1248-54), L2 7 (1270-75, Tunis)", highest_ordinal="7",
      organized_by="dictionary entries with crusade index", url=IA("lexikonderschlac0000bruc"), scheme_family="other", signature_match="no", differing_slots="sixth;seventh;eighth",
      notes="Item snippets: 'Vierter Kreuzzug'; 'Fünfter Kreuzzug (1219-1221): Damiette (5. 11. 1219 bis 8. 9. 1221) Sechster Kreuzzug (1248-1254)'; 'Beim Kreuzzug Kaiser Friedrichs II. (1228/29), im Anschluß an den fünften Kreuzzug, konnte Jerusalem vertraglich wiedergewonnen' ; 'Siebenter Kreuzzug (1270-1275): Tunis II (1270)'. A seven with Damietta fifth and Frederick unnumbered: the count of the English original (Bruce, Harbottle's Dictionary of Battles), not an Austrian one. Translation published in Graz; kept as an Austrian row and marked."),
    W("sj-1995-zoellner-werden-oesterreichs", "at", label="Erich Zöllner, Das Werden Österreichs: ein Arbeitsbuch für österreichische Geschichte (Vienna: Tosa, 1995)", author="Erich Zöllner",
      work="Das Werden Österreichs: ein Arbeitsbuch für österreichische Geschichte", year_label="1995", year_sort="1995", place_publisher="Vienna: Tosa", genre="School",
      census_frame="j_school", enumerates="partial", numbering_shorthand="E2 2 (1147-49), E3 3 (1189-91); D unnumbered (Leopold VI 'vor Damiette', 1217)", highest_ordinal="3",
      organized_by="tables and narrative", url=IA("daswerdenosterre0000zoll"), scheme_family="", signature_match="no",
      notes="Item snippets: table '2. Kreuzzug 1147-1149'; 'Teilnahme am zweiten Kreuzzug (1147-1149)'; '1191 war Leopold V. vom dritten Kreuzzug heimgekehrt'; table '3. Kreuzzug 1189-1191'; Leopold VI went 'nach Ägypten, wo er sich dem Kreuzheer vor Damiette anschloß (1217)'. Zöllner was the leading Austrian national historian; the Arbeitsbuch numbers only the crusades with Babenberger participation up to the Third."),
    W("sj-1996-csendes-so-wurde-oesterreich", "at", label="Peter Csendes, So wurde Österreich (Vienna: Brandstätter, 1996)", author="Peter Csendes",
      work="So wurde Österreich", year_label="1996", year_sort="1996", place_publisher="Vienna: Christian Brandstätter", genre="Popular history", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="E1 1, E2 2, E3 3, C 4 (timeline)", highest_ordinal="4", organized_by="timeline", url=IA("sowurdeosterreic0000csen"),
      scheme_family="", signature_match="no",
      notes="Item snippets (timeline): '1096-1099 Erster Kreuzzug'; '1147-1149 Zweiter Kreuzzug (unter Beteiligung des Babenbergers Heinrich'; '1189-1192 Dritter Kreuzzug'; '1202-1204 Vierter Kreuzzug. Plünderung [Konstantinopels]'; 'Leopold V. nimmt am 3. Kreu[zzug teil]'. Leopold VI's entry ('1198-1230 Leopold VI.') has no crusade hit. Numbers stop at the Fourth."),
    W("sj-2004-oesterreich-lexikon", "at", label="Österreich-Lexikon, ed. Ernst Bruckmüller (Vienna: Verlagsgemeinschaft Österreich-Lexikon, 2004, 3 vols), art. Kreuzzüge (online as AEIOU, austria-forum.org)",
      author="Ernst Bruckmüller (ed.)", work="Österreich-Lexikon", year_label="2004 (text possibly from the 1995 edition; not checked)", year_sort="2004",
      place_publisher="Vienna: Verlagsgemeinschaft Österreich-Lexikon", headword="Kreuzzüge", genre="Reference", census_frame="j_ref", enumerates="partial",
      numbering_shorthand="E1 1, E2 2 (1147/48), E3 3, H6 6 ('Vorhut des 6. Kreuzzugs', 1198); D unnumbered (1217-19)", highest_ordinal="6", organized_by="dictionary entry",
      url="https://austria-forum.org/af/AEIOU/Kreuzz%C3%BCge", scheme_family="other", signature_match="no",
      how_verified="austria-forum.org AEIOU page read by WebFetch (14 Dec 2026; fetch model quoted short phrases); page names the 2004 Österreich-Lexikon as its source",
      title_page_note="Edition from the page's source line only",
      notes="Article quotes: 'ab dem 1. Kreuzzug 1096'; 'am 2. Kreuzzug 1147/48 die Babenberger Heinrich II. und Otto von Freising'; 'Am 3. Kreuzzug hatte Herzog Leopold V. 1191 in Akkon den bekannten Konflikt'; 'Herzog Friedrich I. starb 1198 bei der Vorhut des 6. Kreuzzugs'; Leopold VI 'beteiligte sich 1217-19 an einem Kreuzzug nach Ägypten, bei dem die Festung Damiette erobert wurde'. Henry VI's crusade (1197-98) as the sixth is unexplained (no 4th or 5th in the article); possibly an error. Just outside the 2001 window; the 1995 first edition (2 vols) not checked."),
]

X = {}
CL = [
    ("sj-1947-gsteu-geschichte-oesterreichs", "main", "E1", "ordinal", "1", "Schon beim ersten Kreuzzug zur Zeit Leopolds III.", "item search snippet", X),
    ("sj-1947-gsteu-geschichte-oesterreichs", "main", "E2", "ordinal", "2", "Beim zweiten Kreuzzug zählte man Heinrich Jasomirgott", "item search snippet", X),
    ("sj-1947-gsteu-geschichte-oesterreichs", "main", "D", "unnumbered", "", "die Stadt Damiette zu erobern", "item search snippet", X),
    ("sj-1959-hantsch-geschichte-oesterreichs", "main", "D", "unnumbered", "", "vor Damiette in Ägypten", "item search snippet", X),
    ("sj-1984-bruce-lexikon-der-schlachten", "main", "C", "ordinal", "4", "Vierter Kreuzzug", "item search snippet", X),
    ("sj-1984-bruce-lexikon-der-schlachten", "main", "D", "ordinal", "5", "Fünfter Kreuzzug (1219-1221): Damiette", "crusade index, item search snippet", X),
    ("sj-1984-bruce-lexikon-der-schlachten", "main", "F", "unnumbered", "", "Beim Kreuzzug Kaiser Friedrichs II. (1228/29), im Anschluß an den fünften Kreuzzug", "item search snippet", X),
    ("sj-1984-bruce-lexikon-der-schlachten", "main", "L1", "ordinal", "6", "Sechster Kreuzzug (1248-1254)", "crusade index, item search snippet", X),
    ("sj-1984-bruce-lexikon-der-schlachten", "main", "L2", "ordinal", "7", "Siebenter Kreuzzug (1270-1275): Tunis II (1270)", "crusade index, item search snippet", X),
    ("sj-1995-zoellner-werden-oesterreichs", "main", "E2", "ordinal", "2", "2. Kreuzzug 1147-1149", "table, item search snippet", X),
    ("sj-1995-zoellner-werden-oesterreichs", "main", "E3", "ordinal", "3", "3. Kreuzzug 1189-1191", "table, item search snippet", X),
    ("sj-1995-zoellner-werden-oesterreichs", "main", "D", "unnumbered", "", "wo er sich dem Kreuzheer vor Damiette anschloß (1217)", "item search snippet", X),
    ("sj-1996-csendes-so-wurde-oesterreich", "main", "E1", "ordinal", "1", "1096-1099 Erster Kreuzzug", "timeline, item search snippet", X),
    ("sj-1996-csendes-so-wurde-oesterreich", "main", "E2", "ordinal", "2", "1147-1149 Zweiter Kreuzzug", "timeline, item search snippet", X),
    ("sj-1996-csendes-so-wurde-oesterreich", "main", "E3", "ordinal", "3", "1189-1192 Dritter Kreuzzug", "timeline, item search snippet", X),
    ("sj-1996-csendes-so-wurde-oesterreich", "main", "C", "ordinal", "4", "1202-1204 Vierter Kreuzzug", "timeline, item search snippet", X),
    ("sj-2004-oesterreich-lexikon", "main", "E1", "ordinal", "1", "ab dem 1. Kreuzzug 1096", "art. Kreuzzüge", X),
    ("sj-2004-oesterreich-lexikon", "main", "E2", "ordinal", "2", "am 2. Kreuzzug 1147/48", "art. Kreuzzüge", X),
    ("sj-2004-oesterreich-lexikon", "main", "E3", "ordinal", "3", "Am 3. Kreuzzug hatte Herzog Leopold V. 1191 in Akkon", "art. Kreuzzüge", X),
    ("sj-2004-oesterreich-lexikon", "main", "H6", "ordinal", "6", "Herzog Friedrich I. starb 1198 bei der Vorhut des 6. Kreuzzugs", "art. Kreuzzüge", X),
    ("sj-2004-oesterreich-lexikon", "main", "D", "unnumbered", "", "beteiligte sich 1217-19 an einem Kreuzzug nach Ägypten", "art. Kreuzzüge", X),
]

REASONS = []
STEMMA = []
REFERENTS = []
RLINKS = []

FRAME = [
    ("JR05", "j_ref", "Austria 1918-2001: national histories, lexica, school workbooks",
     "Gsteu 1947, Hantsch 1959, Bruce (Styria) 1984, Zöllner 1995, Csendes 1996, Österreich-Lexikon 2004; searched without ordinals: Kirchengeschichte in Schwerpunkten (Styria 1982), Stadtchronik Wien 1986, Der Fenstergucker (Ueberreuter 1974), Privilegium minus (Böhlau 1973), Der Wiener Stephansdom 1978",
     "1918-2001", "German", "reference", "archive.org; austria-forum.org",
     "sj-1947-gsteu-geschichte-oesterreichs;sj-1959-hantsch-geschichte-oesterreichs;sj-1984-bruce-lexikon-der-schlachten;sj-1995-zoellner-werden-oesterreichs;sj-1996-csendes-so-wurde-oesterreich;sj-2004-oesterreich-lexikon",
     "partial", "No Austrian Gymnasium textbook 1918-2001 found in full text (archive.org, GEI-Digital). ÖNB ANNO newspapers 1918-1955 list ~40 ordinal hits; pages behind a Cloudflare check, not read", "1", "sample"),
]
WA = [
    ("sj-1947-gsteu-geschichte-oesterreichs", "JR05", "high_narrative", "general", "catholic", "Tyrolia", "", "Snippet"),
    ("sj-1959-hantsch-geschichte-oesterreichs", "JR05", "high_narrative", "general", "catholic", "Styria", "", "Snippet"),
    ("sj-1984-bruce-lexikon-der-schlachten", "JR05", "reference", "general", "none_stated", "Styria", "", "Snippet; translation"),
    ("sj-1995-zoellner-werden-oesterreichs", "JR05", "school", "school", "none_stated", "Tosa", "", "Snippet; Arbeitsbuch"),
    ("sj-1996-csendes-so-wurde-oesterreich", "JR05", "popular", "general", "none_stated", "Brandstätter", "", "Snippet"),
    ("sj-2004-oesterreich-lexikon", "JR05", "reference", "general", "none_stated", "Verlagsgemeinschaft Österreich-Lexikon", "Österreich-Lexikon", "Online text"),
]

AC = "archive.org full-text search (fts), browser console (signed in)"
LOG = [
    (AC, '"Kreuzzug" "Leopold VI" / Babenberger / "sieben Kreuzzüge" / "acht Kreuzzüge" / "fünfte(n) Kreuzzug" / "5. Kreuzzug" / "sechste Kreuzzug" / "siebente|siebte Kreuzzug" / Damiette Leopold', "year 1918-2001", "420", "32",
     "sj-1947-gsteu-geschichte-oesterreichs; sj-1959-hantsch-geschichte-oesterreichs; sj-1984-bruce-lexikon-der-schlachten; sj-1995-zoellner-werden-oesterreichs; sj-1996-csendes-so-wurde-oesterreich (32 items with Austrian imprints examined)"),
    ("ÖNB ANNO full-text search (REST), built-in browser", '"fünfte(n) Kreuzzug(e)" / "sechste(n)" / "siebente(n)" / "achte(n)" / "neunte" / "sieben|acht Kreuzzüge(n)"', "1918-1955 hits", "41", "0",
     "none (page text behind Cloudflare Turnstile; hits listed in the findings note for a later read)"),
    ("austria-forum.org (AEIOU Österreich-Lexikon), WebFetch", "Kreuzzüge", "", "1", "1", "sj-2004-oesterreich-lexikon"),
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
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

rc_, refs = read(DATA / "referents.csv")
rh = {r["referent_id"] for r in refs}
for r in REFERENTS:
    if r[0] not in rh:
        refs.append(dict(zip(rc_, r)))
write(DATA / "referents.csv", rc_, refs)
lc_, links = read(DATA / "referent_links.csv")
lh = {(r["referent_id"], r["relation"], r["other_id"]) for r in links}
for r in RLINKS:
    if r[:3] not in lh:
        links.append(dict(zip(lc_, r)))
write(DATA / "referent_links.csv", lc_, links)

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
rn = 341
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
