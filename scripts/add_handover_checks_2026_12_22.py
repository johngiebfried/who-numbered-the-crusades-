"""Closing checks before the hand-over, 22 December 2026.

1. Gin 1802 and Mercier 1802, read on the page (archive.org IIIF images): both count Henry VI as the fourth.
2. Koch 1771, pp. 64-65: page images read; wording corrected from the OCR; E1 and E2 added.
3. Wording and locator for ordinals from the fourth up in works of 1750-1845 that had neither, for the works
   whose text on archive.org or at the Munich library could be fetched. The wording is quoted from the OCR text with plain letter errors
   mended (long s, broken hyphens); no ordinal was changed. A locator that names no page says so.

Claim ids c09951-c09999. Rerunnable: existing claims are skipped and filled cells are left alone.
Then run derive_from_claims.py, d2_analyses.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-22", "Claude"


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def save(name, fields, rows):
    with open(DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def ocr(where, item):
    return f"{where} (archive.org {item}, OCR text; page not recorded)"


EB2 = ocr("vol. 3, s.v. CROISADE", "bim_eighteenth-century_encyclopdia-britannica_1778_3")
EB3 = ocr("vol. 5, s.v. CROISADE", "encbritannica05macf")
AM = ocr("vol. 4, s.v. CRUSADES", "00110080RX4.nlm.nih.gov")
AMC = ocr("vol. 6, chronological table", "encyclopaediaam00bradgoog")
PEN = ocr("vol. 8, s.v. CRUSADES", "B-001-002-936")
BRO = ocr("vol. 2, s.v. Kreuz(züge)", "10434756bsb")
CONV = ocr("t. 18, s.v. CROISADES, section heading", "bub_gb__Q2_vuKtInUC")
HSH = ocr("ch. XVIII", "10032020bsb")
STE = ocr("chapter heading", "dli.ministry.14023")
MAC = "archive.org extraordinarypop0001char, OCR text"
FRE = "archive.org modernhistoryfro00fre, OCR text"
HAA = ocr("Zeittafel", "11287230bsb")
STR = ocr("chronological table (Streit)", "jbc.bj.uj.edu.pl.NDIGKART022297")
KEI = ocr("chapter on the crusades", "outlineshistory00lardgoog")
TAY = "p. 420 or just before (archive.org amanualancienta00henrgoog, OCR text)"

# claim_id: (phrase, locator)
FILL = {
    "c00062": ("Den vierten Kreuzzug unternahm der Kaiser Heinrich VI, 1195, nach Saladins Tode", BRO),
    "c00064": ("Der sechste Kreuzzug nahm 1228 seinen Anfang; in welchem die Christen die Stadt Damiata einnahmen", BRO),
    "c00066": ("Den siebenten Kreuzzug führete der heil. Ludwig 1249 an, und eroberte Damiata", BRO),
    "c00084": ("The fourth croisade was undertaken, in the year 1195, by the emperor Henry VI. after Saladin's death", EB2),
    "c00085": ("The fifth croisade was published, by order of Pope Innocent III. in 1198", EB2),
    "c00086": ("The sixth croisade began in 1228; in which the Christians took the town of Damietta", EB2),
    "c00089": ("The seventh croisade was headed by St Lewis, in the year 1249, who took the town of Damietta", EB2),
    "c00092": ("", EB2),
    "c00107": ("The fourth croisade was undertaken, in the year 1195, by the emperor Henry VI. after Saladin's death", EB3),
    "c00108": ("The fifth croisade was published, by order of pope Innocent III. in 1198", EB3),
    "c00109": ("The sixth croisade began in 1228; in which the Christians took the town of Damietta", EB3),
    "c00112": ("The seventh croisade was headed by St Lewis, in the year 1249, who took the town of Damietta", EB3),
    "c00115": ("eight different croisades were set on foot, one after another", EB3),
    "c00116": ("A fourth crusade was fitted out in 1202, under Baldwin Count of Flanders", ocr("section on the crusades, § 5", "elementsgeneral00woodgoog")),
    "c00119": ("Der fünfte Kreuzzug", ocr("contents, after 'Der vierte Kreuzzug'", "dieweltgeschicht04beck")),
    "c00124": ("A seventh crusade was undertaken by the emperor Frederic II., who set out A.D. 1228", ocr("vol. 10, s.v. CRUSADE", "cyclopaediaoruni10rees")),
    "c00165": ("recorded the capture of Constantinople in the fourth crusade", ocr("passage on Villehardouin", "cu31924027794639")),
    "c07062": ("Vierter Kreuzzug. Kaiser Friedrich I. Richard Löwenherz und Philipp August von Frankreich", ""),
    "c00224": ("The fourth crusade was conducted by the king of Hungary, Andrew II, in 1217, by sea", AM),
    "c00225": ("The emperor Frederic II, compelled by the pope ... undertook the fifth crusade", AM),
    "c00226": ("St. Louis, king of France (who conducted the sixth crusade, commencing in 1248)", AM),
    "c00233": ("The fifth crusade had ended, as we have seen, without producing any other benefit to Palestine", ocr("opening of the last chapter on the crusades", "historyofchivalr00jameuoft")),
    "c00235": ("The fourth crusade was composed of French and Germans, led by Baldwin count of Flanders", KEI),
    "c00236": ("The fifth crusade was chiefly composed of Germans and the neighbouring people; Andrew II., king of Hungary, was its commander", KEI),
    "c00238": ("CHAPTER VII. THE FOURTH CRUSADE AND ITS INGLORIOUS TERMINATION", STE),
    "c00240": ("JOHN OF BRIENNE ELECTED KING OF JERUSALEM ... FREDERIC II. AND THE FIFTH CRUSADE", STE),
    "c00242": ("CHAPTER XI. LOUIS IX. AND THE SIXTH AND SEVENTH CRUSADES", STE),
    "c00243": ("CHAPTER XI. LOUIS IX. AND THE SIXTH AND SEVENTH CRUSADES", STE),
    "c00244": ("He died before Tunis, in what is called the seventh Crusade, in 1270", ocr("footnote on Louis IX", "historyenglandd00turngoog")),
    "c00250": ("", AMC),
    "c00251": ("Fifth crusade. Pope Innocent III, sovereign of Rome", AMC),
    "c00252": ("Seventh crusade (Andrew II of Hungary)", AMC),
    "c00253": ("Eighth Crusade (Frederic II)", AMC),
    "c00254": ("", AMC),
    "c00280": ("Siebenter u. letzter Kreuzzug 1270", ocr("table of popes", "bub_gb_z6ZBAAAAcAAJ")),
    "c00287": ("Sixième croisade (1213 à 1240)", CONV),
    "c00290": ("Septième croisade (1245 à 1251)", CONV),
    "c00299": ("Der vierte Kreuzzug", HSH),
    "c00300": ("Der fünfte Kreuzzug. Andreas II. Johann von Brienne — Friedrich II.", ocr("contents, ch. XVIII", "10032020bsb")),
    "c00302": ("Der sechste Kreuzzug. Ludwig der Heilige", ocr("contents, ch. XVIII", "10032020bsb")),
    "c00303": ("Siebenter Kreuzzug. St. Ludwig stirbt", ocr("chronological table, year 1270", "10032020bsb")),
    "c00304": ("with the design of procuring conveyance to Palestine, for a fourth crusade", ocr("section on Venice and Constantinople", "asystemuniversa00willgoog")),
    "c00312": ("THE NINTH CRUSADE. CHAPTER VI. A.D. 1267. HENRY III.", "p. 100, ch. VI heading (archive.org historyantiquiti00wall, OCR text)"),
    "c00317": ("Fourth Crusade. — Isaac Angelos, the Emperor of Greece, was robbed of his throne", PEN),
    "c00318": ("The hatred of the pope against the house of Hohenstauffen was the cause of the fifth crusade", PEN),
    "c00320": ("Sixth Crusade. — Louis IX., king of France, called St. Louis, undertook in the year 1249 a new crusade", PEN),
    "c00322": ("Seventh Crusade. — England was the pioneer of the seventh and last crusade", PEN),
    "c00328": ("Pope Celestine announced to the Christian world a fourth crusade", ocr("chapter on the late twelfth century", "historyofthechri00reevuoft")),
    "c00353": ("Das sonderbarste Schicksal hatte der vierte Zug", "§ 73, p. 75 (archive.org 10034254bsb, OCR text)"),
    "c00354": ("Der fünfte Kreuzzug dauerte von 1217 — 1229", "§ 73, p. 75 (archive.org 10034254bsb, OCR text)"),
    "c00356": ("sur l'histoire de cette quatrième croisade", ocr("Notice (preface)", "chroniquestrang00unkngoog")),
    "c00357": ("dans les provinces démembrées de l'empire grec à la suite de la quatrième croisade", ocr("title page", "bub_gb_NIUPAAAAQAAJ")),
    "c00362": ("The fourth Crusade, as connected with popular feeling, requires little or no notice", f"pp. 432-433 by the index ({MAC})"),
    "c00363": ("this was the grand result of the fifth Crusade", f"p. 434 ff. by the index ({MAC})"),
    "c00364": ("And thus ended the sixth Crusade. The seventh was more successful", f"pp. 438-443 by the index ({MAC})"),
    "c00365": ("And thus ended the seventh Crusade", f"pp. 443-446 by the index ({MAC})"),
    "c00366": ("Thus ended the eighth Crusade, the most beneficial of all", f"p. 447 ff. by the index ({MAC})"),
    "c00367": ("Ninth Crusade, began by Louis IX., 450", f"index, referring to p. 450 ({MAC})"),
    "c00368": ("", f"index ({MAC})"),
    "c00414": ("1228. Vierter Kreuzzug. Erneuerung des Königr. Jerusalem", ocr("chronological table (Stein)", "jbc.bj.uj.edu.pl.NDIGKART022297")),
    "c00417": ("1228. Fünfter Kreuzzug — 1229. Friedrich II. im Banne durch Gregor", STR),
    "c00418": ("FOURTH CRUSADE.— A. C. 1195—1198", f"p. 48, heading ({FRE})"),
    "c00419": ("FIFTH CRUSADE. FOUNDATION OF THE LATIN EMPIRE OF CONSTANTINOPLE", f"p. 50, heading ({FRE})"),
    "c00420": ("SIXTH CRUSADE — A. D. 1217—1244", f"p. 66, heading ({FRE})"),
    "c00421": ("SEVENTH CRUSADE.— ST. LOUIS.— A. D. 1244—1254", f"p. 69, heading ({FRE})"),
    "c00422": ("", f"contents, referring to p. 75 ({FRE})"),
    "c00424": ("Baldwin, count of Flanders, collected an army to act against the Mahometans in a fourth crusade", ocr("chapter on the crusades", "elementshistory00unkngoog")),
    "c00427": ("1204. Vierter Kreuzzug", HAA),
    "c00428": ("1228. Fünfter Kreuzzug", HAA),
    "c00429": ("1248. Sechster Kreuzzug. Ludwig", HAA),
    "c00431": ("The fourth crusade was undertaken at the instigation of Innocent III. (A.D. 1202)", TAY),
    "c00432": ("The fifth crusade was conducted by the king of Hungary", TAY),
    "c00433": ("", TAY),
    "c07082": ("Auf dem vierten Kreuzzuge kamen französische und venetianische Kreuzfahrer nur bis Griechenland", ""),
    # Munich copies (api.digitale-sammlungen.de OCR)
    'c00206': ('Quatrième croisade entreprise par plusieurs seigneurs françois et allemands, réunis aux Vénitiens', 'scan 420 (Munich, bsb10932737, OCR text)'),
    'c00207': ("Cinquième croisade, conduite par André, roi d'Hongrie", 'scan 428 (Munich, bsb10932737, OCR text)'),
    'c00208': ("Sixième croisade entreprise par l'empereur Frédéric II", 'scan 430 (Munich, bsb10932737, OCR text)'),
    'c00209': ('Septième et dernière croisade, entreprise par St Louis', 'scan 438 (Munich, bsb10932737, OCR text)'),
    'c00273': ('1202. Quatrième croisade, dirigée par Boniface', 'scan 264 (Munich, bsb10291667, OCR text)'),
    'c00274': ('1217. Cinquième croisade, dirigée par André II', 'scan 264 (Munich, bsb10291667, OCR text)'),
    'c00275': ('1228. Sixième croisade, dirigée par Frédéric II', 'scan 264 (Munich, bsb10291667, OCR text)'),
    'c00276': ('1248. Septième croisade, dirigée par saint Louis', 'scan 264 (Munich, bsb10291667, OCR text)'),
    'c00349': ('Quatrième croisade. Boniface, marquis de Montferrat, chef', 'scan 73 (Munich, bsb10983688, OCR text)'),
    'c00350': ("Cinquième croisade sous la conduite d'André II, roi de Hongrie", 'scan 73 (Munich, bsb10983688, OCR text)'),
    'c00351': ("Sixième croisade, ayant pour chef l'empereur Frédéric II", 'scan 77 (Munich, bsb10983688, OCR text)'),
    'c00352': ('Septième et dernière croisade, entreprise par Saint-Louis', 'scan 77 (Munich, bsb10983688, OCR text)'),
    'c00388': ('Quatrième croisade, Celle qui eut lieu, en 1202', 'p. 295, s.v. CROISADE, scan 335 (Munich, bsb10627876, OCR text)'),
    'c00389': ('qui fut entreprise en 1217, par André, roi de Hongrie', 'p. 295, s.v. CROISADE, scan 335 (Munich, bsb10627876, OCR text)'),
    'c00390': ("Sixième croisade, Celle que dirigea, en 1227, l'empereur Frédéric II", 'p. 295, s.v. CROISADE, scan 335 (Munich, bsb10627876, OCR text)'),
    'c00391': ('Septième croisade, Celle qui ... Saint Louis y fut fait prisonnier', 'p. 295, s.v. CROISADE, scan 335 (Munich, bsb10627876, OCR text)'),
    'c00392': ('', 'p. 295, s.v. CROISADE, scan 335 (Munich, bsb10627876, OCR text)'),
    'c00343': ("La sixième croisade, entreprise par l'empereur Frédéric II, en 1228 et 1229", 'scan 426 (Munich, bsb10357263, OCR text)'),
    'c00344': ('Neuvième croisade. - Louis IX prend la croix', 'scan 450 (Munich, bsb10357263, OCR text)'),
    'c00411': ('SIXIÈME CROISADE (1222-1229)', 'p. 231, scan 245 (Munich, bsb10137542, OCR text)'),
    'c00412': ('INTERVALLE DE LA SEPTIÈME A LA HUITIÈME CROISADE (1254-1269)', 'scan 256 (Munich, bsb10137542, OCR text)'),
    'c00413': ('INTERVALLE DE LA SEPTIÈME A LA HUITIÈME CROISADE (1254-1269)', 'scan 256 (Munich, bsb10137542, OCR text)'),
    # Gallica ALTO reading of 27 Nov 2026, until now held on the work row only
    "c00174": ("4e croisade [1202]", "ch. XIV, 'De l'Orient et des croisades', Gallica views 17-18 (ALTO text)"),
    "c00175": ("Cinquième croisade [1228]. Frédéric II", "ch. XIV, 'De l'Orient et des croisades', Gallica views 17-18 (ALTO text)"),
    "c00176": ("Sixième et septième croisades [1248-1270]", "ch. XIV, 'De l'Orient et des croisades', Gallica views 17-18 (ALTO text)"),
    "c00177": ("Sixième et septième croisades [1248-1270]", "ch. XIV, 'De l'Orient et des croisades', Gallica views 17-18 (ALTO text)"),
}

KIMG = "(page image, archive.org tableaudesrvolu07kochgoog)"
GIMG = "(page image, archive.org bub_gb_yXI46Nw3QW8C)"
MIMG = "(page image, archive.org bub_gb_npr1kxuXif0C)"

# claim_id: replacement cells
SET = {
    "c00079": dict(phrase="La quatrieme en 1202, par les François & les Vénitiens, sous la conduite de Boniface Marquis de Montferrat", locator=f"p. 64 {KIMG}"),
    "c00080": dict(phrase="La cinquieme en 1217, par André, Roi d'Hongrie", locator=f"p. 64 {KIMG}"),
    "c00081": dict(phrase="La sixieme en 1228, par l'Empereur Fréderic II", locator=f"p. 64 {KIMG}"),
    "c00082": dict(phrase="La septieme enfin, en 1248, par Louis IX, Roi de France", locator=f"pp. 64-65 {KIMG}"),
    "c00083": dict(phrase="On compte proprement sept de ces sortes d'expéditions, entreprises en Orient, durant l'espace de deux siecles", locator=f"p. 64, side-note 'On en compte sept' {KIMG}"),
    "c01180": dict(phrase="La troisieme en 1189, par l'Empereur Frederic I, dit Barberousse, Philippe Auguste, Roi de France, & Richard cœur de Lion", locator=f"p. 64 {KIMG}"),
    "c06067": dict(referent_id="H6", referent_text="", phrase="La quatrieme croisade contre les Musulmans, publiée par Célestin III, n'a aucun succès", locator=f"t. I, p. 98 {GIMG}", verification_level="full_text"),
    "c06068": dict(referent_id="C", referent_text="", phrase="La cinquieme, par Innocent III, présente des projets plus vastes", locator=f"t. I, p. 98 {GIMG}", verification_level="full_text"),
    "c06069": dict(phrase="Sixieme Croisade contre les Musulmans", locator="t. I, heading, pp. 125-130 (archive.org bub_gb_yXI46Nw3QW8C, OCR text)", verification_level="full_text", notes="Gin has two sixths: the text of p. 100 calls the Damietta crusade the sixth, the later heading gives the number to Louis IX"),
    "c06070": dict(phrase="Septieme et derniere Croisade contre les Musulmans", locator=f"t. I, p. 131, heading {GIMG}", verification_level="full_text"),
}

NEW = [
    ("c09951", "sb-1771-koch-tableau", "main", "E1", "ordinal", "1", "", "", "La premiere fut entreprise en 1096, par differens Princes François, sous la conduite du fameux Godefroi de Bouillon", f"p. 64 {KIMG}", "The page reads 1096; 1095 in an earlier note was an OCR error"),
    ("c09952", "sb-1771-koch-tableau", "main", "E2", "ordinal", "2", "", "", "La seconde en 1147, par Conrad III, Empereur d'Allemagne, & Louis VII, Roi de France", f"p. 64 {KIMG}", ""),
    ("c09953", "sc-1802-gin-discours", "main", "D", "ordinal", "6", "", "expedition of Jean de Brienne to Egypt", "a choisi pour chef de la sixieme croisade, proclamée par le même pape, Innocent III", f"t. I, p. 100 {GIMG}", "Second use of 'sixth' is Louis IX's (c06069)"),
    ("c09954", "sc-1802-mercier-histoire-france-t2", "main", "", "total", "7", "", "", "Il y eut sept croisades dans l'espace de deux siècles", f"t. II, p. 7 {MIMG}", ""),
    ("c09955", "sc-1802-mercier-histoire-france-t2", "main", "E1", "ordinal", "1", "", "", "On publie la première croisade, dont les autres ont retenu le nom", f"t. II, p. 4 {MIMG}", ""),
    ("c09956", "sc-1802-mercier-histoire-france-t2", "main", "E2", "ordinal", "2", "", "", "La seconde croisade fut donc prêchée dans une assemblée de la nation, tenue à Vezelai", "t. II (archive.org bub_gb_npr1kxuXif0C, OCR text; page not recorded)", ""),
    ("c09957", "sc-1802-mercier-histoire-france-t2", "main", "E3", "ordinal", "3", "", "", "pour former une troisième croisade. Aucune ne fut mieux ordonnée", "t. II (archive.org bub_gb_npr1kxuXif0C, OCR text; page not recorded)", ""),
    ("c09958", "sc-1802-mercier-histoire-france-t2", "main", "H6", "ordinal", "4", "", "an unnamed crusade before Foulques de Neuilly's", "Il s'étoit fait précédemment une quatrième croisade, et tant d'efforts malheureux n'avoient pas ralenti le goût pour ces émigrations lointaines", f"t. II, p. 54 {MIMG}", "Referent inferred: the only expedition between the Third and Foulques's preaching is Henry VI's"),
    ("c09959", "sc-1802-mercier-histoire-france-t2", "main", "C", "unnumbered", "", "", "", "Cette croisade fut remarquable, en ce qu'elle fit passer l'empire grec aux Latins", f"t. II, p. 55 {MIMG}", "Fifth by implication: it follows 'une quatrième' and Louis IX's is the sixth"),
    ("c09960", "sc-1802-mercier-histoire-france-t2", "main", "L1", "ordinal", "6", "", "", "La sixième croisade n'eut point d'autre motif, ni un autre objet", f"t. II, p. 91 {MIMG}", ""),
    ("c09961", "sc-1802-mercier-histoire-france-t2", "main", "L2", "unnumbered", "", "", "", "Sa première croisade l'avoit mis dans les fers, sa seconde le mit au tombeau", "t. II, after p. 111 (archive.org bub_gb_npr1kxuXif0C, OCR text)", "Seventh by implication (total 7)"),
    ("c09962", "sb-1839-hugo-france-historique", "main", "B", "ordinal", "7", "", "", "La septième croisade fut entreprise en 1238 par Thibaut, comte de Champagne et roi de Navarre", "scan 426 (Munich, bsb10357263, OCR text)", "Makes Louis IX's crusade of 1248 the eighth by implication (Tunis is the ninth)"),
]

GIN = dict(
    numbering_shorthand="E3 3; H6 4; C 5; D 6 in the text (p. 100); L1 6 (heading), L2 7 'et dernière'",
    enumerates="yes", verification_level="full_text", organized_by="chapter headings and running text",
    url="https://archive.org/details/bub_gb_yXI46Nw3QW8C", pages="t. I, pp. 98-100, 125-131",
    quote="La quatrieme croisade contre les Musulmans, publiée par Célestin III, n'a aucun succès. La cinquieme, par Innocent III, présente des projets plus vastes ... la sixieme croisade, proclamée par le même pape ... Septieme et derniere Croisade contre les Musulmans",
    how_verified="page images of t. I, pp. 96-101, 113, 122-125 and 131 (archive.org IIIF, 22 Dec 2026), with the OCR text for the heading of the sixth",
    notes="Counts Henry VI's crusade (published by Celestine III) fourth and Constantinople fifth, so it is not the 'seven without Andrew' that Choiseul reports in 1809. The number six is used twice: for the Damietta crusade of Innocent III and Jean de Brienne in the text, and for Louis IX's in the later heading. Earlier reading (15 Dec) was of the contents list only (t. II, bub_gb_p6r-OVMumdQC).",
    checked_on=TODAY)

MERCIER = dict(
    work_id="sc-1802-mercier-histoire-france-t2", label="Mercier, Histoire de France, t. II (1802)", author="Louis-Sébastien Mercier",
    work="Histoire de France, depuis Clovis jusqu'au règne de Louis XVI", year_label="1802", year_sort="1802",
    place_publisher="Paris: Cérioux; Lepetit jeune", volume="2", pages="4-7, 54-55, 91", language="French", tradition="France", genre="History",
    census_frame="strand_c_sweep", enumerates="yes", numbering_shorthand="total 7; E1-E3 1-3, H6 4 (unnamed), C told after it, L1 6, L2 told as Louis's second",
    highest_ordinal="6", organized_by="total and ordinals in running text", scheme_family="other", signature_match="no",
    quote="Il y eut sept croisades dans l'espace de deux siècles, tant la première impulsion avoit été profonde ... Il s'étoit fait précédemment une quatrième croisade ... La sixième croisade n'eut point d'autre motif",
    how_verified="page images of t. II, pp. 4, 7, 54, 55 and 91 (archive.org IIIF, 22 Dec 2026); the rest in the OCR text",
    url="https://archive.org/details/bub_gb_npr1kxuXif0C", verification_level="full_text", title_page_checked="yes_ocr",
    title_page_note="Title page of t. I read in the OCR text (archive.org bub_gb_BByX1ofV2HAC): 'par L. S. Mercier, membre de l'Institut national. Tome I. À Paris, Cérioux, Libraire, Quai Voltaire ... Lepetit, jeune ... An X. — 1802'; t. II's own title page not seen",
    research_pass="strand_c",
    notes="Implied slots H6 4, C 5, L1 6, L2 7: a seven that leaves out Damietta and Frederick II but counts Henry VI. The nearest pattern is Hénault's six with Henry VI added. Found by full-text search on 22 Dec 2026. It leaves out Andrew II, but it is not a good match for the 'seven without Andrew' that Choiseul reports in 1809, which should have Constantinople fourth.",
    checked_on=TODAY)


def main():
    wf, works = load("works.csv")
    by = {w["work_id"]: w for w in works}
    by["sc-1802-gin-discours"].update(GIN)
    koch = by["sb-1771-koch-tableau"]
    koch.update(quote="On compte proprement sept de ces sortes d'expéditions, entreprises en Orient ... La quatrieme en 1202, par les François & les Vénitiens ... La cinquieme en 1217, par André, Roi d'Hongrie. La sixieme en 1228, par l'Empereur Fréderic II. La septieme enfin, en 1248, par Louis IX",
                how_verified="page images of pp. 64, 65 and 68 (archive.org IIIF, 22 Dec 2026); djvu text before that; 1st ed.", checked_on=TODAY)
    if MERCIER["work_id"] not in by:
        works.append({k: MERCIER.get(k, "") for k in wf})
    save("works.csv", wf, works)

    cf, claims = load("claims.csv")
    ix = {c["claim_id"]: c for c in claims}
    n = 0
    for cid, (phrase, loc) in FILL.items():
        c = ix[cid]
        before = dict(c)
        if phrase and not c["phrase"]:
            c["phrase"] = phrase
        if loc and (not c["locator"] or c["locator"].startswith("not recorded")):
            c["locator"] = loc
        if c != before:
            if c["locator"] and (c["phrase"] or c["label"]):
                c["evidence_scope"] = "claim"
            c["checked_on"] = TODAY
            c["coder"] = CODER
            n += 1
    for cid, cells in SET.items():
        ix[cid].update(cells, checked_on=TODAY)
    for cid, wid, count, ref, typ, o, label, rtext, phrase, loc, note in NEW:
        if cid in ix:
            continue
        claims.append({k: {"claim_id": cid, "work_id": wid, "count": count, "referent_id": ref, "claim_type": typ, "ordinal": o, "label": label,
                           "referent_text": rtext, "phrase": phrase, "locator": loc, "evidence_scope": "claim", "verification_level": "full_text",
                           "checked_on": TODAY, "coder": CODER, "notes": note}.get(k, "") for k in cf})
    save("claims.csv", cf, claims)

    with open(DATA / "search_log.csv", encoding="utf-8", newline="") as f:
        raw = f.read()
    line = ['2026-12-22', 'archive.org full-text search and page images', '"sept croisades" / "huit croisades" and ordinals, 1771-1808 (26 phrases, FR/DE/IT/EN)', '1771-1808', '', '', 'sc-1802-mercier-histoire-france-t2; sc-1802-gin-discours re-read', 'Claude']
    if "26 phrases, FR/DE/IT/EN" not in raw:
        with open(DATA / "search_log.csv", "a", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\r\n" if raw.endswith("\r\n") else "\n").writerow(line)
    print(f"{n} claims given wording or locator")


if __name__ == "__main__":
    main()
