"""Before Koch 1771 (15 December 2026, late): search for C 4 / D 5 / F 6 before Koch's first edition, and learned
journals of 1808. Findings: notes/findings/2026-12-15-pre-koch-sweep.md. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-15", "Claude"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


ME = "sc-1808-magasin-encyclopedique-pagny"
W = [
    dict(work_id=ME, label="Magasin encyclopédique (1808), antiquarian article on the lords of Pagny, p. 103",
         author="Anonymous contributor (journal ed. A.-L. Millin)", work="Magasin encyclopédique, ou Journal des sciences, des lettres et des arts",
         year_label="1808", year_sort="1808", place_publisher="Paris", pages="103",
         language="French", tradition="France", genre="Scholarship", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="L2 6 'qui fut la dernière'", highest_ordinal="6", organized_by="running text", scheme_family="other", signature_match="no",
         quote="Le voyage de la Terre-Sainte dont je veux parler, n'est pas la sixième croisade, qui fut la dernière. En 1268, Hugues, comte de Vienne et seigneur de Pagny",
         how_verified="Google Books text layer (output=text) read in Claude in Chrome, 15 Dec 2026", url="https://books.google.at/books?id=LvhfAAAAcAAJ&pg=PA103",
         verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Millin's learned journal in the year of the Institut prize: Tunis is 'la sixième croisade, qui fut la dernière', Hénault's six, taken as given by an antiquarian. Volume and article author not recorded; a second Google Books copy is bAXgNYBq_AQC."),
]
CL = [(ME, "L2", "ordinal", "6", "n'est pas la sixième croisade, qui fut la dernière. En 1268, Hugues, comte de Vienne ... s'engageant à l'accompagner dans le malheureux voyage d'où ce prince ne revint pas", "p. 103", {"label": "last"})]
LOG = [
    ("archive.org full text (fts)", '"cinquième croisade" and "sixième croisade" filtered for André/1217/Damiette and Frédéric/1228', "1700-1811", "74; 33", "all highlights",
     "D 5 only in Koch (1807 ed.) and in misdated 19th-century volumes (Histoire littéraire, Recueil des historiens); no F 6 at all"),
    ("archive.org full text (fts)", '"fifth crusade"; "fourth crusade"; "sixth crusade"; "seventh crusade"; "eighth crusade"', "1700-1800", "54 for 'fifth'", "'fifth' highlights to 1790",
     "C 5 in Butler's Lives 1756 and Keysler's Travels 1758; L1 5 in Nugent's Hénault 1762; D 5 + L1 5 only in Maclaine's Mosheim tables 1765/1768/1774 (already coded); no other English D 5 before 1788"),
    ("archive.org full text (fts)", '"quinta expeditio"; "expeditio quinta"; "quinta cruciata"; "sexta expeditio"; "octava expeditio"; "octo expeditiones"; "expeditiones sacrae"', "1600-1790", "23; 2; 2; 7; 0; 1; 7", "crusade-context highlights",
     "no Latin series with D 5; Torelli, Armamentarium (1751) numbers by papal call (Clement III 4th, Innocent III 5th)"),
    ("Google Books (Claude in Chrome)", '"cinquième croisade" André Hongrie; "sixième croisade" Frédéric', "1700-1772; 1700-1790", "c. 10 each", "all",
     "only Moréri (C 5 entry continuing to Andrew; sixth = Innocent III's call with Frederick as chief) and Lenfant: no D 5 before Koch 1771"),
    ("archive.org djvu text", "Pfeffel, Nouvel abrégé chronologique de l'histoire et du droit public d'Allemagne (1777, two copies)", "", "20 'croisade' each", "all",
     "numbers only the first crusade; not Koch's source for slots 4-7"),
    ("Google Books (Claude in Chrome)", 'Lemoine "influence des croisades"; "Bas-Empire" with sixième/septième/huitième croisade', "1806-1812; 1779-1812", "", "all",
     f"Lemoine's 1808 Discours (first honourable mention) is on Google Books without preview; {ME}; no Ameilhon hit"),
]
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
TAG = "[2026-12-15 K]"
for w in works:
    if w["work_id"] == "se-1765-maclaine-mosheim" and TAG not in w["notes"]:
        w["notes"] += f" | {TAG} The tables are Maclaine's own, not Mosheim's: the 1765 title page reads 'Translated from the original, and accompanied with notes and chronological tables, by Archibald Maclaine' (archive.org vol. 1 OCR). So the C 4 / D 5 is an English translator's apparatus of 1765, six years before Koch."
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}
ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
for wid, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, ref, ctype, ordinal) in existing:
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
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
