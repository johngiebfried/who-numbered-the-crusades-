"""Maclaine-Koch gap (21 December 2026, expansive tier item 3). Pre-1772 ordinal sweeps in German, Latin, Italian,
Dutch, French and English on archive.org full text; Maclaine's Mosheim 1767-68 and the Italian Mosheim (1769).
Adds Biner's Apparatus eruditionis (1767; the Miraeus ten), Sassi's Milan archbishops (1755; D 4) and the Italian
Hénault (1757). Claims c09701-c09749 (fixed range). Run after add_pre1771_milieu_2026_12_15.py.
Findings: notes/findings/2026-12-21-maclaine-koch-gap.md. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-21", "Claude"
FIRST_ID, LAST_ID = 9701, 9749


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


BI = "sc-1767-biner-apparatus"
SA = "sc-1755-sassi-archiepiscopi-mediolanenses"
HE = "sc-1757-henault-nuovo-compendio-it"
W = [
    dict(work_id=BI, label="Joseph Biner SJ, Apparatus eruditionis ad jurisprudentiam praesertim ecclesiasticam, pars III (Augsburg and Freiburg 1767)",
         author="Joseph Biner SJ (1697-1766)",
         work="Apparatus eruditionis ad jurisprudentiam, praesertim ecclesiasticam ... continua saeculorum serie ad praesens usque tempus deductum",
         edition="revised and enlarged edition ('reviso, auctoque')", year_label="1767", year_sort="1767",
         place_publisher="Augsburg and Freiburg im Breisgau: Ignaz and Anton Wagner", volume="pars III",
         pages="c. III art. IV (Lateran IV), summary and §§ 1-20, pp. c. 155-161",
         language="Latin", tradition="Germany", genre="Church history", census_frame="strand_c_sweep", enumerates="yes",
         numbering_shorthand="E1 1, 1101 2, E2 3, E3 4, H6 5, C 6, D 7, F 8, L1 9, L2 10 ('Fuerunt decem praecipuae'; the Miraeus ten)",
         H6="5", C="6", D="7", F="8", L1="9", L2="10", highest_ordinal="10", organized_by="numbered summary and paragraphs",
         scheme_family="other", signature_match="no",
         quote="Fuerunt decem praecipuae ... Septimam adornavit Andreas Rex Hungariae ... Octavam Fridericus II. Imperator ... Nona decreta est in Concilio Lugdunensi I. suscepta a S. Ludovico ... Decimam denique idem Rex molitus est cum Eduardo Angliae Principe",
         how_verified="archive.org djvu text fetched in the container, 21 Dec 2026 (two copies: apparatuseruditi00bine and bub_gb_fxqfpP2JDdwC); page images not viewed",
         url="https://archive.org/details/apparatuseruditi00bine", verification_level="full_text", title_page_checked="no",
         title_page_note="Imprint and date from archive.org metadata: Augustae Vindelicorum & Friburgi Brisgojae, sumptibus Fratrum Ignatii & Ant. Wagner, 1767",
         research_pass="strand_c",
         notes="A Jesuit canon-law textbook for the Catholic universities of south-west Germany and Austria (Biner taught at Innsbruck), printed at Freiburg im Breisgau, a day's ride from Strasbourg, four years before Koch. The synopsis of the article on Lateran IV says 'Fuerunt decem praecipuae' and lists: 'Prima Bullionii'; 'Altera Welfonis' (1101); 'Tertia expeditio a Conrado III'; 'Suscepta igitur quarta expeditio a Friderico I'; 'Quinta expeditio pariter sine suo fructu' (Henry VI; the text has Celestine III 'urgebat ... quintam expeditionem cruciatam' in 1195); 'In sexta, a Balduino, Dandalo suscepta expugnata Constantinopolis'; 'Septimam adornavit Andreas Rex Hungariae'; 'Octavam Fridericus II. Imperator'; 'Nona decreta est in Concilio Lugdunensi I. suscepta a S. Ludovico'; 'Decimam denique idem Rex molitus est cum Eduardo Angliae Principe. At expugnata Carthagine obiit'. The body repeats the count ('Septima dein expeditio suscepta est anno 1217 ab Andrea Rege Hungariae & Leopoldo Austriae Duce'; 'Nona expeditio decreta est in Concilio Lugdunensi I.'). This is Miraeus's ten (se-1622-miraeus-fasti) slot for slot, still taught in 1767. It numbers D and F as separate, consecutive expeditions, as Koch does, three places higher. A 1766 printing of the same work (bub_gb_l08TUSMjnkIC) has the 'quintam expeditionem cruciatam' phrase too (not read further)."),
    dict(work_id=SA, label="Giuseppe Antonio Sassi, Archiepiscoporum Mediolanensium series historico-chronologica, t. 2 (Milan 1755)",
         author="Giuseppe Antonio Sassi (Saxius); posthumous, ed. Baldassarre Oltrocchi",
         work="Archiepiscoporum Mediolanensium series historico-chronologica ad criticae leges et veterum monumentorum fidem illustrata",
         year_label="1755", year_sort="1755", place_publisher="Milan (imprint not read)", pages="c. 549 (Henricus I Septala)",
         language="Latin", tradition="Italy", genre="Church history", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="D 4 (Italian crusaders' 'quarta expeditio', 1218)", D="4", highest_ordinal="4",
         organized_by="running text", scheme_family="other", signature_match="no",
         quote="Collectis autem undique Italicis Crucesignatis, quarta expeditio facta est Anno MCCXVIII",
         how_verified="archive.org djvu text fetched in the container, 21 Dec 2026 (three copies agree: bub_gb_o_awcXmGBCsC, bub_gb_wbgHnyeawQwC, bub_gb_CFqMcEuSah8C); page images not viewed",
         url="https://archive.org/details/bub_gb_o_awcXmGBCsC", verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="In the life of Archbishop Henricus I Septala, who joined the Damietta expedition. After Honorius III's letter of 1217 to the Lombards, 'quarta expeditio facta est Anno MCCXVIII'. No other ordinal near it; the count behind 'quarta' (all crusades with E1-E3 before, C skipped; or the Lombards' own expeditions) is not stated. A pre-Koch D 4, isolated."),
    dict(work_id=HE, label="Hénault, Nuovo compendio cronologico della storia di Francia (Venice: Remondini, 1757; Italian translation)",
         author="Charles-Jean-François Hénault (Italian translator not named in the record)",
         work="Nuovo compendio cronologico della storia di Francia ... del signor presidente Hainault adesso per la prima volta dalla francese nell'italiana lingua recato",
         edition="first Italian translation", year_label="1757", year_sort="1757", place_publisher="Venice: Remondini",
         pages="years 1095, 1147, 1189-90, 1202-04, 1248", language="Italian", tradition="Italy", genre="Chronology",
         census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="E1 1, E2 2, E3 3, C 4, L1 5 (Hénault six; the sixth not found in the OCR)",
         C="4", L1="5", highest_ordinal="5", organized_by="chronological abridgement (year entries)", scheme_family="other", signature_match="no",
         quote="Prima Crociata intimata nel Concilio di Clermont ... Quarta Crociata: Bonifacio Marchese di Monferrato Capo dell'Impresa ... Quinta Crociata. S. Lodovico parte per Terra Santa",
         how_verified="archive.org djvu text fetched in the container, 21 Dec 2026; page images not viewed",
         url="https://archive.org/details/bub_gb_aWSGlyZcG0sC", verification_level="full_text", title_page_checked="no",
         title_page_note="Title, place and date from archive.org metadata (In Venezia: Nella Stamperia Remondini, 1757)", research_pass="strand_c",
         notes="Hénault's six in Italian, fourteen years before Koch: 'Prima Crociata', 'seconda Crociata', 'terza Crociata', 'Quarta Crociata' (1202-04), 'Quinta Crociata' (1248). Tunis is told under 1270 without a number in the OCR (the French 'sixième et dernière' not found; OCR is poor). The earliest Italian Hénault in the record."),
]
CL = [
    (BI, "E1", "ordinal", "1", "Prima Bullionii, aliorumque Principum gloriosa", "summary § 3", {}),
    (BI, "R0002", "ordinal", "2", "Altera Welfonis, perfidia Alexii Comneni frustrata", "summary § 4", {"referent_text": "crusade of 1101"}),
    (BI, "E2", "ordinal", "3", "Tertia expeditio a Conrado III Imperatore, Ludovico VII. Galliae Rege suscepta", "summary § 7", {}),
    (BI, "E3", "ordinal", "4", "Suscepta igitur quarta expeditio a Friderico I. Imperatore, Leopoldo Austriaco, & Richardo Angliae Rege", "summary § 11", {}),
    (BI, "H6", "ordinal", "5", "Quinta expeditio pariter sine suo fructu; text: Caelestinus III. quintam expeditionem cruciatam urgebat (1195), mittente etiam Henrico", "summary § 14; body", {}),
    (BI, "C", "ordinal", "6", "In sexta, a Balduino, Dandalo suscepta expugnata Constantinopolis", "summary § 15", {}),
    (BI, "D", "ordinal", "7", "Septimam adornavit Andreas Rex Hungariae; body 'Septima dein expeditio suscepta est anno 1217. ab Andrea Rege Hungariae & Leopoldo Austriae Duce'", "summary § 17; body § 17", {}),
    (BI, "F", "ordinal", "8", "Octavam Fridericus II. Imperator, qui recepta Jerosolyma mox rediit", "summary § 18", {}),
    (BI, "L1", "ordinal", "9", "Nona decreta est in Concilio Lugdunensi I. suscepta a S. Ludovico", "summary § 19; body § 19", {}),
    (BI, "L2", "ordinal", "10", "Decimam denique idem Rex molitus est cum Eduardo Angliae Principe. At expugnata Carthagine obiit", "summary § 20", {"label": "last"}),
    (SA, "D", "ordinal", "4", "Collectis autem undique Italicis Crucesignatis, quarta expeditio facta est Anno MCCXVIII", "life of Henricus I Septala, c. p. 549", {}),
    (HE, "E1", "ordinal", "1", "Prima Crociata intimata nel Concilio di Clermont", "year 1095", {}),
    (HE, "E2", "ordinal", "2", "Il motivo di questa seconda Crociata era l'espugnazione di Edessa", "year 1147", {}),
    (HE, "E3", "ordinal", "3", "Filippo, e Riccardo mettono alla vela per la terza Crociata", "year 1190", {}),
    (HE, "C", "ordinal", "4", "Quarta Crociata: Bonifacio Marchese di Monferrato Capo dell'Impresa in luogo del Conte di Sciampagna", "years 1202-04", {}),
    (HE, "L1", "ordinal", "5", "Quinta Crociata. S. Lodovico parte per Terra Santa il Venerdì 12. di Giugno 1248", "year 1248", {}),
]
FTS = "archive.org full text (fts), container"
LOG = [
    (FTS, '"fünften Kreuzzug"; "fünfte Kreuzzug"; "fünften/fünfte Creutzzug"; "fünften Kreutzzug"', "1700-1771", "0 (of 321 hits for 'fünften Kreuzzug' overall, earliest 1782)", "all", "none before 1772"),
    (FTS, '"vierten Kreuzzug"; "vierte Kreuzzug"; "sechste Kreuzzug"; "siebente/siebenten Kreuzzug"; "vierten/sechsten Kreutzzug"; "vierten Creutzzug"', "1600-1771", "1; 0; 1; 0/1; 0; 0", "all",
     "only Broughton's Lexicon (1756), already coded (sa-de-1756-broughton-lexicon: H6 4, D+F 6, L1 7)"),
    (FTS, '"quinta expeditio"; "expeditio quinta"; "quintam expeditionem"; "quarta expeditio"; "sexta expeditio"', "before 1772", "24; 2; 8; 39; 10", "all",
     f"{BI} (Miraeus ten), {SA} (D 4); Besold 1636 and Miraeus 1638 already coded; the rest are Italian wars, Poland, Maccabees, Drake"),
    (FTS, '"quinta crociata"; "vijfde kruisvaart"', "before 1772", "1; 0", "all", f"{HE} (Hénault six, L1 5)"),
    (FTS, '"septième croisade"; "sixième croisade"', "1600-1771", "6; 8", "all", "Moréri editions (already coded as a family) and the Recueil des historiens (1738, a local 'sixième croisade' for Damietta); no Koch slots"),
    ("archive.org djvu text", "Maclaine's Mosheim, 1767 (4to, vol. 4) and 1768 (2nd ed., 8vo, vols. 2 and 5), chronological tables", "1767-1768", "3 volumes", "all",
     "the 1768 tables keep 'A Fifth Crusade' (Damietta) and 'The Fifth Crusade undertaken by Lewis IX' (double fifth unchanged); no row added"),
    ("archive.org djvu text", "Mosheim, Dell'istoria ecclesiastica antica e moderna (Italian, from Maclaine's English; 1769), 7 volumes on archive.org", "1769", "7 volumes", "all",
     "no 'quarta/quinta crociata'; Maclaine's tables not found in the volumes scanned"),
    ("archive.org djvu text", "Koch, Tableau des révolutions (1771), crusade passage re-read", "1771", "1", "pp. 64-65",
     "'On en compte proprement sept de ces sortes d'expéditions, entreprises en Orient'; no source; first crusade 'entreprise en 1096' (page image p. 64; an earlier OCR reading of 1095 was wrong)"),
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
key = lambda c: (c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_ID
for wid, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, ref, ctype, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    assert nxt <= LAST_ID, "claim id range exhausted"
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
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
