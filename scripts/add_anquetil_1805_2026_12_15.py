"""Anquetil, Histoire de France, first edition (Paris: Garnery, 1805), t. II (15 Dec 2026).

Gap item 3 from the Strand G flag: the 1817 Janet et Cotelle issue's tables call 1204 the 'Quatrième croisade' and Tunis the
'Huitième et dernière croisade'. Question: does the 1805 first edition already carry the eight?

Answer: no. The 1805 t. II counts six, Hénault's six (E1 E2 E3 C L1 L2), and calls Tunis 'la sixième et la dernière de toutes'
in the text itself. The Tunis-eighth in the Anquetil tables is a later editorial change (1817 or between 1805 and 1817), not
Anquetil's. Read on page images in John's Chrome (Claude in Chrome): Google Books, KU Leuven copy (id exIftE1d3uMC, labelled
'9 (1805)' by Google but its own 'Table des sommaires du tome II'). Same edition is on HathiTrust (Harvard copy, hvd.hwhivl, full
view), used for in-volume search only. Run after add_strand_j_austria_press_2026_12_15.py. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 ANQ]"
WID = "sg-1805-anquetil-histoire-de-france"
OLD = "sg-1817-anquetil-histoire-de-france"
GB = "https://www.google.at/books/edition/_/exIftE1d3uMC?gbpv=1"
HT = "https://hdl.handle.net/2027/hvd.hwhivl"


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


WORK = dict(
    work_id=WID,
    label="Anquetil, Histoire de France, first edition, t. II (Paris: Garnery, 1805)",
    author="Louis-Pierre Anquetil",
    work="Histoire de France depuis les Gaulois jusqu'à la fin de la monarchie",
    edition="first edition, 14 vols",
    year_label="1805",
    year_sort="1805",
    place_publisher="Paris: Garnery (de l'imprimerie de Baudouin)",
    volume="2",
    pages="text pp. 17, 155-156, 243, 300; Table des sommaires du tome II pp. 479-486",
    language="French",
    tradition="France",
    genre="History",
    census_frame="g_scholar",
    enumerates="yes",
    numbering_shorthand="E1 1, E2 2, E3 3, C 4, L1 5, L2 6 ('la sixième et la dernière de toutes'); Albigensian crusade unnumbered",
    highest_ordinal="6",
    organized_by="marginal headings and table des sommaires",
    scheme_family="other",
    signature_match="no",
    differing_slots="L1;L2",
    quote="dans la seconde croisade de Saint Louis, la sixième et la dernière de toutes",
    how_verified=("Page images viewed in John's Chrome (Claude in Chrome), 15 Dec 2026: Google Books KU Leuven copy, t. II text pp. 155, 156, 243, 300 "
                  "and the whole Table des sommaires du tome II (pp. 479-487); HathiTrust Harvard copy (hvd.hwhivl) in-volume full-text search for "
                  "croisade, troisième, quatrième, huitième; index volume not read"),
    url=f"{GB} ; {HT}",
    verification_level="full_text",
    title_page_checked="no",
    title_page_note="Imprint and date from the Google Books and HathiTrust records (Garnery 1805); table headed 'Table des sommaires du tome II'",
    research_pass="strand_g",
    notes=("First edition, read to settle the Strand G flag on the 1817 issue. It counts six, Hénault's six: table 'Première croisade, 17', "
           "'Motifs de la seconde croisade', 'Troisième croisade, 125', 'Quatrième croisade, 155', 'Cinquième croisade, 243', 'Sixième croisade, 300'; "
           "marginal headings match (p. 155 'Quatrième croisade. 1205', p. 243 'Cinquième croisade. 1248', p. 300 'Sixième croisade'), and the text at p. 300 "
           "says 'la seconde croisade de Saint Louis, la sixième et la dernière de toutes'. The Albigensian crusade is 'Croisade contr'eux' (table, 167), "
           "unnumbered. No 'huitième' anywhere in t. II (HathiTrust search: three hits, none about crusades). So the 1817 issue's 'Huitième et dernière "
           "croisade' and its Louis IX 'sixième' are editorial changes made after Anquetil's death (1806), not his text: the Anquetil threat to "
           "Desmichels does not go back to 1805. The 1813 Garnery issue, the first to carry such changes if any, is still unread."),
)

CL = [
    ("E1", "ordinal", "1", "", "Première croisade", "t. II p. 17 (margin) and Table des sommaires p. 479 ('1094. Première croisade, 17'), page images"),
    ("E2", "ordinal", "2", "", "Motifs de la seconde croisade", "t. II Table des sommaires p. 480 ('1142-44-45 ... ibid.' = p. 70), page image"),
    ("E3", "ordinal", "3", "", "Troisième croisade", "t. II Table des sommaires p. 482 ('1187-89 ... 125'), page image"),
    ("C", "ordinal", "4", "", "Quatrième croisade. 1205", "t. II p. 155 (margin; text p. 156 'en former une troisième ... en provoquer une quatrième') and table p. 483, page images"),
    ("L1", "ordinal", "5", "", "Cinquième croisade. 1248", "t. II p. 243 (margin) and table p. 485, page images"),
    ("L2", "ordinal", "6", "last", "dans la seconde croisade de Saint Louis, la sixième et la dernière de toutes",
     "t. II p. 300 (text and margin 'Sixième croisade'; table p. 486 '1269. Sixième croisade, 300'), page images"),
]

STEMMA = [
    (WID, "se-1744-henault-abrege-1st", "", "", "inferred",
     "inferred: same six slots (E1 E2 E3 C L1 L2) and the same 'sixième et dernière' for Tunis; Hénault the standard French chronology"),
    (OLD, WID, "", "", "documented", "documented: later issue of the same work; 1817 tables renumber Tunis 'huitième et dernière' against 1805 'sixième'"),
]

LOG = [
    ("HathiTrust full-text search, in-volume (hvd.hwhivl, Anquetil 1805 t. II), Chrome", "croisade / troisième / quatrième / huitième", "1805", "36 / 7 / 7 / 3", "all",
     "sg-1805-anquetil-histoire-de-france; no crusade 'huitième'"),
    ("Google Books (KU Leuven copy exIftE1d3uMC), page images, Chrome", "Table des sommaires du tome II pp. 479-487; text pp. 155, 156, 243, 300", "1805", "", "",
     "sg-1805-anquetil-histoire-de-france"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
if WID not in {w["work_id"] for w in works}:
    row = {c: "" for c in wcols}
    row.update({k: v for k, v in WORK.items() if k in wcols})
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == OLD:
        w["edition"] = "Paris: Janet et Cotelle, 1817 reissue; first edition (1805) read separately as sg-1805-anquetil-histoire-de-france"
        add_note(w, "notes", "1805 first edition now read (page images, t. II): six crusades, Tunis 'la sixième et la dernière de toutes', no "
                 "'huitième'. The eight-labels here are post-1805 editorial changes, not Anquetil's. See sg-1805-anquetil-histoire-de-france.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 4501
for ref, ctype, ordinal, label, phrase, loc in CL:
    k = (WID, "main", ref, ctype, ordinal)
    if k in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=WID, count="main", referent_id=ref, claim_type=ctype, ordinal=ordinal, label=label, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add(k)
write(DATA / "claims.csv", ccols, claims)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

lcols, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
