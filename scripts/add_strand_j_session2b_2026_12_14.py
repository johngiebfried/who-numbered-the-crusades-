"""Strand J session 2, second pass (1950-2000): reference works not reached in the first pass, school books, German lexica.

Source: archive.org, read in the built-in browser signed in to archive.org (14 Dec 2026, afternoon). Lending copies are read by
full-text search restricted to one item (hit snippets only: verification_level=snippet). Run after
add_strand_j_session2_2026_12_14.py. Rerunnable. Then make_datapackage.py, derive_from_claims.py, validate.py.
Also amends three existing rows: Chambers's 1966 (seventh = Barons' crusade, found this pass), Wisniewski 1984 (chapter
ordinals) and Americana 1953 (a 1957 biography in vol. 13). MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-14", "Claude", "[2026-12-14 J2b]"
IA = lambda i: f"https://archive.org/details/{i}"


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
LANG = {"de": ("German", "Germany"), "fr": ("French", "France"), "en": ("English", "Britain"), "us": ("English", "US")}
S = "snippet"
FF7 = dict(scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth")
MOD = dict(scheme_family="modern_eight", signature_match="modern")


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN,
                verification_level=S, how_verified=ITEM)
    base.update(k)
    return base


WORKS = [
    # ------------------------------------------------------------------ German reference
    W("sj-1962-duden-lexikon", "de", label="Duden-Lexikon (Mannheim: Bibliographisches Institut, 1962)", author="Bibliographisches Institut (publisher)",
      work="Duden-Lexikon", year_label="1962", year_sort="1962", place_publisher="Mannheim: Bibliographisches Institut", genre="Reference", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="F 5 (1228-29), L2 7 (1270)", highest_ordinal="7", organized_by="dictionary entry", url=IA("dudenlexicon0000vari"), **FF7,
      notes="Item snippets: '5.Kreuzzug 1228-29'; '7. Kreuzzug 1270, v. Ludwig IX. v. Frkr. unternommen; Fahrt [nach Tunis]'. Same publisher as Meyers."),
    W("sj-1966-neue-weltgeschichte-2", "de", label="Neue Weltgeschichte, vol. 2: Mittlere Zeit (1966)", author="[not in metadata; to check]",
      work="Neue Weltgeschichte II: Mittlere Zeit", year_label="1966", year_sort="1966", volume="2", genre="Universal history", census_frame="strand_j_sweep",
      enumerates="partial", numbering_shorthand="F 5 (1228-29), L1 6 (1248-54), L2 7 (1270)", highest_ordinal="7", organized_by="narrative", url=IA("bwb_Y0-BWR-692"), **FF7,
      notes="Item snippet: 'die nachfolgenden Kreuzzüge (5. Kreuzzug 1228—29; 6. Kreuzzug 1248—54; 7. Kreuzzug 1270), wie auch der Zug König Andreas von Ungarn' (Damietta named, unnumbered). Also bwb_T4-APS-320 (same text)."),
    W("sj-1968-der-neue-herder-4", "de", label="Der Neue Herder (Freiburg: Herder, 1968), map 'Kreuzzüge'; same key in Herder-Lexikon Geschichte (1977)", author="Herder (publisher)",
      work="Der Neue Herder", year_label="1968 (key also 1977)", year_sort="1968", place_publisher="Freiburg im Breisgau: Herder", genre="Reference", census_frame="j_ref",
      enumerates="yes", numbering_shorthand="C 4; D '5. (oder nicht gezählter)'; F '5. bzw. 6.' (1228-29); L1 '6. bzw. 7.' (1248-54)", highest_ordinal="7",
      organized_by="map key with alternative numbers", url=IA("bwb_C0-CBU-731_4"), **FF7,
      notes="Map key (item snippets): '4. Kreuzzug'; '5. (oder nicht gezählter) Kreuzzug'; '5. bzw. 6. Kreuzzug (1228-29) Ks. Friedrich II.'; '6. bzw. 7. Kreuzzug (1248-54)'. Coded like World Book 1964: Frederick-fifth main (printed first), modern alt. Herder-Lexikon Geschichte (1977, herderlexikonges0000unse) prints the same key; its vol. 2 (1978) says Louis IX 'starb auf dem 7. Kreuzzug'."),
    W("sj-1982-dtv-brockhaus-lexikon-10", "de", label="dtv-Brockhaus-Lexikon in 20 Bänden, vol. 10 KLI-LEM (Wiesbaden: Brockhaus; Munich: dtv, 1982)", author="F. A. Brockhaus (publisher)",
      work="dtv-Brockhaus-Lexikon", year_label="1982", year_sort="1982", volume="10", place_publisher="Wiesbaden: Brockhaus; Munich: dtv", genre="Reference", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="C 4 (1202-04), L2 7 (Tunis 1270)", highest_ordinal="7", organized_by="dictionary entry", url=IA("dtvbrockhauslexi0000unse_w2j4"), **FF7,
      notes="Item snippets: 'Den 4. Kreuzzug (1202-04) lenkten die [Venezianer]'; '... scheiterte wie sein Zug gegen Tunis 1270 (7. Kreuzzug). In Palästina ging 1291 die letzte Bastion'. The Brockhaus Enzyklopädie wording of 1970 in the paperback Brockhaus."),
    W("sj-1983-meyers-grosses-taschenlexikon-12", "de", label="Meyers großes Taschenlexikon in 24 Bänden, vol. 12 (Mannheim: Bibliographisches Institut, 1983; same text 1987, 1992)",
      author="Bibliographisches Institut (publisher)", work="Meyers großes Taschenlexikon", year_label="1983 (also 1987, 1992)", year_sort="1983", volume="12",
      place_publisher="Mannheim: Bibliographisches Institut", genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4 (1202-04), D unnumbered ('Kreuzzug ... 1217-21'), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270)", highest_ordinal="7",
      organized_by="map key and entries", url=IA("meyersgroestasch0012unse"), **FF7,
      notes="Item snippets (1983 and 1987 printings): map key '4. Kreuzzug 1202-04'; '[Andreas II.,] Österreich 1217-21'; 'Kreuzzug Friedrichs II. 1228-29 (5.)'; 'Kreuzzüge Ludwigs IX. 1248-54 u. 1270 (6.u.7.)'; text 'Den Weg über Ägypten wählte der 6. Kreuzzug (1248-54)'; 'Den 7. Kreuzzug unternahm Ludwig 1270 nach Tunis'. Meyers Taschenlexikon 1985 the same."),
    W("sj-1990-brockhaus-enzyklopaedie-19-12", "de", label="Brockhaus Enzyklopädie, 19th ed., vol. 12 KIR-LAG (Mannheim: Brockhaus, 1990), art. Kreuzzüge",
      author="F. A. Brockhaus (publisher)", work="Brockhaus Enzyklopädie, 19th ed.", year_label="1990", year_sort="1990", volume="12", place_publisher="Mannheim: F. A. Brockhaus",
      headword="Kreuzzüge", genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270)",
      highest_ordinal="7", organized_by="narrative", url=IA("brockhausenzyklo0012unse"), **FF7,
      notes="Item snippets: 'Den 4. Kreuzzug (1202-04) lenkten die Venezianer'; 'Trotzdem brach der Kaiser zum 5. Kreuzzug (1228-29) auf'; 'Den Weg über Ägypten wählte der 6. Kreuzzug (1248-54), auf dem Ludwig IX., der Heilige'; 'Auf dem 7. Kreuzzug (1270) starb Ludwig. In Palästina ging 1291'. No hit for a numbered Damietta crusade. The largest German encyclopedia keeps the Frederick-fifth seven in 1990, as in 1931 and 1970."),
    # ------------------------------------------------------------------ German school, church, popular
    W("sj-1957-westermanns-atlas-weltgeschichte", "de", label="Westermanns Atlas zur Weltgeschichte (Braunschweig: Westermann, 1957)", author="Hans-Erich Stier et al. (eds.)",
      work="Westermanns Atlas zur Weltgeschichte", year_label="1957", year_sort="1957", place_publisher="Braunschweig: Georg Westermann", genre="School", census_frame="j_school",
      enumerates="partial", numbering_shorthand="L1 6, L2 7 ('6. u. 7. Kreuzzug König Ludwigs ... 1248-54 u. 1270')", highest_ordinal="7", organized_by="map key",
      url=IA("westermannsatlas00stie"), **FF7, notes="Item snippet (map key, OCR): '3.Kreuzzug Kaiser Friedrichs ... 6.u.7.Kreuzzug König Ludwigs IX. v. Frankr. 1248-54 u.1270'. The standard West German school history atlas."),
    W("sj-1998-arbeitsbuch-geschichte", "de", label="Arbeitsbuch Geschichte (1998)", author="[not in metadata; to check]", work="Arbeitsbuch Geschichte", year_label="1998",
      year_sort="1998", genre="School", census_frame="j_school", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270); notes that the French count 8",
      highest_ordinal="7", organized_by="table and numbered paragraphs", url=IA("arbeitsbuchgesch0000unse"), **FF7,
      notes="Item snippets: table '4. Kreuzzug (1202-04) ... 5. Kreuzzug (1228-29) ... 6. Kreuzzug (1248-54) ... 7. Kreuzzug (1270)'; text '[Damietta crusade] geführt, so daß man in Frankreich von insgesamt 8 Kreuzzügen spricht. 5. Kreuzzug (1228-1229) unter dem gebannten Kaiser Friedrich'; '7. Kreuzzug (1270): Ludwig IX.'. A German school book that names the national difference outright."),
    W("sj-1980-froehlich-grundkurs-kirchengeschichte", "de", label="Fröhlich, Grundkurs Kirchengeschichte (Freiburg: Herder, 1980)", author="Roland Fröhlich",
      work="Grundkurs Kirchengeschichte", year_label="1980", year_sort="1980", place_publisher="Freiburg im Breisgau: Herder", genre="Church history", census_frame="j_church",
      enumerates="partial", numbering_shorthand="L2 7 (1270)", highest_ordinal="7", organized_by="chronological table", url=IA("grundkurskirchen0000frhl"), **FF7,
      notes="Item snippet: '1270 Erneutes Unternehmen Ludwigs IX. (7. Kreuzzug); mit einem Großteil des Heeres kommt er in Tun[is um]'. Author from the identifier and the known Herder title: to check."),
    W("sj-1998-lexikon-der-kirchengeschichte", "de", label="Lexikon der Kirchengeschichte (1998)", author="[not in metadata; to check]", work="Lexikon der Kirchengeschichte",
      year_label="1998", year_sort="1998", genre="Church history", census_frame="j_church", enumerates="partial", numbering_shorthand="L2 7 (1270)", highest_ordinal="7",
      organized_by="dictionary entry", url=IA("lexikonderkirche0000unse"), **FF7,
      notes="fts snippet: '[Ludwig IX.] ... in Gefangenschaft geriet und im 7. Kreuzzug (1270) mit der Masse eines anderen Heeres vor [Tunis]'. Kirchengeschichte in Zeittafeln (1991) also '1270 7. Kreuzzug'.", how_verified=FTS),
    W("sj-1971-knowles-obolensky-frueh-und-hochmittelalter", "de", label="Knowles and Obolensky, Früh- und Hochmittelalter (Geschichte der Kirche, vol. 2; Einsiedeln: Benziger, 1971; German translation)",
      author="David Knowles, Dimitri Obolensky", work="Geschichte der Kirche II: Früh- und Hochmittelalter", year_label="1971", year_sort="1971", volume="2",
      place_publisher="Einsiedeln: Benziger", genre="Church history", census_frame="j_church", enumerates="partial",
      numbering_shorthand="L1 6 (1248), L2 7 with Edward ('den letzten, 7. Kreuzzug ... unter König Ludwig und Lord Edward')", highest_ordinal="7", organized_by="narrative",
      url=IA("fruhundhockmitte0000know"), **FF7,
      notes="Item snippets: '[Ludwig nahm] das Kreuz; vier Jahre später begann dieser sechste Kreuzzug, von Innozenz IV. moralisch und finanziell [unterstützt]'; '[Baibars ... eroberte] Jaffa und Antiochien. Dies löste den letzten, 7. Kreuzzug aus unter König Ludwig und Lord Edward, dem Erben [Englands]'. The same text is in geschichtederkir0002rogi (dated 1963 in the metadata; probably the same edition). The German translation of the Rogier-Aubert-Knowles church history; whether the English original (The Christian Centuries 2, 1969) numbers the same way is not checked."),
    W("sj-1982-zentner-grosser-bildatlas", "de", label="Zentner, Der große Bildatlas zur Weltgeschichte (1982)", author="Christian Zentner", work="Der große Bildatlas zur Weltgeschichte",
      year_label="1982", year_sort="1982", genre="Popular history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="L1 6 (1248-54), L2 7 (1270)",
      highest_ordinal="7", organized_by="map key and captions", url=IA("dergrossebildatl0000chri"), **FF7, how_verified=FTS,
      notes="fts snippets: map key '7. Kreuzzug 1270'; text '[die Christen mussten] ... Beirut und Sidon aufgeben, nachdem der sechste Kreuzzug König Ludwigs IX., des Heiligen, 1254 mit [einem Misserfolg endete]'."),
    # ------------------------------------------------------------------ English
    W("sj-1983-dictionary-middle-ages-4", "us", label="Dictionary of the Middle Ages, ed. Joseph R. Strayer, vol. 4 (New York: Scribner, 1984), art. Crusades and Crusader States: 1212 to 1272; vols. 3 and 5",
      author="Joseph R. Strayer (ed.)", work="Dictionary of the Middle Ages", year_label="1983-84", year_sort="1984", volume="4", place_publisher="New York: Charles Scribner's Sons",
      headword="Crusades and Crusader States", genre="Reference", census_frame="j_ref", enumerates="partial",
      numbering_shorthand="C 4, D 5 ('what historians would ultimately call the Fifth Crusade'), L1 7 (vols. 3, 5), L2 8 ('what became the Eighth Crusade')", highest_ordinal="8",
      organized_by="named sections", url=IA("dictionaryofmidd0004unse"), **MOD,
      notes="Item snippets, vol. 4: 'CRUSADES AND CRUSADER STATES: 1212 TO 1272. THE FIFTH CRUSADE'; '[an expedition that became] what historians would ultimately call the Fifth Crusade'; 'At the end of August 1221 the Fifth Crusade came to [an end]'; 'Louis's appeal for what became the Eighth Crusade, against Carthage'; 'the chapters on the Fifth Crusade and the Crusade of Frederick II' (Frederick named). Vol. 3 (Joinville) and vol. 5: 'the Seventh Crusade (1248-1254)'. Volume date from archive.org (1982); vol. 4 appeared 1984."),
    W("sj-1988-jantzen-world-history-perspectives", "us", label="Jantzen, Krieger and Neill, World History: Perspectives on the Past (Lexington, Mass.: D. C. Heath, 1988)",
      author="Steven L. Jantzen, Larry S. Krieger, Kenneth Neill", work="World History: Perspectives on the Past", year_label="1988", year_sort="1988",
      place_publisher="Lexington, Mass.: D. C. Heath", genre="School", census_frame="j_school", enumerates="yes",
      numbering_shorthand="D 5 (1218-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270)", highest_ordinal="8", organized_by="narrative", url=IA("worldhistorypers0000jant"), **MOD,
      notes="Item snippets: 'The Fifth Crusade (1218-1221), the Seventh Crusade (1248-1254), and the Eighth Crusade (1270) were [failures]'; 'Of all the later Crusades, the Sixth Crusade (1228-1229) came nearest to success'. Most US world-history textbooks sampled this pass (1964-99: Living World History, Pageant of World History, Our Common Heritage, Mazour and Peoples, Reich, Holt, Farah and Karls) number only the first four, sometimes the Fifth on a map; this is the fullest list found."),
    # ------------------------------------------------------------------ French school and juvenile
    W("sj-1995-histoire-cm1", "fr", label="Histoire CM1 (1995)", author="[not in metadata; to check]", work="Histoire CM1", year_label="1995", year_sort="1995", genre="School",
      census_frame="j_school", enumerates="partial", numbering_shorthand="L2 8 (Tunis)", highest_ordinal="8", organized_by="narrative", url=IA("histoire-cm-1"), **MOD,
      how_verified=FTS, notes="fts snippet: '[Godefroy de] Bouillon prend Jérusalem en 1099. Lors de la huitième croisade, le roi Saint Louis meurt devant Tunis en [1270]'. Primary school (CM1)."),
    W("sj-1999-histoire-cycle-3", "fr", label="Histoire, cycle 3: livre de l'élève (1999)", author="[not in metadata; to check]", work="Histoire, cycle 3", year_label="1999",
      year_sort="1999", genre="School", census_frame="j_school", enumerates="partial", numbering_shorthand="L2 8 (Tunis)", highest_ordinal="8", organized_by="timeline",
      url=IA("histoirecycle3li0000bail"), **MOD, how_verified=FTS, notes="fts snippet: '[Règne] du roi Saint Louis. Mort devant Tunis à la huitième croisade'."),
    W("sj-1998-chez-nous-au-moyen-age", "fr", label="Chez nous au Moyen Âge (1998)", author="[not in metadata; to check]", work="Chez nous au Moyen âge", year_label="1998",
      year_sort="1998", genre="Popular history (juvenile)", census_frame="j_school", enumerates="partial", numbering_shorthand="L1 7 (1248-54), L2 8 (1270)", highest_ordinal="8",
      organized_by="chronology", url=IA("cheznousaumoyena0000copp"), **MOD, how_verified=FTS,
      notes="fts snippet: '... de la Sainte-Chapelle à Paris 1248-1254 : Septième croisade 1270 : Huitième croisade ; mort de Saint Louis à Tunis 1270-1285'."),
    W("sj-1999-encyclopedie-des-jeunes-histoire-de-france", "fr", label="Encyclopédie des jeunes: L'histoire de France (Paris: Larousse, 1999)", author="Larousse (publisher)",
      work="Encyclopédie des jeunes: L'histoire de France", year_label="1999", year_sort="1999", place_publisher="Paris: Larousse", genre="Popular history (juvenile)",
      census_frame="j_school", enumerates="partial", numbering_shorthand="L1 7 (1248)", highest_ordinal="7", organized_by="chronology", url=IA("encyclopdiedesje0000laro"), **MOD,
      how_verified=FTS, notes="fts snippet: '(Saint Louis). 1248 Louis IX part pour la septième croisade. 1250 Louis IX est fait prisonnier en Égypte'."),
]

X = {}
CL = [
    ("sj-1962-duden-lexikon", "main", "F", "ordinal", "5", "5.Kreuzzug 1228-29", "item search snippet", X),
    ("sj-1962-duden-lexikon", "main", "L2", "ordinal", "7", "7. Kreuzzug 1270, v. Ludwig IX. v. Frkr. unternommen", "item search snippet", X),
    ("sj-1966-neue-weltgeschichte-2", "main", "F", "ordinal", "5", "5. Kreuzzug 1228—29", "item search snippet", X),
    ("sj-1966-neue-weltgeschichte-2", "main", "L1", "ordinal", "6", "6. Kreuzzug 1248—54", "item search snippet", X),
    ("sj-1966-neue-weltgeschichte-2", "main", "L2", "ordinal", "7", "7. Kreuzzug 1270", "item search snippet", X),
    ("sj-1966-neue-weltgeschichte-2", "main", "D", "unnumbered", "", "wie auch der Zug König Andreas von Ungarn", "item search snippet", X),
    ("sj-1968-der-neue-herder-4", "main", "C", "ordinal", "4", "4. Kreuzzug", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "main", "D", "unnumbered", "", "5. (oder nicht gezählter) Kreuzzug", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "alt", "D", "ordinal", "5", "5. (oder nicht gezählter) Kreuzzug", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "main", "F", "ordinal", "5", "5. bzw. 6. Kreuzzug (1228-29) Ks. Friedrich II.", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "alt", "F", "ordinal", "6", "5. bzw. 6. Kreuzzug (1228-29)", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "main", "L1", "ordinal", "6", "6. bzw. 7. Kreuzzug (1248-54)", "map key, item search snippet", X),
    ("sj-1968-der-neue-herder-4", "alt", "L1", "ordinal", "7", "6. bzw. 7. Kreuzzug (1248-54)", "map key, item search snippet", X),
    ("sj-1982-dtv-brockhaus-lexikon-10", "main", "C", "ordinal", "4", "Den 4. Kreuzzug (1202-04) lenkten die", "item search snippet", X),
    ("sj-1982-dtv-brockhaus-lexikon-10", "main", "L2", "ordinal", "7", "scheiterte wie sein Zug gegen Tunis 1270 (7. Kreuzzug)", "item search snippet", X),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "main", "C", "ordinal", "4", "4. Kreuzzug 1202-04", "map key, item search snippet", X),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "main", "D", "unnumbered", "", "Österreich 1217-21", "map key, item search snippet", X),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "main", "F", "ordinal", "5", "Kreuzzug Friedrichs II. 1228-29 (5.)", "map key, item search snippet", X),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "main", "L1", "ordinal", "6", "Den Weg über Ägypten wählte der 6. Kreuzzug (1248-54)", "item search snippet", X),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "main", "L2", "ordinal", "7", "Den 7. Kreuzzug unternahm Ludwig 1270 nach Tunis", "item search snippet", X),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "main", "C", "ordinal", "4", "Den 4. Kreuzzug (1202-04) lenkten die Venezianer", "item search snippet", X),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "main", "F", "ordinal", "5", "Trotzdem brach der Kaiser zum 5. Kreuzzug (1228-29) auf", "item search snippet", X),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "main", "L1", "ordinal", "6", "Den Weg über Ägypten wählte der 6. Kreuzzug (1248-54), auf dem Ludwig IX.", "item search snippet", X),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "main", "L2", "ordinal", "7", "Auf dem 7. Kreuzzug (1270) starb Ludwig", "item search snippet", X),
    ("sj-1957-westermanns-atlas-weltgeschichte", "main", "L1", "ordinal", "6", "6.u.7.Kreuzzug König Ludwigs IX. v. Frankr. 1248-54 u.1270", "map key, item search snippet", X),
    ("sj-1957-westermanns-atlas-weltgeschichte", "main", "L2", "ordinal", "7", "6.u.7.Kreuzzug König Ludwigs IX. v. Frankr. 1248-54 u.1270", "map key, item search snippet", X),
    ("sj-1998-arbeitsbuch-geschichte", "main", "C", "ordinal", "4", "4. Kreuzzug (1202-04)", "table, item search snippet", X),
    ("sj-1998-arbeitsbuch-geschichte", "main", "F", "ordinal", "5", "5. Kreuzzug (1228-1229) unter dem gebannten Kaiser Friedrich", "item search snippet", X),
    ("sj-1998-arbeitsbuch-geschichte", "main", "L1", "ordinal", "6", "6. Kreuzzug (1248-1254): Ludwig", "item search snippet", X),
    ("sj-1998-arbeitsbuch-geschichte", "main", "L2", "ordinal", "7", "7. Kreuzzug (1270): Ludwig IX.", "item search snippet", X),
    ("sj-1998-arbeitsbuch-geschichte", "reported", "", "total", "8", "so daß man in Frankreich von insgesamt 8 Kreuzzügen spricht", "item search snippet", X),
    ("sj-1980-froehlich-grundkurs-kirchengeschichte", "main", "L2", "ordinal", "7", "1270 Erneutes Unternehmen Ludwigs IX. (7. Kreuzzug)", "item search snippet", X),
    ("sj-1998-lexikon-der-kirchengeschichte", "main", "L2", "ordinal", "7", "im 7. Kreuzzug (1270) mit der Masse eines anderen Heeres", "fts snippet", X),
    ("sj-1971-knowles-obolensky-frueh-und-hochmittelalter", "main", "L1", "ordinal", "6", "vier Jahre später begann dieser sechste Kreuzzug, von Innozenz IV.", "item search snippet", X),
    ("sj-1971-knowles-obolensky-frueh-und-hochmittelalter", "main", "L2", "ordinal", "7", "Dies löste den letzten, 7. Kreuzzug aus unter König Ludwig und Lord Edward", "item search snippet", X),
    ("sj-1971-knowles-obolensky-frueh-und-hochmittelalter", "main", "E", "included", "", "unter König Ludwig und Lord Edward, dem Erben", "item search snippet", {"shared_with": "L2"}),
    ("sj-1982-zentner-grosser-bildatlas", "main", "L1", "ordinal", "6", "nachdem der sechste Kreuzzug König Ludwigs IX., des Heiligen, 1254", "fts snippet", X),
    ("sj-1982-zentner-grosser-bildatlas", "main", "L2", "ordinal", "7", "7. Kreuzzug 1270", "fts snippet (map key)", X),
    ("sj-1983-dictionary-middle-ages-4", "main", "D", "ordinal", "5", "what historians would ultimately call the Fifth Crusade", "vol. 4, item search snippet", X),
    ("sj-1983-dictionary-middle-ages-4", "main", "F", "unnumbered", "", "the Fifth Crusade and the Crusade of Frederick II", "vol. 4, item search snippet", X),
    ("sj-1983-dictionary-middle-ages-4", "main", "L1", "ordinal", "7", "Joinville spent with Louis on the Seventh Crusade (1248-1254)", "vol. 3, art. Joinville, item search snippet", X),
    ("sj-1983-dictionary-middle-ages-4", "main", "L2", "ordinal", "8", "Louis's appeal for what became the Eighth Crusade, against Carthage", "vol. 4, item search snippet", X),
    ("sj-1988-jantzen-world-history-perspectives", "main", "D", "ordinal", "5", "The Fifth Crusade (1218-1221)", "item search snippet", X),
    ("sj-1988-jantzen-world-history-perspectives", "main", "F", "ordinal", "6", "the Sixth Crusade (1228-1229) came nearest to success", "item search snippet", X),
    ("sj-1988-jantzen-world-history-perspectives", "main", "L1", "ordinal", "7", "the Seventh Crusade (1248- 1254)", "item search snippet", X),
    ("sj-1988-jantzen-world-history-perspectives", "main", "L2", "ordinal", "8", "and the Eighth Crusade (1270) were", "item search snippet", X),
    ("sj-1995-histoire-cm1", "main", "L2", "ordinal", "8", "Lors de la huitième croisade, le roi Saint Louis meurt devant Tunis", "fts snippet", X),
    ("sj-1999-histoire-cycle-3", "main", "L2", "ordinal", "8", "Mort devant Tunis à la huitième croisade", "fts snippet", X),
    ("sj-1998-chez-nous-au-moyen-age", "main", "L1", "ordinal", "7", "1248-1254 : Septième croisade", "fts snippet", X),
    ("sj-1998-chez-nous-au-moyen-age", "main", "L2", "ordinal", "8", "1270 : Huitième croisade ; mort de Saint Louis à Tunis", "fts snippet", X),
    ("sj-1999-encyclopedie-des-jeunes-histoire-de-france", "main", "L1", "ordinal", "7", "1248 Louis IX part pour la septième croisade", "fts snippet", X),
    # amendments to existing rows
    ("sd-1966-chambers-enc", "main", "B", "ordinal", "7", "Theobald king of Navarre (sometimes known as the seventh crusade)", "vol. 4, art. CRUSADES, item search snippet (14 Dec 2026)", {"verification_level": "snippet"}),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "main", "C", "ordinal", "4", "Der vierte Kreuzzug (1198-1204, gegen Konstantinopel)", "chapter heading, item search snippet", X),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug (1228-1229, mit Friedrich II.)", "chapter heading, item search snippet", X),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "main", "L1", "ordinal", "6", "Der sechste Kreuzzug (1248-1254, mit Ludwig IX.", "chapter heading, item search snippet", X),
]

REASONS = [
    ("sj-1998-arbeitsbuch-geschichte", "alternative_reckoning", "total", "D", "so daß man in Frankreich von insgesamt 8 Kreuzzügen spricht", "snippet",
     "The Damietta crusade is the one the French count and the Germans do not; the book counts seven."),
    ("sj-1968-der-neue-herder-4", "alternative_reckoning", "ordinal", "D;F;L1", "5. (oder nicht gezählter) Kreuzzug ... 5. bzw. 6. Kreuzzug ... 6. bzw. 7. Kreuzzug", "snippet", "Map key; same in Herder-Lexikon Geschichte 1977."),
    ("sj-1983-dictionary-middle-ages-4", "statement_of_custom", "ordinal", "D", "what historians would ultimately call the Fifth Crusade", "snippet", ""),
]

STEMMA = [
    ("sj-1982-dtv-brockhaus-lexikon-10", "sj-1970-brockhaus-enzyklopaedie-10", "", "", "inferred", "Same publisher; same sentence on Tunis 1270 (7. Kreuzzug)."),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "sj-1970-brockhaus-enzyklopaedie-10", "", "", "documented", "Next edition of the same encyclopedia; same numbering."),
]

FRAME = [
    ("JR03", "j_ref", "General encyclopedias and lexica, 1957-1999 (second pass)", "Duden-Lexikon, Der Neue Herder, dtv-Brockhaus, Meyers großes Taschenlexikon, Brockhaus 19th ed., Dictionary of the Middle Ages; checked: Americana (vol. 8 only 1953 in full text), Chambers's 1966, Enciclopedia Cattolica, Lexikon des Mittelalters (Kreuzzüge volume not on archive.org), Universalis, Meyers Enzyklopädisches Lexikon (no hits)",
     "1957-1999", "German;English", "reference", "archive.org (lending copies by item search)",
     "sj-1962-duden-lexikon;sj-1968-der-neue-herder-4;sj-1982-dtv-brockhaus-lexikon-10;sj-1983-meyers-grosses-taschenlexikon-12;sj-1990-brockhaus-enzyklopaedie-19-12;sj-1983-dictionary-middle-ages-4",
     "partial", "Second pass, 14 Dec. About 130 volumes searched by item; rows only where an ordinal was found", "1", "full"),
    ("JS03", "j_school", "School, church and juvenile books, 1957-1999 (second pass)", "Westermann atlas, Arbeitsbuch Geschichte, Fröhlich, Lexikon der Kirchengeschichte, Knowles-Obolensky (German), Zentner, Neue Weltgeschichte, Jantzen, French CM1 and cycle 3 books, Chez nous au Moyen Âge, Encyclopédie des jeunes",
     "1957-1999", "German;English;French", "school", "archive.org",
     "sj-1957-westermanns-atlas-weltgeschichte;sj-1998-arbeitsbuch-geschichte;sj-1980-froehlich-grundkurs-kirchengeschichte;sj-1998-lexikon-der-kirchengeschichte;sj-1971-knowles-obolensky-frueh-und-hochmittelalter;sj-1982-zentner-grosser-bildatlas;sj-1966-neue-weltgeschichte-2;sj-1988-jantzen-world-history-perspectives;sj-1995-histoire-cm1;sj-1999-histoire-cycle-3;sj-1998-chez-nous-au-moyen-age;sj-1999-encyclopedie-des-jeunes-histoire-de-france",
     "partial", "Found by ordinal sweep (fts 1950-2000) and by title search for textbooks. 18 US world-history textbooks and 6 Spanish ones sampled: most number only the first four; Italian textbooks not found", "2", "sample"),
]
WA = [
    ("sj-1962-duden-lexikon", "JR03", "reference", "general", "none_stated", "Bibliographisches Institut", "Duden", "Snippet"),
    ("sj-1968-der-neue-herder-4", "JR03", "reference", "general", "catholic", "Herder", "Der Neue Herder", "Snippet"),
    ("sj-1982-dtv-brockhaus-lexikon-10", "JR03", "reference", "general", "none_stated", "Brockhaus/dtv", "dtv-Brockhaus", "Snippet"),
    ("sj-1983-meyers-grosses-taschenlexikon-12", "JR03", "reference", "general", "none_stated", "Bibliographisches Institut", "Meyers", "Snippet"),
    ("sj-1990-brockhaus-enzyklopaedie-19-12", "JR03", "reference", "general", "none_stated", "Brockhaus", "Brockhaus Enzyklopädie", "Snippet"),
    ("sj-1983-dictionary-middle-ages-4", "JR03", "reference", "scholarly", "none_stated", "Scribner", "Dictionary of the Middle Ages", "Snippet"),
    ("sj-1957-westermanns-atlas-weltgeschichte", "JS03", "school", "school", "none_stated", "Westermann", "", "Snippet"),
    ("sj-1998-arbeitsbuch-geschichte", "JS03", "school", "school", "none_stated", "", "", "Snippet"),
    ("sj-1980-froehlich-grundkurs-kirchengeschichte", "JS03", "church_manual", "general", "catholic", "Herder", "", "Snippet"),
    ("sj-1998-lexikon-der-kirchengeschichte", "JS03", "church_manual", "general", "none_stated", "", "", "Snippet"),
    ("sj-1971-knowles-obolensky-frueh-und-hochmittelalter", "JS03", "church_manual", "general", "catholic", "Benziger", "Geschichte der Kirche", "Snippet; translation"),
    ("sj-1982-zentner-grosser-bildatlas", "JS03", "popular", "general", "none_stated", "", "", "Snippet"),
    ("sj-1966-neue-weltgeschichte-2", "JS03", "popular", "general", "none_stated", "", "", "Snippet"),
    ("sj-1988-jantzen-world-history-perspectives", "JS03", "school", "school", "none_stated", "D. C. Heath", "", "Snippet"),
    ("sj-1995-histoire-cm1", "JS03", "school", "school", "none_stated", "", "", "Snippet"),
    ("sj-1999-histoire-cycle-3", "JS03", "school", "school", "none_stated", "", "", "Snippet"),
    ("sj-1998-chez-nous-au-moyen-age", "JS03", "school", "school", "none_stated", "", "", "Snippet"),
    ("sj-1999-encyclopedie-des-jeunes-histoire-de-france", "JS03", "school", "school", "none_stated", "Larousse", "Encyclopédie des jeunes", "Snippet"),
]

FC = "archive.org full-text search (fts), browser console (signed in)"
IC = "archive.org full-text search restricted to one item (filter_map identifier), browser console (signed in)"
LOG = [
    (FC, '"huitième croisade" / "septième croisade" / "sixième croisade"', "year 1950-2000", "180", "180", "sj-1995-histoire-cm1; sj-1999-histoire-cycle-3; sj-1998-chez-nous-au-moyen-age; sj-1999-encyclopedie-des-jeunes-histoire-de-france"),
    (FC, '"7. Kreuzzug" / "siebte Kreuzzug" / "sechste Kreuzzug"', "year 1950-2000", "83", "83", "sj-1962-duden-lexikon; sj-1966-neue-weltgeschichte-2; sj-1968-der-neue-herder-4; sj-1982-dtv-brockhaus-lexikon-10; sj-1983-meyers-grosses-taschenlexikon-12; sj-1957-westermanns-atlas-weltgeschichte; sj-1998-arbeitsbuch-geschichte; sj-1980-froehlich-grundkurs-kirchengeschichte; sj-1998-lexikon-der-kirchengeschichte; sj-1971-knowles-obolensky-frueh-und-hochmittelalter; sj-1982-zentner-grosser-bildatlas"),
    (IC, '"Seventh Crusade" / "Kreuzzug 1270" / "settima crociata" / "septième croisade" in each volume', "Americana 1952-99 (40 vols), Chambers's 1950-71, Dictionary of the Middle Ages, Setton, Brockhaus 1987-95, Lexikon des Mittelalters, Enciclopedia Cattolica, Herder, Meyers, Universalis", "110", "110", "sj-1990-brockhaus-enzyklopaedie-19-12; sj-1983-dictionary-middle-ages-4; sd-1966-chambers-enc (amended)"),
    (IC, '"Crusade" / "cruzada" in sampled textbooks', "18 US world-history textbooks 1964-99; 6 Spanish 1976-95", "24", "24", "sj-1988-jantzen-world-history-perspectives"),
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
    if w["work_id"] == "sd-1966-chambers-enc":
        add_note(w, "notes", "The seventh is now found: 'Theobald king of Navarre (sometimes known as the seventh crusade)'; the article heading is 'The Second to Ninth Crusades'. So the count is the Barons'-seventh nine (B 7, L1 8, L2 9), not a gap.")
        w["scheme_family"], w["differing_slots"] = "nine_B7", "seventh;eighth;ninth"
        w["numbering_shorthand"] = "C 4, D 5, F 6, B 7 ('sometimes known as the seventh crusade'), L1 8, L2 9"
    if w["work_id"] == "sj-1984-wisniewski-kreuzzugsdichtung":
        add_note(w, "notes", "Chapter headings (item search): 'Der vierte Kreuzzug (1198-1204, gegen Konstantinopel)'; a Damietta chapter '(1221)' unnumbered; 'Der fünfte Kreuzzug (1228-1229, mit Friedrich II.)'; 'Der sechste Kreuzzug (1248-1254, mit Ludwig IX.'. So the book itself uses the Frederick-fifth count while noting 'sieben oder acht'.")
        w.update(enumerates="partial", numbering_shorthand="C 4 (1198-1204), F 5 (1228-29), L1 6 (1248-54); total 7 or 8 ('sieben oder acht Kreuzzüge')", highest_ordinal="6",
                 organized_by="numbered chapters", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=ITEM)
    if w["work_id"] == "sd-1953-americana":
        add_note(w, "notes", "Vol. 13 of the 1957 printing (encyclopediaamer13mont) has a biography whose subject 'afterward went on the Seventh Crusade' after the Dictum of Kenilworth (1266), i.e. 1270-72: the same Frederick-fifth count. No CRUSADES volume after 1953 is in full text.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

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
rn = 301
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
