"""Before Choiseul-Daillecourt: learned and reference French print 1750-1808 (follow-up to the French numeral sweep), 15 December 2026.
Findings: notes/findings/2026-12-15-french-numeral-sweep.md, section 5. Run after add_french_numeral_sweep_2026_12_15.py.

Reads: archive.org djvu text (Claude in Chrome) and Google Books text layer and search snippets (Claude in Chrome, before Google's
robot check stopped the session). Coded under Strand C. Rerunnable: rows already present are skipped; notes carry [2026-12-15 P].
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 P]"
IA = lambda i: f"https://archive.org/details/{i}"
GB = lambda i, pg="": f"https://books.google.at/books?id={i}" + (f"&pg={pg}" if pg else "")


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


GBT = "Google Books text layer (output=text) read in Claude in Chrome, 15 Dec 2026; imprint from Google Books metadata"
GBS = "Google Books search snippet (Claude in Chrome, 15 Dec 2026); text not opened"
IAV = "archive.org djvu text read in Claude in Chrome (15 Dec 2026); imprint from archive.org metadata"

W = [
    dict(work_id="sc-1790-koch-tableau-t2-tablettes", label="Koch, Tableau des révolutions de l'Europe dans le moyen âge, enrichi de tablettes chronologiques et généalogiques, t. 2 (Treuttel, 1790), tablettes chronologiques",
         author="Christophe-Guillaume Koch", work="Tableau des révolutions de l'Europe dans le moyen âge, enrichi de tablettes chronologiques et généalogiques", edition="2nd ed. (first 1771)",
         year_label="1790", year_sort="1790", place_publisher="Strasbourg and Paris: Treuttel", volume="2", pages="552-554 (second pagination: tablettes chronologiques)", language="French", tradition="France",
         genre="Chronology", census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7; Tunis not in the table", highest_ordinal="7",
         organized_by="chronological table", scheme_family="near_modern", signature_match="no",
         quote="1202 Quatrieme Croisade sous Boniface, Marquis de Montferrat ... 1217 Cinquieme Croisade d'André II Roi de Hongrie ... 1228 Sixieme Croisade de l'Empereur Frederic II ... 1248 Septieme Croisade de Louis IX, dit St. Louis, Roi de France",
         how_verified=GBT + "; Austrian National Library copy", url=GB("VFRcAAAAcAAJ", "RA1-PA552"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Koch's seven as numbered table rows. The table runs 1096 to 1248 and then 1268 and 1273: Tunis has no row, and 1291 is 'Fin des Croisades en Orient'. Choiseul-Daillecourt's 1809 list (sc-1809-choiseul-daillecourt-influence) is this table's seven plus a numbered 'et dernière' Tunis, and its fifth and sixth follow the table's wording ('Cinquieme Croisade d'André II Roi de Hongrie' / '5e. André, roi de Hongrie, prit la croix en 1217'): the likeliest model for slots 1-7, not proved. Not on archive.org, which is why archive.org sweeps missed this edition. Other Google Books copies of 1790 exist (several libraries)."),
    dict(work_id="sc-1772-lacroix-cultes-religieux", label="[Lacroix], Dictionnaire historique des cultes religieux (1772), art. Croisades", author="Jean-François de Lacroix",
         work="Dictionnaire historique des cultes religieux établis dans le monde", year_label="1772", year_sort="1772", volume="2 (archive.org item labelled 03)", pages="129-131 (art. Croisades)", headword="Croisades",
         language="French", tradition="France", genre="Reference", census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="total 8 'ordinairement'; H6 4 (1195), C 5, D 6 (1217); L1, L2 not legible in OCR",
         highest_ordinal="8", organized_by="dictionary entry", scheme_family="moreri_eight", signature_match="no",
         quote="On compte ordinairement huit croisades. Nous allons donner au lecteur un tableau succinct de ces pieuses expéditions",
         how_verified=IAV + "; also Google Books snippet", url=IA("dictionnairehis03croigoog"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="The dictionaries' eight as a 'tableau succinct': the fourth is the German crusade of 1195, the fifth Baudouin and the Venetians, the sixth begun 'en 1217, avec André, roi de Hongrie'. A 1777 edition exists (Google Books, no preview)."),
    dict(work_id="sc-1766-berlie-essai-chronologique", label="Berlié, Essai historique et chronologique (1766)", author="Berlié", work="Essai historique et chronologique", year_label="1766", year_sort="1766",
         pages="346", language="French", tradition="France", genre="Chronology", census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="C 5, D 6 (1217, André)", highest_ordinal="6",
         organized_by="numbered paragraphs", scheme_family="moreri_eight", signature_match="no",
         quote="cinquieme Croisade fut la prise de Constantinople ... La sixieme Croisade se fit l'an 1217, sous la conduite d'André, Roi de Hongrie",
         how_verified=GBS, url="https://books.google.at/ (search '\"cinquième croisade\" 1217', 1750-1808)", verification_level="snippet", title_page_checked="no", research_pass="strand_c",
         notes="Snippet only; the Moréri slots for C and D. Author's first name, place and Google Books id not recorded."),
    dict(work_id="sc-1795-blair-tables-chronologiques-fr", label="Blair, Tables chronologiques (French translation, 1795)", author="John Blair (trans. anon.)",
         work="Tables chronologiques, qui embrassent toutes les parties de l'histoire universelle", year_label="1795", year_sort="1795", language="French", tradition="France", genre="Chronology",
         census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="L1 5", highest_ordinal="5", organized_by="chronological table", scheme_family="other", signature_match="no",
         quote="Cinquième Croisade sous S. Louis, qui s'embarque le 12 Juin, et passe l'hiver en Chypre. Prise de Damiette",
         how_verified=GBS, url="https://books.google.at/ (search '\"cinquième croisade\" \"Frédéric II\"', 1750-1808)", verification_level="snippet", title_page_checked="no", research_pass="strand_c",
         notes="French Blair: Louis IX's first crusade is the fifth (Hénault's six). Snippet only; translator and imprint not recorded. The 1764 Dictionnaire géographique, historique et politique has the same 'Cinquieme Croisade. Saint-Louis part' (snippet, not coded)."),
    dict(work_id="sc-1791-catechisme-papaute", label="Catéchisme historique de la papauté (1791)", author="Anonymous", work="Catéchisme historique de la papauté: ouvrage destiné à l'instruction des enfans de tout âge",
         year_label="1791", year_sort="1791", language="French", tradition="France", genre="Other", census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="L2 6 'et dernière'", highest_ordinal="6",
         organized_by="question and answer", scheme_family="other", signature_match="no", quote="La mort de Louis IX, qui mit fin à la sixième et dernière Croisade",
         how_verified=IAV, url=IA("catchismehistori00unse"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="A Revolutionary anti-papal catechism with Hénault's six (Tunis sixth and last), like Imer 1811 and Nougaret 1820."),
]

CL = [
    ("sc-1790-koch-tableau-t2-tablettes", "main", "E1", "ordinal", "1", "1096 Premiere Croisade par Godefroy de Bouillon", "tablettes, p. 552 (second pagination)", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "E2", "ordinal", "2", "1147 Seconde Croisade de l'Empereur Conrad III & de Louis VII, dit le jeune, Roi de France", "tablettes, p. 552", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "E3", "ordinal", "3", "1189 Troisieme Croisade de l'Empereur Frederic, dit Barberousse, de Philippe Auguste ... & de Richard cœur de lion", "tablettes, p. 552-553", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "C", "ordinal", "4", "1202 Quatrieme Croisade sous Boniface, Marquis de Montferrat", "tablettes, p. 553", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "D", "ordinal", "5", "1217 Cinquieme Croisade d'André II Roi de Hongrie", "tablettes, p. 553", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "F", "ordinal", "6", "1228 Sixieme Croisade de l'Empereur Frederic II", "tablettes, p. 554", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "L1", "ordinal", "7", "1248 Septieme Croisade de Louis IX, dit St. Louis, Roi de France", "tablettes, p. 554", {}),
    ("sc-1790-koch-tableau-t2-tablettes", "main", "L2", "absent", "", "", "tablettes, pp. 554-558: no row for 1270 (1268 Conradin, then 1273)", {}),
    ("sc-1772-lacroix-cultes-religieux", "main", "", "total", "8", "On compte ordinairement huit croisades", "art. Croisades, p. 129", {}),
    ("sc-1772-lacroix-cultes-religieux", "main", "H6", "ordinal", "4", "L'Allemagne eut l'honneur de la quatrième croisade que plusieurs princes de l'Empire ... entreprirent, en 1195", "art. Croisades (OCR)", {}),
    ("sc-1772-lacroix-cultes-religieux", "main", "C", "ordinal", "5", "par les soins de Baudouin, comte de Flandres, que se forma la cinquième croisade dans laquelle l'intérêt fit entrer les Vénitiens", "art. Croisades (OCR)", {}),
    ("sc-1772-lacroix-cultes-religieux", "main", "D", "ordinal", "6", "commença la sixième croisade, en 1217, avec André, roi de Hongrie", "art. Croisades (OCR)", {}),
    ("sc-1766-berlie-essai-chronologique", "main", "C", "ordinal", "5", "cinquieme Croisade fut la prise de Constantinople", "p. 346 (snippet)", {}),
    ("sc-1766-berlie-essai-chronologique", "main", "D", "ordinal", "6", "La sixieme Croisade se fit l'an 1217, sous la conduite d'André, Roi de Hongrie", "p. 346 (snippet)", {}),
    ("sc-1795-blair-tables-chronologiques-fr", "main", "L1", "ordinal", "5", "Cinquième Croisade sous S. Louis, qui s'embarque le 12 Juin ... Prise de Damiette", "table (snippet)", {}),
    ("sc-1791-catechisme-papaute", "main", "L2", "ordinal", "6", "La mort de Louis IX, qui mit fin à la sixième et dernière Croisade", "c. 46% of text (OCR)", {"label": "last"}),
]

STEMMA = [
    ("sc-1809-choiseul-daillecourt-influence", "sc-1790-koch-tableau-t2-tablettes", "", "", "inferred",
     "inferred: Choiseul's 1e-7e have Koch's slots and follow the 1790 table's wording for the fifth and sixth; Choiseul adds Tunis as '8e. et dernière'. Choiseul cites no source for the list."),
]

LOG = [
    ("archive.org full text (fts)", '"4e" ... "8e croisade"; "IVe/VIe/VIIIe croisade"; "5e/6e/8e croifade"; "en comptent huit"; "huit/sept croifades"; "croifade d\'André"; "comptent que sept"; "et dernière croisade"', "1750-1808",
     "0-39 each", "all with croisade context", "sc-1791-catechisme-papaute; sc-1772-lacroix-cultes-religieux (via 'huit croifades'); nothing with D 5 and L2 8 before 1809"),
    ("Google Books (Claude in Chrome)", '"sixième croisade" "Frédéric II"; "huitième croisade"; "huit croisades"; "cinquième croisade" 1217; "cinquième croisade" "Frédéric II"; "septième croisade"', "1700/1750-1808",
     "c. 10 each (first page)", "all", "sc-1790-koch-tableau-t2-tablettes; sc-1772-lacroix-cultes-religieux; sc-1766-berlie-essai-chronologique; sc-1795-blair-tables-chronologiques-fr; then Google's robot check stopped the session"),
    ("archive.org djvu text (scan for ordinal + croisade)", "Mailly, L'esprit des croisades t. 1-3 (1780); L'art de vérifier les dates 1750, 1770, 1783 (3 vols); Heeren-Villers 1808 (whole volume)", "", "0 / 1 / 2", "all",
     "none: no crusade ordinals in Mailly or the Art de vérifier les dates (one 'dernière Croisade de S. Louis'); Heeren numbers only the second and third"),
]

wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] in have:
        continue
    row = {c: "" for c in wcols}
    row.update(w)
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == "sb-1808-heeren-villers":
        add_note(w, "notes", "Whole volume scanned for ordinal + croisade (archive.org essaisurlinflue00villgoog): only 'la seconde croisade' and 'la troisième croisade'. Enumerates no, as coded; Heeren's co-laureate Choiseul-Daillecourt has the modern eight (sc-1809-choiseul-daillecourt-influence).")
    if w["work_id"] == "se-1780-mailly-esprit":
        add_note(w, "notes", "t. 1-3 re-scanned (bub_gb_Eb0WAAAAQAAJ, lespritdescrois01mailgoog, lespritdescrois00mailgoog): no crusade ordinal in any form. t. 4 still not located on archive.org.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal, extra.get("referent_text", ""))
    if k in existing:
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    existing.add(k)
    nxt += 1
write(DATA / "claims.csv", ccols, claims)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
