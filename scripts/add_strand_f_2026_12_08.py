"""Strand F, Sessions 0-1 (8 December 2026): the first printed counts before Miraeus.

Reads were made in the browser (archive.org djvu text, in-book search and IIIF page images; EarlyPrint's BlackLab for the
EEBO-TCP keyed text; see scripts/browser/strand_f.js). This script writes what was read into works.csv, claims.csv,
citations.csv and the Strand F companion tables (data/strand_f/claim_loci.csv, claim_attrs.csv, work_attrs.csv,
chains.csv). Schema: the qualifier and referent rework is not on the branch, so the current schema is used and the
qualifiers, groupings and edition links go into the claim notes in the fixed tags of Amendment 1.6:
[Q:rank=...], [R:...], [W:translates=<work_id>].

Rerunnable: rows already present are skipped. Then run derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SF = DATA / "strand_f"
TODAY, CODER, SRC = "2026-12-08", "Claude", "strand_f"
IIIF = "https://iiif.archive.org/iiif/{id}${leaf}/full/,1600/0/default.jpg"
EP = "https://earlyprint.org/ (BlackLab, EEBO-TCP {tcp}); keyed text, page image not viewed"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


LEM, LEMI = "sf-1533-lemaire-promptuaire", "gri_33125015251271"
LEME = "sf-1539-lemaire-abbreuyacyon"
CRE, CREI = "sf-1581-crespin-estat-eglise", "bim_early-english-books-1641-1700_jean-crespin_1581"
CREE = "sf-1602-crespin-estate-church"
FAV, FAVI = "sf-1620-favyn-theatre", "bub_gb_0c0ipp13AsoC"
FAVE = "sf-1623-favyn-theater-english"
PAS, PASI = "sf-1633-pasquier-recherches", "bub_gb_iHqvNNADGBUC"
MAYE = "sf-1612-mayerne-generall-historie"
CUR, CURI = "sf-1567-curione-sarracenicae", "bub_gb_3MNzhbTUjwUC"
GRE, GREI = "sf-1605-gretser-de-cruce-3", "bub_gb_uioKe5JHEekC"
PL81, PL62 = "sf-1481-platina-vitae", "sf-1562-platina-panvinio"
DIV = "sf-1610-divaeus-brabanticarum"

W = lambda **k: k
WORKS = [
    W(work_id=LEM, label="Jean Lemaire de Belges, Le promptuaire des conciles (Lyon 1533)", author="Jean Lemaire de Belges",
      work="Le promptuaire des conciles de l'église catholique, avec les scismes et la différence d'iceulx (= Traicté de la différence des schismes et des conciles, first printed Lyon 1511)",
      edition="Lyon: Romain Morin, 1533 (the 1511 first edition and the 1512 Paris edition not read)", year_label="1533 (text first printed 1511)", year_sort="1533",
      place_publisher="Lyon: Romain Morin", pages="fol. XXIX r (leaf 60); fol. XXXI (leaf 64); leaf 67; fol. XLVIII (leaf 98)", language="French", tradition="France",
      genre="Church history", census_frame="strand_f_sweep", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3 ('passage vniuersel')", highest_ordinal="3",
      organized_by="councils and schisms, in three parts", scheme_family="other", signature_match="no",
      how_verified="archive.org djvu text (browser); leaves 60, 64, 67 and 98 viewed on the page image", url=f"https://archive.org/details/{LEMI}",
      verification_level="full_text", title_page_checked="partly", title_page_note="Title and imprint from the archive.org record (Getty Research Institute copy): 'On les vend a Lyon: en la boutique de Romain Morin'",
      research_pass=SRC,
      notes="Numbers the 'passages vniuersels' to the Holy Land: 'le grand passage & le pmier vniuersel de Godeffroy de Bouillô' (Clermont, fol. XLVIII), 'Et fut le second passage vniuersel' (Vézelay, fol. XXXI), 'Et fut lors le troisiesme passage vniuersel' (Barbarossa, leaf 67). The Vézelay heading calls it 'la seconde croisee' (leaf 63, OCR). Lemaire says he has compiled 'vng recueil sommaire ... de tous les aultres passaiges qui ont este depuis en vne autre oeuvre par moy compillee' (fol. XXIX r): a numbered list of the later passages may exist in another of his works (chains.csv, open). At the second passage he cites Platina ('Par lhistoire de Platina il semble que...'). Organized by council and pope: the count is keyed to the councils that proclaimed each passage. Earliest numbered series of three or more in the record (text of 1511; edition read 1533)."),
    W(work_id=LEME, label="The abbreuyacyon of all generall councellys (London 1539; English Lemaire)", author="Jean Lemaire de Belges; English translator unnamed",
      work="The abbreuyacyon of all generall councellys holden in Grecia, Germania, Italia, and Fraunce", year_label="1539", year_sort="1539", place_publisher="London",
      language="English", tradition="Britain", pub_country="England", genre="Church history", census_frame="strand_f_sweep", enumerates="partial",
      numbering_shorthand="E2 2, E3 3", highest_ordinal="3", scheme_family="other", signature_match="no", how_verified=EP.format(tcp="A05310"),
      url="https://earlyprint.org/", verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Translation; not evidence for the French. 'wherin was prouoked the seconde Iourney vpon the infydellys'; 'whiche was the seconde passage vnyuersall the crystendome made to the holy Lande of Ierusalem And as Platyne sayth'; 'which was called the thyrde generall viage in to the holy lande'. [W:translates=" + LEM + "]"),
    W(work_id=CRE, label="Jean Crespin, L'estat de l'Église avec le discours des temps (1581 edition)", author="Jean Crespin; continued (Simon Goulart)",
      work="L'estat de l'Église, avec le discours des temps depuis les apostres jusques à present", edition="1581 edition (first edition Geneva 1556 not read)",
      year_label="1581 (first edition 1556)", year_sort="1581", place_publisher="(imprint not read; [Geneva])", pages="pp. 294-295 (leaves 365-366); quatrieme expedition at text offset 0.556",
      language="French", tradition="Switzerland", genre="Church history", census_frame="strand_f_sweep", enumerates="yes",
      numbering_shorthand="E1 1, 1101 2, E2 3, E3 4 (expeditions); reports Lemaire's E2 2 (passage vniuersel)", highest_ordinal="4", organized_by="pontificates, year by year",
      scheme_family="other", signature_match="no", how_verified="archive.org djvu text (EEBO copy, browser); p. 295 viewed on the page image (leaf 366)",
      url=f"https://archive.org/details/{CREI}", verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Under Eugenius III (p. 295, image): 'toutesfois en ce voyage ils ne firent chose digne de memoire: & fut le secod passage vniuersel, ce dit Iean le Maire. Mais ce fut la tierce expedition pour aller en Ierusalem. La premiere sous Vrbain II. la seconde sous Paschal l'an 1101.' Later (OCR, offset 0.556, not yet seen on the image): 'De son temps fut faite la quatrieme expedition outre Mer & se croiserent le Roy de France, Philippe Auguste, Henry roy d'Angleterre'. A count keyed to popes, with 1101 second, which sets it against Lemaire's count of universal passages and names him. These are Miraeus's first four slots, in a Protestant Geneva chronicle, two generations before Miraeus. Whether the 1556 first edition has the passage is not yet checked."),
    W(work_id=CREE, label="The estate of the Church (London 1602; English Crespin, trans. Simon Patrick)", author="Jean Crespin; trans. Simon Patrick",
      work="The estate of the Church with the discourse of times, from the apostles vntill this present", year_label="1602", year_sort="1602", place_publisher="London",
      language="English", tradition="Britain", pub_country="England", genre="Church history", census_frame="strand_f_sweep", enumerates="yes",
      numbering_shorthand="E1 1, 1101 2, E2 3, E3 4", highest_ordinal="4", scheme_family="other", signature_match="no", how_verified=EP.format(tcp="A19602"),
      url="https://archive.org/details/bim_early-english-books-1475-1640_the-estate-of-the-church_crespin-jean_1602", verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Translation; not evidence for the French. 'this was the second vniuersall voyage as Iohn le Maire saith but the third expedition to goe into Ierusalem The first vnder Vrbain and the second vnder Paschal Anno. 1101'; 'In this time was the fourth expedition made beyond the Sea and there were crossed vnto it the King of France Philip Augustus and Henry King of England'. [W:translates=" + CRE + "]"),
    W(work_id=FAV, label="André Favyn, Le théâtre d'honneur et de chevalerie (Paris 1620)", author="André Favyn",
      work="Le théâtre d'honneur et de chevalerie, ou l'histoire des ordres militaires des roys et princes de la chrestienté", edition="first edition", year_label="1620", year_sort="1620",
      place_publisher="Paris (imprint not read)", pages="livre IX: 'Sommaire estat des voyages faicts en Levant par les Princes & Paladins de France' (leaf 619); pp. 1540 (leaf 633), 1543 (leaf 635), 1548 (leaf 640)",
      language="French", tradition="France", genre="History", census_frame="f_orders", enumerates="partial", numbering_shorthand="E2 2, C 4 (French voyages; the third not yet found in the French)",
      highest_ordinal="4", organized_by="voyages of the French princes and paladins", scheme_family="other", signature_match="no",
      how_verified="archive.org djvu text and in-book search (browser); pp. 1540, 1543, 1548 viewed on the page images", url=f"https://archive.org/details/{FAVI}",
      verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="'Le Second Voyage de la Terre Saincte fut fait par nostre Roy Louis le Ieune, Septiesme du nom, qui se croisa au Parlement General tenu à Vezelay' (p. 1540); 'Le quatriesme Voyage d'Outre-Mer, entrepris par les Paladins François, fut en l'Année Mil cent quatre vingts dixhuit, pour lequel se croiserent Thibaud Comte Palatin de Brie, & de Champagne' (p. 1548), followed by Villehardouin, Dandolo and Constantinople. A French count of the voyages, with 1202-04 fourth: earlier than Fleury's discourse (1716) by ninety-six years and two years before Miraeus. Philip Augustus's voyage on p. 1543 has no ordinal in the body; the English (1623) has 'the Third Voyage'."),
    W(work_id=FAVE, label="Favyn, The theater of honour and knight-hood (London 1623)", author="André Favyn; English translation",
      work="The theater of honour and knight-hood", year_label="1623", year_sort="1623", place_publisher="London", language="English", tradition="Britain", pub_country="England",
      genre="History (translation)", census_frame="f_orders", enumerates="yes", numbering_shorthand="E2 2, E3 3, C 4", highest_ordinal="4", scheme_family="other", signature_match="no",
      how_verified=EP.format(tcp="A00580"), url="https://archive.org/details/bim_early-english-books-1475-1640_the-theater-of-honour-an_favyn-andr_1623",
      verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Translation; not evidence for the French. 'The Second Voyage to the Holy-Land was made by our King Lewes the younger'; 'King Phillip Augustus vndertooke the Third Voyage to the Holy-Land. The Third Voyage beyond the Seas was perfourmed by King Phillip Augustus'; 'Now concerning the fourth Voyage beyond the Seas and attempted by the Palladines of France it was in the yeare One thousand one hundred fourescore and eighteene ... Of the Fourth Voyage to the Holy-Land THibault Count Palatine of Brie'. [W:translates=" + FAV + "]"),
    W(work_id=PAS, label="Étienne Pasquier, Les recherches de la France, livre VI ch. XXV (Paris 1633)", author="Étienne Pasquier",
      work="Les recherches de la France", edition="Paris: Olivier de Varennes, 1633 (posthumous; the chapter's first printing not identified: books I-VI first appeared together in 1596)",
      year_label="1633 (Pasquier died 1615)", year_sort="1633", place_publisher="Paris: Olivier de Varennes", volume="", pages="livre VI, ch. XXV, pp. 532-533 (leaves 549-550)",
      language="French", tradition="France", genre="History", census_frame="f_chronicle", enumerates="yes", numbering_shorthand="total 6 'voyages notables': E1 1, E2 2, E3 3, C 4, L1 5, L2 6",
      highest_ordinal="6", organized_by="essay chapter", scheme_family="other", signature_match="no",
      how_verified="archive.org djvu text (browser); p. 532 viewed on the page image (leaf 549)", url=f"https://archive.org/details/{PASI}",
      verification_level="full_text", title_page_checked="yes_ocr", title_page_note="Imprint in the archive.org record: 'chez Olivier De Varennes, rue sainct Iacques, au vase d'Or', 1633",
      research_pass=SRC,
      notes="Chapter XXV, 'Quel fruict nous rapportasmes des voyages d'outremer, que nos ancestres appelloient Croisade' (p. 532, image): 'Je trouve que nous fismes six voyages notables, tant pour aller conquerir que pour côserver la terre Saincte, lors que nous l'eusmes conquise. Le premier sous le regne de Philippes I. le second sous Louys le Ieune, le tiers sous Philippes second, dit le Conquerant, le quart par Baudoüin Comte de Flandres, les 5. & 6. par sainct Louys.' The chapter then runs 'le troisiesme voyage, qui fut conclud l'an 1188' and 'Baudouin Comte de Flandres au quatriesme voyage' (OCR). A French count of six with 1202-04 fourth. Confirms the prehistory row 1590-etienne-pasquier ('Six', from Tyerman via Wikipedia). Its date matters: if the chapter is in the 1596 or 1607-1621 editions, Pasquier's six is older than Miraeus's ten; the edition of first appearance is not yet identified (Gallica, author's list)."),
    W(work_id=MAYE, label="Mayerne Turquet, The generall historie of Spaine (London 1612; trans. Grimeston)", author="Louis de Mayerne Turquet; trans. Edward Grimeston",
      work="The generall historie of Spaine", year_label="1612 (French first edition Lyon 1587)", year_sort="1612", place_publisher="London", language="English", tradition="Britain",
      pub_country="England", genre="History (translation)", census_frame="strand_f_sweep", enumerates="partial", numbering_shorthand="D 5 ('expedition made by publike decree and Councell')",
      highest_ordinal="5", scheme_family="other", signature_match="no", how_verified=EP.format(tcp="A07363"), url="https://archive.org/details/bim_early-english-books-1475-1640_the-generall-historie-of_mayerne-turquet-louis-d_1612",
      verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Translation; not evidence for the French. 'mooued thereunto by the admonitions and decrees of the Councell of Saint Iohn de Latran held by Pope Innocent the third which was the fifth expedition made by publike decree and Councell by the which Andrew king of Hungarie was named Generall of the Christians armie in the West'. Counts expeditions decreed by council; the earlier four are not numbered in the English (OCR search). French editions to read: Lyon 1587, Paris 1608, 1635 (archive.org bub_gb_lQiQOMHn70wC)."),
    W(work_id=CUR, label="Celio Agostino Curione, Sarracenicae historiae libri tres (Basel 1567)", author="Celio Agostino Curione",
      work="Sarracenicae historiae libri tres", year_label="1567", year_sort="1567", place_publisher="Basel: Johannes Oporinus", pages="lib. III, p. 124 (leaf 122)",
      language="Latin", tradition="Switzerland", genre="History", census_frame="f_turk", enumerates="partial", numbering_shorthand="1101 2 ('altera expeditio', against 'priore expeditione')",
      highest_ordinal="2", scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser); p. 124 viewed on the page image", url=f"https://archive.org/details/{CURI}",
      verification_level="full_text", title_page_checked="partly", title_page_note="Imprint from the archive.org record: 'per Ioannem Oporinum'", research_pass=SRC,
      notes="'Deinde Alexio Byzantii imperante, quia Balduinus secundus auxilia a Latinis petebat, altera expeditio in Syriam facta est: profecti sunt Vuilhelmus Aquitaniae dux, Vgo Magnus, Philippi Francorum regis frater, Stephanus Carnutum comes, qui ex priore expeditione domum reuersus erat' (p. 124, image). The leaders are those of 1101, though Curione puts the expedition under Baldwin II. 'Altera' set against 'priore' reads as 'the second'. Coded as one ordinal; the English of 1575 (Newton, EEBO-TCP A19712) has 'there was a thyrde Voyage and expedition made thyther', not yet traced in the Latin. Protestant (Basel)."),
    W(work_id=GRE, label="Jacob Gretser SJ, De Cruce Christi, t. III (Ingolstadt 1605)", author="Jacob Gretser SJ",
      work="De Cruce Christi, tomus tertius (book II: de Cruciatis in Palaestinam expeditionibus)", year_label="1605", year_sort="1605", place_publisher="Ingolstadt",
      pages="p. 33 (leaf 252); book II passim", language="Latin", tradition="Germany", genre="Church history", census_frame="f_sources", enumerates="partial",
      numbering_shorthand="E1 1 ('prima expeditio'), 1101 2 ('altera haec expeditio Cruciata')", highest_ordinal="2", scheme_family="other", signature_match="no",
      how_verified="archive.org djvu text and in-book search (browser); p. 33 viewed on the page image", url=f"https://archive.org/details/{GREI}",
      verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="Miraeus sends readers to Gretser (chains.csv). Book II is 'de Cruciatis in Palaestinam expeditionibus'. P. 33 (image): 'Sic igitur, vt vidimus, dolo improbissimi Imperatoris Graeci, altera haec expeditio Cruciata in terram sanctam miserrime dissipata', and 'ex hac altera, eaque publica expeditione' (1101). 'prima expeditio ... Duce Godefrido Bullionio' at several places (OCR). Gretser has Miraeus's unit ('expeditio Cruciata') and his 1101 second; no ordinal above the second found at OCR level ('nona expeditione' of Hayton is probably 'noua'). [Q:rank=publica] on the 1101 claim."),
    W(work_id=PL81, label="Platina, Vitae pontificum (Nuremberg 1481)", author="Bartolomeo Platina", work="Vitae pontificum", year_label="1481", year_sort="1481",
      place_publisher="Nuremberg: Anton Koberger", language="Latin", tradition="Italy", genre="Church history", census_frame="f_papal", enumerates="no", scheme_family="none",
      signature_match="no", how_verified="archive.org djvu text (browser), Gothic type: OCR search for ordinal + expeditio/profectio/passagium/cruciata; a negative at OCR level only",
      url="https://archive.org/details/vitaepontificum00plat", verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="No numbered crusade found; the OCR of the Gothic type is poor, so the negative is weak. The 1479 first edition was not reached in Session 1. Lemaire cites 'lhistoire de Platina' at his second universal passage."),
    W(work_id=PL62, label="Platina, Opus de vitis ac gestis summorum pontificum, with Panvinio's continuation (1562)", author="Bartolomeo Platina; Onofrio Panvinio",
      work="Opus de vitis ac gestis summorum pontificum ad sua usque tempora deductum (continued by Panvinio)", year_label="1562", year_sort="1562", language="Latin", tradition="Italy",
      genre="Church history", census_frame="f_papal", enumerates="no", scheme_family="none", signature_match="no",
      how_verified="archive.org djvu text (browser): OCR search for ordinal + expeditio/profectio/passagium/cruciata; a negative at OCR level only", url="https://archive.org/details/bub_gb_3K61tUnqTY4C",
      verification_level="full_text", title_page_checked="no", research_pass=SRC,
      notes="No numbered crusade; 'sexto expeditionis suae anno' is the year of Louis IX's expedition, not an ordinal of the series. F2 test: Platina and Panvinio's continuation do not number at OCR level."),
    W(work_id=DIV, label="Petrus Divaeus, Rerum Brabanticarum libri XIX (1610)", author="Petrus Divaeus", work="Rerum Brabanticarum libri XIX", year_label="1610", year_sort="1610",
      language="Latin", tradition="Southern Netherlands", genre="History", census_frame="strand_f_citation", enumerates="no", scheme_family="none", signature_match="no",
      how_verified="archive.org djvu text (browser): OCR search for ordinal + expeditio/profectio/passagium/cruciata; a negative at OCR level only", url="https://archive.org/details/bub_gb_FisH9_mZiC0C",
      verification_level="full_text", title_page_checked="no", research_pass=SRC, notes="Named by Miraeus (chains.csv). No numbered crusade at OCR level."),
]
WORK_UPDATES = {
    "1590-etienne-pasquier": "[2026-12-08, Strand F] Confirmed on the page in the 1633 edition (" + PAS + "): six numbered 'voyages notables', E1 1 to L2 6, with 1202-04 fourth. Edition of first appearance not yet identified.",
    "1550-carion-bullinger": "[2026-12-08, Strand F] Carion's Chronica (Wittenberg 1532, chronica00cari) and the Chronicon Carionis (1592, chroniconcarioni00cari) searched at OCR level for ordinal + Zug/Heerfahrt/expeditio/profectio: no numbered crusade series found. The twelve is not yet confirmed; Bullinger's text not identified.",
}

# ---------------------------------------------------------------- claims
# (work_id, count, expedition_id, claim_type, ordinal, phrase, locator, extras, loci, unit_term, naming_mode)
def I(id_, leaf, page):
    return [("narrative", page, "yes", IIIF.format(id=id_, leaf=leaf))]


def K(page):
    return [("narrative", page, "no", "")]


R1101 = {"referent_text": "crusade of 1101"}
CL = [
    (LEM, "main", "E1", "ordinal", "1", "fut lors publie le grand passage & le pmier vniuersel de Godeffroy de Bouillô", "fol. XLVIII (leaf 98)", {"notes": "[Q:rank=vniuersel] Clermont, Urban II"}, I(LEMI, 98, "fol. XLVIII"), "passage vniuersel", "ordinal+name"),
    (LEM, "main", "E2", "ordinal", "2", "Et aussi firent daultrepart Côrad roy des Rômains, Alphons Despaigne, Henry Dangleterre, & aultres princes. Et fut le second passage vniuersel", "fol. XXXI (leaf 64)", {"notes": "[Q:rank=vniuersel] Vézelay, Eugenius III; the chapter heading (leaf 63, OCR) reads 'la ou se publia la seconde croisee'"}, I(LEMI, 64, "fol. XXXI") + [("book_title", "leaf 63", "no", "")], "passage vniuersel", "ordinal"),
    (LEM, "main", "E3", "ordinal", "3", "Aussi se croisa oudit passage lempereur Federic premier de ce nom, surnomme Barberousse, Et fut lors le troisiesme passage vniuersel", "leaf 67", {"notes": "[Q:rank=vniuersel] Philip Augustus and Henry II at Gisors, the Saladin tithe, Barbarossa"}, I(LEMI, 67, "leaf 67"), "passage vniuersel", "ordinal"),
    (LEME, "main", "E2", "ordinal", "2", "whiche was the seconde passage vnyuersall the crystendome made to the holy Lande of Ierusalem", "EEBO-TCP A05310", {"notes": "[Q:rank=vnyuersall] also 'the seconde Iourney vpon the infydellys' (Vézelay)"}, K("EEBO-TCP A05310"), "passage vnyuersall", "ordinal"),
    (LEME, "main", "E3", "ordinal", "3", "which was called the thyrde generall viage in to the holy lande", "EEBO-TCP A05310", {"notes": "[Q:rank=generall]"}, K("EEBO-TCP A05310"), "generall viage", "ordinal"),
    (CRE, "main", "E1", "ordinal", "1", "La premiere sous Vrbain II.", "p. 295 (leaf 366)", {}, I(CREI, 366, "p. 295"), "expedition", "pope"),
    (CRE, "main", "", "ordinal", "2", "la seconde sous Paschal l'an 1101", "p. 295 (leaf 366)", R1101, I(CREI, 366, "p. 295"), "expedition", "pope"),
    (CRE, "main", "E2", "ordinal", "3", "Mais ce fut la tierce expedition pour aller en Ierusalem", "p. 295 (leaf 366)", {}, I(CREI, 366, "p. 295"), "expedition", "pope"),
    (CRE, "main", "E3", "ordinal", "4", "De son temps fut faite la quatrieme expedition outre Mer & se croiserent le Roy de France, Philippe Auguste, Henry roy d'Angleterre", "text offset 0.556 (about p. 298)", {"notes": "OCR only: not yet seen on the page image (protocol 5)"}, [("narrative", "offset 0.556", "no", "")], "expedition", "pope"),
    (CRE, "reported", "E2", "ordinal", "2", "& fut le secod passage vniuersel, ce dit Iean le Maire", "p. 295 (leaf 366)", {"notes": "[Q:rank=vniuersel] Lemaire's count, reported and set against Crespin's own ('Mais ce fut la tierce expedition')"}, I(CREI, 366, "p. 295"), "passage vniuersel", "ordinal"),
    (CREE, "main", "E1", "ordinal", "1", "The first vnder Vrbain", "EEBO-TCP A19602", {}, K("EEBO-TCP A19602"), "expedition", "pope"),
    (CREE, "main", "", "ordinal", "2", "and the second vnder Paschal Anno. 1101", "EEBO-TCP A19602", R1101, K("EEBO-TCP A19602"), "expedition", "pope"),
    (CREE, "main", "E2", "ordinal", "3", "but the third expedition to goe into Ierusalem", "EEBO-TCP A19602", {}, K("EEBO-TCP A19602"), "expedition", "pope"),
    (CREE, "main", "E3", "ordinal", "4", "In this time was the fourth expedition made beyond the Sea and there were crossed vnto it the King of France Philip Augustus", "EEBO-TCP A19602", {}, K("EEBO-TCP A19602"), "expedition", "pope"),
    (CREE, "reported", "E2", "ordinal", "2", "this was the second vniuersall voyage as Iohn le Maire saith", "EEBO-TCP A19602", {"notes": "[Q:rank=vniuersall]"}, K("EEBO-TCP A19602"), "vniuersall voyage", "ordinal"),
    (FAV, "main", "E2", "ordinal", "2", "Le Second Voyage de la Terre Saincte fut fait par nostre Roy Louis le Ieune, Septiesme du nom, qui se croisa au Parlement General tenu à Vezelay", "p. 1540 (leaf 633)", {}, I(FAVI, 633, "p. 1540"), "Voyage", "ordinal+name"),
    (FAV, "main", "C", "ordinal", "4", "Le quatriesme Voyage d'Outre-Mer, entrepris par les Paladins François, fut en l'Année Mil cent quatre vingts dixhuit", "p. 1548 (leaf 640)", {}, I(FAVI, 640, "p. 1548"), "Voyage d'Outre-Mer", "ordinal+date"),
    (FAVE, "main", "E2", "ordinal", "2", "The Second Voyage to the Holy-Land was made by our King Lewes the younger", "EEBO-TCP A00580", {}, K("EEBO-TCP A00580"), "Voyage", "ordinal+name"),
    (FAVE, "main", "E3", "ordinal", "3", "The Third Voyage beyond the Seas was perfourmed by King Phillip Augustus", "EEBO-TCP A00580", {}, K("EEBO-TCP A00580"), "Voyage", "ordinal+name"),
    (FAVE, "main", "C", "ordinal", "4", "Of the Fourth Voyage to the Holy-Land THibault Count Palatine of Brie and of Champaigne", "EEBO-TCP A00580", {}, K("EEBO-TCP A00580"), "Voyage", "ordinal+name"),
    (PAS, "main", "", "total", "6", "Je trouve que nous fismes six voyages notables, tant pour aller conquerir que pour côserver la terre Saincte", "livre VI, ch. XXV, p. 532 (leaf 549)", {"notes": "a count of the French voyages"}, I(PASI, 549, "p. 532"), "voyages", ""),
    (PAS, "main", "E1", "ordinal", "1", "Le premier sous le regne de Philippes I.", "p. 532", {}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (PAS, "main", "E2", "ordinal", "2", "le second sous Louys le Ieune", "p. 532", {}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (PAS, "main", "E3", "ordinal", "3", "le tiers sous Philippes second, dit le Conquerant", "p. 532; also 'le troisiesme voyage, qui fut conclud l'an 1188' (OCR)", {}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (PAS, "main", "C", "ordinal", "4", "le quart par Baudoüin Comte de Flandres", "p. 532; also 'Baudouin Comte de Flandres au quatriesme voyage' (OCR)", {}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (PAS, "main", "L1", "ordinal", "5", "les 5. & 6. par sainct Louys", "p. 532", {"notes": "the fifth and sixth are given together; the text then has Louis taken in the first and dead in the second"}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (PAS, "main", "L2", "ordinal", "6", "les 5. & 6. par sainct Louys", "p. 532", {"label": "last"}, I(PASI, 549, "p. 532"), "voyage", "ordinal+name"),
    (MAYE, "main", "D", "ordinal", "5", "the Councell of Saint Iohn de Latran held by Pope Innocent the third which was the fifth expedition made by publike decree and Councell by the which Andrew king of Hungarie was named Generall", "EEBO-TCP A07363", {"notes": "[Q:rank=publike decree and Councell]"}, K("EEBO-TCP A07363"), "expedition", "ordinal+name"),
    (CUR, "main", "", "ordinal", "2", "altera expeditio in Syriam facta est: profecti sunt Vuilhelmus Aquitaniae dux, Vgo Magnus ... Stephanus Carnutum comes, qui ex priore expeditione domum reuersus erat", "lib. III, p. 124 (leaf 122)", dict(R1101, notes="'altera' set against 'priore'; put under Baldwin II by Curione"), I(CURI, 122, "p. 124"), "expeditio", "description"),
    (GRE, "main", "E1", "ordinal", "1", "Auctore Anonymo quodam, qui illo ipso tempore, quo prima expeditio, Duce Godefrido Bullionio, suscepta est, vivebat", "book II (text offset 0.79; OCR)", {"notes": "OCR only; several other 'prima expeditio' places"}, [("narrative", "offset 0.79", "no", "")], "expeditio", "ordinal+name"),
    (GRE, "main", "", "ordinal", "2", "altera haec expeditio Cruciata in terram sanctam miserrime dissipata", "p. 33 (leaf 252)", dict(R1101, notes="[Q:rank=publica] 'ex hac altera, eaque publica expeditione' on the same page"), I(GREI, 252, "p. 33"), "expeditio Cruciata", "description"),
]

# ---------------------------------------------------------------- work attributes (coded from title page, imprint and author)
ATTRS = [
    (LEM, "FN09", "erudite", "court;general", "catholic", "yes", "Court historian of Margaret of Austria; text written 1511"),
    (LEME, "FN09", "erudite", "general", "protestant", "yes", "Henrician London, 1539 (anti-papal context)"),
    (CRE, "FN10", "church_manual", "general", "protestant", "yes", "Geneva printer and martyrologist"),
    (CREE, "FN10", "church_manual", "general", "protestant", "yes", ""),
    (FAV, "FO06", "erudite", "court;general", "catholic", "unknown", "Parisian avocat; also FN11"),
    (FAVE, "FO06", "erudite", "general", "unknown", "unknown", ""),
    (PAS, "FC10", "erudite", "general", "catholic", "no", "Gallican lawyer"),
    (MAYE, "FN12", "high_narrative", "general", "protestant", "unknown", "Huguenot author; English translation"),
    (CUR, "FT08", "erudite", "scholars", "protestant", "no", "Italian exile at Basel"),
    (GRE, "FS07", "erudite", "scholars", "catholic", "yes", "Jesuit, Ingolstadt; 'publica expeditio'"),
    (PL81, "FP01", "papal_history", "scholars", "catholic", "no", ""),
    (PL62, "FP01", "papal_history", "scholars", "catholic", "no", "with Panvinio's continuation"),
    (DIV, "", "erudite", "scholars", "catholic", "unknown", "citation target (Miraeus)"),
]

# ---------------------------------------------------------------- citation chains (protocol 6)
CHAINS = [
    ("se-1622-miraeus-fasti", GRE, "Gretser, De Cruce Christi (Ingolstadt 1598-1605)", "Gretserum ... consulat (protocol section 4; Miraeus's wording not re-read this session)", "15 July", "yes", "1", "",
     "Numbers the first and second (1101) only, in Miraeus's unit ('expeditio Cruciata'). Rule 2: cited for the list, so Gretser's own sources are checked one hop further (open)"),
    ("se-1622-miraeus-fasti", DIV, "Divaeus, Rerum Brabanticarum libri XIX (1610)", "named near the crusade passage (startup prompt; not re-read)", "", "no", "1", "1", "OCR negative"),
    ("se-1622-miraeus-fasti", "", "Robert of Torigni (Robertus de Monte), continuation of Sigebert of Gembloux", "named near the crusade passage (startup prompt; not re-read)", "", "open", "1", "3",
     "Medieval source: ends the print chain and passes to f_medieval. The Paris 1513 Sigebert (ARes10521) has no numbered expedition at OCR level; whether it carries Robert's continuation is not checked"),
    ("se-1622-miraeus-fasti", "", "'Ioannes Scholasticus Santensis'", "named near the crusade passage (startup prompt; not re-read)", "", "not_reached", "1", "4", "Not identified; on the author's list"),
    (LEM, PL81, "Platina, Vitae pontificum", "Par lhistoire de Platina il semble que le dessus nôme pape Eugene troisiesme fut present audict Côcile", "fol. XXXI", "no", "1", "1",
     "Platina 1481 and 1562 (with Panvinio) number nothing at OCR level; Lemaire cites him for Eugenius's presence, not for the count"),
    (LEM, "", "Lemaire's own 'recueil sommaire ... de tous les aultres passaiges' in another work", "Et nous en auons fait vng recueil sommaire & de tous les aultres passaiges qui ont este depuis en vne autre oeuvre par moy compillee", "fol. XXIX r", "open", "1", "",
     "Not identified; candidates are Lemaire's chronicle-type works (the Illustrations de Gaule, the Légende des Vénitiens). On the author's list"),
    (CRE, LEM, "Jean Lemaire de Belges", "& fut le secod passage vniuersel, ce dit Iean le Maire", "p. 295", "yes", "1", "",
     "Crespin reports Lemaire's count and sets his own against it (third expedition, with 1101 second)"),
]
CITES = [
    dict(citing_work_id=CRE, cited_work_id=LEM, relation="names", relation_note="reports Lemaire's 'second passage vniuersel' and corrects it to the third expedition", evidence="p. 295: '& fut le secod passage vniuersel, ce dit Iean le Maire. Mais ce fut la tierce expedition'", confidence="documented"),
    dict(citing_work_id=LEM, cited_work_id=PL81, relation="names", relation_note="cites Platina on Eugenius III at Vézelay", evidence="fol. XXXI: 'Par lhistoire de Platina il semble que...'", confidence="documented"),
    dict(citing_work_id=CREE, cited_work_id=LEM, relation="names", relation_note="(translation of Crespin) 'as Iohn le Maire saith'", evidence="EEBO-TCP A19602", confidence="documented"),
]

# ================================================================ apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
for w in works:
    add = WORK_UPDATES.get(w["work_id"])
    if add and add not in w["notes"]:
        w["notes"] = (w["notes"] + " | " if w["notes"] else "") + add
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
                          notes=("coded 2026-12-08 from title, imprint and author before reading; " + note).strip("; ")))
write(SF / "work_attrs.csv", tcols, trows)

hcols, hrows = read(SF / "chains.csv")
hk = {(r["from_work"], r["to_label"]) for r in hrows}
for fw, tw, tl, ph, loc, tn, hop, stop, note in CHAINS:
    if (fw, tl) not in hk:
        hrows.append(dict(from_work=fw, to_work=tw, to_label=tl, cited_phrase=ph, locator=loc, to_numbers=tn, hop=hop, stop_rule=stop, notes=note))
write(SF / "chains.csv", hcols, hrows)

ccols2, crows = read(DATA / "citations.csv")
ck = {(r["citing_work_id"], r["cited_work_id"], r["cited_agent_id"]) for r in crows}
for c in CITES:
    if (c["citing_work_id"], c["cited_work_id"], "") not in ck:
        crows.append({k: c.get(k, "") for k in ccols2})
write(DATA / "citations.csv", ccols2, crows)

# frame statuses
fcols, frows = read(SF / "frame.csv")
READ = {"FN09": (LEM + ";" + LEME, "read"), "FN10": (CRE + ";" + CREE, "read"), "FN11": (FAV + ";" + FAVE, "partial"), "FO06": (FAV + ";" + FAVE, "partial"),
        "FN12": (MAYE, "partial"), "FC10": ("1590-etienne-pasquier;" + PAS, "partial"), "FT08": (CUR, "partial"), "FS07": (GRE, "partial"),
        "FP01": (PL81 + ";" + PL62, "partial"), "FC03": ("1550-carion-bullinger", "partial")}
for r in frows:
    if r["frame_id"] in READ:
        ex, st = READ[r["frame_id"]]
        r["existing_work_ids"] = ";".join(dict.fromkeys([x for x in (r["existing_work_ids"].split(";") + ex.split(";")) if x]))
        r["status"] = st
        tag = "[2026-12-08] read in Session 1; see notes/findings/2026-12-08-strand-f-session-0-1.md"
        if tag not in r["notes"]:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + tag
write(SF / "frame.csv", fcols, frows)
print("works", len(works), "claims", len(claims), "loci", len(lrows), "attrs", len(arows), "work_attrs", len(trows), "chains", len(hrows), "citations", len(crows))
