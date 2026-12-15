"""French numeral and count-phrase sweep, 1800-1822 (gap item 2), 15 December 2026.
Findings: notes/findings/2026-12-15-french-numeral-sweep.md.

Question: does anything printed in French before Desmichels's Tableau chronologique (registered 21 December 1822) carry the
modern eight? Earlier sweeps (Strand C, Gallica sweep, Strand G) searched ordinal words and "huit croisades"; this pass searched
numeral ordinals (4e, 5e., IVe, VIe ...) and count phrases ("en comptent huit", "on en compte sept") on archive.org full text.

Result: yes. Choiseul-Daillecourt, De l'influence des croisades (Paris: Tilliard, 1809), note 12, pp. 224-225, lists the complete
modern eight in numerals (1e ... 8e et dernière), and Peignot (Paris: Renouard, 1817) copies it with attribution.

Reads: archive.org djvu text and page images (IIIF) in Claude in Chrome. Coded under Strand C (pre-1823 search for the modern eight).
Rerunnable: rows already present are skipped; notes carry the [2026-12-15 N] tag. Then run derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 N]"
IA = lambda i: f"https://archive.org/details/{i}"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows, eol="\n"):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator=eol)
        w.writeheader()
        w.writerows(rows)


def add_note(row, field, text):
    if TAG not in row.get(field, ""):
        row[field] = (row[field] + " | " if row.get(field) else "") + f"{TAG} {text}"


IAV = "archive.org djvu text read in Claude in Chrome (15 Dec 2026); imprint from archive.org metadata and OCR title page"
IMG = "archive.org djvu text and page images (IIIF) viewed in Claude in Chrome, 15 Dec 2026"

# ---------------------------------------------------------------- new works
W = [
    dict(work_id="sc-1809-choiseul-daillecourt-influence", label="Choiseul-Daillecourt, De l'influence des croisades sur l'état des peuples de l'Europe (Tilliard, 1809), note 12",
         author="Maxime de Choiseul-Daillecourt", work="De l'influence des croisades sur l'état des peuples de l'Europe", edition="1st ed.", year_label="1809", year_sort="1809",
         place_publisher="Paris: Tilliard frères", pages="224-225 (Preuves et éclaircissemens, note 12)", language="French", tradition="France", genre="Scholarship",
         census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8 'et dernière'; reports a seven that omits D",
         highest_ordinal="8", organized_by="numbered list in a note", scheme_family="modern_eight", signature_match="modern",
         quote="Il y a des auteurs qui ne comptent que sept Croisades, ne faisant pas mention de celle d'André II, roi de Hongrie; d'autres en comptent huit: 1e. Croisade en 1095 ... 5e. André, roi de Hongrie, prit la croix en 1217 ... 6e. Frédéric II se croisa en 1228 ... 7e. En 1248 saint Louis passe en Asie ... 8e. et dernière Croisade, qui se termine par la mort de saint Louis.",
         how_verified=IMG + "; title page (leaf 13) and pp. 224-225 (leaves 246-247) viewed; copy John Carter Brown Library", url=IA("delinfluencedesc00choi_0"),
         verification_level="full_text", title_page_checked="yes", title_page_note="Title page image viewed: 'Ouvrage qui a partagé le prix décerné par l'Institut, dans la Séance publique du 1er juillet 1808'; Paris, Tilliard frères, 1809",
         research_pass="strand_c",
         notes="EARLIEST COMPLETE MODERN EIGHT FOUND (15 Dec 2026), 13 years before Desmichels (sb-1823-desmichels-tableau-chronologique). In note 12 of the 'Preuves et éclaircissemens' of the Institut prize essay (prize of 1808 shared with Heeren). Numerals, not words, and the total is 'en comptent huit', which is why the ordinal-word and 'huit croisades' sweeps (Strand C, Gallica 12 Dec) missed it. Choiseul presents the eight as one existing count among two ('d'autres en comptent huit'), not as his own invention; the seven he reports omits Andrew II's crusade. Sources of either count not named. Other archive.org copies: delinfluencedes00choigoog, delinfluencedes00daigoog, delinfluencedesc00choi, bub_gb_ILnpqTquQzsC. Strand B frame F30 (not_reached until now)."),
    dict(work_id="sc-1817-peignot-pragmatiques", label="Peignot, Précis historique et analytique des pragmatiques, concordats ... (Renouard, 1817), note on the Pragmatique de S. Louis",
         author="Gabriel Peignot", work="Précis historique et analytique des pragmatiques, concordats, déclaration, constitution, convention, et autres actes relatifs à la discipline de l'Église en France",
         year_label="1817", year_sort="1817", place_publisher="Paris: A.-A. Renouard", pages="5-6 (note 2)", language="French", tradition="France", genre="Church history",
         census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8 (copied from Choiseul-Daillecourt 1809, with attribution)",
         highest_ordinal="8", organized_by="numbered list in a note", scheme_family="modern_eight", signature_match="modern",
         quote="M. le comte Maxime de Choiseul d'Aillecourt dit ... qu'il y a des auteurs qui ne comptent que sept croisades ... et que d'autres en comptent huit. Voici comment il les énumère",
         how_verified=IMG + "; p. 5 (leaf 16) viewed; the rest of the list from OCR", url=IA("prcishistoriquee00peig"), verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="OCR title page: chez Ant. Aug. Renouard; archive.org date 1817", research_pass="strand_c",
         notes="Copies Choiseul's eight with attribution and adds glosses (Godefroy took command only in 1096; Boniface only in 1204; Baudouin emperor); the eighth is written out: '8° En 1270, saint Louis retourne dans le Levant, et meurt de la peste ... devant Tunis'. A second French printing of the modern eight before Desmichels, and evidence that Choiseul's note was read. The main text calls Louis IX's 1270 departure 'la seconde croisade' (person-relative). Other copies: prcishistorique00peiggoog, bub_gb_A6ofo7gUGqkC."),
    dict(work_id="sc-1804-burel-elemens", label="Burel, Élémens de géographie et d'histoire (1804)", author="Burel", work="Élémens de géographie et d'histoire",
         year_label="1804", year_sort="1804", language="French", tradition="France", genre="School", census_frame="strand_c_sweep", enumerates="yes",
         numbering_shorthand="total 8; E1 1, E2 2, E3 3, H6 4, C 5, D 6, L1 7, L2 8", highest_ordinal="8", organized_by="running text", scheme_family="moreri_eight", signature_match="no",
         quote="On en compte huit; la première fut conduite par Godefroi de Bouillon ... la quatrième, par Henri V [sic], en 1196; la cinquième, par les Français et les Vénitiens ... la sixième fut commencée par André, Roi de Hongrie; la septième et la huitième, furent entreprises par S. Louis",
         how_verified=IAV, url=IA("gri_elemensdegeo00bure"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="School geography-and-history manual with the Moréri eight (Henry VI's crusade fourth, written 'Henri V'). Leaf 256. Author's first name and publisher not recorded."),
    dict(work_id="sc-1808-lesage-atlas", label="A. Le Sage [Las Cases], Atlas historique, généalogique, chronologique et géographique (1808)", author="A. Le Sage [Emmanuel de Las Cases]",
         work="Atlas historique, généalogique, chronologique et géographique", year_label="1808 (also 1814 issue, same text)", year_sort="1808", place_publisher="Paris: Sourdon (imprimerie de Pierre Didot l'aîné)",
         language="French", tradition="France", genre="Chronology", census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="total 7; E1 1, E2 2, E3 3, C 4, D 5, L1 6, L2 7 'dernière'; F not in the list",
         highest_ordinal="7", organized_by="running text on an atlas sheet", scheme_family="other", signature_match="no",
         quote="Voilà ce qu'on appelle les croisades: on en compte sept ... La cinquième (1218) nous montre des armées de femmes, d'enfants, et de moines ... Jean de Brienne ... La sixième (1248) fut conduite en Égypte par S. Louis ... La septième (1270) ... ce fut la dernière de ces expéditions",
         how_verified=IAV, url=IA("rcin.org.pl.WA51-18325_PANB1749-r1808_Atlas-historique-ch_154642"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="The Le Sage atlas, a much-reprinted reference. A seven with D fifth and no Frederick II, the reverse of the seven Choiseul reports (which drops D). The same passage is in the 1814 issue (rcin.org.pl.WA51_17055_PANB1768-r1814_Atlas-historique-ge_147307). Strand B frame F26 (not_reached until now). Exact sheet number not recorded."),
    dict(work_id="sc-1811-imer-introduction", label="Imer, Introduction à l'étude de l'histoire universelle, dédiée à la jeunesse (1811)", author="Jean-François Imer",
         work="Introduction à l'étude de l'histoire universelle, dédiée à la jeunesse", year_label="1811", year_sort="1811", language="French", tradition="France", genre="School",
         census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="E2 2, E3 3, C 4, L1 5, L2 6 'et dernière'", highest_ordinal="6", organized_by="question and answer; table des matières",
         scheme_family="other", signature_match="no", quote="La cinquième croisade, en 1248, dont le chef fut St. Louis ... La sixième et dernière croisade, en 1269",
         how_verified=IAV, url=IA("bub_gb_DhFbAAAAQAAJ"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="A six for young readers: D and F are not counted, so Louis IX's crusades are fifth and sixth. The table des matières repeats 'Sixième et dernière croisade, 1269'. Place and publisher not recorded."),
    dict(work_id="sc-1802-gin-discours", label="Gin, Discours sur l'histoire universelle, depuis Charlemagne jusqu'à nos jours (1802), contents", author="Pierre-Louis-Claude Gin",
         work="Discours sur l'histoire universelle, depuis Charlemagne jusqu'à nos jours, faisant suite à celui de Bossuet", year_label="1802", year_sort="1802", language="French", tradition="France",
         genre="Universal history", census_frame="strand_c_sweep", enumerates="partial", numbering_shorthand="E3 3; 'quatrième et cinquième croisades' (Latin empire); L1 6, L2 7 'et dernière'", highest_ordinal="7",
         organized_by="table des matières", scheme_family="other", signature_match="no",
         quote="Fondation de l'empire des Latins, dans l'Orient, quatrième et cinquième croisades ... Sixième croisade contre les Musulmans ... Septième et dernière croisade contre les Musulmans",
         how_verified=IAV + "; contents only", url=IA("bub_gb_p6r-OVMumdQC"), verification_level="contents", title_page_checked="yes_ocr", research_pass="strand_c",
         notes="Contents-level seven: Louis IX's crusades sixth and seventh-and-last. The fourth and fifth share a heading on the Latin empire, so their referents (H6/C or C/D) are not decided; text not read."),
    dict(work_id="sc-1820-nougaret-beautes-christianisme", label="Nougaret, Beautés et merveilles du christianisme (1820)", author="Pierre-Jean-Baptiste Nougaret",
         work="Beautés et merveilles du christianisme", year_label="1820", year_sort="1820", language="French", tradition="France", genre="Popular history", census_frame="strand_c_sweep",
         enumerates="partial", numbering_shorthand="L2 6 'et dernière'", highest_ordinal="6", organized_by="narrative", scheme_family="other", signature_match="no",
         quote="lorsqu'il partit pour la sixième et dernière Croisade en 1270", how_verified=IAV, url=IA("31761124284332"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Popular Catholic anthology; Tunis is the 'sixième et dernière' croisade, the six that Imer 1811 spells out. Leaf 22. Other ordinals not searched."),
]

# ---------------------------------------------------------------- claims: (work, count, referent, type, ordinal, phrase, locator, extra)
CH, PE = "sc-1809-choiseul-daillecourt-influence", "sc-1817-peignot-pragmatiques"
CL = [
    (CH, "main", "", "total", "8", "d'autres en comptent huit", "p. 224, note 12 (page image)", {}),
    (CH, "main", "E1", "ordinal", "1", "1e. Croisade en 1095; elle ne fut autorisée par la présence d'aucun souverain", "p. 225, note 12 (page image)", {}),
    (CH, "main", "E2", "ordinal", "2", "2e. L'empereur Conrad III, et Louis VII, roi de France, l'entreprirent en 1147", "p. 225 (page image)", {}),
    (CH, "main", "E3", "ordinal", "3", "3e. Cette expédition eut pour chefs l'empereur Frédéric Ier ... Philippe Auguste ... Richard Cœur-de-Lion", "p. 225 (page image)", {}),
    (CH, "main", "C", "ordinal", "4", "4e. En 1202 on se croisa, sur les fortes instances du pape Innocent III ... s'emparèrent de Constantinople", "p. 225 (page image)", {}),
    (CH, "main", "D", "ordinal", "5", "5e. André, roi de Hongrie, prit la croix en 1217, d'après les décrets du concile de Latran, tenu en 1215", "p. 225 (page image)", {}),
    (CH, "main", "F", "ordinal", "6", "6e. Frédéric II se croisa en 1228, et par un traité ... il obtint la restitution de Jérusalem", "p. 225 (page image)", {}),
    (CH, "main", "L1", "ordinal", "7", "7e. En 1248 saint Louis passe en Asie; il est fait prisonnier avec toute son armée en 1250", "p. 225 (page image)", {}),
    (CH, "main", "L2", "ordinal", "8", "8e. et dernière Croisade, qui se termine par la mort de saint Louis", "p. 225 (page image)", {"label": "last"}),
    (CH, "reported", "", "total", "7", "Il y a des auteurs qui ne comptent que sept Croisades", "p. 224, note 12 (page image)", {}),
    (CH, "reported", "D", "absent", "", "ne faisant pas mention de celle d'André II, roi de Hongrie", "p. 224, note 12 (page image)", {}),
    (PE, "main", "", "total", "8", "d'autres en comptent huit. Voici comment il les énumère", "p. 5, note 2 (page image)", {}),
    (PE, "main", "E1", "ordinal", "1", "1° Croisade en 1095 (ce n'est qu'en 1096 que Godefroi de Bouillon en a pris le commandement)", "p. 5, note 2 (page image)", {}),
    (PE, "main", "E2", "ordinal", "2", "2° En 1147: l'empereur Conrad III, et Louis VII, dit le Jeune", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "E3", "ordinal", "3", "3° ... entreprirent cette croisade à l'occasion de la prise de Jérusalem par Saladin en 1187", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "C", "ordinal", "4", "4° En 1202, on se croisa sur les instances du pape Innocent III", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "D", "ordinal", "5", "5° En 1217, André II, roi de Hongrie, prit la croix d'après les décrets du Concile de Latran", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "F", "ordinal", "6", "6° En 1228 [OCR 1208], Frédéric II se croisa", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "L1", "ordinal", "7", "7° En 1248, saint Louis passe en Asie", "p. 6, note 2 (OCR)", {}),
    (PE, "main", "L2", "ordinal", "8", "8° En 1270, saint Louis retourne dans le Levant, et meurt de la peste ... devant Tunis", "p. 6, note 2 (OCR)", {}),
    ("sc-1804-burel-elemens", "main", "", "total", "8", "On en compte huit", "leaf 256 (OCR)", {}),
    ("sc-1804-burel-elemens", "main", "E1", "ordinal", "1", "la première fut conduite par Godefroi de Bouillon", "leaf 256 (OCR)", {}),
    ("sc-1804-burel-elemens", "main", "E2", "ordinal", "2", "La seconde se fit en 1147, par l'Empereur Conrad et Louis Le Jeune", "leaf 256 (OCR)", {}),
    ("sc-1804-burel-elemens", "main", "E3", "ordinal", "3", "la troisième par l'Empereur Fréderic, Philippe-Auguste ... et Richard", "leaf 256-257 (OCR)", {}),
    ("sc-1804-burel-elemens", "main", "H6", "ordinal", "4", "la quatrième, par Henri V [sic], en 1196", "OCR", {}),
    ("sc-1804-burel-elemens", "main", "C", "ordinal", "5", "la cinquième, par les Français et les Vénitiens; les Français enlevèrent alors Constantinople aux Grecs", "OCR", {}),
    ("sc-1804-burel-elemens", "main", "D", "ordinal", "6", "la sixième fut commencée par André, Roi de Hongrie", "OCR", {}),
    ("sc-1804-burel-elemens", "main", "L1", "ordinal", "7", "la septième et la huitième, furent entreprises par S. Louis", "OCR", {}),
    ("sc-1804-burel-elemens", "main", "L2", "ordinal", "8", "la septième et la huitième, furent entreprises par S. Louis", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "", "total", "7", "Voilà ce qu'on appelle les croisades: on en compte sept", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "E1", "ordinal", "1", "La première (1096), immortalisée par les vers du Tasse, fut commandée par Godefroi de Bouillon", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "E2", "ordinal", "2", "La seconde (1147), prêchée par saint Bernard", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "E3", "ordinal", "3", "La troisième (1187) fut conduite par Frédéric-Barberousse, Philippe-Auguste, et Richard-Cœur-de-Lion", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "C", "ordinal", "4", "La quatrième (1204), prêchée par Foulques de Neuilly, fut commandée par Baudouin", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "D", "ordinal", "5", "La cinquième (1218) nous montre des armées de femmes, d'enfants, et de moines ... Jean de Brienne", "OCR", {"notes": "The fifth runs the Children's Crusade into the Damietta campaign"}),
    ("sc-1808-lesage-atlas", "main", "L1", "ordinal", "6", "La sixième (1248) fut conduite en Egypte par S. Louis", "OCR", {}),
    ("sc-1808-lesage-atlas", "main", "L2", "ordinal", "7", "La septième (1270) fut encore commandée par saint Louis ... ce fut la dernière de ces expéditions", "OCR", {"label": "last"}),
    ("sc-1811-imer-introduction", "main", "E2", "ordinal", "2", "La seconde croisade qui fut prêchée en 1146 par S. Bernard", "c. 45% of text (OCR)", {}),
    ("sc-1811-imer-introduction", "main", "E3", "ordinal", "3", "La troisième croisade, qui eut lieu en 1188 contre Saladin", "c. 45% of text (OCR)", {}),
    ("sc-1811-imer-introduction", "main", "C", "ordinal", "4", "La quatrième croisade, en 1203 [OCR], dont le chef fut Boniface de Montferrat", "c. 48% of text (OCR)", {}),
    ("sc-1811-imer-introduction", "main", "L1", "ordinal", "5", "La cinquième croisade, en 1248, dont le chef fut St. Louis; il prit d'abord Damiette", "c. 48% of text (OCR)", {}),
    ("sc-1811-imer-introduction", "main", "L2", "ordinal", "6", "La sixième et dernière croisade, en 1269, toujours par St. Louis ... assiégea Tunis", "c. 48% of text; table des matières (OCR)", {"label": "last"}),
    ("sc-1802-gin-discours", "main", "E3", "ordinal", "3", "Troisième croisade", "table des matières (OCR)", {}),
    ("sc-1802-gin-discours", "main", "", "ordinal", "4", "Fondation de l'empire des Latins, dans l'Orient, quatrième et cinquième croisades", "table des matières (OCR)", {"referent_text": "fourth of 'quatrième et cinquième croisades' (Latin empire heading); referent not decided"}),
    ("sc-1802-gin-discours", "main", "", "ordinal", "5", "Fondation de l'empire des Latins, dans l'Orient, quatrième et cinquième croisades", "table des matières (OCR)", {"referent_text": "fifth of 'quatrième et cinquième croisades' (Latin empire heading); referent not decided"}),
    ("sc-1802-gin-discours", "main", "L1", "ordinal", "6", "Sixième croisade contre les Musulmans", "table des matières (OCR), after 'De St. Louis et de son frère'", {}),
    ("sc-1802-gin-discours", "main", "L2", "ordinal", "7", "Septième et dernière croisade contre les Musulmans", "table des matières (OCR)", {"label": "last"}),
    ("sc-1820-nougaret-beautes-christianisme", "main", "L2", "ordinal", "6", "lorsqu'il partit pour la sixième et dernière Croisade en 1270", "p. 214 (OCR running head), leaf 22", {"label": "last"}),
]

STEMMA = [
    (PE, CH, "", "", "documented", "Peignot 1817, p. 5 n. 2: 'M. le comte Maxime de Choiseul d'Aillecourt dit, dans son savant ouvrage ... Voici comment il les énumère'"),
]

# reason_id, year, work, author, language, entry_id, kind, target, expeditions_affected, phrase, verification, source, notes
REASONS = [
    ("r401", "1809", "De l'influence des croisades", "Choiseul-Daillecourt", "fr", CH, "alternative_reckoning", "total", "D",
     "Il y a des auteurs qui ne comptent que sept Croisades, ne faisant pas mention de celle d'André II, roi de Hongrie; d'autres en comptent huit",
     "full_text", "French numeral sweep 2026-12-15", "Two counts set side by side; the difference is Andrew II's crusade. The eight listed is the modern eight. Neither count's authors named."),
]

LOG = [
    ("archive.org full text (fts)", '"4e croisade" / "5e croisade" / "6e croisade" / "7e croisade" / "8e croisade"', "1800-1822", "1 / 3 / 0 / 0 / 0", "all", "none (Biographie universelle 1811 incidental: '5e. croisade' once for D, once for E3, different articles)"),
    ("archive.org full text (fts)", '"IVe croisade" ... "VIIIe croisade"; "4me" ... "8me croisade"; "4.e" / "8.e croisade"', "1800-1822", "0-1 each", "all", "none"),
    ("archive.org full text (fts)", '"IV croisade" / "VI croisade" / "V croisade" / "croisade IV" / "croisade VIII"', "1800-1822", "21 / 4 / 6 / 5 / 2", "all", "none (index noise; Chantreau 1803 numbers Albigensian crusades)"),
    ("archive.org full text (fts)", '"8 croisades" / "huit croisades" / "sept croisades" / "six croisades" / "cinq croisades"', "1800-1822", "7 / 6 / 10 / 5 / 5", "all", "sc-1809-choiseul-daillecourt-influence (via 'sept croisades'); Marchangy (known)"),
    ("archive.org full text (fts)", '"en comptent huit" / "en comptent sept"', "1800-1822", "20 / 26", "all", "sc-1809-choiseul-daillecourt-influence; sc-1817-peignot-pragmatiques"),
    ("archive.org full text (fts)", '"croisades on en compte"', "1800-1822", "3", "all", "sc-1804-burel-elemens; sc-1808-lesage-atlas"),
    ("archive.org full text (fts)", '"et dernière croisade"', "1800-1822", "24", "all", "sc-1811-imer-introduction; sc-1802-gin-discours; sc-1820-nougaret-beautes-christianisme"),
    ("archive.org full text (fts)", '"5 André roi de Hongrie" / "6 Frédéric II" / "5e André" / "6e Frédéric"', "1800-1822", "4 / 11 / 4 / 1", "all", "Choiseul copies only"),
    ("archive.org full text (fts)", '"présence d\'aucun souverain" / "ne faisant pas mention de celle d\'André"', "1800-1900", "5 / 4", "all", "Choiseul and Peignot copies only; no later copy of the note's wording"),
    ("Gallica (Claude in Chrome, site search)", '"ne faisant pas mention de celle d\'Andre"', "", "0", "0", "Choiseul's text not found on Gallica by this phrase"),
]

# ---------------------------------------------------------------- apply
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
    if w["work_id"] == "sb-1823-desmichels-tableau-chronologique":
        add_note(w, "notes", "No longer the earliest complete modern eight: Choiseul-Daillecourt 1809 (sc-1809-choiseul-daillecourt-influence), note 12, pp. 224-225, has the same slots in numerals, copied by Peignot 1817. Desmichels stays the earliest school or course text with it found so far.")
    if w["work_id"] == "sc-1817-marchangy-gaule-poetique":
        add_note(w, "notes", "The same note ('On compte huit Croisades; la première eut lieu en 1095, la huitième se termina par la mort de saint Louis') is in a volume archive.org dates 1813 (lagaulepoetiqueo05marcuoft) and in the 1819 issue (bub_gb_YW5amKHcRAkC); first edition date not checked.")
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

rc, rs = read(DATA / "reasons" / "reasons.csv")
rk = {r["reason_id"] for r in rs}
for r in REASONS:
    if r[0] not in rk:
        rs.append(dict(zip(rc, r)))
write(DATA / "reasons" / "reasons.csv", rc, rs)

fc, fr = read(DATA / "strand_b" / "frame.csv")
for r in fr:
    if r["work_id"] == "F30":
        r["status"] = "coded (sc-1809-choiseul-daillecourt-influence, 2026-12-15)"
        r["source_of_listing"] = "archive.org delinfluencedesc00choi_0"
    if r["work_id"] == "F26":
        r["status"] = "coded (sc-1808-lesage-atlas, 2026-12-15)"
write(DATA / "strand_b" / "frame.csv", fc, fr, eol="\r\n")  # this file has CRLF line ends

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
