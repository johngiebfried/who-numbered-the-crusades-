"""Strand F, Session 1 continued (9 December 2026): earliest editions, the papal annals, the start nodes' sources.

Reads in the browser: MDZ (IIIF search-in-volume and page images; site search API from a digitale-sammlungen.de tab)
and archive.org (djvu text, in-book search, IIIF page images). Same conventions as add_strand_f_2026_12_08.py; run that
script first. Rerunnable: rows already present are skipped; the two corrections below are idempotent.
Then run derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SF = DATA / "strand_f"
TODAY, CODER, SRC = "2026-12-09", "Claude", "strand_f"
IA = "https://iiif.archive.org/iiif/{id}${leaf}/full/,1600/0/default.jpg"
MDZ = "https://api.digitale-sammlungen.de/iiif/image/v2/{id}_{n:05d}/full/,1600/0/default.jpg"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


LEM12, LEM12I = "sf-1512-lemaire-traictie", "bub_gb_Nduno1wcrDkC"
CRE61, CRE61I = "sf-1561-crespin-estat-eglise", "bsb11344716"
PAS96, PAS96I = "sf-1596-pasquier-recherches", "bsb10143165"
MAY08, MAY08I = "sf-1608-mayerne-histoire-espagne", "bsb10796240"
MIR09, MIR09I = "sf-1609-miraeus-origines", "bsb11211278"
MEN13 = "sf-1613-mennens-deliciae"
CIA01 = "sf-1601-ciaconius-vitae"
BAR09 = "sf-1609-baronius-annales-12"
BZO27 = "sf-1627-bzovius-annales"
PLA66 = "sf-1666-platina-vite"
MIC42 = "sf-1642-michieli-tesoro"
CRE81, FAV, LEM33 = "sf-1581-crespin-estat-eglise", "sf-1620-favyn-theatre", "sf-1533-lemaire-promptuaire"
FAVI = "bub_gb_0c0ipp13AsoC"

NEG = dict(enumerates="no", scheme_family="none", signature_match="no", verification_level="full_text", title_page_checked="no", research_pass=SRC)
WORKS = [
    dict(work_id=LEM12, label="Jean Lemaire de Belges, Le traictie de la difference des scismes et des concilles (Paris 1512)", author="Jean Lemaire de Belges",
         work="Le traictie intitule de la difference des scismes et des concilles de leglise (with La vraye histoire du prince Syach Ysmail, dit Sophy, and the Blason des armes des Venitiens)",
         edition="Paris: Geoffroy de Marnef, for the author, 1512 (colophon); the title page reads 1511. The Lyon 1511 first edition not read",
         year_label="1512 (text dated 1511)", year_sort="1512", place_publisher="Paris: Geoffroy de Marnef", pages="leaves 32, 34 and 51 (archive.org)",
         language="French", tradition="France", genre="Church history", census_frame="strand_f_sweep", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3 ('passage vniuersel')",
         highest_ordinal="3", organized_by="councils and schisms, in three parts", scheme_family="other", signature_match="no",
         how_verified="archive.org djvu text (Gothic type, poor OCR) and IIIF page images of leaves 32, 34 and 51 (browser)", url=f"https://archive.org/details/{LEM12I}",
         verification_level="full_text", title_page_checked="yes_ocr", title_page_note="Title in the archive.org record ('... 1511'); colophon (OCR): 'Imprime a Paris lan Mil.v.c.xij pour maistre Jan Lemaire ... par Geoffroy de Marnef libraire ... a lenseigne du pellican'",
         research_pass=SRC,
         notes="The earliest edition read of Lemaire's count (see " + LEM33 + " for the 1533 reissue). All three read on the page images (abbreviations expanded). Leaf 32: heading 'Du concille de Vezelay en Bourgoigne/celebre du temps du roy Loys le Jeune/ou se publia la seconde croisee', and below '...Henry Dangleterre/et autres princes et fut le second passaige vniuersel', followed by 'Par lhistoire de Platina'. Leaf 34: 'Et fut nomme ledit subside/La disme Salhadin. Aussi se croisa oudit passaige/lempereur Federic/premier de ce nom surnomme Barberousse. Et fut lors le troisiesme passaige vniuersel.' Leaf 51: 'Et fut lors publie/le grand passaige/et le premier vniuersel/de Godefroy de Buillon.' The heading on leaf 32 is the earliest 'seconde croisee' found so far."),
    dict(work_id=CRE61, label="L'estat de l'Église avec le discours des temps (1561 edition)", author="Jean de Hainault (MDZ: '[par Jean de Hainault]'); the 1581 and later editions go under Jean Crespin",
         work="L'estat de l'église, avec le discours des temps, depuis les apostres, sous Néron, jusques à présent sous Charles V", edition="1561 edition, s.l. (MDZ; 540 pp.); earlier editions not reached",
         year_label="1561 (first edition 1556)", year_sort="1561", place_publisher="s.l. [Geneva]", pages="pp. 367 (canvas 391), 384 (canvas 408)", language="French", tradition="Switzerland",
         genre="Church history", census_frame="strand_f_sweep", enumerates="yes", numbering_shorthand="E1 1, 1101 2, E2 3, E3 4 (expeditions); reports Lemaire's E2 2",
         highest_ordinal="4", organized_by="pontificates, year by year", scheme_family="other", signature_match="no",
         how_verified="MDZ IIIF search-in-volume (browser); pp. 367 and 384 viewed on the page images", url="https://www.digitale-sammlungen.de/en/view/bsb11344716",
         verification_level="full_text", title_page_checked="partly", title_page_note="MDZ manifest: title, '[par Jean de Hainault]', S.l., 1561",
         research_pass=SRC,
         notes="The earliest edition read of the count that the 1581 edition carries (" + CRE81 + "). Attribution open: MDZ catalogs this edition under Jean de Hainault, the 1581 copy goes under Crespin; the numbering is attested in the 1561 text whoever compiled it. P. 367 (Eugene III; margin 'Iean le Maire.'), on the page image: '...voy La mer des hist. toutesfois en cedit voyage ils ne firent gueres de choses dignes de memoire: & fut le second passage vniuersel, ce dit Iean le Maire. Mais ce fut la tierce expedition pour aller en Ierusalem. La premiere sous Vrbain II. la seconde sous Paschal l'an mille cent & vn.' P. 384 (margin 'Disme Saladin.'), on the page image: 'De son temps fut la quatrieme expedition outre mer, & se croiserent le roy de France Philipe auguste, Henry roy d'Angleterre: & fut mis sus vn decime de tous les benefices & reuenus des gens d'eglise, pour subuenir aux frais de la guerre, & fut nommé ce subside, le disme Saladin. Iean le Maire.' Lemaire is cited at both places; the second follows his leaf 34 ('La disme Salhadin') but renumbers the passage."),
    dict(work_id=PAS96, label="Étienne Pasquier, Les recherches de la France, livre V ch. XII (Paris 1596)", author="Étienne Pasquier", work="Les recherches de la France",
         edition="Paris: Jamet Mettayer and Pierre L'Huillier, 1596 (folio; books I-VI)", year_label="1596", year_sort="1596", place_publisher="Paris: Jamet Mettayer and Pierre L'Huillier",
         pages="livre V, ch. XII, fol. 270v (canvas 552)", language="French", tradition="France", genre="History", census_frame="f_chronicle", enumerates="yes",
         numbering_shorthand="total 6 'voyages notables': E1 1, E2 2, E3 3, C 4, L1 5, L2 6", highest_ordinal="6", organized_by="essay chapter", scheme_family="other", signature_match="no",
         how_verified="MDZ IIIF search-in-volume (browser); fol. 270v viewed on the page image; imprint from the MDZ manifest", url="https://www.digitale-sammlungen.de/en/view/bsb10143165",
         verification_level="full_text", title_page_checked="yes_ocr", title_page_note="MDZ manifest: 'A Paris, Chez Iamet Mettayer, et Pierre L'huillier, Imprimeurs & Libraires', 1596; [4], 377, [16] Bl.",
         research_pass=SRC,
         notes="The chapter is in print in 1596, as livre V ch. XII (the table of contents, canvas 11: 'Ch.12.f.270'). Canvas 552, on the page image: 'Quel fruit nous rapportasmes des voyages d'outremer, que noz ancestres appelloient Croisades. Chapitre XII. Je trouue que nous feimes six voyages notables, tant pour aller conquerir, que conseruer la Terre saincte, lors que nous l'eusmes conquise. Le premier souz le regne de Philippes premier, le second souz Louys le Ieune, le tiers souz Philippes second, dit le Conquerant, le quart par Baudouin, Comte de Flandres, les cinq & sixiesme par S. Louys.' Twenty-six years before Miraeus."),
    dict(work_id=MAY08, label="Mayerne Turquet, Histoire générale d'Espagne (Paris 1608)", author="Louis de Mayerne Turquet", work="Histoire générale d'Espagne, comprise en XXX livres",
         edition="Paris 1608 (second edition; Lyon 1587 first edition not reached)", year_label="1608 (first edition 1587)", year_sort="1608", place_publisher="Paris",
         pages="vol. 1, p. 436 (canvas 462)", language="French", tradition="France", genre="History", census_frame="strand_f_sweep", enumerates="partial",
         numbering_shorthand="D 5 ('expedition faite par decret public & de Concile')", highest_ordinal="5", scheme_family="other", signature_match="no",
         how_verified="MDZ IIIF search-in-volume (browser); p. 436 viewed on the page image", url="https://www.digitale-sammlungen.de/en/view/bsb10796240",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="P. 436 (canvas 462): '...les admonitions, ordonnances & decrets du Concile de S. Iean de Latran, tenu par Pape Innocent iij. qui fut la cinquiesme expedition fai-' (the page ends mid-word; the next page not read). The French behind the 1612 English (sf-1612-mayerne-generall-historie)."),
    dict(work_id=MIR09, label="Miraeus, Origines equestrium sive militarium ordinum (Antwerp 1609)", author="Aubertus Miraeus", work="Origines equestrium sive militarium ordinum libri duo",
         edition="first edition", year_label="1609", year_sort="1609", place_publisher="Antwerp", pages="56 images; index (canvas 55)", language="Latin", tradition="Southern Netherlands", genre="History",
         census_frame="f_orders", how_verified="MDZ IIIF search-in-volume (expeditio, expeditionem, Cruciata, Cruciatae, Hierosolymam, CAPVT) and the index on the page image (canvas 55)",
         url="https://www.digitale-sammlungen.de/en/view/bsb11211278",
         notes="No crusade chapter, and no 'expeditio' or 'Cruciata' in the volume (search-in-volume); the index (canvas 55, page image) lists the orders only. The Hospitaller chapter already cites Gretser in the margin ('Iac. Gretserus lib.', canvas 11). Miraeus's ten are therefore first in print between 1609 and 1622, after Gretser's De Cruce t. III (1605).",
         **NEG),
    dict(work_id=MEN13, label="Frans Mennens, Deliciae equestrium sive militarium ordinum (Antwerp 1613)", author="Frans Mennens", work="Deliciae equestrium sive militarium ordinum et eorundem origines",
         year_label="1613", year_sort="1613", place_publisher="Antwerp", language="Latin", tradition="Southern Netherlands", genre="History", census_frame="strand_f_citation",
         how_verified="MDZ IIIF search-in-volume (bsb10455224): expeditio, expeditionem, Cruciata, Cruciatae, Hierosolymam, sacra", url="https://www.digitale-sammlungen.de/en/view/bsb10455224",
         notes="Canvas 63: 'tot belli sacri expeditiones in terram Sanctam susceptae, quae Cruciata aut via S. Sepulchri nomine, ab auctoribus commendantur' (no ordinal). Named by Schoonebeek 1697 as an authority on the orders (not at his crusade passage).", **NEG),
    dict(work_id=CIA01, label="Alfonso Chacón (Ciaconius), Vitae et gesta summorum pontificum (Rome 1601)", author="Alfonso Chacón", work="Vitae et gesta summorum pontificum",
         year_label="1601", year_sort="1601", place_publisher="Rome", language="Latin", tradition="Italy", genre="Church history", census_frame="f_papal",
         how_verified="MDZ IIIF search-in-volume (bsb11195658): expeditio, expeditionem, expeditione, expeditionis, profectio, read in context for ordinals", url="https://www.digitale-sammlungen.de/en/view/bsb11195658",
         notes="F2: no numbered crusade.", **NEG),
    dict(work_id=BAR09, label="Baronius, Annales ecclesiastici t. XII (Antwerp 1609)", author="Cesare Baronio", work="Annales ecclesiastici, tomus duodecimus (to 1198)", year_label="1609", year_sort="1609",
         place_publisher="Antwerp", language="Latin", tradition="Italy", genre="Church history", census_frame="f_papal",
         how_verified="MDZ IIIF search-in-volume (bsb11834581; t. XI, Antwerp 1608, bsb10938743, the same way): expeditio and its cases, read in context",
         url="https://www.digitale-sammlungen.de/en/view/bsb11834581",
         notes="F2: no numbered crusade. Only 'cum prior expeditio male cessisset' of the Second Crusade (canvas 380) and 'altera ... altera' in the sense of 'the one ... the other' (canvas 346: 'INDICTA duplex, altera (vt dictum est) in Palaestinam, altera aduersus boreales Paganos').", **NEG),
    dict(work_id=BZO27, label="Bzovius, Annalium ecclesiasticorum post Baronium tomus (1627)", author="Abraham Bzovius", work="Annalium ecclesiasticorum post Baronium tomus (archive.org copy)",
         year_label="1627", year_sort="1627", language="Latin", tradition="Italy", genre="Church history", census_frame="f_papal",
         how_verified="archive.org djvu text (bub_gb_K7_dP_p_Bf0C), OCR search for ordinal + expeditio/profectio/passagium/cruciata/traiectio; Bzovius's epitome of Baronius (1617, bub_gb_M_fu5Xg1v7gC) the same way",
         url="https://archive.org/details/bub_gb_K7_dP_p_Bf0C", notes="F2: no numbered crusade at OCR level in this tome or in the 1617 epitome. Which years the tome covers is not checked; t. XIII (1198-) not yet identified.", **NEG),
    dict(work_id=PLA66, label="Platina, Delle vite de' pontefici (Italian, 1666)", author="Bartolomeo Platina; continuators", work="Delle vite de' pontefici dal Salvator nostro fino a Paolo II, accresciute",
         year_label="1666", year_sort="1666", language="Italian", tradition="Italy", genre="Church history", census_frame="f_papal",
         how_verified="archive.org djvu text (bartolomeoplatin00plat), OCR search for ordinal + impresa/passaggio/crociata/spedizione", url="https://archive.org/details/bartolomeoplatin00plat",
         notes="The last continued edition before 1675 (Amendment 1.4). No numbered crusade; 'questa impresa' only.", **NEG),
    dict(work_id=MIC42, label="Joseph Micheli y Márquez, Tesoro militar de cavalleria (Madrid 1642)", author="Joseph Micheli y Márquez", work="Tesoro militar de cavalleria",
         year_label="1642", year_sort="1642", place_publisher="Madrid", language="Spanish", tradition="Spain", genre="History", census_frame="strand_f_citation",
         how_verified="MDZ IIIF search-in-volume (bsb10329137): cruzada, jornada, expedicion, passage, passaje", url="https://www.digitale-sammlungen.de/en/view/bsb10329137",
         notes="Named by Schoonebeek 1697 as an authority on the orders (not at his crusade passage). No numbered crusade.", **NEG),
]
WORK_NOTES = {
    "se-1697-huebner-kurtze-fragen": "[2026-12-09, Strand F] Sources: Hübner names none on pp. 596-598 (MDZ bsb10032494, canvases 658-660, page images). His four are keyed to emperors (Conrad III, Frederick Barbarossa, Frederick II), not to popes. The 'Haupt-Expeditiones' are set against the smaller sailings: 'wie denn damahls aus den Niederlanden ordentlich eine Flotte nach der andern gegen Orient absegelte / welche durch die Straße bey Gibraltar paßirte / und unterwegens bißweilen dem Könige in Portugall einen guten Ritter-Dienst that: Dennoch aber / wenn man die Haupt-Expeditiones rechnen will / so sind ihrer ...' (canvas 659, p. 597; text layer). The Netherlandish detail points to a Dutch source (inference).",
    "se-1697-schoonebeek-krygsorders": "[2026-12-09, Strand F] Sources: none named in or near the crusade passage (pp. 166-170, claims c01434-c01442). Mennens 1613 and Michieli 1642, named in the book as authorities on the orders, number nothing (sf-1613-mennens-deliciae, sf-1642-michieli-tesoro).",
    "sf-1605-gretser-de-cruce-3": "[2026-12-09] Gretser declines to fix a count: 'Numerent alij arbitratu suo has sacrae militiae expeditiones. Mihi minores p[raetermittenti] ...' (book II ch. XII, text offset 0.483; OCR, not yet on the image). His 1101 chapter ends 'Et haec de altera expeditione, primo Balduini Primi coronati Regis anno, a supradictis nationibus suscepta. Tyr. lib. [x]' (offset 0.495; OCR) and cites the 'epitome Bellorum sacrorum' beside William of Tyre.",
    FAV: "[2026-12-09] The French also numbers the first ('En ce premier Voyage de la Terre Saincte le Roy Philippes Premier', leaf 632, image). The third (Philip Augustus, p. 1543) is unnumbered in the French: the 'Third Voyage' of the 1623 English is the translator's.",
    CRE81: "[2026-12-09] The fourth confirmed on the page image: p. 310 (leaf 381), under Lucius III.",
    LEM33: "[2026-12-09] The same three passages are in the Paris 1512 edition (" + LEM12 + "), the earliest read.",
    "sf-1633-pasquier-recherches": "[2026-12-09] The chapter is in print in 1596 (" + PAS96 + ", livre V ch. XII), twenty-six years before Miraeus.",
    "sf-1612-mayerne-generall-historie": "[2026-12-09] The French (Paris 1608, " + MAY08 + ") has 'la cinquiesme expedition' at the same place.",
}


def I(id_, leaf, page):
    return [("narrative", page, "yes", IA.format(id=id_, leaf=leaf))]


def M(id_, n, page):
    return [("narrative", page, "yes", MDZ.format(id=id_, n=n))]


R1101 = {"referent_text": "crusade of 1101"}
CL = [
    (LEM12, "main", "E1", "ordinal", "1", "Et fut lors publie/le grand passaige/et le premier vniuersel/de Godefroy de Buillon", "leaf 51", {"notes": "[Q:rank=vniuersel]"}, I(LEM12I, 51, "leaf 51"), "passage vniuersel", "ordinal+name"),
    (LEM12, "main", "E2", "ordinal", "2", "et autres princes et fut le second passaige vniuersel", "leaf 32", {"notes": "[Q:rank=vniuersel] heading on the same leaf: 'Du concille de Vezelay en Bourgoigne/celebre du temps du roy Loys le Jeune/ou se publia la seconde croisee'"}, I(LEM12I, 32, "leaf 32"), "passage vniuersel", "ordinal"),
    (LEM12, "main", "E3", "ordinal", "3", "Aussi se croisa oudit passaige/lempereur Federic/premier de ce nom surnomme Barberousse. Et fut lors le troisiesme passaige vniuersel", "leaf 34", {"notes": "[Q:rank=vniuersel] abbreviations expanded"}, I(LEM12I, 34, "leaf 34"), "passaige vniuersel", "ordinal"),
    (CRE61, "main", "E1", "ordinal", "1", "La premiere sous Vrbain II.", "p. 367", {}, M(CRE61I, 391, "p. 367"), "expedition", "pope"),
    (CRE61, "main", "", "ordinal", "2", "la seconde sous Paschal l'an mille cent & vn", "p. 367", R1101, M(CRE61I, 391, "p. 367"), "expedition", "pope"),
    (CRE61, "main", "E2", "ordinal", "3", "Mais ce fut la tierce expedition pour aller en Ierusalem", "p. 367", {}, M(CRE61I, 391, "p. 367"), "expedition", "pope"),
    (CRE61, "main", "E3", "ordinal", "4", "De son temps fut la quatrieme expedition outre mer, & se croiserent le roy de France Philipe auguste, Henry roy d'Angleterre", "p. 384", {"notes": "margin 'Disme Saladin'; the paragraph ends 'Iean le Maire.'"}, M(CRE61I, 408, "p. 384"), "expedition", "pope"),
    (CRE61, "reported", "E2", "ordinal", "2", "& fut le second passage vniuersel, ce dit Iean le Maire", "p. 367", {"notes": "[Q:rank=vniuersel]"}, M(CRE61I, 391, "p. 367"), "passage vniuersel", "ordinal"),
    (PAS96, "main", "", "total", "6", "Je trouue que nous feimes six voyages notables, tant pour aller conquerir, que conseruer la Terre saincte", "livre V ch. XII, fol. 270v", {"notes": "a count of the French voyages"}, M(PAS96I, 552, "fol. 270v"), "voyages", ""),
    (PAS96, "main", "E1", "ordinal", "1", "Le premier souz le regne de Philippes premier", "fol. 270v", {}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (PAS96, "main", "E2", "ordinal", "2", "le second souz Louys le Ieune", "fol. 270v", {}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (PAS96, "main", "E3", "ordinal", "3", "le tiers souz Philippes second, dit le Conquerant", "fol. 270v", {}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (PAS96, "main", "C", "ordinal", "4", "le quart par Baudouin, Comte de Flandres", "fol. 270v", {}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (PAS96, "main", "L1", "ordinal", "5", "les cinq & sixiesme par S. Louys", "fol. 270v", {}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (PAS96, "main", "L2", "ordinal", "6", "les cinq & sixiesme par S. Louys", "fol. 270v", {"label": "last"}, M(PAS96I, 552, "fol. 270v"), "voyage", "ordinal+name"),
    (MAY08, "main", "D", "ordinal", "5", "les admonitions, ordonnances & decrets du Concile de S. Iean de Latran, tenu par Pape Innocent iij. qui fut la cinquiesme expedition fai-", "vol. 1, p. 436", {"notes": "the page ends mid-word"}, M(MAY08I, 462, "p. 436"), "expedition", "ordinal+name"),
    (FAV, "main", "E1", "ordinal", "1", "En ce premier Voyage de la Terre Saincte le Roy Philippes Premier auoit inconsiderément faict veu d'y marcher armé", "leaf 632", {}, I(FAVI, 632, "leaf 632"), "Voyage", "ordinal+name"),
]
ATTRS = [
    (LEM12, "FN09", "erudite", "court;general", "catholic", "yes", "court historian of Margaret of Austria; printed for the author"),
    (CRE61, "FN10", "church_manual", "general", "protestant", "yes", ""),
    (PAS96, "FC10", "erudite", "general", "catholic", "no", "Gallican lawyer"),
    (MAY08, "FN12", "high_narrative", "general", "protestant", "unknown", "Huguenot"),
    (MIR09, "FO07", "erudite", "scholars", "catholic", "no", "first edition, no crusade chapter"),
    (MEN13, "", "erudite", "scholars", "catholic", "no", "citation target (Schoonebeek, book level)"),
    (CIA01, "FP03", "papal_history", "scholars", "catholic", "no", ""),
    (BAR09, "FP04", "papal_history", "scholars", "catholic", "no", ""),
    (BZO27, "FP05", "papal_history", "scholars", "catholic", "no", ""),
    (PLA66, "FP28", "papal_history", "general", "catholic", "no", "last continued edition before 1675"),
    (MIC42, "", "erudite", "court", "catholic", "no", "citation target (Schoonebeek, book level)"),
]
CHAINS = [
    (CRE61, LEM12, "Jean Lemaire de Belges", "& fut le second passage vniuersel, ce dit Iean le Maire ... [p. 384:] le disme Saladin. Iean le Maire.", "pp. 367, 384", "yes", "1", "",
     "The 1561 edition names Lemaire at the second passage (and renumbers it the third expedition) and at the fourth expedition"),
    (CRE61, "", "La Mer des histoires", "voy La mer des hist.", "p. 367", "open", "1", "",
     "Cited just before the count on p. 367 (and at the paragraph before the fourth on p. 384). The Mer des histoires (Paris 1488-89) not yet read for ordinals"),
    ("sf-1605-gretser-de-cruce-3", "", "William of Tyre, book X", "Et haec de altera expeditione ... suscepta. Tyr. lib. [x] (OCR)", "book II ch. XII (text offset 0.495)", "no", "2", "3",
     "Gretser's authority for the 1101 expedition is William of Tyre (medieval: rule 3). William narrates 1101 without an ordinal"),
    ("sf-1605-gretser-de-cruce-3", "", "Epitome bellorum sacrorum", "vt praeter Tyrium testatur epitome Bellorum sacrorum (OCR)", "book II ch. XII (text offset 0.495)", "open", "2", "",
     "A sixteenth-century epitome cited beside William of Tyre; edition not identified, not read"),
]
SWEEP = {  # identifier -> (status, work_id, note) for sweep_hits.csv (applied by build_strand_f_sweep_hits.py from data/strand_f/sweep_raw/triage.tsv)
}

# ================================================================ apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
for w in works:
    add = WORK_NOTES.get(w["work_id"])
    if add and add not in w["notes"]:
        w["notes"] = (w["notes"] + " | " if w["notes"] else "") + add
    if w["work_id"] == FAV:
        w["numbering_shorthand"] = "E1 1, E2 2, C 4 (French voyages; the third unnumbered in the French)"
    if w["work_id"] == CRE81:
        w["pages"] = "pp. 294-295 (leaves 365-366); p. 310 (leaf 381)"
        w["how_verified"] = "archive.org djvu text (EEBO copy, browser); pp. 295 and 310 viewed on the page images (leaves 366, 381)"
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c): c for c in claims}
# correction: Crespin 1581's fourth, now seen on the page image (the phrase stays as the OCR gave it)
crespin4 = None
for c in claims:
    if c["work_id"] == CRE81 and c["expedition_id"] == "E3" and c["ordinal"] == "4" and c["count"] == "main":
        c["locator"] = "p. 310 (leaf 381)"
        c["notes"] = "seen on the page image 2026-12-09 (p. 310, leaf 381)"
        crespin4 = c["claim_id"]
assert crespin4, "Crespin 1581 E3 claim not found"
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
    if r["claim_id"] == crespin4 and r["locus"] == "narrative":
        r.update(page="p. 310", image_checked="yes", image_url=IA.format(id="bim_early-english-books-1641-1700_jean-crespin_1581", leaf=381))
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
                          notes=("coded 2026-12-09 from title, imprint and author before reading; " + note).strip("; ")))
write(SF / "work_attrs.csv", tcols, trows)

hcols, hrows = read(SF / "chains.csv")
hk = {(r["from_work"], r["to_label"]) for r in hrows}
for fw, tw, tl, ph, loc, tn, hop, stop, note in CHAINS:
    if (fw, tl) not in hk:
        hrows.append(dict(from_work=fw, to_work=tw, to_label=tl, cited_phrase=ph, locator=loc, to_numbers=tn, hop=hop, stop_rule=stop, notes=note))
write(SF / "chains.csv", hcols, hrows)

ccols2, crows = read(DATA / "citations.csv")
ck = {(r["citing_work_id"], r["cited_work_id"]) for r in crows}
for c in [dict(citing_work_id=CRE61, cited_work_id=LEM12, relation="names", relation_note="reports Lemaire's 'second passage vniuersel' and corrects it; cites him again at the fourth expedition", evidence="pp. 367, 384 (images)", confidence="documented")]:
    if (c["citing_work_id"], c["cited_work_id"]) not in ck:
        crows.append({k: c.get(k, "") for k in ccols2})
write(DATA / "citations.csv", ccols2, crows)

fcols, frows = read(SF / "frame.csv")
READ = {"FN09": (LEM12, "read"), "FN10": (CRE61, "read"), "FC10": (PAS96, "read"), "FN12": (MAY08, "read"), "FO07": (MIR09, "read"), "FO06": (FAV, "read"), "FN11": (FAV, "read"),
        "FP03": (CIA01, "partial"), "FP04": (BAR09, "partial"), "FP05": (BZO27, "partial"), "FP28": (PLA66, "partial"),
        "FN07": ("", "read"), "FN08": ("", "read")}
for r in frows:
    if r["frame_id"] in READ:
        ex, st = READ[r["frame_id"]]
        if ex:
            r["existing_work_ids"] = ";".join(dict.fromkeys([x for x in (r["existing_work_ids"].split(";") + [ex]) if x]))
        r["status"] = st
        tag = "[2026-12-09] Session 1b; see notes/findings/2026-12-09-strand-f-session-1b.md"
        if tag not in r["notes"]:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + tag
write(SF / "frame.csv", fcols, frows)
print("works", len(works), "claims", len(claims), "loci", len(lrows), "work_attrs", len(trows), "chains", len(hrows), "citations", len(crows))
