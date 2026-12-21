"""Koch's milieu and before (15 December 2026, night): Mosheim's Latin Institutiones (1755) and its two German
translations (1772), Pfeffel's Abrégé (1754). Negative searches for Schöpflin, Gatterer, Schröckh, Pfeffel 1758/1761,
Dacier 1810, Ameilhon. Run after add_pre_koch_sweep_2026_12_15.py. Findings: notes/findings/2026-12-15-pre-koch-sweep.md
(section 'Koch's milieu'). Rerunnable. MIT License.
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


ML = "sc-1755-mosheim-institutiones-latin"
MS = "sc-1772-mosheim-schlegel-kg-2"
ME = "sc-1772-mosheim-einem-kg-4"
PF = "sc-1754-pfeffel-abrege"
CENT = ("Century-relative ordinal: Mosheim's history is arranged by centuries, and in saec. XIII the count starts again "
        "('Primam ... Alteram'), so C is the first and D the second crusade of that century, not of the series.")
W = [
    dict(work_id=ML, label="Mosheim, Institutionum historiae ecclesiasticae antiquae et recentioris libri IV (Helmstedt 1755)",
         author="Johann Lorenz von Mosheim",
         work="Institutionum historiae ecclesiasticae antiquae et recentioris libri quatuor, ex ipsis fontibus insigniter emendati",
         edition="final Latin edition (earlier forms 1726, 1737-41)", year_label="1755", year_sort="1755",
         place_publisher="Helmstedt: Weygand (BSB copy: Helmstedt and Leipzig, Weygand and Breitkopf)", pages="445, 492-494",
         language="Latin", tradition="Germany", genre="Church history", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E2 2, E3 3; saec. XIII starts again: C 'Primam', D 'Alteram' (century-relative); F, L1 unnumbered",
         highest_ordinal="3", organized_by="running text and margins", scheme_family="other", signature_match="no",
         quote="Inchoabat tertiam expeditionem sacram FRIDERICUS I. ... Primam expeditionem INNOCENTIUS III. imperabat ... Alteram expeditionem sacram A. MCCXVII. sub HONORIO III. Pontifice, Itali et Germani iunctis copiis suscipiebant",
         how_verified="MDZ page images (IIIF) of pp. 445, 492, 493, read in Claude in Chrome, 15 Dec 2026; index via MDZ full text",
         url="https://www.digitale-sammlungen.de/en/view/bsb10005172", verification_level="full_text", title_page_checked="yes",
         title_page_note="Helmstadii, Lipsiae: Weygand, Officina Breitkopfia, 1755 (MDZ record; title page image seen)",
         research_pass="strand_c",
         notes="The Latin behind Maclaine (1765) and the two German translations (1772). Saec. XII, c. I §§ IX-XI (p. 445): 'secundi huius belli sacri', 'secundae expeditionis cruciatae', 'Inchoabat tertiam expeditionem sacram FRIDERICUS I.', margin 'Tertia Expeditio cruciata'. Saec. XIII, pars I, c. I § III (p. 492, margin 'Expeditiones cruciatae'): 'Primam expeditionem INNOCENTIUS III. imperabat', then the capture of Constantinople; § IV (p. 493, margin 'Altera expeditio sacra'): 'Alteram expeditionem sacram A. MCCXVII. sub HONORIO III.'; § V (margin 'Reliquarum expeditionum historia ordine exponitur'): Frederick II, then Theobald and Richard of Cornwall, then 'Ludovici IX. expeditio' (p. 494), all unnumbered. Index: 'Honorius III. ... sub eo altera expeditio cruciata suscipitur 493'. So Mosheim does not number past the Third in the series; in the thirteenth century he counts afresh. Read as a running count, his sequence of separately told expeditions (C, D, F, L1) is the modern 4-7 that Maclaine's tables (1765: C 4, D 5) and Koch (1771: C 4, D 5, F 6, L1 7) print. Whether Koch took it from Mosheim is not shown. 'Altera' is read as 'the second' here because it follows 'Primam' (schema-oddities 20) and both German translators render it so. Other copies on MDZ: an Augsburg copy of 1755 and two BSB copies of the 1764 reprint (not read)."),
    dict(work_id=MS, label="Mosheim, Vollständige Kirchengeschichte des Neuen Testaments, ed. Schlegel, vol. 2 (1772)",
         author="Johann Lorenz von Mosheim; tr. and ed. Johann Rudolph Schlegel",
         work="Vollständige Kirchengeschichte des Neuen Testaments, aus dessen gesammten größern Werken ... vermehret und bis auf die neuern Zeiten fortgesetzet, vol. 2",
         year_label="1772", year_sort="1772", place_publisher="Heilbronn (imprint not read; Schlegel's edition)", volume="2", pages="635-639",
         language="German", tradition="Germany", genre="Church history", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E3 3 (margin); saec. XIII: C 'erste', D 'zweyte' (century-relative)", highest_ordinal="3",
         organized_by="running text and margins", scheme_family="other", signature_match="no",
         quote="Den ersten Creutzzug befahl Innocentius III ... Den zweyten Creutzzug unternahmen im J. 1217. ... dem Papst Honorius III. die Italiäner und Teutschen gemeinschaftlich",
         how_verified="archive.org djvu text of the BSB scans (browser), 15 Dec 2026", url="https://archive.org/details/10026430bsb",
         verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Schlegel's German Mosheim renders 'Primam ... Alteram' as 'Den ersten ... Den zweyten Creutzzug', with the margins 'Creutzzüge', 'Zweyter Creutzzug' (1217) and 'Geringere Creutzzüge' (1239, 1240). The twelfth-century margin 'Dritter Creutzzug' is in the second BSB copy of the same volume (10026441bsb). OCR only. The same edition's chronological tables (vol. 4, 1780; sc-1780-mosheim-schlegel-tafeln) use Moréri slots instead: the translator's tables and the translated text disagree."),
    dict(work_id=ME, label="Mosheim, Vollständige Kirchengeschichte des Neuen Testaments, tr. von Einem, part 4 (1772)",
         author="Johann Lorenz von Mosheim; tr. Johann August Christoph von Einem",
         work="Vollständige Kirchengeschichte des Neuen Testaments, part 4, with Archibald Maclaine's notes to the English translation",
         year_label="1772", year_sort="1772", place_publisher="Leipzig (imprint not read)", volume="4", pages="423-439; index",
         language="German", tradition="Germany", genre="Church history", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E3 3 (index); saec. XIII: C 'erste', D 'andere' (century-relative)", highest_ordinal="3",
         organized_by="running text, contents and index", scheme_family="other", signature_match="no",
         quote="Innocentius ... III. 336. 358 ordnet den ersten Kreuzzug im 12. Jahrhundert an 432",
         how_verified="archive.org djvu text of the BSB scan (browser); index page image MDZ bsb10026416 scan 927, 15 Dec 2026",
         url="https://www.digitale-sammlungen.de/en/view/bsb10026416", verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Von Einem's translation says the century-relative count outright. Contents of saec. XIII: '§ 132 Der erste und andere Kreuzzug. § 133 Die Geschichte der übrigen Kreuzzüge nach der Ordnung. Ludwigs IX. Kreuzzug'. Text: 'Den andern Kreuzzug unternahmen im Jahr 1217'. Index (image): 'Innocentius ... III. ... ordnet den ersten Kreuzzug im 12. Jahrhundert an 432' (p. 432 is in the thirteenth century; '12.' as printed), 'Honorius ... III. R. P. nimmt den andern Kreuzzug vor 435', and 'Friedrich I. Kaiser, macht den dritten heil. Kreuzzug, 272' (OCR). The title advertises Maclaine's notes, but not his tables' C 4 / D 5."),
    dict(work_id=PF, label="Pfeffel, Abrégé chronologique de l'histoire et du droit public d'Allemagne (Paris 1754), index",
         author="Christian Friedrich Pfeffel von Kriegelstein",
         work="Abrégé chronologique de l'histoire et du droit public d'Allemagne", edition="1st ed.",
         year_label="1754", year_sort="1754", place_publisher="Paris (imprint not read)", pages="index s.v. Croisade",
         language="French", tradition="France", genre="Chronology", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3 (index); H6 and F named", highest_ordinal="3", organized_by="index",
         scheme_family="other", signature_match="no",
         quote="Croisade première, 145. seconde, 176. troisième, 192. de Henri VI, 198. de Frédéric II, 216.",
         how_verified="archive.org djvu text (browser), 15 Dec 2026; two-column index OCR, interleaving resolved by page order",
         url="https://archive.org/details/bub_gb_AtBBnQsQvJYC", verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Pfeffel was Schöpflin's pupil at Strasbourg, as Koch was. His imperial chronology numbers three crusades in the index and then names Henry VI's and Frederick II's (the index OCR reads 'de H nrt VU'). The running text numbers only 'la première croisade'. The 1758 edition (abrgchronologiq00conggoog), the German Chronologischer Auszug (1761; index: 'Kreuzzug, Erster ... Conrads III. ... Friedrichs I. ... Friedrichs II.') and the 1776-77 Nouvel abrégé number only the first. Not Koch's source for 4-7."),
]
CL = [
    (ML, "E2", "ordinal", "2", "Igitur secundi huius belli sacri ... per infelicem secundae expeditionis cruciatae exitum", "saec. XII, c. I §§ IX-X, p. 445 (page image)", {}),
    (ML, "E3", "ordinal", "3", "Inchoabat tertiam expeditionem sacram FRIDERICUS I. cognomine BARBAROSSA; margin 'Tertia Expeditio cruciata'", "saec. XII, c. I § XI, p. 445 (page image)", {}),
    (ML, "C", "relative", "1", "Primam expeditionem INNOCENTIUS III. imperabat: at pauci Europaei iussis eius obtemperabant", "saec. XIII, pars I, c. I § III, p. 492 (page image)", {"notes": CENT}),
    (ML, "D", "relative", "2", "Alteram expeditionem sacram A. MCCXVII. sub HONORIO III. Pontifice, Itali et Germani iunctis copiis suscipiebant; margin 'Altera expeditio sacra'", "saec. XIII, pars I, c. I § IV, p. 493 (page image)", {"notes": CENT}),
    (ML, "F", "unnumbered", "", "§ V, margin 'Reliquarum expeditionum historia ordine exponitur': Frederick II's expedition told without a number", "saec. XIII, pars I, c. I § V, pp. 493-494", {}),
    (ML, "L1", "unnumbered", "", "margin 'Ludovici IX. expeditio'", "p. 494 (MDZ full text)", {}),
    (MS, "E3", "ordinal", "3", "margin 'Dritter Creutzzug'", "vol. 2, twelfth century (copy 10026441bsb, OCR)", {}),
    (MS, "C", "relative", "1", "Den ersten Creutzzug befahl Innocentius III ... aber wenige Europäer gehorchten seinem Befehl", "vol. 2, saec. XIII § 3, pp. 635-636 (OCR)", {"notes": CENT}),
    (MS, "D", "relative", "2", "Den zweyten Creutzzug unternahmen im J. 1217. ... dem Papst Honorius III. die Italiäner und Teutschen gemeinschaftlich; margin 'Zweyter Creutzzug'", "vol. 2, saec. XIII § 4, p. 637 (OCR)", {"notes": CENT}),
    (MS, "F", "unnumbered", "", "Friedrich II. ... folgte erst im J. [1228]", "vol. 2, saec. XIII § 5, p. 638 (OCR)", {}),
    (ME, "E3", "ordinal", "3", "Friedrich I. Kaiser, macht den dritten heil. Kreuzzug, 272", "part 4, index (OCR)", {}),
    (ME, "C", "relative", "1", "Innocentius ... III. ... ordnet den ersten Kreuzzug im 12. Jahrhundert an 432", "part 4, index (page image, scan 927); text p. 432", {"notes": CENT + " The index says so: 'den ersten Kreuzzug im 12. [sic] Jahrhundert'."}),
    (ME, "D", "relative", "2", "Den andern Kreuzzug unternahmen im Jahr 1217. unter dem Pabst Honorius ...; index 'Honorius ... III. R. P. nimmt den andern Kreuzzug vor 435'", "part 4, saec. XIII § 132, p. 435 (OCR; index page image)", {"notes": CENT}),
    (ME, "L1", "unnumbered", "", "Ludwigs IX. Kreuzzug, und dessen Erneurung", "part 4, contents of saec. XIII, § 133 (OCR)", {}),
    (PF, "E1", "ordinal", "1", "Croisade première, 145.", "index s.v. Croisade (OCR)", {}),
    (PF, "E2", "ordinal", "2", "seconde, 176.", "index s.v. Croisade (OCR)", {}),
    (PF, "E3", "ordinal", "3", "troisième, 192.", "index s.v. Croisade (OCR)", {}),
    (PF, "H6", "unnumbered", "", "de Henri VI, 198. (OCR 'de H nrt VU')", "index s.v. Croisade (OCR)", {}),
    (PF, "F", "unnumbered", "", "de Frédéric II, 216.", "index s.v. Croisade (OCR)", {}),
]
LOG = [
    ("MDZ full text and page images", "Mosheim, Institutionum historiae ecclesiasticae (1755), in-book search 'expeditio', 'Damiatam', 'MCLXXXIX', 'MCXLVII'", "1755", "13; 2; 1; 4", "all",
     f"{ML}: E2, E3 numbered; saec. XIII 'Primam ... Alteram' (century-relative)"),
    ("archive.org djvu text", "Mosheim German: von Einem (Leipzig 1769-78) and Schlegel (Heilbronn 1770-80) volumes, 15 BSB scans scanned for crusade words with ordinals", "1769-1780", "15 volumes", "all",
     f"{MS}; {ME}"),
    ("archive.org djvu text", "Pfeffel, Abrégé chronologique (1754, 1758), Chronologischer Auszug (1761), Nouvel abrégé (1776)", "1754-1776", "4 items", "all",
     f"{PF}; later editions number only the first crusade"),
    ("archive.org djvu text", "Schöpflin, Alsatia illustrata (1751, 1761), Historia Zaringo-Badensis (1763-66, 5 vols), Opera oratoria (1769); Voltaire, Annales de l'Empire (Colmar 1753)", "1751-1769", "10 items", "all",
     "no crusade ordinals (Schöpflin hardly mentions the crusades; Voltaire names them only)"),
    ("archive.org djvu text", "Gatterer, Handbuch der Universalhistorie (1761, 1764), Abriß der Universalhistorie (1765), Einleitung in die synchronistische Universalhistorie (1771), Versuch einer allgemeinen Weltgeschichte (1792), Kurzer Begriff der Weltgeschichte (1785)", "1761-1792", "7 items", "all",
     "only 'den ersten Kreuzzug'; Gatterer's Synopsis historiae universalis (1766) not found on archive.org or MDZ"),
    ("archive.org djvu text", "Schröckh, Lehrbuch der allgemeinen Weltgeschichte (1777), Allgemeine Weltgeschichte für Kinder (1782-84)", "1777-1784", "4 items", "all",
     "only 'Erster Kreuzzug'; se-1797-schroeckh-kg-25 already has E1-E3"),
    ("archive.org full text (fts)", '"cinquième/sixième/septième/huitième croisade"; "fifth/sixth/seventh crusade"; "fünfte/fünften/sechste/siebente Kreuzzug"', "1771-1800", "17; 10; 5; 0; 44; 35; 27; 8; 6; 2; 0", "titles",
     "almost all already coded (d'Éon, Condillac, Blair, Gibbon, Herder, Pütter, Mosheim-Maclaine, Méhégan-en, EB 1778); not coded: Hurd, New Universal History of Religious Rites (1780), 'The fourth crusade was in 1195, by the emperor Henry VI' and 'The fifth ... 1198 ... Innocent III' (Moréri slots in English)"),
    ("archive.org djvu text", "Dacier, Rapport historique sur les progrès de l'histoire et de la littérature ancienne depuis 1789 (1810)", "1810", "1", "all 'croisade' and 'prix/concours' passages",
     "no crusade ordinal; the 1806-08 crusade prize is not mentioned; it notes Ameilhon's t. 25-26 of the Bas-Empire continuation (to John VIII Palaiologos)"),
    ("archive.org advancedsearch + djvu text", "Le Beau/Ameilhon, Histoire du Bas-Empire, continuation volumes (1781-1811); Saint-Martin ed. 1824-30 vols", "1781-1830", "5 scanned", "all",
     "Ameilhon's own volumes not on archive.org; the Saint-Martin volumes reached have no crusade words; Lemoine 1808 and Regenbogen 1809 not on archive.org"),
]
NOTE_TAG = "[2026-12-15 M]"
NOTE_MAC = (f" | {NOTE_TAG} Mosheim's Latin (1755, page images) numbers only to the Third and then counts the thirteenth century "
            "afresh: 'Primam expeditionem Innocentius III. imperabat' (C), 'Alteram expeditionem sacram A. MCCXVII' (D). Maclaine's "
            "text renders 'Alteram' as 'Another sacred expedition'; his tables turn the century's first and second into a running "
            "'Fourth' and 'Fifth' (sc-1755-mosheim-institutiones-latin).")

wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
for w in works:
    if w["work_id"] == "se-1765-maclaine-mosheim" and NOTE_TAG not in w["notes"]:
        w["notes"] += NOTE_MAC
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
