"""Before Choiseul-Daillecourt, second pass (15 December 2026, evening): the Brussels Academy prize memoir of 1778 and
the Encyclopédie méthodique, Histoire, art. Croisades (1786). Findings: notes/findings/2026-12-15-french-numeral-sweep.md, section 6.
Run after add_pre1809_learned_2026_12_15.py.

Reads: Google Books text layer (output=text) in Claude in Chrome, after John passed Google's robot check; Gallica result
lists (site search form, sorted by date). Rerunnable: rows already present are skipped. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-15", "Claude"
GB = lambda i, pg="": f"https://books.google.at/books?id={i}" + (f"&pg={pg}" if pg else "")
GBT = "Google Books text layer (output=text) read in Claude in Chrome, 15 Dec 2026; imprint from Google Books metadata"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


CH = "sc-1778-chasteler-memoire-expeditions-belges"
EM = "sc-1786-encyclopedie-methodique-histoire-croisades"
W = [
    dict(work_id=CH, label="Marquis du Chasteler, prize memoir on the expeditions of the Belgians (Brussels Academy, prize of 1778)",
         author="Marquis du Chasteler",
         work="Mémoire sur la question historique proposée par l'Académie impériale & royale des sciences & belles-lettres de Bruxelles en 1776; relative aux principales expéditions ou émigrations des Belges dans des pays éloignés; auquel cette Académie a adjugé le prix en 1778",
         edition="in Mémoires sur les questions proposées par l'Académie ... de Bruxelles, qui ont remporté les prix (vol. 2, 1774-1778)",
         year_label="1778 (prize; volume printing year not checked)", year_sort="1778", place_publisher="Brussels: Académie impériale et royale",
         volume="2", pages="crusade sections at Google Books page ids RA10-PA31 to RA10-PA55 (printed pages not recorded)",
         language="French", tradition="Southern Netherlands", genre="Scholarship", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3, H6 4 (1195-97), C 5, D 6 (Frederick II named as its chief); L1 and L2 unnumbered under 'Dernières croisades'",
         highest_ordinal="6", organized_by="section headings", scheme_family="moreri_eight", signature_match="no",
         quote="SIXIEME CROISADE. CETTE fixieme Croisade fut décidée au 4me. Concile de Latran, (1) & Frédéric II, Empereur, en fut le Chef.",
         how_verified=GBT + "; Ghent University copy", url=GB("RVwTAAAAQAAJ", "RA10-PA52"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="An academy prize essay 30 years before the Institut's 1806 question, set on the same theme: the question asked for the main expeditions of the Belgians 'jusques & compris celle des Croisades' and their influence on customs and national character. Section headings PREMIERE to SIXIEME CROISADE, then DERNIERES CROISADES for Louis IX's two. The fourth is the German crusade of 1195-97 (diet of Worms, Henry of Brabant): Moréri's slots 4-6. Cites 'Hist. des Crois. T. III' (Maimbourg) and Wagenaar. Parts of the page text came through the browser's automatic English translation; the quoted headings and sixth-crusade sentence were read in French. Author's full name not checked."),
    dict(work_id=EM, label="Encyclopédie méthodique, Histoire, t. 2 (1786), art. Croisades",
         author="Anonymous ('Article fourni'); Histoire volumes ed. Gabriel-Henri Gaillard",
         work="Encyclopédie méthodique, ou par ordre de matières. Histoire", year_label="1786", year_sort="1786", place_publisher="Paris: Panckoucke; Liège: Plomteux",
         volume="2", pages="c. 282-286 (art. Croisades; Google Books returns PA282-PA286 as one text block)", headword="Croisades",
         language="French", tradition="France", genre="Reference", census_frame="strand_c_sweep", enumerates="yes",
         numbering_shorthand="E1 1 (dated 1092), E2 2, E3 3, C 4 (1205), L1 5 (1245), L2 6 (1269); Barons' crusade 1238 a 'Croisade particulière', unnumbered; D and F not told",
         highest_ordinal="6", organized_by="section headings", scheme_family="other", signature_match="no",
         quote="Cette expédition fut suivie vers 1238, d'une Croisade particulière de quelques seigneurs françois ... Cinquième Croisade sous Saint-Louis, 1245.",
         how_verified=GBT + "; several Google Books copies (f3dBAAAAcAAJ read; Tp00VFiF1kUC is the same article)", url=GB("f3dBAAAAcAAJ", "PA284"),
         verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="The learned reference work of the 1780s has Hénault's six (E1 E2 E3 C L1 L2, as Imer 1811 and Anquetil 1805), headed by French kings: 'Troisième Croisade sous Philippe II, 1189', 'Quatrième Croisade sous Philippe II, 1205'. Damietta is mentioned only as 'conquise autrefois par Jean de Brienne' and Frederick II only as Brienne's son-in-law. Ends: the 1390 African expedition is not to be counted among the crusades. Signed '(Article fourni)': not by Gaillard. Not Mailly or Velly: a footnote defends Voltaire against Velly. The first headings (1 and 2) were read through the browser's automatic English translation, so their French wording is not quoted."),
]
TR = "[heading read through the browser's English translation; French wording not seen]"
CL = [
    (CH, "main", "E1", "ordinal", "1", "PREMIERE CROISADE", "RA10-PA31", {}),
    (CH, "main", "E2", "ordinal", "2", "DEUXIEME CROISADE", "RA10-PA40", {}),
    (CH, "main", "E3", "ordinal", "3", "TROISIEME CROISADE ... Philippe, Roi de France, & Henri, Roi d'Angleterre", "RA10-PA46-47", {}),
    (CH, "main", "H6", "ordinal", "4", "QUATRIEME CROISADE ... l'Empereur convoqua une diete à Worms; la Croisade y fut décidée", "RA10-PA47 (1195, 1197)", {}),
    (CH, "main", "C", "ordinal", "5", "CINQUIEME CROISADE. CETTE Croisade, plus qu'aucune autre, eft intéressante pour l'histoire des Pays-Bas", "RA10-PA50-52", {}),
    (CH, "main", "D", "ordinal", "6", "CETTE fixieme Croisade fut décidée au 4me. Concile de Latran ... & Frédéric II, Empereur, en fut le Chef", "RA10-PA52 (1218, Damietta)", {}),
    (CH, "main", "L1", "unnumbered", "", "DERNIERES CROISADES ... Louis IX ... deux Croisades", "RA10-PA55", {}),
    (CH, "main", "L2", "unnumbered", "", "DERNIERES CROISADES ... Louis IX ... deux Croisades", "RA10-PA55", {}),
    (EM, "main", "E1", "ordinal", "1", "First Crusade under Philip I, 1092 " + TR, "art. Croisades", {}),
    (EM, "main", "E2", "ordinal", "2", "Second Crusade under Louis VII, 1145 " + TR, "art. Croisades", {}),
    (EM, "main", "E3", "ordinal", "3", "Troisième Croisade sous Philippe II, 1189", "art. Croisades", {}),
    (EM, "main", "C", "ordinal", "4", "Quatrième Croisade sous Philippe II, 1205", "art. Croisades", {}),
    (EM, "main", "B", "unnumbered", "", "une Croisade particulière de quelques seigneurs françois, à la tête desquels étoient Thibaut, comte de Champagne", "art. Croisades", {}),
    (EM, "main", "D", "absent", "", "", "art. Croisades: Damietta only as 'conquise autrefois par Jean de Brienne'", {}),
    (EM, "main", "F", "absent", "", "", "art. Croisades: Frederick II only as Brienne's son-in-law", {}),
    (EM, "main", "L1", "ordinal", "5", "Cinquième Croisade sous Saint-Louis, 1245", "art. Croisades (c. p. 284)", {}),
    (EM, "main", "L2", "ordinal", "6", "Sixième Croisade sous Saint-Louis, 1269", "art. Croisades (c. p. 285)", {}),
]
LOG = [
    ("Google Books (Claude in Chrome)", '"huitième croisade"; "septième croisade"; "cinquième croisade"; croisade Damiette "Jean de Brienne" cinquième', "1700-1808 (1785-1812 for the last)",
     "c. 7-12 each (first one or two pages)", "all",
     f"{CH}; {EM}; otherwise items already coded (Lenfant 1724, Fleury tables, Moréri 1744, Velly 1755, Condillac, Lacroix, Domairon, Panckoucke 1803)"),
    ("Gallica (site search form, sorted by date ascending)", '"huitième croisade"; "septième croisade"', "",
     "708; 1,194", "first page of 15 (date order)",
     "before 1809 only items already coded: Corneille 1732, Moréri 1759, Grillet 1788, Torchet de Boismêlé 1744; the next 'huitième croisade' hit is 1821. Document pages hit Cloudflare; result rows after the third did not load for 'septième'"),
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
lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
