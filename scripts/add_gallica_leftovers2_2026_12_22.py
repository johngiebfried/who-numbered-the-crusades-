"""Gallica leftovers, second pass (22 December 2026, expansive tier item 8).
Moréri 1674 (no 'Croisade' article: negative), Sismondi, Histoire des Français t. VI (title page 1823), and two
'huit croisades' hits flagged in the 12 Dec sweep: Leveson, Émile chrétien t. 2 (1764) and Étrennes du Parnasse
(1783). Claims c09901-c09919 (fixed range). Findings: notes/findings/2026-12-22-gallica-leftovers-2.md.
Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-22", "Claude"
FIRST_ID, LAST_ID = 9901, 9919
G = "Gallica IIIF page image viewed in Claude in Chrome, 22 Dec 2026"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


LE = "sc-1764-leveson-emile-chretien-t2"
EP = "sc-1783-etrennes-du-parnasse"
SI = "sc-1823-sismondi-histoire-francais-t6"
COMMON = dict(language="French", tradition="France", census_frame="strand_c_gallica", research_pass="strand_c", verification_level="full_text",
              title_page_checked="no", signature_match="no", enumerates="no", scheme_family="stated_only", how_verified=G)
W = [
    dict(work_id=LE, label="C. de Leveson, Émile chrétien, ou De l'éducation, t. 2 (1764)", author="C. de Leveson",
         work="Émile chrétien, ou De l'éducation", year_label="1764", year_sort="1764", volume="2", pages="p. 331 (view f339)", genre="Other",
         numbering_shorthand="total 8 ('Il y a eu huit croisades'), no list", organized_by="running text (by century)",
         quote="Ces croisades ont abouti à faire périr bien des Chrétiens, & à augmenter l'autorité du Pape. Il y a eu huit croisades.",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k9617830m/f339", title_page_note="Year from the Gallica record (1764)",
         notes="A Catholic answer to Rousseau's Émile, arranged by centuries. Under the eleventh century, after Godfrey: 'Il y a eu huit croisades.' A bare total, Moréri's figure; no slots."),
    dict(work_id=EP, label="Étrennes du Parnasse (1783), historical section, thirteenth century", author="Étrennes du Parnasse (almanac, unsigned)",
         work="Étrennes du Parnasse", year_label="1783", year_sort="1783", pages="p. 129 (view f161)", genre="Other",
         numbering_shorthand="total 8 crusades preached in the 13th century, against infidels and Christians alike", organized_by="running text",
         quote="Il fut publié, pendant le cours du même siecle, huit croisades, non-seulement contre les infideles de l'Asie & de l'Afrique, mais encore contre plusieurs",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k9701269h/f161", title_page_note="Issue year from the Gallica record (1783; the 1782-85 issues also match)",
         notes="An almanac's sketch of the thirteenth century (popes, interdicts, excommunications): eight crusades were 'published' in that century, not only against the infidels of Asia and Africa but also against Christian princes. A count of crusades preached in one century, of every target; not the Holy Land eight. Coded as a total with no referent."),
]
CL = [
    (LE, "total", "8", "Il y a eu huit croisades.", "p. 331 (view f339)", {}),
    (EP, "total", "8", "Il fut publié, pendant le cours du même siecle, huit croisades, non-seulement contre les infideles de l'Asie & de l'Afrique",
     "p. 129 (view f161)", {"notes": "thirteenth-century crusades of every target (Asia, Africa, Christian princes); not the Holy Land count"}),
]
LOG = [
    ("Gallica IIIF (Claude in Chrome)", "Moréri, Grand dictionnaire historique 1674 (bpt6k15108754): page images of the CR articles (views f418-f423, pp. 372-377)", "1674", "0", "6 pages",
     "negative: no CROISADE article (CROESUS is followed by CROISSANT, ordre de chevalerie); the 1674 first edition has no crusade list, so Moréri's eight enters between 1674 and 1689"),
    ("Gallica IIIF (Claude in Chrome)", "Sismondi, Histoire des Français t. VI (bpt6k6140319p), title page", "", "1", "1", f"{SI}: title page reads Paris, Treuttel et Würtz, 1823"),
    ("Gallica site search (Claude in Chrome)", '"huit croisades", refined by Parnasse and by Emile', "", "44; 1", "2", f"{EP}, {LE}"),
]

wcols, works = read(DATA / "works.csv")
for w in works:
    if w["work_id"] == SI and w["title_page_checked"] != "yes":
        w.update(year_label="1823", title_page_checked="yes",
                 title_page_note="Title page (view f10): 'A Paris, chez Treuttel et Würtz ... 1823'. Tome sixième.", checked_on=TODAY)
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(COMMON)
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}
ccols, claims = read(DATA / "claims.csv")
existing = {(c["work_id"], c["claim_type"], c["ordinal"]) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_ID
for wid, ctype, val, phrase, loc, extra in CL:
    if (wid, ctype, val) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    assert nxt <= LAST_ID, "claim id range exhausted"
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id="", claim_type=ctype, ordinal=val, phrase=phrase,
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
