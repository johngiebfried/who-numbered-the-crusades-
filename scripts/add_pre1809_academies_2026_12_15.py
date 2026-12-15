"""Before Choiseul-Daillecourt, third pass (15 December 2026, night): Besançon Academy prize of 1767 (Perreciot, Sornet),
the French Pufendorf continuation (1753) and Sérieys's government tables for the lycées (1803).
Findings: notes/findings/2026-12-15-french-numeral-sweep.md, section 7. Run after add_pre1809_prize_2026_12_15.py.
Reads: Google Books text layer and archive.org djvu text in Claude in Chrome. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-15", "Claude"
GBT = "Google Books text layer (output=text) read in Claude in Chrome, 15 Dec 2026"
IAV = "archive.org djvu text read in Claude in Chrome (15 Dec 2026); imprint from archive.org metadata"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


PE, SO, PU, SE = ("sc-1767-perreciot-besancon-croisades", "sc-1767-sornet-besancon-croisades",
                  "sc-1753-pufendorf-introduction-fr-t7", "sc-1803-serieys-tables-chronologiques")
BES = ("Besançon Academy prize question of 1767, 'Quels sont les princes et seigneurs de Franche-Comté qui se sont distingués dans les croisades?'; "
       "first prize shared by Perreciot and Dom Sornet. Printed (Perreciot in full, Sornet in extracts) only in 1867")
W = [
    dict(work_id=PE, label="Perreciot, prize memoir on the Franche-Comté lords in the crusades (Besançon Academy, 1767; printed 1867)",
         author="Claude-Joseph Perreciot", work="Mémoire sur les princes et seigneurs de Franche-Comté qui se sont distingués dans les croisades",
         edition="printed in Mémoires et documents inédits pour servir à l'histoire de la Franche-Comté, vol. 4 (Besançon 1867)",
         year_label="1767 (prize; printed 1867)", year_sort="1767", place_publisher="Besançon: Académie (1867 printing)", volume="4", pages="313-388 (both memoirs); ordinals at 333, 356, 360",
         language="French", tradition="France", genre="Scholarship", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E3 3, H6 4 ('presque composée que d'Allemands'), C 5, D 6 (1217), L1 7; no eighth seen", highest_ordinal="7",
         organized_by="section headings and text", scheme_family="moreri_eight", signature_match="no",
         quote="La quatrième croisade ne fut presque composée que d'Allemands ... La cinquième croisade est celle où il est le plus parlé des seigneurs comtois ... Amédée de Tramelay, archevêque de Besançon, fut de la sixième croisade, et partit vers l'an 1217 ... Quoique la septième croisade ne fut presque composée que de Français",
         how_verified=GBT, url="https://books.google.at/books?id=cpIEAAAAQAAJ&pg=PA333", verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes=BES + ". The ordinals are in Perreciot's running text as well as the headings, so they are not only the 1867 editors'; the printed text may still be edited. Moréri's slots (H6 4, C 5, D 6, L1 7). Lead from the Ellenblum notes thread (notes/ellenblum-2007-historiography-notes.md §10). E1 and E2 sections not read; pages 364-376 not scanned for an eighth."),
    dict(work_id=SO, label="Dom Sornet, prize memoir on the Franche-Comté lords in the crusades (Besançon Academy, 1767; extracts printed 1867)",
         author="Dom Sornet", work="Mémoire sur les princes et seigneurs de Franche-Comté qui se sont distingués dans les croisades (extracts)",
         edition="extracts in Mémoires et documents inédits pour servir à l'histoire de la Franche-Comté, vol. 4 (Besançon 1867)",
         year_label="1767 (prize; extracts printed 1867)", year_sort="1767", place_publisher="Besançon: Académie (1867 printing)", volume="4", pages="380-388",
         language="French", tradition="France", genre="Scholarship", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="C 5; heading 'Sixième, septième et huitième croisades' (slots not read)", highest_ordinal="8",
         organized_by="section headings (perhaps the editors')", scheme_family="", signature_match="no",
         quote="SIXIÈME, SEPTIÈME ET HUITIÈME CROISADES. 2e Extrait du Mémoire de Don SORNET. Tandis que la cinquième croisade formait des établissements et élevait des souverainetés",
         how_verified=GBT, url="https://books.google.at/books?id=cpIEAAAAQAAJ&pg=PA380", verification_level="contents", title_page_checked="no", research_pass="strand_c",
         notes=BES + ". The fifth is the conquest of Constantinople (establishments and sovereignties), so likely Moréri's eight, but the 6th-8th slots were not read and the heading may be the 1867 editors'."),
    dict(work_id=PU, label="Pufendorf, Introduction à l'histoire moderne, générale et politique de l'univers, French continuation, t. 7 (Paris 1753)",
         author="Samuel Pufendorf (French edition continued by others)", work="Introduction à l'histoire moderne, générale et politique de l'univers", edition="nouvelle édition",
         year_label="1753", year_sort="1753", place_publisher="Paris: Mérigot, Grangé, Hochereau, Robustel, Le Loup", volume="7", pages="343-45x (crusades); index s.v. Croisades",
         language="French", tradition="France", genre="Universal history", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="index Première-Septième Croisade (pp. 343, 376, 417, 441, 443, 445, 45x); text: H6 4 (by page), C 5 (margin 'CINQUIEME Croisade' after Henry VI's death); 6th and 7th not identified",
         highest_ordinal="7", organized_by="marginal headings and index", scheme_family="moreri_eight", signature_match="no",
         quote="Croisades. Origine de cette guerre de Religion, 343. Première Croisade, 343. Seconde Croisade, 376. Troisieme Croisade, 417. Quatrième Croisade, 441. Cinquième Croisade, 443. Sixième Croisade, 445. Septième Croisade, 45[?]",
         how_verified=IAV, url="https://archive.org/details/introductionlhis07pufe", verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="The French Pufendorf's crusade chapter (Liv. VII ch. XIV) has numbered marginal headings indexed as seven crusades. The fifth follows the German crusade of 1195-97 and Henry VI's death, so it is Innocent III's (C); the fourth (p. 441) is the German crusade. The 6th and 7th (pp. 445, 45x) are not identified: OCR of the margins is poor. Moréri slots as far as read."),
    dict(work_id=SE, label="Sérieys, Tables chronologiques de l'histoire ancienne et moderne, à l'usage du Prytanée français (1803)",
         author="Antoine Sérieys", work="Tables chronologiques de l'histoire ancienne et moderne, jusqu'à la Paix d'Amiens, à l'usage du prytanée français. Ouvrage adopté par le gouvernement pour l'enseignement des lycées",
         year_label="1803", year_sort="1803", place_publisher="Paris: Obré", pages="c. 285-293 (OCR)",
         language="French", tradition="France", genre="School", census_frame="strand_c_sweep", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4 (1204), L1 5 (1248), L2 6 (1269); 1238 'Croisade dont Thibaud' unnumbered; no row for D or F",
         highest_ordinal="6", organized_by="chronological table", scheme_family="other", signature_match="no",
         quote="1204. Quatrième croisade. Boniface de Montferrat, Baudouin, comte de Flandre ... 1238. Croisade dont Thibaud, comte de Champagne, est le chef ... 1248. Cinquième croisade. Saint Louis part pour la Terre-Sainte ... Sixième croisade en 1269",
         how_verified=IAV, url="https://archive.org/details/bub_gb_HATTUnv5Y68C", verification_level="full_text", title_page_checked="yes_ocr", research_pass="strand_c",
         notes="The Consulate's official lycée chronology ('adopté par le gouvernement') has Hénault's six, seventeen years before the 1820 programme and Desmichels's eight. Same six in other 1797-1809 tables and geographies found by archive.org fts ('cinquième/sixième croisade', 1700-1811): Éphémérides astronomiques 1797, Guide de l'histoire 1803, Mentelle-type Géographie mathématique 1803, Nouvelle géographie universelle 1807/1809, Histoire d'Italie 1803, Annales du pays de Liège 1808, Legrand, Description de Paris 1806 (not coded)."),
]
CL = [
    (PE, "E3", "ordinal", "3", "La troisième croisade eut lieu en 1189", "p. 333"),
    (PE, "H6", "ordinal", "4", "La quatrième croisade ne fut presque composée que d'Allemands", "p. 333"),
    (PE, "C", "ordinal", "5", "La cinquième croisade est celle où il est le plus parlé des seigneurs comtois", "p. 333"),
    (PE, "D", "ordinal", "6", "Amédée de Tramelay, archevêque de Besançon, fut de la sixième croisade, et partit vers l'an 1217", "p. 356"),
    (PE, "L1", "ordinal", "7", "Quoique la septième croisade ne fut presque composée que de Français ... accompagnèrent aussi saint Louis", "p. 360"),
    (SO, "C", "ordinal", "5", "Tandis que la cinquième croisade formait des établissements et élevait des souverainetés", "p. 380"),
    (PU, "H6", "ordinal", "4", "Quatrième Croisade, 441 (index; p. 441 tells the German crusade of Henry VI)", "index; Liv. VII ch. XIV"),
    (PU, "C", "ordinal", "5", "CINQUIEME Croisade (margin, after Henry VI's death and Innocent III's call)", "c. p. 443"),
    (SE, "E1", "ordinal", "1", "1095. Première croisade conclue au concile de Clermont", "table, 1095"),
    (SE, "E2", "ordinal", "2", "lui conseille une seconde croisade en personne", "table, 1146"),
    (SE, "E3", "ordinal", "3", "1189. Philipe et Richard partent pour la troisième croisade", "table, 1189"),
    (SE, "C", "ordinal", "4", "1204. Quatrième croisade. Boniface de Montferrat, Baudouin, comte de Flandre", "table, 1204"),
    (SE, "B", "unnumbered", "", "1238. Croisade dont Thibaud, comte de Champagne, est le chef", "table, 1238"),
    (SE, "D", "absent", "", "", "table 1204-1248: no crusade row"),
    (SE, "F", "absent", "", "", "table 1204-1248: no crusade row"),
    (SE, "L1", "ordinal", "5", "1248. Cinquième croisade. Saint Louis part pour la Terre-Sainte", "table, 1248 (p. 292?)"),
    (SE, "L2", "ordinal", "6", "Sixième croisade en 1269. Saint Louis retourne en Afrique", "table, 1269"),
]
EXTRA = [(PU, "6", "Sixième Croisade, 445 (index; slot not identified)", "index"), (PU, "7", "Septième Croisade, 45[?] (index; slot not identified)", "index")]
LOG = [
    ("archive.org full text (fts)", '"sixième croisade"; "septième croisade"; "huitième croisade"; "cinquième croisade"; "quatrième croisade"', "1700-1811",
     "33; 12; 1; 74; 83", "sixième, septième, huitième all; cinquième highlights all",
     f"{SE}; {PU}; the rest Hénault sixes (L1 5, L2 6) in tables and geographies 1797-1809, Moréri C 5, or items already coded; 'huitième croisade' only Muséum de la jeunesse 1809"),
    ("archive.org djvu text (scan for ordinal + croisade)", "Le Beau / Ameilhon, Histoire du Bas-Empire, 39 volumes dated before 1812 (advancedsearch title:bas-empire)", "", "", "12 of 39 volumes scanned before the browser stalled",
     "no fts hit for any spelled ordinal in Bas-Empire volumes; Ameilhon's continuation still open"),
    ("Google Books (Claude in Chrome)", "Mémoires et documents inédits ... Franche-Comté vol. 4 (cpIEAAAAQAAJ) pp. 333-392", "", "", "pp. 333-392",
     f"{PE}; {SO}"),
]
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}
ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
rows = [(w, r, t, o, ph, loc, "") for w, r, t, o, ph, loc in CL] + [(w, "", "ordinal", o, ph, loc, ph.split(" (")[0]) for w, o, ph, loc in EXTRA]
for wid, ref, ctype, ordinal, phrase, loc, rtext in rows:
    k = (wid, ref, ctype, ordinal, rtext)
    if k in existing:
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, referent_text=rtext, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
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
