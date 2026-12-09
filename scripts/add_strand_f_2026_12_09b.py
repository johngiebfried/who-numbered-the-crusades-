"""Strand F, 9 December 2026 (second part): Session 1 close-out and Session 2 (f_turk, f_sources), tier 1.

Reads in the browser: archive.org djvu text (an ordinal-near-unit-noun scan in six languages, scripts/browser/strand_f.js
ordScan) and IIIF page images; MDZ IIIF search-in-volume (unit nouns, ordinal in the 45 characters before or the 30 after).
Run after add_strand_f_2026_12_09.py; rerunnable. Then build_strand_f_sweep_hits.py, derive_from_claims.py, validate.py.
MIT License.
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


PON, PONI = "sf-1567-pontac-chronographia", "bub_gb_CIySjLjLUdgC"
GEN, GENI = "sf-1580-genebrard-chronographia", "bub_gb_IyxXbMFyflEC"
NEG8, NEG8I = "sf-1658-negri-prima-crociata", "bub_gb_7yabADHeAHYC"
GRE = "sf-1605-gretser-de-cruce-3"

WORKS = [
    dict(work_id=PON, label="Génébrard and Pontac, Chronographia in duos libros distincta (Paris 1567)", author="Arnaud de Pontac (the posterior book); Gilbert Génébrard (the prior book)",
         work="Chronographia in duos libros distincta. Prior auctore G. Genebrardo est de rebus veteris populi; posterior Ar. Pontaco auctore recentes historias, praesertimque ecclesiasticas complectitur",
         edition="first edition", year_label="1567", year_sort="1567", place_publisher="Paris: Martin le Jeune", pages="leaf 145 (archive.org)", language="Latin", tradition="France",
         genre="Chronology", census_frame="f_papal", enumerates="partial", numbering_shorthand="L1 5 ('quintae expeditionis')", highest_ordinal="5", organized_by="pontificates, with the general councils numbered",
         scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser), ordinal scan and in-book search; leaf 145 viewed on the page image",
         url=f"https://archive.org/details/{PONI}", verification_level="full_text", title_page_checked="yes_ocr", title_page_note="archive.org record: 'Apud Martinum Iuuenem', 1567", research_pass=SRC,
         notes="Under Innocent IV, in the entry for the thirteenth general council (Lyon 1245), on the page image: 'Fuit etiam actum de recuperanda terra Sancta, D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis: qui Cruce signatus vbi in Asia cum ingenti exercitu traiecisset, rediit in Galliam quinto post anno. Plati. AEmyl. lib. 7. Guilel. de Nangiaco. Tom. 3. Concil. Vincenti. lib. 32. Gagui. lib. 7.' The only ordinal found; no first to fourth (OCR scan and in-book search). Louis IX's first crusade as the fifth fits the pope-keyed count of the 1561 Estat de l'Église (1, 1101 2, the Second Crusade 3, the Third 4), with 1202-04 and Damietta not counted (inference). The sources cited at the passage (Platina, Paolo Emilio, Guillaume de Nangis, Vincent, Gaguin) number nothing where read."),
    dict(work_id=GEN, label="Génébrard, Chronographiae libri quatuor (Paris 1580)", author="Gilbert Génébrard (books III-IV augmented from Arnaud de Pontac)",
         work="Chronographiae libri quatuor. Priores duo sunt de rebus veteris populi; posteriores, e D. Arnaldi Pontaci Vasatensis episcopi chronographia aucti, recentes historias reliquorum annorum complectuntur",
         edition="first edition in four books", year_label="1580", year_sort="1580", place_publisher="Paris: Michel Sonnius", pages="pp. 363 (leaf 386), 373 (leaf 396)", language="Latin", tradition="France",
         genre="Chronology", census_frame="f_papal", enumerates="partial", numbering_shorthand="E2 3, E3 4", highest_ordinal="4", organized_by="pontificates", scheme_family="other", signature_match="no",
         how_verified="archive.org djvu text (browser), ordinal scan and in-book search; pp. 363 and 373 viewed on the page images", url=f"https://archive.org/details/{GENI}",
         verification_level="full_text", title_page_checked="yes_ocr", title_page_note="Title page (OCR): 'apud Michaelem Sonnium, via Iacobaea sub scuto Basiliensi, 1580. Cum privilegio regis'", research_pass=SRC,
         notes="P. 363 (Eugene III), on the page image: 'Bellum sacrum tertium Eugenij tempore, cui praefuerunt Conradus Imp. & Ludouicus Iunior. Hanc expeditionem Tyrius scripsit, & ex Graecis Nicetas Coniates.' and 'Hinc vterque cum magno exercitu in terram sanctam profectus est, tempore Balduinorum. Illa fuit 3. expeditio contra Turcas. Tyri. lib. 16. cap. 18.' P. 373 (Clement III), on the page image: 'Quarti belli sacri auctor.' then 'Fridericus Imperator, Philippus rex Francorum, Guilelmus Siciliae, Richardus Angliae, Odo Dux Burgundiae, Philippus comes Flandriae, Henricus comes Campaniae, Theobaldus Comes Blesensis, Episcopi quamplurimi, & omnes fere regni Franciae Barones, quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt ... Palmer. in Chron. Gaguin. lib. 6. Blond. lib. 6. dec. 2.' The second is not named; the slots are those of the 1561 Estat de l'Église (Second Crusade third, Third Crusade fourth). Pontac's 1567 Louis IX 'quintae expeditionis' is not found in this edition at OCR level. Catholic (Génébrard was later a Leaguer archbishop of Aix)."),
    dict(work_id=NEG8, label="Giovanni Francesco Negri, Prima crociata ouero lega di militie christiane (Bologna 1658)", author="Giovanni Francesco Negri",
         work="Prima crociata ouero lega di militie christiane, segnalate di croce, liberatrice del Sacro Sepolcro di Giesu Christo", year_label="1658", year_sort="1658",
         place_publisher="Bologna: Gio. Battista Ferroni", pages="title; text offsets 0.678 and 0.927 (OCR)", language="Italian", tradition="Italy", genre="History", census_frame="f_sources",
         enumerates="partial", numbering_shorthand="E1 1 ('Prima Crociata'), 1101 2 ('seconda Crociata')", highest_ordinal="2", scheme_family="other", signature_match="no",
         how_verified="archive.org djvu text (browser), ordinal scan", url=f"https://archive.org/details/{NEG8I}", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="archive.org record: 'presso Gio. Battista Ferroni', 1658", research_pass=SRC,
         notes="The title calls the First Crusade 'Prima Crociata'. At the end: '...Guglielmo Conte di Poitù, Stefano Conte di Carnuti, Stefano Conte di Borgogna e d'altri Signori, che leggeremo nel racconto della seconda CROCIATA' (offset 0.678) and 'il racconto della prima CROCIATA ... accennare i preparamenti della seconda' (0.927): the expedition of 1101 is the second crusade, as in the pope-keyed count. After 1622; OCR only. Crociata as a counted noun in Italian, 1658."),
]

NEG = dict(enumerates="no", scheme_family="none", signature_match="no", verification_level="full_text", title_page_checked="no", research_pass=SRC)
N = []  # (work_id, label, author, year, place, language, tradition, genre, frame, verified_by, url, note)


def neg(wid, label, author, year, place, lang, trad, genre, frame, how, url, note):
    N.append(dict(work_id=wid, label=label, author=author, year_label=year, year_sort=year[:4], place_publisher=place, language=lang, tradition=trad, genre=genre,
                  census_frame=frame, how_verified=how, url=url, notes=note, **NEG))


AO = "archive.org djvu text (browser), ordinal-near-unit-noun scan ({}); "
ia = lambda i: f"https://archive.org/details/{i}"
mdz = lambda i: f"https://www.digitale-sammlungen.de/en/view/{i}"
SIV = "MDZ IIIF search-in-volume for unit nouns ({}), ordinal within 45 characters before or 30 after"
neg("sf-1557-panvinio-epitome", "Panvinio, Epitome pontificum Romanorum (Venice 1557)", "Onofrio Panvinio", "1557", "Venice", "Latin", "Italy", "Church history", "f_papal",
    AO.format("la") + "context search for expeditio, cruciat-, Hierosolym-", ia("bub_gb_Gx0PAAAAQAAJ"), "F2: no numbered crusade; one 'bellum ... quod cruciatam appellant' against the Turks.")
neg("sf-1568-panvinio-chronicon", "Panvinio, Chronicon ecclesiasticum (Cologne 1568)", "Onofrio Panvinio", "1568", "Cologne", "Latin", "Italy", "Chronology", "f_papal", AO.format("la"), ia("bub_gb_LO3QXbTI4TUC"), "F2: no numbered crusade.")
neg("sf-1652-raynaldus-annales", "Raynaldus, Annales ecclesiastici ab anno 1198 (Rome 1652 volume)", "Odorico Rinaldi", "1652", "Rome", "Latin", "Italy", "Church history", "f_papal", AO.format("la"), ia("bub_gb_v_fgNOEabDsC"),
    "F2: no numbered crusade at OCR level in this volume (which years it covers not checked). The 1667 epitome (bub_gb_7XoyPziywpkC) the same: 'altera expeditione commutarent' in the sense of 'another'.")
neg("sf-1623-spondanus-annales", "Spondanus, Annales ecclesiastici ex XII tomis Baronii (1623)", "Henri de Sponde", "1623", "", "Latin", "France", "Church history", "f_papal", AO.format("la"), ia("annalesecclesias00spon"), "F2: no numbered crusade.")
neg("sf-1505-stella-vitae", "Johannes Stella, Vitae ducentorum et triginta summorum pontificum (Venice 1505)", "Johannes Stella", "1505", "Venice", "Latin", "Italy", "Church history", "f_papal", AO.format("la"), ia("bub_gb_vjwIpbCVVpIC"), "F2: no numbered crusade.")
neg("sf-1481-pius-epistolae", "Pius II, Epistolae in pontificatu editae (Milan 1481)", "Pius II (Enea Silvio Piccolomini)", "1481", "Milan", "Latin", "Italy", "Other", "f_turk",
    AO.format("la") + "also the 1505 Epistole et varii tractatus (bub_gb_GWyct_sIQT8C), the 1474 Epistola ad Mahumetem and the Commentarii (Rome 1584, piisecvndipontif00pius)", ia("epistolaeinponti00pius"),
    "F3: no numbered crusade in the letters, the Commentarii or the letter to Mehmed; 'expeditio' only of his own planned expedition.")
neg("sf-1594-bessarion-lettere", "Bessarion, Lettere et orazioni scritte a' principi d'Italia (Venice 1594)", "Bessarion", "1594", "Venice", "Italian", "Italy", "Other", "f_turk", AO.format("it"), ia("bub_gb_hUY5mgjTxtcC"),
    "F3: no numbered crusade (Italian translation; the Latin orations of 1471 not reached).")
neg("sf-1532-accolti-bello", "Benedetto Accolti, De bello a Christianis contra barbaros gesto (Venice 1532)", "Benedetto Accolti", "1532", "Venice", "Latin", "Italy", "History", "f_turk",
    AO.format("la, it") + "also the Italian of 1549 (laguerrafattadac00acco) and the Florence 1623 edition (debellochristian00acco)", ia("bub_gb_xxuZWpluQ8gC"), "F3: no numbered crusade in any of the three editions.")
neg("sf-1520-lateran-v-concilium", "Concilium Lateranense novissimum (the Fifth Lateran Council, 1520)", "Lateran V (Leo X)", "1520", "", "Latin", "Italy", "Church history", "f_turk", SIV.format("la"), mdz("bsb10141708"),
    "F3: 'generalem contra eos expeditionem indixit' (Calixtus III and Pius II), 'quando erit incepta expeditio' (the tenths); no ordinal.")
neg("sf-1529-luther-kriege-tuercken", "Martin Luther, Vom Kriege widder die Türcken (Wittenberg 1529)", "Martin Luther", "1529", "Wittenberg", "German", "Germany", "Other", "f_turk",
    SIV.format("de") + "; also the Heerpredigt (1530, bsb10204143)", mdz("bsb11004423"), "F3: no numbered crusade; the Fraktur text layer is thin (few hits for any unit noun).")
neg("sf-1596-reusner-orationum", "Reusner, Selectissimarum orationum et consultationum de bello Turcico (Leipzig 1595-1596)", "Nikolaus Reusner (ed.)", "1596", "Leipzig", "Latin", "Germany", "Other", "f_turk",
    SIV.format("la") + "; volumes bsb11212195 (1595) and bsb11212196 (1596)", mdz("bsb11212196"), "F3: 'Post primam illam Godefridi expeditionem, bellatum est ultra centum quadraginta annos' (1596 volume, canvas 96): a first, no series.")
neg("sf-1603-knolles-turkes", "Richard Knolles, The Generall Historie of the Turkes (London 1603)", "Richard Knolles", "1603", "London", "English", "Britain", "History", "f_turk", AO.format("en"),
    ia("bim_early-english-books-1475-1640_the-generall-historie-of_knolles-richard_1602"), "F3: no series; 'the first expedition that the said king his father made into the Holy land' is Louis IX's first (relative).")
neg("sf-1600-sansovino-historia", "Sansovino, Historia universale dell'origine et imperio de' Turchi (Venice 1600)", "Francesco Sansovino", "1600", "Venice", "Italian", "Italy", "History", "f_turk",
    SIV.format("it") + "; also 1568 (bsb11212260), the 1654 edition and the Annali of 1571 on archive.org", mdz("bsb10169089"), "F3: 'la gran crociata' of Pius II, no ordinal.")
neg("sf-1535-giovio-commentario", "Paolo Giovio, Commentario de le cose de' Turchi (1535)", "Paolo Giovio", "1535", "", "Italian", "Italy", "History", "f_turk", AO.format("it") + "also the Venice 1541 edition", ia("bub_gb_rvcZNdMyHLEC"), "F3: no numbered crusade.")
neg("sf-1611-french-herald", "The French Herald, summoning all true Christian princes to a generall crusade (London 1611)", "Jean Loiseau de Tourval (translator)", "1611", "London", "English", "Britain", "Other", "f_turk", AO.format("en"),
    ia("bim_early-english-books-1475-1640_the-french-herald-summo_french-herald_1611"), "F3: no numbered crusade.")
neg("sf-1533-robert-monk-bellum", "Robert the Monk, Bellum Christianorum principum (Basel 1533)", "Robert the Monk; ed.", "1533", "Basel", "Latin", "Switzerland", "History", "f_sources",
    AO.format("la") + "the German Histori wie die Türcken (Augsburg 1482, MDZ bsb00087100) by search-in-volume", ia("bub_gb_yndAXKljwyYC"), "F4: no numbered crusade ('Prima illi expeditio' of Murad I in the appended Turkish matter).")
neg("sf-1549-tyre-belli-sacri", "William of Tyre, Belli sacri historia, with Herold's continuation (Basel 1549)", "William of Tyre; Basilius Johannes Herold", "1549", "Basel", "Latin", "Switzerland", "History", "f_sources",
    AO.format("la") + "also the 1564 Historia belli sacri (bub_gb_qIE3yJ0d4p0C) and Herold's continuation of 1560 (bub_gb_KWalYXYgTk0C)", ia("bub_gb_ZDGabydO3GcC"),
    "F4: 'prima expeditio' throughout for the First Crusade and 'expeditioni priori'; no second or later ordinal.")
neg("sf-1584-reuber-veterum", "Reuber, Veterum scriptorum qui Caesarum et Imperatorum Germanicorum res ... gestas (Frankfurt 1584)", "Justus Reuber (ed.)", "1584", "Frankfurt", "Latin", "Germany", "History", "f_sources", AO.format("la"),
    ia("bub_gb_wvz5q_PMzhAC"), "F4: no numbered crusade ('altera in eos expeditio' of Barbarossa's Milanese war).")
neg("sf-1543-emilio-rebus-gestis", "Paolo Emilio, De rebus gestis Francorum (Paris 1543)", "Paolo Emilio", "1543", "Paris", "Latin", "France", "History", "f_sources", AO.format("la") + "also the 1548 edition", ia("bub_gb_b89bjW1HheEC"),
    "F4: no numbered crusade. Cited by Pontac at Louis IX's 'quinta expeditio'.")
neg("sf-1597-vitry-historia", "Jacques de Vitry, Libri duo, Orientalis sive Hierosolymitanae historiae (Douai 1597)", "Jacques de Vitry; ed. Franciscus Moschus", "1597", "Douai", "Latin", "Southern Netherlands", "History", "f_sources",
    AO.format("la"), ia("bub_gb_85gfLAldnzsC"), "F4: no numbered crusade.")
neg("sf-1529-hayton-passagium", "Hayton, Liber historiarum partium Orientis, sive Passagium terrae sanctae (Haguenau 1529)", "Hayton of Corycus", "1529", "Haguenau", "Latin", "Germany", "History", "f_sources", AO.format("la"),
    ia("bub_gb_7wad2bZgq7YC"), "F4: no numbered crusade.")
neg("sf-1591-angeli-syrias", "Pietro Angeli, Syrias, hoc est expeditio illa celeberrima (Florence 1591)", "Pietro Angeli (Bargaeus)", "1591", "Florence", "Latin", "Italy", "Other", "f_sources",
    AO.format("la") + "also the Hierosolyma of 1616 (bub_gb_QR4kH1IqjUQC)", ia("bub_gb__1CwVI6l1ekC"), "Epic on the First Crusade; no numbered crusade.")
neg("sf-1620-duchat-guerre-saincte", "Yves Duchat, Histoire de la guerre saincte (Paris 1620)", "Yves Duchat", "1620", "Paris: Jean Petit-Pas", "French", "France", "History", "f_sources", AO.format("fr"), ia("bub_gb_ZiAztIDiGRcC"),
    "No numbered crusade (the frame's FS35).")
neg("sf-1643-outreman-constantinopolis", "Pierre d'Outreman, Constantinopolis Belgica (Tournai 1643)", "Pierre d'Outreman SJ", "1643", "Tournai", "Latin", "Southern Netherlands", "History", "f_sources", AO.format("la"),
    ia("constantinopolis-belgica"), "On the Fourth Crusade; 'ipsa sacra expeditio, quam Cruciatam dicebant' and 'prima Constantinopolis expugnatio', no numbered crusade. His Pierre l'Hermite (FS09) not reached.")
neg("sf-1625-coppenstein-index", "Coppenstein, Saecularis index Romano-catholicus (1625)", "Johann Andreas Coppenstein", "1625", "", "Latin", "Germany", "Church history", "strand_f_sweep",
    AO.format("la") + "and context search; second copy 10004145bsb", ia("bub_gb_YXgqDHQf3XAC"),
    "Not coded: 'Instituta altera Expeditio Cruciata frequentat victorias' (1101) and, under Gregory VII, 'Papa adornat Expeditionem Ierosolymitanam I. contra Saracenos & Northmannos' (OCR, copy 10004145bsb, offset 0.796): the 'I.' is uncertain in the OCR and would make Gregory VII's plan the first. After 1622; image not checked.")
neg("sf-1664-bucelin-nuclei", "Bucelin, Nuclei historiae universalis (1664) and Chronologica rerum Italiae (1664)", "Gabriel Bucelin", "1664", "", "Latin", "Germany", "Chronology", "strand_f_sweep", AO.format("la"),
    ia("bub_gb_hXmaLzxmFcwC"), "Not coded: 'Alteram expeditionem contra Saracenos mittit Paschalis' (1101), with no first set against it.")
neg("sf-1488-mer-des-histoires", "La Mer des histoires (Paris 1488-89)", "anonymous (French Rudimentum novitiorum)", "1488", "Paris", "French", "France", "Universal history", "strand_f_citation",
    AO.format("fr") + "also the 1550 edition (MerDesHistoires1550)", ia("rudimentumnoviti00pari"), "Cited at the 1561 Estat's count ('voy La mer des hist.'). No numbered crusade at OCR level (Gothic type; OCR poor).")
for wid, lab, au, yr, pl, lang, tr, gen, idn, note in [
    ("sf-1483-biondo-decades", "Flavio Biondo, Historiarum ab inclinatione Romanorum decades (Venice 1483)", "Flavio Biondo", "1483", "Venice", "Latin", "Italy", "History", "A336042", "Cited by Génébrard at the fourth. 'alteram ipse expeditionem recipienda Hierosolyma destinauerat' (Boniface VIII, 'another'); no series. Also Basel 1531 and the Italian of 1543."),
    ("sf-1497-gaguin-compendium", "Robert Gaguin, Compendium de origine et gestis Francorum (Paris 1497)", "Robert Gaguin", "1497", "Paris", "Latin", "France", "History", "CompendiumGaguin1497", "Cited by Génébrard and Pontac. No numbered crusade; also the 1577 Annales and the French Croniques of 1514 and 1527."),
    ("sf-1473-palmieri-temporibus", "Matteo Palmieri, De temporibus (1473), and the Chronicon of 1529", "Matteo Palmieri", "1473", "", "Latin", "Italy", "Chronology", "ARes335138", "Cited by Génébrard ('Palmer. in Chron.'). No numbered crusade."),
    ("sf-1481-fasciculus-temporum", "Werner Rolevinck, Fasciculus temporum (1481)", "Werner Rolevinck", "1481", "", "Latin", "Germany", "Chronology", "fasciculustempor00role", "Cited by Génébrard. No numbered crusade."),
    ("sf-1544-nauclerus-chronica", "Nauclerus, Chronica (Cologne 1544)", "Johannes Nauclerus", "1544", "Cologne", "Latin", "Germany", "Universal history", "bub_gb_kwb2GAsqr20C", "Cited in the 1561 Estat ('Nauc.'). No numbered crusade."),
    ("sf-1535-sabellicus-enneades", "Sabellicus, Rapsodiae historiarum enneades (1535)", "Marcantonio Sabellico", "1535", "", "Latin", "Italy", "Universal history", "bub_gb_hgNPfH2LoSsC", "No numbered crusade."),
    ("sf-1537-ursperg-chronicum", "Chronicum Abbatis Urspergensis (1537)", "Burchard of Ursperg (Ekkehard)", "1537", "", "Latin", "Germany", "Chronology", "b33551741", "Cited by Gretser ('populosa profectio, inquit Vrspergensis'). No numbered crusade."),
    ("sf-1483-miroir-historial", "Vincent of Beauvais, Speculum historiale in French (1483 copy on archive.org)", "Vincent of Beauvais", "1483", "Paris", "French", "France", "Universal history", "LaMerDesHistoires1544", "Cited by Pontac ('Vincenti. lib. 32'). No numbered crusade at OCR level."),
]:
    neg(wid, lab, au, yr, pl, lang, tr, gen, "strand_f_citation", AO.format("la" if lang == "Latin" else "fr" if lang == "French" else "it"), ia(idn), note)
WORKS += N

R1101 = {"referent_text": "crusade of 1101"}
I = lambda i, leaf, page: [("narrative", page, "yes", IA.format(id=i, leaf=leaf))]
O = lambda page: [("narrative", page, "no", "")]
CL = [
    (PON, "main", "L1", "ordinal", "5", "D. Ludouico Franc. Rege constituto Duce illius quintae expeditionis: qui Cruce signatus vbi in Asia cum ingenti exercitu traiecisset", "leaf 145", {"notes": "council of Lyon (1245), under Innocent IV"}, I(PONI, 145, "leaf 145"), "expeditio", "ordinal+name"),
    (GEN, "main", "E2", "ordinal", "3", "Illa fuit 3. expeditio contra Turcas", "p. 363 (leaf 386)", {"notes": "also on the page: 'Bellum sacrum tertium Eugenij tempore, cui praefuerunt Conradus Imp. & Ludouicus Iunior'"}, I(GENI, 386, "p. 363"), "expeditio", "pope"),
    (GEN, "main", "E3", "ordinal", "4", "quartam expeditionem contra Turcas precibus huius Clementis Papae suscipiunt", "p. 373 (leaf 396)", {"notes": "the pope above is 'Quarti belli sacri auctor'"}, I(GENI, 396, "p. 373"), "expeditio", "pope"),
    (NEG8, "main", "E1", "ordinal", "1", "Prima Crociata ouero Lega di Militie Christiane", "title", {}, O("title page"), "Crociata", "ordinal"),
    (NEG8, "main", "", "ordinal", "2", "d'altri Signori, che leggeremo nel racconto della seconda CROCIATA", "text offset 0.678 (OCR)", dict(R1101, notes="William of Poitou, Stephen of Blois, Stephen of Burgundy"), O("offset 0.678"), "Crociata", "ordinal"),
]
ATTRS = [
    (PON, "FP06", "chronology_table", "scholars", "catholic", "yes", "Pontac, bishop of Bazas; councils numbered"),
    (GEN, "FP06", "chronology_table", "scholars", "catholic", "no", "Paris theologian, royal professor of Hebrew"),
    (NEG8, "FS21", "high_narrative", "general", "catholic", "no", "dedicated to Alexander VII"),
]
CHAINS = [
    (GEN, "", "William of Tyre, book XVI", "Illa fuit 3. expeditio contra Turcas. Tyri. lib. 16. cap. 18.", "p. 363", "no", "1", "3", "Medieval: rule 3. William narrates the Second Crusade without an ordinal"),
    (GEN, "sf-1483-biondo-decades", "Flavio Biondo, Decades", "Palmer. in Chron. Gaguin. lib. 6. Blond. lib. 6. dec. 2.", "p. 373", "no", "1", "2", "Read at OCR level: no series"),
    (GEN, "sf-1497-gaguin-compendium", "Robert Gaguin, Compendium", "Gaguin. lib. 6.", "p. 373", "no", "1", "2", "Read at OCR level: no series"),
    (GEN, "sf-1473-palmieri-temporibus", "Matteo Palmieri, chronicle", "Palmer. in Chron.", "p. 373", "no", "1", "2", "Read at OCR level: no series"),
    (PON, "sf-1543-emilio-rebus-gestis", "Paolo Emilio, De rebus gestis Francorum, book 7", "Plati. AEmyl. lib. 7. Guilel. de Nangiaco. Tom. 3. Concil. Vincenti. lib. 32. Gagui. lib. 7.", "leaf 145", "no", "1", "2", "Platina (1481, 1562), Emilio, Gaguin and Vincent read: none numbers"),
    ("sf-1561-crespin-estat-eglise", "sf-1544-nauclerus-chronica", "Nauclerus, Chronica", "Nauc.", "p. 384 (the paragraph before the fourth)", "no", "1", "2", "Read at OCR level: no series"),
    ("sf-1561-crespin-estat-eglise", "sf-1488-mer-des-histoires", "La Mer des histoires", "voy La mer des hist.", "p. 367", "no", "1", "2", "Read at OCR level (poor OCR): no series. Replaces the open edge"),
    (GRE, "sf-1537-ursperg-chronicum", "Chronicon Urspergense", "populosa profectio, inquit Vrspergensis", "p. 51 (leaf 248)", "no", "2", "2", "Read at OCR level: no series"),
]

# ================================================================ apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
GNOTE = "[2026-12-09b] 'Numerent alij arbitratu suo has sacrae militiae expeditiones. Mihi minores percensere non propositum, nisi obiter; sed generales tantum, & publico populorum concursu celebratas' now read on the page image: p. 51 (leaf 248), the opening of book II ch. XII ('Altera expeditio Cruciata in terram sanctam')."
for w in works:
    if w["work_id"] == GRE and GNOTE not in w["notes"]:
        w["notes"] += " | " + GNOTE
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
for c in claims:  # correction: Gretser's 1101 page is p. 55, not p. 33 (leaf 252; leaf 248 is p. 51)
    if c["work_id"] == GRE and c["referent_text"] == "crusade of 1101" and c["locator"] == "p. 33 (leaf 252)":
        c["locator"] = "p. 55 (leaf 252)"
        c["notes"] += " [2026-12-09b: page number corrected from the image]"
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
for r in lrows:
    if r["page"] == "p. 33" and "uioKe5JHEekC$252" in r["image_url"]:
        r["page"] = "p. 55"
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

hcols, hrows = read(SF / "chains.csv")
hrows = [r for r in hrows if not (r["from_work"] == "sf-1561-crespin-estat-eglise" and r["to_label"] == "La Mer des histoires" and r["to_work"] == "")]
hk = {(r["from_work"], r["to_label"]) for r in hrows}
for fw, tw, tl, ph, loc, tn, hop, stop, note in CHAINS:
    if (fw, tl) not in hk:
        hrows.append(dict(from_work=fw, to_work=tw, to_label=tl, cited_phrase=ph, locator=loc, to_numbers=tn, hop=hop, stop_rule=stop, notes=note))
write(SF / "chains.csv", hcols, hrows)

fcols, frows = read(SF / "frame.csv")
NR = "not_reached"
READ = {"FP02": ("sf-1557-panvinio-epitome;sf-1568-panvinio-chronicon", "read"), "FP06": (PON + ";" + GEN, "read"), "FP07": ("sf-1652-raynaldus-annales", "partial"),
        "FP08": ("sf-1623-spondanus-annales", "partial"), "FP09": ("sf-1505-stella-vitae", "read"), "FP05": ("", "partial"),
        "FT01": ("sf-1481-pius-epistolae", "read"), "FT02": ("sf-1594-bessarion-lettere", "partial"), "FT03": ("sf-1532-accolti-bello", "read"), "FT04": ("sf-1520-lateran-v-concilium", "partial"),
        "FT05": ("sf-1529-luther-kriege-tuercken", "partial"), "FT06": ("sf-1596-reusner-orationum", "read"), "FT07": ("sf-1603-knolles-turkes", "read"), "FT08": ("", "read"),
        "FT09": ("sf-1600-sansovino-historia", "read"), "FT10": ("sf-1535-giovio-commentario", "read"), "FT53": ("", NR), "FT54": ("sf-1611-french-herald", "read"),
        "FS01": ("sf-1533-robert-monk-bellum", "read"), "FS02": ("sf-1549-tyre-belli-sacri", "read"), "FS03": ("sf-1584-reuber-veterum", "read"), "FS06": ("sf-1543-emilio-rebus-gestis", "read"),
        "FS07": (GRE, "read"), "FS08": ("sf-1597-vitry-historia", "read"), "FS09": ("sf-1643-outreman-constantinopolis", NR), "FS12": ("sf-1533-robert-monk-bellum", "read"),
        "FS16": ("", NR), "FS17": ("", NR), "FS18": ("", NR), "FS19": ("", NR), "FS20": ("sf-1529-hayton-passagium", "read"), "FS21": (NEG8, "read"),
        "FS26": ("sf-1591-angeli-syrias", "read"), "FS27": ("sf-1591-angeli-syrias", "read"), "FS33": ("", NR), "FS34": ("", NR), "FS35": ("sf-1620-duchat-guerre-saincte", "read"),
        "FS36": ("", NR), "FS37": ("", NR), "FS38": ("", "read"), "FS39": ("sf-1549-tyre-belli-sacri", "read")}
for r in frows:
    if r["frame_id"] in READ:
        ex, st = READ[r["frame_id"]]
        if ex:
            r["existing_work_ids"] = ";".join(dict.fromkeys([x for x in (r["existing_work_ids"].split(";") + ex.split(";")) if x]))
        r["status"] = st
        tag = "[2026-12-09b] Session 1 close-out / Session 2; see notes/findings/2026-12-09-strand-f-session-2.md"
        if tag not in r["notes"]:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + tag
write(SF / "frame.csv", fcols, frows)

# sweep leads triaged (raw list; build_strand_f_sweep_hits.py rebuilds sweep_hits.csv)
TRI = {"cosmographiaeuni00mnst": "no_crusade", "bim_early-english-books-1641-1700_the-wo": "other_referent", "chronologicareru00buce": "not_resolved",
       "bub_gb_hXmaLzxmFcwC": "not_resolved", "10004145bsb": "not_resolved"}
p = SF / "sweep_raw" / "archiveorg_hits.tsv"
with open(p, newline="", encoding="utf-8") as f:
    rd = csv.DictReader(f, delimiter="\t")
    hc, hr = rd.fieldnames, list(rd)
for r in hr:
    if r["id"] in TRI and r["status"] == "untriaged":
        r["status"] = TRI[r["id"]]
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=hc, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(hr)
print("works", len(works), "claims", len(claims), "chains", len(hrows))
