"""Strand J, Austria pass (14 Dec 2026): Austrian school books and encyclopedias, for comparison with the German and French counts.

Sources: GEI-Digital (Georg Eckert Institute textbook library, collection Österreich), whole-book OCR text read through the viewer's
plaintext API in the built-in browser (verification_level=full_text; page images not viewed); archive.org (Österreichische
National-Encyklopädie). The browser went offline before the rest of the 65 GEI-Digital Austrian hits were read.
Run after add_strand_j_session2b_2026_12_14.py. Rerunnable. Then make_datapackage.py, derive_from_claims.py, validate.py.
Also retags sh-1903-weiss-weltgeschichte-5 (Graz: Styria) from Germany to Austria. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-14", "Claude", "[2026-12-14 JAT]"
IA = lambda i: f"https://archive.org/details/{i}"
GEI = lambda p: f"https://gei-digital.gei.de/viewer/image/{p}/1/"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def add_note(row, field, text):
    if TAG not in row.get(field, ""):
        row[field] = (row[field] + " | " if row.get(field) else "") + f"{TAG} {text}"


ITEM = ("archive.org full-text search restricted to this item (lending copy; browser signed in to archive.org, 14 Dec 2026): "
        "hit snippets only, book not opened; imprint and date from archive.org metadata")
FTS = "archive.org full-text search hit snippet (14 Dec 2026), with a second search restricted to the item; book not opened; imprint and date from archive.org metadata"
TPN = "Imprint and date from archive.org metadata only"
LANG = {"at": ("German", "Austria"), "de": ("German", "Germany"), "fr": ("French", "France"), "en": ("English", "Britain"), "us": ("English", "US")}
S = "snippet"
FF7 = dict(scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth")
MOD = dict(scheme_family="modern_eight", signature_match="modern")


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN,
                verification_level=S, how_verified=ITEM)
    base.update(k)
    return base


GT = ("GEI-Digital whole-book OCR text (viewer plaintext API) read in the built-in browser, 14 Dec 2026; page images not viewed; "
      "imprint and date from the GEI-Digital record")
GTP = "Imprint and date from the GEI-Digital record only"


def A(wid, **k):
    return W(wid, "at", verification_level="full_text", how_verified=GT, title_page_note=GTP, **k)


WORKS = [
    W("sj-1835-oesterreichische-national-encyklopaedie", "at", label="Oesterreichische National-Encyklopädie, 6 vols. (Vienna, 1835-38), art. Leopold VI",
      author="Franz Gräffer, Johann Jakob Czikann (eds.)", work="Oesterreichische National-Encyklopädie", year_label="1835-38", year_sort="1835",
      place_publisher="Vienna", genre="Reference", census_frame="j_ref", enumerates="no", numbering_shorthand="D unnumbered (Leopold VI, 1217)",
      highest_ordinal="", organized_by="dictionary entry", url=IA("10010741bsb"), scheme_family="none", signature_match="no",
      notes="Item searches of all six volumes (10010741bsb-10010746bsb) for Kreuzzug with ordinals: none. Leopold VI 'unternahm 1217 einen Kreuzzug nach Palästina', unnumbered. The Vormärz Austrian national encyclopedia does not number crusades."),
    A("sj-1822-kk-geschichte-deutschlands-frankreichs", label="Geschichte Deutschlands, Frankreichs, Rußlands und der Türkey (Vienna: k. k. Schulbücher-Verschleiß-Administration, 1822)",
      author="[anonymous; k. k. Gymnasium textbook]", work="Geschichte Deutschlands, Frankreichs, Rußlands und der Türkey", year_label="1822", year_sort="1822",
      place_publisher="Vienna: k. k. Schulbücher-Verschleiß-Administration", genre="School", census_frame="j_school", enumerates="partial",
      numbering_shorthand="E1 1, E2 2 (Conrad III), E3 3; C unnumbered ('in einem Kreuzzuge begriffen'); F 4 (Frederick II)", highest_ordinal="4",
      organized_by="narrative", url=GEI("PPN1736270834"), scheme_family="other", signature_match="no", differing_slots="fourth",
      notes="OCR text: Conrad III 'nahm am zweyten Kreuzzuge Theil'; Barbarossa died 'bey Gelegenheit des dritten Kreuzzuges'; the Venetians and French 'die eben in einem Kreuzzuge begriffen waren' took Constantinople (unnumbered); Frederick II 'unternahm auch den vierten Kreuzzug'. The state-issued Vormärz Gymnasium book makes Frederick II's crusade the fourth: Constantinople is not counted, as in older imperial (Reich) histories. Only these ordinals occur; Louis IX's crusades are told in the French section without numbers."),
    A("sj-1826-brand-allgemeine-weltgeschichte", label="Jakob Brand, Allgemeine Weltgeschichte (Vienna: Geistinger, 1826)", author="Jakob Brand",
      work="Allgemeine Weltgeschichte", year_label="1826", year_sort="1826", place_publisher="Vienna: Geistinger", genre="School", census_frame="j_school",
      enumerates="yes", numbering_shorthand="C 4 (1204), D+F 5 (1217-29, 'Fünfter Kreuzzug'), L1 6 ('der sechste, und der letzte', 1249)", highest_ordinal="6",
      organized_by="narrative with margin headings and table", url=GEI("PPN1737511703"), scheme_family="other", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      notes="OCR text: margin 'Vierter Kreuzzug' (Innocent III, only French counts, 'ohne Gewinn 1204'); margin 'Fünfter Kreuzzug' over Honorius III moving Frederick II, Andreas of Hungary and German princes to take the cross, Damiette taken 1220, then 'Friedrich II. erschien erst 1228, erhielt Jerusalem durch Vertrag'; 'Zwanzig Jahre nach dem fünften Kreuzzuge begann der sechste, und der letzte, an dessen Spitze ein König stand. Dieser König war Ludwig IX.' Table: 'Fünfter Kreuzzug 1216 ... durch Vertrag ... Sechste'. Six crusades with a D+F fifth (referent R0126) and Louis's Egyptian crusade the last; Tunis not counted. Close to german_six but with D and F merged, so coded other."),
    A("sj-1867-gindely-mittelalter", label="Anton Gindely, Das Mittelalter (Prague: Tempsky, 1867)", author="Anton Gindely", work="Das Mittelalter", year_label="1867", year_sort="1867",
      place_publisher="Prague: F. Tempsky", genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L2 7 (1270)", highest_ordinal="7",
      organized_by="bracketed section headings and Zeittafel", url=GEI("PPN1736252410"), **FF7,
      notes="OCR text: '[Der vierte Kreuzzug 1202-1204.]'; '[Der fünfte Kreuzzug 1228-1229.]'; Zeittafel '1228-9 Der fünfte Kreuzzug, unternommen von Friedrich II.' and '1270 Der siebente Kreuzzug. Ludwig IX. stirbt vor Tunis'. Earlier edition of the 1871 Lehrbuch."),
    A("sj-1871-gindely-lehrbuch-2", label="Anton Gindely, Lehrbuch der allgemeinen Geschichte für die oberen Classen der Mittelschulen, vol. 2: Mittelalter (Prague: Tempsky, 1871)",
      author="Anton Gindely", work="Lehrbuch der allgemeinen Geschichte, Bd. 2", year_label="1871", year_sort="1871", volume="2", place_publisher="Prague: F. Tempsky",
      genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="F 5 (1228-29), L1 6 (1248), L2 7 (1270, Tunis)", highest_ordinal="7",
      organized_by="numbered section headings and Zeittafel", url=GEI("PPN1736154141"), **FF7,
      notes="OCR text: headings '[Der fünfte Kreuzzug 1228—1229.]', '[Der sechste Kreuzzug 1248.]', '[Der siebente Kreuzzug 1270.]'; Zeittafel '1228-9 Der fünfte Kreuzzug, unternommen von Friedrich II.' and '1270 Der siebente Kreuzzug; Ludwig IX stirbt vor Tunis'. Gindely was the standard author for Austrian Gymnasium history (Tempsky); the Frederick-fifth seven, as in Germany."),
    A("sj-1876-gindely-erzaehlungen", label="Anton Gindely, Erzählungen aus der Geschichte des Mittelalters und der Neuzeit, for the 7th class of Volks- und Bürgerschulen (Prague: Tempsky, 1876)",
      author="Anton Gindely", work="Erzählungen aus der Geschichte des Mittelalters und der Neuzeit", year_label="1876", year_sort="1876", place_publisher="Prague: F. Tempsky",
      genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="F 5", highest_ordinal="5", organized_by="narrative", url=GEI("PPN1737518082"), **FF7,
      notes="OCR text: 'Der fünfte Kreuzzug.) Als Friedrich im J. 1215 in Aachen gekrönt wurde, that er das Gelübde'. The primary-school version of Gindely; 1878 edition (PPN1737521776) the same."),
    A("sj-1879-hannak-lehrbuch-mittelalter", label="Emanuel Hannak, Lehrbuch der Geschichte des Mittelalters für Oberklassen der Mittelschulen (Vienna: Hölder, 1879)",
      author="Emanuel Hannak", work="Lehrbuch der Geschichte des Mittelalters", year_label="1879", year_sort="1879", place_publisher="Vienna: Alfred Hölder",
      genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="C 4 (1202-04), F 5 (1228-29)", highest_ordinal="5",
      organized_by="numbered sections", url=GEI("PPN173855340X"), **FF7,
      notes="OCR text: 'IV. Der vierte Kreuzzug (1202—1204)'; 'V. Der fünfte Kreuzzug (1228—1229)'. Hannak's books were the other main Austrian Gymnasium series (Hölder). See the 1885 teacher-training edition for the sixth and seventh."),
    A("sj-1885-hannak-lehrbuch-lehrerbildung", label="Emanuel Hannak, Lehrbuch der Geschichte des Mittelalters für Lehrer- und Lehrerinnenbildungs-Anstalten (Vienna: Hölder, 1885)",
      author="Emanuel Hannak", work="Lehrbuch der Geschichte des Mittelalters für Lehrer- und Lehrerinnenbildungs-Anstalten", year_label="1885", year_sort="1885",
      place_publisher="Vienna: Alfred Hölder", genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270)",
      highest_ordinal="7", organized_by="numbered sections", url=GEI("PPN1736264206"), **FF7,
      notes="OCR text (contents and body): '4. Der vierte Kreuzzug (1202—1204)'; '5. Der fünfte Kreuzzug (1228—1229)'; '6. Der sechste Kreuzzug (1248—1254)'; '7. Der siebente Kreuzzug (1270)'. Leopold VI's crusade told before the fourth, unnumbered. For teacher-training colleges, so the count went into primary teaching."),
    A("sj-1895-seidel-militaer-realschulen-2", label="[Geschichte] Abth. 2, Schülerband, for the k.u.k. Militär-Realschulen and Cadettenschulen (Vienna: Seidel, 1895)",
      author="[not in record]", work="[Lehrbuch der Geschichte] Abth. 2, für die k.u.k. Militär-Realschulen und Cadettenschulen", year_label="1895", year_sort="1895",
      place_publisher="Vienna: L. W. Seidel", genre="School", census_frame="j_school", enumerates="yes",
      numbering_shorthand="D unnumbered ('Kreuzzug Leopold's VI.'; 'Kreuzzug Andreas' II.'), F 5 ('Der (fünfte) Kreuzzug Friedrich's II.'), L1 6 (1248), L2 7 (1270)", highest_ordinal="7",
      organized_by="sections and synchronic tables", url=GEI("PPN1724763881"), **FF7,
      notes="OCR text: section 'Der (fünfte) Kreuzzug Friedrich's II. 1228-1229', the numeral in brackets; preceded by a section on the crusade 'des Herzogs Leopold VI. von Österreich und des Königs Andreas II. von Ungarn 1217-1219' (unnumbered); tables '1248. Sechster Kreuzzug. Ludwig IX. gefangen', '1270. Siebenter Kreuzzug'. The army school book names Damietta after the Austrian duke and leaves it out of the count."),
    A("sj-1902-mayer-mittelalter", label="Franz Martin Mayer, Das Mittelalter (Vienna: Tempsky, 1902)", author="Franz Martin Mayer", work="Das Mittelalter", year_label="1902", year_sort="1902",
      place_publisher="Vienna: F. Tempsky", genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L1 6 (1248), L2 7 (1270)",
      highest_ordinal="7", organized_by="sections and Zeittafel", url=GEI("PPN1736059599"), **FF7,
      notes="OCR text: '3. Der vierte Kreuzzug. 1202'; '§ 41 ... Der fünfte Kreuzzug'; '[Der sechste Kreuzzug 1248.]'; '[Der siebte Kreuzzug 1270.]'; Zeittafel '1228—1229 Der fünfte Kreuzzug, unternommen von Friedrich II.' The Gindely Lehrbuch revised by Mayer (Gindely named in the record)."),
    A("sj-1906-zeehe-mittelalter", label="Andreas Zeehe, Vom Beginn des Mittelalters bis zum Ausbruch des 30jähr. Krieges (Laibach: Kleinmayr & Bamberg, 1906; also 1915)",
      author="Andreas Zeehe", work="Lehrbuch der Geschichte: Vom Beginn des Mittelalters", year_label="1906 (also 1915)", year_sort="1906",
      place_publisher="Laibach: Kleinmayr & Bamberg", genre="School", census_frame="j_school", enumerates="yes",
      numbering_shorthand="total 7 ('Man unterscheidet sieben Kreuzzüge'); C 4 'sogenannte' (1202-04), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270)", highest_ordinal="7",
      organized_by="numbered sections", url=GEI("PPN1737507617"), **FF7,
      notes="OCR text: 'Man unterscheidet sieben Kreuzzüge, doch fanden auch in den Zwischenzeiten fortwährend Zuzüge aus dem Abendlande statt'; 'V. Der vierte sogenannte Kreuzzug (1202—1204)'; 'VI. Der fünfte Kreuzzug (1228 — 1229)'; 'VIII. Der sechste und siebente Kreuzzug'; 1915 edition (PPN1737508699) adds '2. Der siebente Kreuzzug (1270)'. Laibach (Ljubljana), Carniola."),
    A("sj-1906-amon-kraft-rothaug-buergerschulen", label="Amon, Kraft and Rothaug, Österreichisches Geschichtsbuch für Bürgerschulen (Vienna: Tempsky, 1906; Kraft and Rothaug 1904 the same)",
      author="Wilhelm Amon, Josef Kraft, Johann Georg Rothaug", work="Österreichisches Geschichtsbuch für Bürgerschulen", year_label="1906 (also 1904)", year_sort="1906",
      place_publisher="Vienna: F. Tempsky", genre="School", census_frame="j_school", enumerates="no", numbering_shorthand="total 7 ('Man zählt im ganzen sieben Kreuzzüge')",
      highest_ordinal="", organized_by="narrative", url=GEI("PPN1737477645"), scheme_family="stated_only", signature_match="no",
      notes="OCR text: 'es fand durch zwei Jahrhunderte eigentlich ein beständiger Kreuzzug statt, der aber zu bestimmten Zeiten mächtiger anschwoll und dann von der Geschichte als neuer und besonderer Kreuzzug bezeichnet wird. Man zählt im ganzen sieben Kreuzzüge.' Kraft and Rothaug 1904 (PPN173752449X): 'Man zählt im ganzen sieben solcher Züge.' The count is presented as historians' convention over a continuous movement."),
    A("sj-1912-rebhann-geschichte-mittelalter", label="Anton Rebhann, Geschichte des Mittelalters und der Neuzeit bis zum Westfälischen Frieden (Vienna: Hölder, 1912)", author="Anton Rebhann",
      work="Geschichte des Mittelalters und der Neuzeit bis zum Westfälischen Frieden", year_label="1912", year_sort="1912", place_publisher="Vienna: Alfred Hölder",
      genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="total 'meist sieben'; C 4 (1202-04), F 5 (1228-29), L1 6 (1248), L2 7 (1270)", highest_ordinal="7",
      organized_by="sections and Zeittafel", url=GEI("PPN1736622560"), **FF7,
      notes="OCR text: 'der Kreuzzüge hebt man meist sieben wegen ihrer größeren Bedeutung hervor'; Zeittafel '1202—1204 Der vierte Kreuzzug ... 1228-1229 Der fünfte Kreuzzug ... 1248 Der sechste Kreuzzug ... 1270 Der siebte Kreuzzug'; 'Bald nach dem fünften Kreuzzuge war Jerusalem wieder in die Hände der Ungläubigen gefallen'; '(Sechster Kreuzzug 1248.)'. The 'fünfte' near Leopold VI (1215) seen in the first read is Frederick II's crusade in the Zeittafel, not Damietta."),
    A("sj-1913-woynar-altertum-mittelalter", label="Karl Woynar, I. Altertum, II. Mittelalter (Vienna: Tempsky, 1913)", author="Karl Woynar", work="Lehrbuch der Geschichte: I. Altertum, II. Mittelalter",
      year_label="1913", year_sort="1913", place_publisher="Vienna: F. Tempsky", genre="School", census_frame="j_school", enumerates="partial",
      numbering_shorthand="C 4 'sogenannte' (1202-04), L1 6 'sogenannte' (1248), D unnumbered ('jener Leopolds VI.')", highest_ordinal="6", organized_by="narrative", url=GEI("PPN1736261339"), **FF7,
      notes="OCR text: 'Der sogenannte vierte Kreuzzug 1202—1204'; 'Dieser sogenannte sechste Kreuzzug ward wie jener Leopolds VI. von Österreich gegen Ägypten unternommen'; 'Die Kreuzzugsbewegung bis zum Abschlusse des fünften Kreuzzuges'. Both ordinals marked 'so-called'; Damietta is 'Leopold's' crusade, unnumbered. Approved by ministerial decree of 16 May 1913."),
    A("sj-1914-schreier-lernbuechlein", label="Gottfried Schreier, Lernbüchlein der Geschichte, for Austrian Volks- und Bürgerschulen (Sternberg in Mähren: Hitschfeld, 1914)", author="Gottfried Schreier",
      work="Lernbüchlein der Geschichte", year_label="1914", year_sort="1914", place_publisher="Sternberg (Mähren): Hitschfeld", genre="School", census_frame="j_school",
      enumerates="partial", numbering_shorthand="total 7 plus a children's crusade; F 5", highest_ordinal="5", organized_by="question-and-answer", url=GEI("PPN1737541130"), **FF7,
      notes="OCR text: 'Es waren sieben Kreuzzüge nebst einem Kinderkreuzzuge'; 'Friedrich II. nimmt am fünften Kreuzzuge teil'."),
    A("sj-1915-raithel-mittelalter", label="Richard Raithel, Mittelalter (Vienna: Braumüller, 1915)", author="Richard Raithel", work="Lehrbuch der Geschichte: Mittelalter", year_label="1915", year_sort="1915",
      place_publisher="Vienna: Wilhelm Braumüller", genre="School", census_frame="j_school", enumerates="yes",
      numbering_shorthand="C 4 (1202-04), D unnumbered (footnote: 1217, Andreas II and Leopold VI), F 5 (1228/9), L1 6 (1248-54), L2 7 'und letzte' (1270)", highest_ordinal="7",
      organized_by="narrative with footnotes", url=GEI("PPN1737542765"), **FF7,
      notes="OCR text: 'Vierte Kreuzzug (1202 bis 1204)'; 'Fünfter Kreuzzug 1228/9'; footnote to the fifth: 'Bereits 1217 war ein Kreuzzug, an dem unter anderen König Andreas II. von Ungarn und Herzog Leopold VI. der Glorreiche von Österreich ... teilnahmen'; 'Wie dieser Sechste Kreuzzug (1248—1254) so sollte auch der Siebente und letzte Kreuzzug (1270)'. Raithel's Fragen (1914) the same."),
    A("sj-1918-slanar-geschichte-deutsch", label="Slanar, Hammer et al., Geschichte, Deutsch (review book for Gymnasium classes 4-8; Vienna: Fromme, 1918)",
      author="Hans Slanar, Wilhelm Arthur Hammer, Anton Hebar et al.", work="Geschichte, Deutsch", year_label="1918", year_sort="1918", place_publisher="Vienna: Carl Fromme",
      genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="C 4 'sogenannte' (1202-04), F 5 (1228-29), L1 6 (1249-50), L2 7 (1270)", highest_ordinal="7",
      organized_by="numbered summary", url=GEI("PPN1737510421"), **FF7,
      notes="OCR text: 'Der sogenannte 4. Kreuzzug (1202—1204)'; 'Der 5. Kreuzzug (1228—1229), von Friedrich II.'; 'Ludwigs IX., des Heiligen 6. Kreuzzug (1249—1250) nach Ägypten ... ebenso wie der 7. Kreuzzug (1270), der vor Tunis'. OCR reads the Third as '8. Kreuzzug (1189—1198)'."),
]

X = {}
CL = [
    ("sj-1835-oesterreichische-national-encyklopaedie", "main", "D", "unnumbered", "", "unternahm 1217 einen Kreuzzug nach Palästina", "art. Leopold VI, item search snippet", X),
    ("sj-1822-kk-geschichte-deutschlands-frankreichs", "main", "E2", "ordinal", "2", "zweyten Kreuzzuge Theil", "OCR text", X),
    ("sj-1822-kk-geschichte-deutschlands-frankreichs", "main", "E3", "ordinal", "3", "bey Gelegenheit des dritten Kreuzzuges", "OCR text", X),
    ("sj-1822-kk-geschichte-deutschlands-frankreichs", "main", "C", "unnumbered", "", "die eben in einem Kreuzzuge begriffen waren", "OCR text", X),
    ("sj-1822-kk-geschichte-deutschlands-frankreichs", "main", "F", "ordinal", "4", "Er unternahm auch den vierten Kreuzzug", "OCR text (Frederick II)", X),
    ("sj-1826-brand-allgemeine-weltgeschichte", "main", "C", "ordinal", "4", "An dem vierten Kreuzzuge, welchen der Pabst Innocenz III. in Bewegung setzte", "margin heading and text, OCR", X),
    ("sj-1826-brand-allgemeine-weltgeschichte", "main", "R0126", "ordinal", "5", "Fünfter Kreuzzug ... doch eroberten die übrigen 1220 Damiate ... Friedrich II. erschien erst 1228", "margin heading and text, OCR", {"shared_with": "D;F"}),
    ("sj-1826-brand-allgemeine-weltgeschichte", "main", "L1", "ordinal", "6", "begann der sechste, und der letzte, an dessen Spitze ein König stand", "OCR text", X),
    ("sj-1826-brand-allgemeine-weltgeschichte", "main", "", "total", "6", "der sechste, und der letzte", "OCR text", X),
    ("sj-1867-gindely-mittelalter", "main", "C", "ordinal", "4", "Der vierte Kreuzzug 1202-1204", "section heading, OCR text", X),
    ("sj-1867-gindely-mittelalter", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug, unternommen von Friedrich II.", "Zeittafel and heading, OCR text", X),
    ("sj-1867-gindely-mittelalter", "main", "L2", "ordinal", "7", "1270 Der siebente Kreuzzug. Ludwig IX. stirbt vor Tunis", "Zeittafel, OCR text", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug 1228—1229", "section heading, OCR text", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "L1", "ordinal", "6", "Der sechste Kreuzzug 1248", "section heading, OCR text", X),
    ("sj-1871-gindely-lehrbuch-2", "main", "L2", "ordinal", "7", "1270 Der siebente Kreuzzug; Ludwig IX stirbt vor Tunis", "heading and Zeittafel, OCR text", X),
    ("sj-1876-gindely-erzaehlungen", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug.) Als Friedrich im J. 1215 in Aachen gekrönt wurde", "OCR text", X),
    ("sj-1879-hannak-lehrbuch-mittelalter", "main", "C", "ordinal", "4", "IV. Der vierte Kreuzzug (1202—1204)", "section heading, OCR text", X),
    ("sj-1879-hannak-lehrbuch-mittelalter", "main", "F", "ordinal", "5", "V. Der fünfte Kreuzzug (1228—1229)", "section heading, OCR text", X),
    ("sj-1885-hannak-lehrbuch-lehrerbildung", "main", "C", "ordinal", "4", "4. Der vierte Kreuzzug. (1202—1204.)", "section heading, OCR text", X),
    ("sj-1885-hannak-lehrbuch-lehrerbildung", "main", "F", "ordinal", "5", "5. Der fünfte Kreuzzug. (1228—1229.)", "section heading, OCR text", X),
    ("sj-1885-hannak-lehrbuch-lehrerbildung", "main", "L1", "ordinal", "6", "6. Der sechste Kreuzzug. (1248-1254.)", "section heading, OCR text", X),
    ("sj-1885-hannak-lehrbuch-lehrerbildung", "main", "L2", "ordinal", "7", "7. Der siebente Kreuzzug. (1270.)", "section heading, OCR text", X),
    ("sj-1895-seidel-militaer-realschulen-2", "main", "D", "unnumbered", "", "Kreuzzug Leopold's VI. von Österreich 1217-1219", "table, OCR text", X),
    ("sj-1895-seidel-militaer-realschulen-2", "main", "F", "ordinal", "5", "Der (fünfte) Kreuzzug Friedrich's II. 1228-1229", "section heading, OCR text", X),
    ("sj-1895-seidel-militaer-realschulen-2", "main", "L1", "ordinal", "6", "1248. Sechster Kreuzzug. Ludwig IX. gefangen", "table, OCR text", X),
    ("sj-1895-seidel-militaer-realschulen-2", "main", "L2", "ordinal", "7", "1270. Siebenter Kreuzzug", "table, OCR text", X),
    ("sj-1902-mayer-mittelalter", "main", "C", "ordinal", "4", "3. Der vierte Kreuzzug. 1202", "section heading, OCR text", X),
    ("sj-1902-mayer-mittelalter", "main", "F", "ordinal", "5", "1228—1229 Der fünfte Kreuzzug, unternommen von Friedrich II.", "Zeittafel, OCR text", X),
    ("sj-1902-mayer-mittelalter", "main", "L1", "ordinal", "6", "[Der sechste Kreuzzug 1248.]", "section heading, OCR text", X),
    ("sj-1902-mayer-mittelalter", "main", "L2", "ordinal", "7", "[Der siebte Kreuzzug 1270.]", "section heading, OCR text", X),
    ("sj-1906-zeehe-mittelalter", "main", "", "total", "7", "Man unterscheidet sieben Kreuzzüge", "OCR text", X),
    ("sj-1906-zeehe-mittelalter", "main", "C", "ordinal", "4", "V. Der vierte sogenannte Kreuzzug (1202—1204)", "section heading, OCR text", X),
    ("sj-1906-zeehe-mittelalter", "main", "F", "ordinal", "5", "VI. Der fünfte Kreuzzug (1228 — 1229)", "section heading, OCR text", X),
    ("sj-1906-zeehe-mittelalter", "main", "L1", "ordinal", "6", "1. Der sechste Kreuzzug (1248—1254)", "section heading, OCR text", X),
    ("sj-1906-zeehe-mittelalter", "main", "L2", "ordinal", "7", "2. Der siebente Kreuzzug (1270)", "section heading, OCR text (1915 edition)", X),
    ("sj-1906-amon-kraft-rothaug-buergerschulen", "main", "", "total", "7", "Man zählt im ganzen sieben Kreuzzüge", "OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "reported", "", "total", "7", "hebt man meist sieben wegen ihrer größeren Bedeutung hervor", "OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "main", "C", "ordinal", "4", "1202—1204 Der vierte Kreuzzug", "Zeittafel, OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "main", "F", "ordinal", "5", "1228-1229 Der fünfte Kreuzzug", "Zeittafel, OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "main", "L1", "ordinal", "6", "1248 Der sechste Kreuzzug", "Zeittafel, OCR text", X),
    ("sj-1912-rebhann-geschichte-mittelalter", "main", "L2", "ordinal", "7", "1270 Der siebte Kreuzzug", "Zeittafel, OCR text", X),
    ("sj-1913-woynar-altertum-mittelalter", "main", "C", "ordinal", "4", "Der sogenannte vierte Kreuzzug 1202—1204", "section heading, OCR text", X),
    ("sj-1913-woynar-altertum-mittelalter", "main", "L1", "ordinal", "6", "Dieser sogenannte sechste Kreuzzug ward wie jener Leopolds VI.", "OCR text", X),
    ("sj-1913-woynar-altertum-mittelalter", "main", "D", "unnumbered", "", "wie jener Leopolds VI. von Österreich gegen Ägypten", "OCR text", X),
    ("sj-1914-schreier-lernbuechlein", "main", "", "total", "7", "Es waren sieben Kreuzzüge nebst einem Kinderkreuzzuge", "OCR text", X),
    ("sj-1914-schreier-lernbuechlein", "main", "F", "ordinal", "5", "Friedrich II. nimmt am fünften Kreuzzuge teil", "OCR text", X),
    ("sj-1915-raithel-mittelalter", "main", "C", "ordinal", "4", "Vierte Kreuzzug (1202 bis 1204)", "OCR text", X),
    ("sj-1915-raithel-mittelalter", "main", "D", "unnumbered", "", "Bereits 1217 war ein Kreuzzug, an dem unter anderen König Andreas II. von Ungarn und Herzog Leopold VI.", "footnote, OCR text", X),
    ("sj-1915-raithel-mittelalter", "main", "F", "ordinal", "5", "Fünfter Kreuzzug 1228/9", "OCR text", X),
    ("sj-1915-raithel-mittelalter", "main", "L1", "ordinal", "6", "Sechste Kreuzzug (1248—1254)", "OCR text", X),
    ("sj-1915-raithel-mittelalter", "main", "L2", "ordinal", "7", "Siebente und letzte Kreuzzug (1270)", "OCR text", X),
    ("sj-1918-slanar-geschichte-deutsch", "main", "C", "ordinal", "4", "Der sogenannte 4. Kreuzzug (1202—1204)", "OCR text", X),
    ("sj-1918-slanar-geschichte-deutsch", "main", "F", "ordinal", "5", "Der 5. Kreuzzug (1228—1229), von Friedrich II.", "OCR text", X),
    ("sj-1918-slanar-geschichte-deutsch", "main", "L1", "ordinal", "6", "Ludwigs IX., des Heiligen 6. Kreuzzug (1249—1250)", "OCR text", X),
    ("sj-1918-slanar-geschichte-deutsch", "main", "L2", "ordinal", "7", "der 7. Kreuzzug (1270), der vor Tunis", "OCR text", X),
]

REFERENTS = [("R0126", "author_defined", "fifth crusade = 1217-29, Damietta and Frederick II (Brand, Allgemeine Weltgeschichte, Vienna 1826)", "1217", "1229", "", "",
              "sj-1826-brand-allgemeine-weltgeschichte", "Damietta and Frederick II together; Louis IX's Egyptian crusade the sixth and last")]
RLINKS = [("R0126", "comprises", "D", ""), ("R0126", "comprises", "F", "")]

REASONS = [
    ("sj-1912-rebhann-geschichte-mittelalter", "statement_of_custom", "total", "", "hebt man meist sieben wegen ihrer größeren Bedeutung hervor", "full_text",
     "Seven picked out 'because of their greater importance': the count is a selection, not a census."),
    ("sj-1906-amon-kraft-rothaug-buergerschulen", "statement_of_custom", "total", "", "von der Geschichte als neuer und besonderer Kreuzzug bezeichnet wird. Man zählt im ganzen sieben Kreuzzüge", "full_text",
     "A continuous movement that 'history' cuts into seven named crusades."),
    ("sj-1913-woynar-altertum-mittelalter", "alternative_reckoning", "ordinal", "C;L1", "Der sogenannte vierte Kreuzzug ... Dieser sogenannte sechste Kreuzzug", "full_text",
     "Ordinals hedged as 'so-called'; Damietta named for Leopold VI and not counted."),
]

STEMMA = [
    ("sj-1871-gindely-lehrbuch-2", "sj-1867-gindely-mittelalter", "", "", "documented", "Same author and publisher; same headings and Zeittafel wording."),
    ("sj-1902-mayer-mittelalter", "sj-1871-gindely-lehrbuch-2", "", "", "documented", "GEI record names Gindely with Mayer; same Zeittafel wording ('Der fünfte Kreuzzug, unternommen von Friedrich II.')."),
]

FRAME = [
    ("JS04", "j_school", "Austrian school books, 1822-1918 (GEI-Digital, collection Österreich)",
     "65 records with 'Kreuzzug' in the Austria collection; 38 whole texts searched for crusade ordinals and counts; rows for every book that numbers. Searched without ordinals: Vormärz k.k. Gymnasien class books 1825-45 (9 of 10), Villgrattner 1914, Rusch 1916, Pennerstorfer 1903, Eidam 1916, Weyrich 1910/1914, Gatti 1868, Löhr 1839, Lehmann 1835, Neuhauser 1872",
     "1822-1918", "German", "school", "GEI-Digital (built-in browser, plaintext API)",
     "sj-1822-kk-geschichte-deutschlands-frankreichs;sj-1826-brand-allgemeine-weltgeschichte;sj-1867-gindely-mittelalter;sj-1871-gindely-lehrbuch-2;sj-1876-gindely-erzaehlungen;sj-1879-hannak-lehrbuch-mittelalter;sj-1885-hannak-lehrbuch-lehrerbildung;sj-1895-seidel-militaer-realschulen-2;sj-1902-mayer-mittelalter;sj-1906-zeehe-mittelalter;sj-1906-amon-kraft-rothaug-buergerschulen;sj-1912-rebhann-geschichte-mittelalter;sj-1913-woynar-altertum-mittelalter;sj-1914-schreier-lernbuechlein;sj-1915-raithel-mittelalter;sj-1918-slanar-geschichte-deutsch",
     "read", "Collection ends 1918. Post-1918 and post-1945 Austrian school books not found on GEI-Digital or archive.org", "1", "full"),
    ("JR04", "j_ref", "Austrian encyclopedias and national histories",
     "Oesterreichische National-Encyklopädie 1835-38; Mayer, Geschichte Österreichs 1900; Hantsch, Geschichte Österreichs 1959 (both unnumbered beyond 2-3; no rows); Weiß, Weltgeschichte (Graz, retagged)",
     "1835-1959", "German", "reference", "archive.org",
     "sj-1835-oesterreichische-national-encyklopaedie;sh-1903-weiss-weltgeschichte-5", "partial", "No post-1945 Austrian lexicon found in full text", "1", "sample"),
]
WA = [
    ("sj-1835-oesterreichische-national-encyklopaedie", "JR04", "reference", "general", "none_stated", "", "", "Snippet"),
    ("sj-1822-kk-geschichte-deutschlands-frankreichs", "JS04", "school", "school", "catholic", "k. k. Schulbücher-Verschleiß-Administration", "k.k. Gymnasien", "Full OCR text; state school-book office"),
    ("sj-1826-brand-allgemeine-weltgeschichte", "JS04", "school", "school", "none_stated", "Geistinger", "", "Full OCR text"),
    ("sj-1867-gindely-mittelalter", "JS04", "school", "school", "none_stated", "Tempsky", "Gindely", "Full OCR text"),
    ("sj-1871-gindely-lehrbuch-2", "JS04", "school", "school", "none_stated", "Tempsky", "Gindely", "Full OCR text"),
    ("sj-1876-gindely-erzaehlungen", "JS04", "school", "school", "none_stated", "Tempsky", "Gindely", "Full OCR text; Volks- und Bürgerschulen"),
    ("sj-1879-hannak-lehrbuch-mittelalter", "JS04", "school", "school", "none_stated", "Hölder", "Hannak", "Full OCR text"),
    ("sj-1885-hannak-lehrbuch-lehrerbildung", "JS04", "school", "school", "none_stated", "Hölder", "Hannak", "Full OCR text; teacher training"),
    ("sj-1895-seidel-militaer-realschulen-2", "JS04", "school", "school", "none_stated", "Seidel", "k.u.k. Militär-Realschulen", "Full OCR text; army schools"),
    ("sj-1902-mayer-mittelalter", "JS04", "school", "school", "none_stated", "Tempsky", "Gindely", "Full OCR text"),
    ("sj-1906-zeehe-mittelalter", "JS04", "school", "school", "none_stated", "Kleinmayr & Bamberg", "", "Full OCR text; Laibach"),
    ("sj-1906-amon-kraft-rothaug-buergerschulen", "JS04", "school", "school", "none_stated", "Tempsky", "", "Full OCR text; Bürgerschulen"),
    ("sj-1912-rebhann-geschichte-mittelalter", "JS04", "school", "school", "none_stated", "Hölder", "", "Full OCR text"),
    ("sj-1913-woynar-altertum-mittelalter", "JS04", "school", "school", "none_stated", "Tempsky", "", "Full OCR text"),
    ("sj-1914-schreier-lernbuechlein", "JS04", "school", "school", "none_stated", "Hitschfeld", "", "Full OCR text; Volks- und Bürgerschulen"),
    ("sj-1915-raithel-mittelalter", "JS04", "school", "school", "none_stated", "Braumüller", "", "Full OCR text"),
    ("sj-1918-slanar-geschichte-deutsch", "JS04", "school", "school", "none_stated", "Fromme", "", "Full OCR text"),
]

GC = "GEI-Digital full-text search, collection Österreich (built-in browser)"
LOG = [
    (GC, "Kreuzzug (then ordinal/count regex over 38 whole OCR texts via plaintext API)", "collection DC:oesterreich", "65", "38", "16 sj- rows, 1822-1918 (frame JS04)"),
    ("archive.org full-text search restricted to one item (browser)", "Kreuzzug", "Oesterreichische National-Encyklopädie 6 vols.", "6", "6", "sj-1835-oesterreichische-national-encyklopaedie"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] in have:
        continue
    row = {c: "" for c in wcols}
    row.update({k: v for k, v in w.items() if k in wcols})
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == "sh-1903-weiss-weltgeschichte-5":
        add_note(w, "notes", "Retagged tradition Germany -> Austria: Weiß taught in Graz and Styria (Graz) published the work; it belongs with the Austrian comparison (Strand J, Austria pass). Coding unchanged.")
        w["tradition"] = "Austria"
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

rc_, refs = read(DATA / "referents.csv")
rh = {r["referent_id"] for r in refs}
for r in REFERENTS:
    if r[0] not in rh:
        refs.append(dict(zip(rc_, r)))
write(DATA / "referents.csv", rc_, refs)
lc_, links = read(DATA / "referent_links.csv")
lh = {(r["referent_id"], r["relation"], r["other_id"]) for r in links}
for r in RLINKS:
    if r[:3] not in lh:
        links.append(dict(zip(lc_, r)))
write(DATA / "referent_links.csv", lc_, links)

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 4001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal)
    if k in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add(k)
write(DATA / "claims.csv", ccols, claims)

rc, reasons = read(DATA / "reasons" / "reasons.csv")
rhave = {(r["entry_id"], r["kind"], r["target"]) for r in reasons}
ids = {r["reason_id"] for r in reasons}
LC = {"German": "de", "French": "fr", "Italian": "it", "English": "en", "Spanish": "es", "Dutch": "nl"}
rn = 338
for wid, kind, target, exps, phrase, ver, note in REASONS:
    if (wid, kind, target) in rhave:
        continue
    while f"r{rn}" in ids:
        rn += 1
    w = WV[wid]
    reasons.append(dict(reason_id=f"r{rn}", year=w["year_sort"], work=w["work"], author=w["author"], language=LC.get(w["language"], ""), entry_id=wid, kind=kind, target=target,
                        expeditions_affected=exps, phrase=phrase, verification=ver, source="Strand J", notes=note))
    ids.add(f"r{rn}")
write(DATA / "reasons" / "reasons.csv", rc, reasons)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SJ = DATA / "strand_j"
fc, fr = read(SJ / "frame.csv")
fh = {r["frame_id"] for r in fr}
fr += [dict(zip(fc, r)) for r in FRAME if r[0] not in fh]
write(SJ / "frame.csv", fc, fr)
ac, ar = read(SJ / "work_attrs.csv")
ah = {r["work_id"] for r in ar}
ar += [dict(zip(ac, r)) for r in WA if r[0] not in ah]
write(SJ / "work_attrs.csv", ac, ar)

lcols, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
