"""Strand F, 9 December 2026 (third part): Session 3 (f_chronicle, f_orders, f_calendar), tier 1, and three checks.

Same method as add_strand_f_2026_12_09b.py (ordScan over archive.org djvu text, mdzOrd over MDZ search-in-volume, page
images for every pre-1622 ordinal). Run after it; rerunnable. Then derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SF = DATA / "strand_f"
TODAY, CODER, SRC = "2026-12-09", "Claude", "strand_f"
IA = "https://iiif.archive.org/iiif/{id}${leaf}/full/,1600/0/default.jpg"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


G99, G99I = "sf-1599-genebrard-chronographia", "bub_gb_XggeA7_O46kC"
COP, COPI = "sf-1625-coppenstein-index", "10004145bsb"
WORKS = [dict(work_id=G99, label="Génébrard, Chronographiae libri quatuor (Lyon 1599)", author="Gilbert Génébrard (books III-IV augmented from Arnaud de Pontac)",
              work="Chronographiae libri quatuor ... hac postrema editione accuratius emendati ad annum 1599", edition="Lyon: Jean Pillehotte, 1599 ('postrema editio'); reprinted Lyon 1609",
              year_label="1599", year_sort="1599", place_publisher="Lyon: Jean Pillehotte", pages="pp. 616 (leaf 721), 632 (leaf 736), 646 (leaf 750)", language="Latin", tradition="France",
              genre="Chronology", census_frame="f_papal", enumerates="yes", numbering_shorthand="E2 3, E3 4, L1 5 (keyed to popes and councils)", highest_ordinal="5",
              organized_by="pontificates", scheme_family="other", signature_match="no",
              how_verified="archive.org djvu text (browser), ordinal scan; pp. 616, 632 and 646 viewed on the page images", url=f"https://archive.org/details/{G99I}",
              verification_level="full_text", title_page_checked="yes_ocr", title_page_note="Title (OCR): 'Gilberti Genebrardi ... Aquensis Archiepiscopi, Chronographiae libri quatuor ... hac postrema editione accuratius emendati ad annum 1599'; archive.org: 'apud Ioannem Pillehotte, sub signo nominis Iesu'",
              research_pass=SRC,
              notes="All three ordinals in one edition, on the page images. P. 616 (Eugene III): 'Hinc vterque cum magno exercitu in terram sanctam profectus est, tempore Balduinorum. Illa fuit tertia expeditio contra Turcas. Tyri. libro 16, cap. 18.' and 'Bellum ergo sacrum tertium Eugenij tempore'. P. 632 (Clement III): 'quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt ... Palmer. in Chron. Gagui. lib. 6. Blond. 6. dec. 2.' P. 646 (Innocent IV, the thirteenth general council, Lyon 1245): 'Fuit etiam actum de recuperanda terra Sancta D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis'. The 1580 numeral '3.' is written out as 'tertia'; Pontac's 1567 Louis IX fifth, not found in 1580 at OCR level, is here. The second (1101) is not named. The series is the 1561 Estat's and Miraeus's first five slots minus Miraeus's 5-8 (Henry VI, 1202-04, Damietta, Frederick II): Miraeus 1622 has 1 E1, 2 1101, 3 E2, 4 E3, then H6 5 ... L1 9.")]

NEG = dict(enumerates="no", scheme_family="none", signature_match="no", verification_level="full_text", title_page_checked="no", research_pass=SRC)
ia = lambda i: f"https://archive.org/details/{i}"
mdz = lambda i: f"https://www.digitale-sammlungen.de/en/view/{i}"
AO = "archive.org djvu text (browser), ordinal-near-unit-noun scan ({})"
SIV = "MDZ IIIF search-in-volume for unit nouns ({}), ordinal within 45 characters before or 30 after"
NEGS = [  # work_id, label, author, year, place, lang, tradition, genre, frame, how, url, note
    ("sf-1493-schedel-liber-chronicarum", "Hartmann Schedel, Liber chronicarum (Nuremberg 1493)", "Hartmann Schedel", "1493", "Nuremberg: Anton Koberger", "Latin", "Germany", "Chronology", "f_chronicle", AO.format("la"), ia("A335107"), "No numbered crusade."),
    ("sf-1557-carion-chronicorum", "Carion, Chronicorum libri tres (Latin, 1557)", "Johann Carion; Philipp Melanchthon", "1557", "", "Latin", "Germany", "Chronology", "f_chronicle",
     AO.format("la") + "; also the German Chronica of 1532 (chronica00cari) and the Melanchthon-Peucer Chronica in German (1569, MDZ bsb11196700, search-in-volume)", ia("bub_gb_Xa5SWwAucDIC"),
     "No numbered crusade; 'der erst zug Antiochi gen Jerusalem' is Antiochus IV. The 'twelve' credited to Carion and Bullinger is still not found."),
    ("sf-1562-gilles-annales", "Nicole Gilles, Annales et croniques de France (1562 edition)", "Nicole Gilles; continuators", "1562", "Paris", "French", "France", "History", "f_chronicle", AO.format("fr"), ia("bub_gb_G94hB9w7WwoC"), "No numbered crusade."),
    ("sf-1572-haillan-estat", "Bernard de Girard du Haillan, De l'estat et succez des affaires de France (1572)", "Bernard de Girard du Haillan", "1572", "Paris", "French", "France", "History", "f_chronicle",
     AO.format("fr") + "; his Histoire generale des roys de France (1615, MDZ bsb10327812) by search-in-volume", ia("bub_gb_xk_MD9LCvr0C"),
     "No series: 'Godefroy de Buillon & les autres du premier voyage', and Louis IX's 'premier voyage' (relative)."),
    ("sf-1577-holinshed-chronicles", "Holinshed, Chronicles of England, Scotland and Ireland (London 1577)", "Raphael Holinshed", "1577", "London", "English", "Britain", "History", "f_chronicle",
     AO.format("en") + "; also the 1587 edition", ia("bim_early-english-books-1475-1640_the-firste-volume-of-the_r-holinshed_1577"), "No numbered crusade (the 'generall passage' noted on 8 December is unnumbered)."),
    ("sf-1580-stow-chronicles", "John Stow, The Chronicles of England (London 1580)", "John Stow", "1580", "London", "English", "Britain", "History", "f_chronicle", AO.format("en") + "; also the Annales of 1592",
     ia("bim_early-english-books-1475-1640_the-chronicles-of-englan_stow-john_1580"), "No numbered crusade."),
    ("sf-1646-mezeray-histoire", "Mézeray, Histoire de France depuis Faramond (Paris 1646)", "François Eudes de Mézeray", "1646", "Paris", "French", "France", "History", "f_chronicle", AO.format("fr"), ia("bub_gb_QcjJcBvR7WcC"),
     "No numbered crusade (as Strand E found for the later editions)."),
    ("sf-1634-petau-rationarium", "Denis Pétau, Rationarium temporum (Paris 1634)", "Denis Pétau SJ", "1634", "Paris", "Latin", "France", "Chronology", "f_chronicle", AO.format("la"), ia("bub_gb_CX5fkOTIGSsC"), "No numbered crusade."),
    ("sf-1531-franck-chronica", "Sebastian Franck, Chronica, Zeytbuch und Geschychtbibel (Strasbourg 1531)", "Sebastian Franck", "1531", "Strasbourg", "German", "Germany", "Chronology", "f_chronicle",
     SIV.format("de") + "; his Germaniae chronicon (1539) on archive.org by the scan", mdz("bsb11196826"), "No numbered crusade; 'der ander zug' of Barbarossa's Italian wars only."),
    ("sf-1621-dupleix-histoire", "Scipion Dupleix, Histoire generale de France (Paris 1621)", "Scipion Dupleix", "1621", "Paris", "French", "France", "History", "f_chronicle", AO.format("fr"), ia("bub_gb_-cT41GSS4_wC"),
     "No numbered crusade (the first volume; later volumes not read)."),
    ("sf-1620-calvisius-opus", "Seth Calvisius, Opus chronologicum (Frankfurt 1620)", "Seth Calvisius", "1620", "Frankfurt", "Latin", "Germany", "Chronology", "f_chronicle", SIV.format("la"), mdz("bsb10321518"), "No numbered crusade."),
    ("sf-1561-funck-chronologia", "Johann Funck, Chronologia (1561)", "Johann Funck", "1561", "", "Latin", "Germany", "Chronology", "f_chronicle", SIV.format("la"), mdz("bsb00088969"),
     "Weak negative: one hit for any unit noun (thin text layer)."),
    ("sf-1557-sleidan-quatre-empires", "Sleidan, Trois livres des quatre empires souverains (French, 1557)", "Johannes Sleidan", "1557", "", "French", "Germany", "Chronology", "f_chronicle", SIV.format("fr"), mdz("bsb10176323"), "No numbered crusade."),
    ("sf-1594-bosio-istoria", "Giacomo Bosio, Dell'istoria della sacra religione et ill.ma militia di San Giovanni Gierosolimitano (Rome 1594-1602)", "Giacomo Bosio", "1594", "Rome", "Italian", "Italy", "History", "f_orders",
     AO.format("it") + "; parts 1-2 (1594) and 3 (1602), and the French of 1629 (hin-wel-all-00001966-001)", ia("BosioDellIstoriaDellaSacraReligioneEtIllustrissimaGierosolomitanaparte12"),
     "No numbered crusade; 'primo viaggio', 'seconda Impresa del Pignone' are galley voyages and sixteenth-century actions."),
    ("sf-1581-pantaleon-johannitarum", "Heinrich Pantaleon, Militaris ordinis Johannitarum ... historia (Basel 1581)", "Heinrich Pantaleon", "1581", "Basel", "Latin", "Switzerland", "History", "f_orders", AO.format("la"), ia("bub_gb_MHhsFUgJpEEC"), "No numbered crusade."),
    ("sf-1566-sansovino-cavalieri", "Francesco Sansovino, Origine de' cavalieri (Venice 1566)", "Francesco Sansovino", "1566", "Venice", "Italian", "Italy", "History", "f_orders", AO.format("it") + "; also the 1583 edition", ia("bub_gb_ZsUotBm1VsYC"), "No numbered crusade."),
    ("sf-1627-bremond-relation", "Placide de Brémond, Relation (1627)", "Placide de Brémond", "1627", "", "French", "France", "Other", "f_orders", AO.format("fr"), ia("relationduperepl00brmo"), "No numbered crusade (a short text)."),
    ("sf-1668-mendo-ordinibus", "Andrés Mendo, De ordinibus militaribus disquisitiones (Lyon 1668)", "Andrés Mendo SJ", "1668", "Lyon", "Latin", "Spain", "Other", "f_orders", SIV.format("la"), mdz("bsb10329138"),
     "No numbered crusade ('Bulla Cruciata' only). Named by Schoonebeek 1697 among his authorities."),
    ("sf-1495-privilegia-sjohannis", "Privilegia ordinis sancti Johannis Hierosolymitani (after 1495)", "Knights of St John", "1495", "", "Latin", "Italy", "Other", "f_orders", SIV.format("la"), mdz("bsb00075716"), "No unit noun found at all."),
    ("sf-1586-baronius-martyrologium", "Baronius, Martyrologium Romanum with notes (Rome 1586)", "Cesare Baronio", "1586", "Rome", "Latin", "Italy", "Church history", "f_calendar", AO.format("la") + "; also Antwerp 1589", ia("bub_gb_X7tqlVAPFhkC"),
     "No numbered crusade ('cruciati' of martyrs only)."),
    ("sf-1550-eber-calendarium", "Paul Eber, Calendarium historicum (Wittenberg 1550)", "Paul Eber", "1550", "Wittenberg", "Latin", "Germany", "Chronology", "f_calendar", AO.format("la"), ia("bub_gb_D1s8AAAAcAAJ"), "No numbered crusade."),
    ("sf-1613-ferrari-catalogus", "Filippo Ferrari, Catalogus sanctorum Italiae (Milan 1613)", "Filippo Ferrari", "1613", "Milan", "Latin", "Italy", "Church history", "f_calendar", AO.format("la"), ia("bub_gb_mdIm5f7sf1MC"), "No numbered crusade."),
    ("sf-1595-molanus-natales", "Johannes Molanus, Natales sanctorum Belgii (Louvain 1595)", "Johannes Molanus", "1595", "Louvain", "Latin", "Southern Netherlands", "Church history", "f_calendar", SIV.format("la"), mdz("bsb11288210"),
     "No numbered crusade: 'ipsa expeditio Cruciata est vocata' (canvas 344), Godfrey's 'expeditio' (646)."),
    ("sf-1637-saussay-martyrologium", "Andreas du Saussay, Martyrologium Gallicanum (Paris 1637)", "Andreas du Saussay", "1637", "Paris", "Latin", "France", "Church history", "f_calendar", SIV.format("la"), mdz("bsb10637097"),
     "No series: 'expeditio altera S. Ludouici' (canvas 1617) is Louis IX's second (relative)."),
    ("sf-1552-beuther-ephemeris", "Michael Beuther, Ephemeris historica (1552)", "Michael Beuther", "1552", "", "Latin", "Germany", "Chronology", "f_calendar", SIV.format("la"), mdz("bsb10173082"), "Weak negative: one hit for any unit noun."),
    ("sf-1515-usuard-martyrologium", "Martyrologium Usuardi (1515)", "Usuard", "1515", "", "Latin", "France", "Church history", "f_calendar", SIV.format("la"), mdz("bsb00006186"), "Weak negative: one hit for any unit noun. Molanus's edition (1568, 1583) not found."),
]
for wid, lab, au, yr, pl, lang, tr, gen, fr, how, url, note in NEGS:
    WORKS.append(dict(work_id=wid, label=lab, author=au, year_label=yr, year_sort=yr, place_publisher=pl, language=lang, tradition=tr, genre=gen, census_frame=fr,
                      how_verified=how, url=url, notes=note, **NEG))

I = lambda i, leaf, page: [("narrative", page, "yes", IA.format(id=i, leaf=leaf))]
CL = [
    (G99, "main", "E2", "ordinal", "3", "Illa fuit tertia expeditio contra Turcas", "p. 616 (leaf 721)", {"notes": "also 'Bellum ergo sacrum tertium Eugenij tempore'"}, I(G99I, 721, "p. 616"), "expeditio", "pope"),
    (G99, "main", "E3", "ordinal", "4", "quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt", "p. 632 (leaf 736)", {}, I(G99I, 736, "p. 632"), "expeditio", "pope"),
    (G99, "main", "L1", "ordinal", "5", "D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis", "p. 646 (leaf 750)", {"notes": "council of Lyon (1245), under Innocent IV"}, I(G99I, 750, "p. 646"), "expeditio", "ordinal+name"),
    (COP, "main", "", "ordinal", "1", "Papa adornat Expeditionem Ierosolymitanam I. contra Saracenos & Northmannos, inuitatque ad eam literis Principes Imperij", "p. 249 (leaf 258)",
     {"referent_text": "Gregory VII's planned expedition (1074)", "notes": "under 1073-74; the 'I.' read on the page image"}, I(COPI, 258, "p. 249"), "Expeditio Ierosolymitana", "ordinal"),
    (COP, "main", "", "ordinal", "2", "Instituta altera Expeditio Cruciata frequentat victorias", "under 1101 (text offset 0.857; OCR)", {"referent_text": "crusade of 1101", "notes": "'altera' set against the 'I.' of Gregory VII's plan; Urban II's expedition is not numbered"},
     [("narrative", "offset 0.857", "no", "")], "Expeditio Cruciata", "ordinal"),
]
ATTRS = [(G99, "FP06", "chronology_table", "scholars", "catholic", "no", "Lyon reissue; Génébrard archbishop of Aix")]

# ================================================================ apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
for w in works:
    if w["work_id"] == COP and w["enumerates"] == "no":
        w.update(enumerates="partial", scheme_family="other", numbering_shorthand="Gregory VII's planned expedition 'I.', 1101 'altera'", highest_ordinal="2", pages="p. 249 (leaf 258 of 10004145bsb)",
                 how_verified=w["how_verified"] + "; p. 249 viewed on the page image (copy 10004145bsb)",
                 notes="[2026-12-09c] Coded: 'Papa adornat Expeditionem Ierosolymitanam I. contra Saracenos & Northmannos' (Gregory VII, 1074; image) and 'Instituta altera Expeditio Cruciata' (1101; OCR). Urban II's expedition of 1096 is described ('Suadet & indicit Sacrum bellum, seu Expeditionem cruciatam') but not numbered. A count that starts from Gregory VII's plan; after 1622.")
    if w["work_id"] == "sf-1580-genebrard-chronographia" and "1599" not in w["notes"]:
        w["notes"] += " | [2026-12-09c] The Lyon 1599 edition (sf-1599-genebrard-chronographia) has all three, E2 3, E3 4 and L1 5."
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c): c for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
ids = []
for wid, count, exp, ctype, ordinal, phrase, loc, extras, loci, unit, mode in CL:
    k = (wid, count, exp, ctype, ordinal, extras.get("referent_text", ""))
    if k in existing:
        c = existing[k]
    else:
        c = {col: "" for col in ccols}
        c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
                 evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
        c.update(extras)
        claims.append(c)
        existing[k] = c
        nxt += 1
    ids.append((c["claim_id"], loci, unit, mode))
write(DATA / "claims.csv", ccols, claims)

lcols, lrows = read(SF / "claim_loci.csv")
lk = {(r["claim_id"], r["locus"]) for r in lrows}
acols, arows = read(SF / "claim_attrs.csv")
ak = {r["claim_id"] for r in arows}
for cid, loci, unit, mode in ids:
    for locus, page, img, url in loci:
        if (cid, locus) not in lk:
            lrows.append(dict(claim_id=cid, locus=locus, page=page, image_checked=img, image_url=url))
            lk.add((cid, locus))
    if cid not in ak:
        arows.append(dict(claim_id=cid, unit_term=unit, naming_mode=mode))
        ak.add(cid)
write(SF / "claim_loci.csv", lcols, lrows)
write(SF / "claim_attrs.csv", acols, arows)

tcols, trows = read(SF / "work_attrs.csv")
tk = {r["work_id"] for r in trows}
for wid, fid, reg, aud, conf, ranks, note in ATTRS:
    if wid not in tk:
        trows.append(dict(work_id=wid, frame_id=fid, register=reg, audience=aud, confession=conf, division_match="n/a", prior_known="no", ranks=ranks,
                          notes="coded 2026-12-09 from title, imprint and author before reading; " + note))
write(SF / "work_attrs.csv", tcols, trows)

fcols, frows = read(SF / "frame.csv")
NR = "not_reached"
READ = {"FC01": ("sf-1493-schedel-liber-chronicarum", "read"), "FC02": ("sf-1544-nauclerus-chronica", "read"), "FC03": ("sf-1557-carion-chronicorum", "read"), "FC04": ("sf-1561-funck-chronologia", "partial"),
        "FC05": ("sf-1557-sleidan-quatre-empires", "partial"), "FC06": ("sf-1562-gilles-annales", "read"), "FC07": ("sf-1572-haillan-estat", "read"), "FC08": ("sf-1577-holinshed-chronicles", "read"),
        "FC09": ("sf-1580-stow-chronicles", "read"), "FC11": ("sf-1646-mezeray-histoire", "read"), "FC12": ("sf-1634-petau-rationarium", "read"), "FC13": ("sf-1620-calvisius-opus", "read"),
        "FC14": ("sf-1531-franck-chronica", "read"), "FC15": ("sf-1621-dupleix-histoire", "partial"), "FP06": (G99, "read"),
        "FO01": ("sf-1594-bosio-istoria", "read"), "FO02": ("sf-1495-privilegia-sjohannis", "partial"), "FO03": ("", NR), "FO04": ("", NR), "FO05": ("sf-1668-mendo-ordinibus", "read"),
        "FO08": ("sf-1581-pantaleon-johannitarum", "read"), "FO09": ("sf-1566-sansovino-cavalieri", "read"), "FO14": ("sf-1627-bremond-relation", "read"), "FO19": ("", NR), "FO20": ("sf-1594-bosio-istoria", "read"),
        "FK01": ("sf-1515-usuard-martyrologium", "partial"), "FK02": ("sf-1586-baronius-martyrologium", "read"), "FK03": ("sf-1595-molanus-natales", "read"), "FK04": ("sf-1613-ferrari-catalogus", "read"),
        "FK05": ("sf-1637-saussay-martyrologium", "read"), "FK06": ("sf-1550-eber-calendarium", "read"), "FK07": ("sf-1552-beuther-ephemeris", "partial")}
for r in frows:
    if r["frame_id"] in READ:
        ex, st = READ[r["frame_id"]]
        if ex:
            r["existing_work_ids"] = ";".join(dict.fromkeys([x for x in (r["existing_work_ids"].split(";") + ex.split(";")) if x]))
        r["status"] = st
        tag = "[2026-12-09c] Session 3; see notes/findings/2026-12-09-strand-f-session-3.md"
        if tag not in r["notes"]:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + tag
write(SF / "frame.csv", fcols, frows)
print("works", len(works), "claims", len(claims))
