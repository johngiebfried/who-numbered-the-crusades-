"""Strand J (numbering 1905-1965: English, French, German, Italian; Spanish and Dutch noted), session 1, 14 December 2026.
Findings: notes/findings/2026-12-14-strand-j-session-1.md. Protocol: notes/strand-j-protocol.md.

Reads: archive.org full-text search (fts), in the built-in browser signed in to John's archive.org account. For lending copies
(1920s-1960s) the search was restricted to one item (filter_map identifier) and only its hit snippets were read: those rows are
verification_level=snippet. Open items were read in their djvu text (full_text). The Enciclopedia Italiana article was read on
treccani.it. Work ids sj-; claims from c04001; reasons from r301; referent R0122.
Rerunnable. Then run make_datapackage.py, derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-14", "Claude", "[2026-12-14 J1]"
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


TXT = "archive.org djvu text read in the built-in browser (14 Dec 2026); imprint and date from archive.org metadata; page images not viewed"
ITEM = ("archive.org full-text search restricted to this item (lending copy; browser signed in to archive.org, 14 Dec 2026): "
        "hit snippets only, book not opened; imprint and date from archive.org metadata")
FTS = "archive.org full-text search hit snippet only (14 Dec 2026); book not opened; imprint and date from archive.org metadata"
TPN = "Imprint and date from archive.org metadata only"

LANG = {"de": ("German", "Germany"), "fr": ("French", "France"), "it": ("Italian", "Italy"), "en": ("English", "Britain"),
        "us": ("English", "US"), "es": ("Spanish", "Spain"), "nl": ("Dutch", "Netherlands")}


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base


S, F = "snippet", "full_text"

WORKS = [
    # ---------------------------------------------------------------- German
    W("sj-1907-andrae-grundriss", "de", label="Andrä, Grundriss der Geschichte für höhere Schulen (1907)", author="Jacob Carl Andrä",
      work="Grundriss der Geschichte für höhere Schulen", year_label="1907", year_sort="1907", genre="School", census_frame="j_school",
      enumerates="yes", numbering_shorthand="F 5 (1228-29), L1 6 (c. 1250), L2 7 (1270); D told unnumbered ('1218 blieb gleichfalls erfolglos')",
      highest_ordinal="7", organized_by="numbered paragraphs (§ 31)", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=FTS, url=IA("grundrissdergesc01andr"), verification_level=S,
      notes="fts snippets: '1218 blieb gleichfalls erfolglos. 5. Der fünfte Kreuzzug 1228—1229'; '6. Der sechste Kreuzzug um 1250 ... Ludwig IX.'; '7. Der siebente Kreuzzug 1270'. A long-lived German school Grundriss (first ed. 1850s)."),
    W("sj-1909-hampe-kaisergeschichte", "de", label="Hampe, Deutsche Kaisergeschichte in der Zeit der Salier und Staufer (Leipzig: Quelle & Meyer, 1909)", author="Karl Hampe",
      work="Deutsche Kaisergeschichte in der Zeit der Salier und Staufer", year_label="1909", year_sort="1909", place_publisher="Leipzig: Quelle & Meyer",
      genre="Scholarship", census_frame="j_scholar", enumerates="partial", numbering_shorthand="C 4, F 5 (1228-29)", highest_ordinal="5", organized_by="narrative",
      scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth", how_verified=TXT, url=IA("deutschekaiserge00hampuoft"), verification_level=F,
      notes="'Nachdem der vierte Kreuzzug sein ursprüngliches Ziel verfehlt hatte'; 'Der fünfte Kreuzzug (1228—29) unterschied sich scharf von seinen Vorgängern durch die Führerrolle eines Gebannten'. The standard German university narrative of the Staufer period uses the Frederick-fifth slot."),
    W("sj-1910-baedeker-palaestina", "de", label="Baedeker, Palästina und Syrien, 7th ed. (Leipzig, 1910)", author="Karl Baedeker (publisher)",
      work="Palästina und Syrien: die Hauptrouten durch Mesopotamien und Babylonien", year_label="1910", year_sort="1910", place_publisher="Leipzig: Karl Baedeker",
      genre="Other", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="D 5 ('der fünfte Kreuzzug, der des Königs Andreas von Ungarn'); elsewhere F 5 (alt)",
      highest_ordinal="5", organized_by="narrative (historical introduction and route notes)", scheme_family="", signature_match="", how_verified=FTS,
      url=IA("palstinaundsyr00karluoft"), verification_level=S,
      notes="fts snippets: 'Auch der fünfte Kreuzzug, der des Königs Andreas von Ungarn' and 'Auf dem fünften Kreuzzug landete Kaiser Friedrich II. in Limassol'. Two fifths in one guidebook; coded D 5 main, F 5 alt."),
    W("sj-1910-einhart-deutsche-geschichte", "de", label="Einhart [Heinrich Claß], Deutsche Geschichte (Leipzig, 1910)", author="Einhart (pseudonym of Heinrich Claß)",
      work="Deutsche Geschichte", year_label="1910", year_sort="1910", genre="Popular history", census_frame="strand_j_sweep", enumerates="no",
      numbering_shorthand="total 7 ('im ganzen sieben Kreuzzüge gezählt werden')", highest_ordinal="", organized_by="narrative", scheme_family="stated_only", signature_match="",
      how_verified=FTS, url=IA("geschichtszweifel345"), verification_level=S,
      notes="fts snippet: 'es genügt festzustellen, daß im ganzen sieben Kreuzzüge gezählt werden'. Pan-German popular national history."),
    W("sj-1913-meyers-reisebuecher-aegypten", "de", label="Meyers Reisebücher, Ägypten und Palästina, 2. Teil, 5th ed. (Leipzig: Bibliographisches Institut, 1913)",
      author="Bibliographisches Institut (Meyers Reisebücher)", work="Ägypten und Palästina", edition="5th", year_label="1913", year_sort="1913",
      place_publisher="Leipzig: Bibliographisches Institut", genre="Other", census_frame="strand_j_sweep", enumerates="partial",
      numbering_shorthand="F 6 (1228-29), L1 7 (1248-54)", highest_ordinal="7", organized_by="narrative (historical introduction)", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("agypten-und-palastina-2.-teil-5.-auflage-1913"), verification_level=S,
      notes="fts snippets: 'Den sechsten Kreuzzug (1228/29) unternahm der vom Papst gebannte' and 'veranlaßte Ludwig IX. von Frankreich zum siebenten Kreuzzug (1248-54)'. The same publisher's lexicon kept the Frederick-fifth count (Meyers 1909, 1939)."),
    W("sj-1922-westermann-weltatlas", "de", label="Westermanns Weltatlas (Braunschweig: Westermann, 1922; same text 1926)", author="Westermann (publisher)",
      work="Westermanns Weltatlas", year_label="1922 (also 1926)", year_sort="1922", place_publisher="Braunschweig: G. Westermann", genre="Other", census_frame="strand_j_sweep",
      enumerates="partial", numbering_shorthand="D 5 (1217-21)", highest_ordinal="5", organized_by="map text", scheme_family="", signature_match="", how_verified=FTS,
      url=IA("westermannsweltatlas1922"), verification_level=S,
      notes="fts snippet: 'Der fünfte Kreuzzug (1217—21) brachte die Kreuzfahrer zwar wieder'. Same in the 1926 printing (westermannswelta00lieb_0). A school atlas with the Damietta fifth."),
    W("sj-1923-greven-frankreich-fuenfter-kreuzzug", "de", label="Greven, 'Frankreich und der fünfte Kreuzzug', Historisches Jahrbuch 43 (1923), 15-52", author="Joseph Greven",
      work="Frankreich und der fünfte Kreuzzug", year_label="1923", year_sort="1923", place_publisher="Historisches Jahrbuch 43 (Görres-Gesellschaft)", genre="Scholarship",
      census_frame="j_scholar", enumerates="partial", numbering_shorthand="D 5 (title; content per Neues Archiv 46, 1926)", highest_ordinal="5", organized_by="title",
      scheme_family="", signature_match="", how_verified="Title from citations (fts); content from the notice in Neues Archiv 46 (1926), Nachrichten no. 105, read in the archive.org djvu text (14 Dec 2026). Article itself not read",
      url=IA("neuesarchivdergesellschaft46"), verification_level=S,
      notes="Neues Archiv 46 (1926): 'Unter dem fünften Kreuzzug — das muß man dazu bemerken — versteht er das Unternehmen, das von Innozenz III. eingeleitet und unter Honorius III. ausgeführt wurde, und das in Ägypten scheiterte.' The reviewer has to gloss the number: in German usage 'fünfter Kreuzzug' still meant Frederick's."),
    W("sj-1926-steinacker-historia-peregrinorum", "de", label="Article on the Historia Peregrinorum, MIÖG 41 (1926) [author probably Harold Steinacker]",
      author="[Harold Steinacker? attribution from the nearest preceding byline in the OCR; to check]", work="Mitteilungen des Instituts für österreichische Geschichtsforschung 41",
      year_label="1926", year_sort="1926", place_publisher="Innsbruck: Wagner", genre="Scholarship", census_frame="j_scholar", enumerates="partial",
      numbering_shorthand="D 5 ('der fünfte Kreuzzug', with a critique of counting)", highest_ordinal="5", organized_by="narrative", scheme_family="", signature_match="",
      how_verified=TXT, url=IA("mittheilungendesinstitutsfuroesterr41"), verification_level=F,
      notes="'der neue Kreuzzug ... könnte, um bei der irreführenden, aber hergebrachten Art zu bleiben, mit der man die ununterbrochene Flut der Kreuzfahrer nach ihren größten Wellen gliedert und diese zählt, der fünfte Kreuzzug gewesen sein'; also 'die dem sogen. fünften Kreuzzug vorangehende' (propaganda before Damietta)."),
    W("sj-1927-rgg2", "de", label="Die Religion in Geschichte und Gegenwart, 2nd ed. (Tübingen: Mohr, 1927-31)", author="Hermann Gunkel, Leopold Zscharnack (eds.)",
      work="Die Religion in Geschichte und Gegenwart", edition="2nd", year_label="1927 (vol. 3; reprinted 1929)", year_sort="1927", place_publisher="Tübingen: J. C. B. Mohr",
      genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="F 5 (1228)", highest_ordinal="5", organized_by="narrative",
      scheme_family="", signature_match="", how_verified=ITEM, url=IA("diereligioninges03unse"), verification_level=S,
      notes="fts snippet: 'Besitz der Christen gekommen und zwar durch den fünften Kreuzzug, der unter dem Protest des Papstes 1228 von'. The Protestant reference work keeps the Frederick-fifth slot."),
    W("sj-1931-grosser-brockhaus-15-10", "de", label="Der Große Brockhaus, 15th ed., vol. 10 (Leipzig: Brockhaus, 1931), art. Kreuzzüge", author="F. A. Brockhaus (publisher)",
      work="Der Große Brockhaus: Handbuch des Wissens in zwanzig Bänden", edition="15th", year_label="1931", year_sort="1931", place_publisher="Leipzig: F. A. Brockhaus",
      volume="10", headword="Kreuzzüge", genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4, D unnumbered ('der Kreuzzug (1217-19) des Königs Andreas'), F 5 (1228/29), L1 6 (1248-54), L2 7 (1270, 'wird bezeichnet')",
      highest_ordinal="7", organized_by="narrative", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("greatbrockhaus0010vari"), verification_level=S,
      notes="Item search snippets: 'Der vierte Kreuzzug (1202—04) erreichte das Heil. Land nicht'; 'Einigen Erfolg hatte der Kreuzzug (1217-19) des Königs Andreas von Ungarn, wobei 1219 Damiette erobert wurde. Den fünften Kreuzzug (1228/29) unternahm Kaiser Friedrich II.'; 'Der sechste Kreuzzug (1248-54), unternommen von Ludwig IX. dem Heiligen'; 'Als siebenter Kreuzzug (1270) wird der Zug Ludwigs IX. gegen Tunis bezeichnet'. The Brockhaus count is now the Frederick-fifth seven (contrast its D-fourth german_six of 1837-66)."),
    W("sj-1932-propylaeen-weltgeschichte-3", "de", label="Propyläen-Weltgeschichte, vol. 3: Das Mittelalter bis zum Ausgang der Staufer (Berlin: Propyläen, 1932)", author="Walter Goetz (ed.)",
      work="Das Mittelalter bis zum Ausgang der Staufer, 400-1250 (Propyläen-Weltgeschichte 3)", year_label="1932", year_sort="1932", place_publisher="Berlin: Propyläen-Verlag",
      genre="Universal history", census_frame="j_scholar", enumerates="partial", numbering_shorthand="F 5 (1228-1229)", highest_ordinal="5", organized_by="narrative",
      scheme_family="", signature_match="", how_verified=ITEM, url=IA("dasmittelalterbi0000vari"), verification_level=S,
      notes="Item snippets: 'Der fünfte Kreuzzug (1228—1229) unterschied sich von den früheren'; 'dem deutschen Kaiser Friedrich II., der den fünften Kreuzzug (1228-1229) unternahm'. Series identification from the title (archive.org metadata lacks the series): to check."),
    W("sj-1939-meyers-lexikon-8-6", "de", label="Meyers Lexikon, 8th ed., vol. 6 (Leipzig: Bibliographisches Institut, 1939), art. Kreuzzüge", author="Bibliographisches Institut (publisher)",
      work="Meyers Lexikon", edition="8th", year_label="1939", year_sort="1939", place_publisher="Leipzig: Bibliographisches Institut", volume="6", headword="Kreuzzüge",
      genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="main C 4 ('sog.'), F 5, L1 6, L2 7; in parentheses D (Fünfte), F (sechsten), L1 (siebenter), L2 (achter)", highest_ordinal="8",
      organized_by="narrative with alternative numbers in parentheses", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=TXT, url=IA("dbc.wroc.pl.034997"), verification_level=F,
      notes="'Der sog. Vierte Kreuzzug (1202—04)'; '1218 kam der (Fünfte) Kreuzzug (1217-19), von einem päpstlichen Legaten geleitet ... zustande'; 'Friedrich II. erreichte auf dem Fünften (sechsten) Kreuzzug (1228-29)'; 'Die späteren Züge Ludwigs IX. ...: Sechster (siebenter) Kreuzzug (1248 bis 1254) und Siebenter (achter) Kreuzzug (1270)'. Both counts printed side by side; the parenthesised one is the modern eight. Text near the end of the volume's OCR (offset 0.953); no page number taken."),
    W("sj-1939-knaur-weltgeschichte", "de", label="Valentin, Knaurs Weltgeschichte (Berlin: Knaur, 1939)", author="Veit Valentin",
      work="Knaurs Weltgeschichte", year_label="1939", year_sort="1939", place_publisher="Berlin: Th. Knaur", genre="Popular history", census_frame="strand_j_sweep",
      enumerates="no", numbering_shorthand="total 7 ('Man zählt üblicherweise sieben Kreuzzüge')", organized_by="narrative", scheme_family="stated_only",
      how_verified=ITEM, url=IA("knaursweltgeschi0000albe"), verification_level=S,
      notes="Item snippet: 'Man zählt üblicherweise sieben Kreuzzüge; in Wirklichkeit sind damit nur die hervor[ragendsten]'. archive.org gives Albert Wucher as creator (a later reviser?); the 1939 date fits Valentin's own edition: to check."),
    W("sj-1955-sethe-epochen", "de", label="Sethe, Epochen der Weltgeschichte (1955)", author="Paul Sethe", work="Epochen der Weltgeschichte", year_label="1955", year_sort="1955",
      genre="Popular history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="L1 6, L2 7", highest_ordinal="7", organized_by="narrative",
      scheme_family="", signature_match="", how_verified=FTS, url=IA("epochenderweltge0000paul"), verification_level=S,
      notes="fts snippet: 'Frömmigkeit veranlaßte Ludwig zum Sechsten und zum Siebenten Kreuzzug. Auf dem Siebenten starb Ludwig'."),
    W("sj-1960-mayer-bibliographie", "de", label="Mayer, Bibliographie zur Geschichte der Kreuzzüge (Hannover, 1960)", author="Hans Eberhard Mayer",
      work="Bibliographie zur Geschichte der Kreuzzüge", year_label="1960", year_sort="1960", place_publisher="Hannover: Hahnsche Buchhandlung", genre="Catalog",
      census_frame="j_scholar", enumerates="partial", numbering_shorthand="L1 6 (section 'Vom sechsten Kreuzzug bis zum Jahre 1285')", highest_ordinal="6",
      organized_by="bibliography sections", scheme_family="", signature_match="", how_verified=ITEM, url=IA("bibliographiezur0000hans"), verification_level=S,
      notes="Item snippet: 'und Richard von Cornwall (1241) 2196 Vom sechsten Kreuzzug bis zum Jahre 1285 2198 Ludwig der Heilige'. No 'fünften Kreuzzug' or 'siebenten Kreuzzug' hit in the item except in cited titles (Röhricht, Greven, Hoogeweg 'Der Kreuzzug von Damiette'). The section headings name the other expeditions; only Louis IX's first is numbered, in the German slot."),
    W("sj-1962-loewenstein-deutsche-geschichte", "de", label="Löwenstein, Deutsche Geschichte (1962)", author="Hubertus Prinz zu Löwenstein", work="Deutsche Geschichte",
      year_label="1962", year_sort="1962", genre="Popular history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="F 6 (1228-1229)", highest_ordinal="6",
      organized_by="narrative", scheme_family="", signature_match="", how_verified=FTS, url=IA("deutschegeschich0000hube_t2p4"), verification_level=S,
      notes="fts snippet: 'Dieser Sechste Kreuzzug 1228—1229 ist einer der ungewöhnlichsten'. A German national history with the modern sixth."),
    W("sj-1963-matt-paepste", "de", label="von Matt and Hauser?, Die Päpste (1963)", author="Leonard von Matt", work="Die Päpste", year_label="1963", year_sort="1963",
      genre="Church history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="F 5, L1 6 (1248), L2 7 (1270)", highest_ordinal="7",
      organized_by="chronological table and narrative", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=FTS, url=IA("bwb_C0-BHC-119"), verification_level=S,
      notes="fts snippets: 'auf dem fünften Kreuzzug durch einen Vertrag mit seinem Freunde Sultan' (Frederick II); '1248 Der sechste Kreuzzug'; '1270 Der siebente Kreuzzug. 1270, 25.8. Tod König Ludwigs IX.'. Co-author not confirmed."),
    # ---------------------------------------------------------------- French
    W("sj-1905-reclus-homme-terre", "fr", label="Reclus, L'Homme et la Terre (Paris, 1905-08)", author="Élisée Reclus", work="L'Homme et la Terre", year_label="1905", year_sort="1905",
      genre="Universal history", census_frame="strand_j_sweep", enumerates="no", numbering_shorthand="none ('bien plus de six ou huit croisades')", organized_by="narrative",
      scheme_family="none", signature_match="", how_verified=FTS, url=IA("lhommeetlaterre01reclgoog"), verification_level=S,
      notes="fts snippet: 'il y eut bien plus de six ou huit croisades. Un besoin de classement de belle[s ...]'. Rejects the count."),
    W("sj-1910-ducoudray-lecons-18", "fr", label="Ducoudray, Leçons complètes d'histoire de France, 18th ed. (Hachette, 1910)", author="Gustave Ducoudray",
      work="Leçons complètes d'histoire de France", edition="18th", year_label="1910", year_sort="1910", place_publisher="Paris: Hachette", genre="School", census_frame="j_school",
      enumerates="yes", numbering_shorthand="total 8; D 5 (1217-21), F 6, L1 7 (1249-54), L2 8 (Tunis)", highest_ordinal="8", organized_by="numbered paragraphs",
      scheme_family="modern_eight", signature_match="modern", how_verified=TXT, url=IA("in.ernet.dli.2015.340392"), verification_level=F,
      notes="'On ne la compte d'ailleurs pas dans les huit croisades' (the Albigensian crusade); '235.— La cinquième et la sixième croisade. — La cinquième ... de Brienne ... dirigée vers l'Égypte ... (1217-1221). La sixième, toute allemande, entreprise par l'empereur Frédéric II'; 'IV. — Les croisades de saint Louis (septième et huitième.) 236.— La septième croisade (1249-1254)'; '237.— Huitième croisade; mort de saint Louis devant Tunis'."),
    W("sj-1920-albers-hedde-manuel", "fr", label="Albers, Manuel d'histoire ecclésiastique, French adaptation by R. Hedde (Paris: Gabalda, 1920; same in 1923, 1939)",
      author="Petrus Albers SJ; French adaptation by René Hedde OP", work="Manuel d'histoire ecclésiastique", year_label="1920 (also 1923, 1939)", year_sort="1920",
      place_publisher="Paris: Gabalda", genre="Church history", census_frame="j_church", enumerates="yes",
      numbering_shorthand="contents: D 5 (siège de Damiette), L1 6, L2 7; chronology: F 5 (1228), L1 6 (1248)", highest_ordinal="7",
      organized_by="numbered sections and chronological table", scheme_family="other", signature_match="no", differing_slots="sixth;seventh;eighth",
      how_verified=ITEM, url=IA("manueldhistoiree0000rppi"), verification_level=S,
      notes="Item snippets (1920): 'Cinquième croisade. Siège de Damiette, — 13. Sixième croisade. S. Louis. — 14. Septième croisade' (contents); '1228 Cinquième croisade. 1231 Mort de sainte Élisabeth' (chronology); 'firent naître en Europe l'idée d'une septième croisade. En 1266 Clément IV envoya à saint Louis'. The 1923 printing (manueldhistoire00heddgoog) has '1228 Cinquième croisade' and '1248 Sixième croisade. 1249 Prise de Damiette'. A Dutch Jesuit seminary manual in French: seven, with two different fifths. Publisher from catalog memory, to check."),
    W("sj-1924-malet-nouvelle-histoire-universelle", "fr", label="Malet, Nouvelle histoire universelle depuis l'antiquité jusqu'à nos jours (Hachette, 1924)", author="Albert Malet",
      work="Nouvelle histoire universelle depuis l'antiquité jusqu'à nos jours", year_label="1924", year_sort="1924", place_publisher="Paris: Hachette", genre="School",
      census_frame="j_school", enumerates="yes", numbering_shorthand="total 8 ('Il est d'usage de compter huit croisades'); C 4, D 5 (1217-21), F 6 (1228-29), L2 8 (Tunis)",
      highest_ordinal="8", organized_by="section headings", scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("nouvellehistoire0000male_v5c0"), verification_level=S,
      notes="Item snippets: 'LES HUIT CROISADES. Il est d'usage de compter huit croisades. Deux d'entre elles'; 'QUATRIÈME CROISADE'; 'LES DERNIÈRES CROISADES. La cinquième Croisade (1217-1221), dirigée contre l'Égypte par'; 'La sixième Croisade (1228-1229), ou Croisade de l'Empereur Frédéric'; 'La huitième Croisade, ou Croisade de Tunis (1270)'."),
    W("sj-1928-malet-histoire-de-france", "fr", label="Malet, Histoire de France (Hachette; New York: Doubleday, Doran, 1928)", author="Albert Malet", work="Histoire de France",
      year_label="1928", year_sort="1928", place_publisher="Paris: Hachette; Garden City, NY: Doubleday, Doran", genre="School", census_frame="j_school", enumerates="yes",
      numbering_shorthand="total 8 ('Il est d'usage de compter huit croisades'); D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270)", highest_ordinal="8",
      organized_by="section headings", scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("histoiredefrance0000unse"), verification_level=S,
      notes="Item snippets: 'Les Huit Croisades. — Il est d'usage de compter huit croisades'; 'La cinquième croisade (1217-1221), dirigée contre l'Égypte par'; 'La sixième croisade (1228-1229), ou croisade de l'empereur Frédéric'; 'La septième (1248-1254) et la huitième croisade (1270)'. An American printing of a Hachette school text. Compare sg-1900-malet-histoire-de-france."),
    W("sj-1934-boulenger-histoire-abregee-eglise", "fr", label="Boulenger, Histoire abrégée de l'Église, cours moyen, 4th ed. (Lyon and Paris: Vitte, 1934)", author="Auguste Boulenger",
      work="Histoire abrégée de l'Église. Cours moyen", edition="4th", year_label="1934", year_sort="1934", place_publisher="Lyon and Paris: Librairie catholique Emmanuel Vitte",
      genre="Church history", census_frame="j_church", enumerates="yes",
      numbering_shorthand="total 8 ('les historiens comptent généralement huit croisades'); D 5 (1217-21), F 6 (1228-29), L1 7, L2 8", highest_ordinal="8",
      organized_by="numbered paragraphs with questions", scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("histoire_Eglise"), verification_level=S,
      notes="Item snippets: 'les historiens comptent généralement huit croisades. Avant de les passer en revue'; '144. — Les quatre dernières croisades. — La cinquième croisade (1217-1221), due à l'initiative d'Innocent'; 'La sixième croisade (1228-1229), entreprise sous le pontificat'; 'Quelle fut l'issue de la septième croisade? Où mourut saint Louis?'; 'Seize ans plus tard il repartit pour la huitième croisade. Il se dirigea vers Tunis'. Catholic catechism-level church history."),
    W("sj-1939-grousset-epopee", "fr", label="Grousset, L'Épopée des croisades (Paris: Plon, 1939)", author="René Grousset", work="L'Épopée des croisades", year_label="1939", year_sort="1939",
      place_publisher="Paris: Plon", genre="Scholarship", census_frame="j_scholar", enumerates="partial", numbering_shorthand="C 4, D 5 (chapter XIV), L2 8; F and L1 not numbered in hits",
      highest_ordinal="8", organized_by="chapter titles", scheme_family="", signature_match="", how_verified=ITEM, url=IA("bwb_KU-773-236"), verification_level=S,
      notes="Item snippets: '1199 Innocent entreprit la prédication d'une quatrième croisade'; 'XIV LA CINQUIÈME CROISADE UN ROI-CHEVALIER : JEAN DE BRIENNE'; 'L'annonce d'une huitième croisade dirigée par Louis IX'. No hits for 'sixième croisade' or 'septième croisade'. The popular abridgement of his Histoire des croisades (1934-36, not reached)."),
    W("sj-1947-histoire-generale-religions-4", "fr", label="Histoire générale des religions, vol. 4 (Paris: Quillet, 1947)", author="Maxime Gorce, Raoul Mortier (eds.)",
      work="Histoire générale des religions", volume="4", year_label="1947", year_sort="1947", place_publisher="Paris: Aristide Quillet", genre="Reference", census_frame="j_ref",
      enumerates="no", numbering_shorthand="total 8 reported as schoolroom convention", organized_by="narrative", scheme_family="stated_only", how_verified=ITEM,
      url=IA("histoiregenerale0000vari_f4y6"), verification_level=S,
      notes="Item snippet: 'On apprend aux écoliers qu'il y a huit croisades comme il y a dans l'Église sept sacrements'. Editors from catalog memory, to check."),
    W("sj-1952-nouveau-petit-larousse", "fr", label="Nouveau petit Larousse illustré (Paris: Larousse, 1952; same in 1959)", author="Claude Augé, Paul Augé (eds.)",
      work="Nouveau petit Larousse illustré", year_label="1952 (also 1959)", year_sort="1952", place_publisher="Paris: Larousse", genre="Reference", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="L1 7 (1248), L2 8 (1270)", highest_ordinal="8", organized_by="chronological table", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("bwb_C0-CEJ-445"), verification_level=S,
      notes="fts snippet (chronology): '(Saint Louis). 1248 Septième croisade, 1270 Huitième croisade. Mort de Saint Louis'. The 1959 printing (nouveaupetitlaro00larorich) has '1270 Huitième croisade'. Compare pn-fr-1906-petit-larousse (modern eight)."),
    W("sj-1959-larousse-jeunesse", "fr", label="Encyclopédie Larousse pour la jeunesse (Paris: Larousse, 1959)", author="Larousse (publisher)", work="Encyclopédie Larousse pour la jeunesse",
      year_label="1959", year_sort="1959", place_publisher="Paris: Larousse", genre="Reference", census_frame="j_ref", enumerates="no",
      numbering_shorthand="total 8 ('La tradition distingue huit croisades')", organized_by="article with date table", scheme_family="stated_only", how_verified=FTS,
      url=IA("bwb_KU-404-192"), verification_level=S, notes="fts snippet: 'La tradition distingue huit croisades dans le flot'."),
    W("sj-1964-isaac-histoire-5e", "fr", label="Collection Jules Isaac, Histoire, classe de 5e (Hachette, 1964)", author="Jules Isaac (collection); authors of the volume not read",
      work="Histoire 5e (Collection Jules Isaac)", year_label="1964", year_sort="1964", place_publisher="Paris: Hachette", genre="School", census_frame="j_school", enumerates="no",
      numbering_shorthand="total 8 ('En Orient, huit Croisades')", organized_by="summary points", scheme_family="stated_only", how_verified=FTS,
      url=IA("histoire-5e-collection-jules-isaac"), verification_level=S,
      notes="fts snippet: 'ce qu'on appelle une Croisade. En Orient, huit Croisades. En Europe, lutte contre les musulmans d'Espagne'. The successor series to Malet-Isaac."),
    # ---------------------------------------------------------------- Italian
    W("sj-1931-cognasso-enciclopedia-italiana", "it", label="Cognasso, 'Crociate', Enciclopedia Italiana, vol. XII (Rome: Treccani, 1931)", author="Francesco Cognasso",
      work="Enciclopedia Italiana di scienze, lettere ed arti, art. Crociate", year_label="1931", year_sort="1931", place_publisher="Roma: Istituto Giovanni Treccani",
      volume="XII", pages="pp. 14-16 (per the index vol. 36: 'Quinta crociata, 12 14 f. — Sesta crociata, 12 15 e. — Settima crociata, 12 15 f.')", headword="Crociate",
      genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4, D+F 5 (1215-29), L1 6, L2 7; Henry VI's 1195-97 expedition under the Third", highest_ordinal="7", organized_by="section headings",
      scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified="treccani.it online text of the 1931 article (signed Francesco Cognasso), read in the built-in browser (14 Dec 2026); headings confirmed in the scan enciclopediaital0012isti by item full-text search; index vol. 36 (1939) by fts",
      url="https://www.treccani.it/enciclopedia/crociate_(Enciclopedia-Italiana)/", verification_level=F,
      notes="Section headings Prima ... Quarta crociata; 'Alle operazioni della III crociata si collega ancora l'invio nel 1195 di una flotta siciliana ... per opera di Enrico VI'; 'Quinta crociata. - Sebbene la quarta crociata avesse preso uno sviluppo inaspettato' (the section runs from Innocent III's call of 1215 through Damietta 1218-21 to Frederick II's treaty of Jaffa); 'Sesta crociata. - Allora Innocenzo IV, nel concilio di Lione del 1245'; 'Settima crociata. - I Latini di Siria rimasero, dopo la partenza di Luigi IX' (Tunis 1270). Other articles of the same encyclopedia number otherwise: Alfonso di Poitiers (vol. 2/7, 1929) 'settima crociata (1249)'; Elisabetta di Turingia (vol. 13, 1932) her husband died 1227 'durante la quinta crociata'; vol. 19 (1933) 'Nel 1248 partì per la sesta crociata'."),
    W("sj-1928-scuola-di-guerra-programma", "it", label="Valletti-Borgnini, Il programma di Storia politico-militare, vols. I-II (Scuola di guerra, 1928)", author="Marino Valletti-Borgnini (Scuola di guerra)",
      work="Il programma di Storia politico-militare", year_label="1928", year_sort="1928", place_publisher="Torino: Scuola di guerra", genre="Syllabus", census_frame="j_school",
      enumerates="yes", numbering_shorthand="D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1268-70)", highest_ordinal="8", organized_by="programme headings with dates",
      scheme_family="modern_eight", signature_match="modern", how_verified=FTS, url=IA("storia-politico-militare-vol-i"), verification_level=S,
      notes="fts snippets: 'Quinta crociata: 1217-1221. — Giovanni di Brienne, re titolare'; 'Sesta crociata: 1228-1229. — Federico II ottiene dal Sultano'; 'Settima crociata: 1248-1254. — Un voto fatto da Luigi IX'; 'Ottava crociata: 1268-1270. — San Luigi IX re di Francia intraprende'. Staff-college course text; place not confirmed."),
    W("sj-1933-enciclopedia-militare", "it", label="Enciclopedia militare (Milan: Il Popolo d'Italia, 1927-33)", author="[editorial]", work="Enciclopedia militare", year_label="1933", year_sort="1933",
      place_publisher="Milano: Istituto editoriale scientifico / Il Popolo d'Italia", genre="Reference", census_frame="j_ref", enumerates="partial",
      numbering_shorthand="B 6 (Gaza 1239), L1 7 (1248), L2 8 (1268)", highest_ordinal="8", organized_by="articles", scheme_family="", signature_match="", how_verified=FTS,
      url=IA("ENC_MIL"), verification_level=S,
      notes="fts snippets: 'Battaglia di Gaza (1239 d. C.). Appartiene alla sesta Crociata'; Louis IX 'Organizzò la settima Crociata (V.) nel 1248, e l'ottava nel 1268'. Imprint from catalog memory, to check."),
    W("sj-1944-enciclopedia-ecclesiastica-2", "it", label="Enciclopedia ecclesiastica, vol. 2 (1944), art. Crociate", author="[editorial; Catholic]", work="Enciclopedia ecclesiastica",
      volume="2", year_label="1944", year_sort="1944", genre="Reference", census_frame="j_ref", headword="Crociate", enumerates="yes",
      numbering_shorthand="C 4, D 5 (1217-21), F 6 (1228-29), L1 7 (1248-51), L2 8 (1270-72)", highest_ordinal="8", organized_by="narrative with dated headings",
      scheme_family="modern_eight", signature_match="modern", how_verified=TXT, url=IA("enciclopedia-ecclesiastica-vol.-2"), verification_level=F,
      notes="'La quarta crociata, intrapresa per iniziativa di Innocenzo III'; 'La quinta crociata (1217-1221), bandita ancora da Innocenzo III nel 1215'; 'La sesta crociata (1228-1229)'; 'La settima crociata (1248-1251) venne indetta da Innocenzo IV'; 'L'ottava crociata (1270-1272) fu ancora ... capitanata da S. Luigi IX'. Publisher not in the metadata (Vallardi?)."),
    W("sj-1948-enciclopedia-cattolica-7", "it", label="Enciclopedia cattolica, vol. 7 (Vatican City, 1951; archive.org dates 1948)", author="[editorial]", work="Enciclopedia cattolica",
      volume="7", year_label="1948-54 (archive.org: 1948)", year_sort="1948", place_publisher="Città del Vaticano: Ente per l'Enciclopedia cattolica", genre="Reference",
      census_frame="j_ref", enumerates="partial", numbering_shorthand="L1 6 (1248-50)", highest_ordinal="6", organized_by="biographical article", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("enciclopedia-cattolica-vol.-7"), verification_level=S,
      notes="fts snippet: 'Navarra, e dei re di Francia. Prese parte alla sesta Crociata (1248-50), condividendo con s. Luigi IX'. The Crociate article (vol. 4) returned no hits (OCR or volume coverage unknown): not reached."),
    W("sj-1915-randi-adriatico", "it", label="Randi, L'Adriatico: studio geografico, storico e politico (1915)", author="Oscar Randi", work="L'Adriatico", year_label="1915", year_sort="1915",
      genre="Popular history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="total 7 ('sette crociate principali'); F 5", highest_ordinal="5",
      organized_by="narrative", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth", how_verified=FTS, url=IA("randi-adriatico-studio"), verification_level=S,
      notes="fts snippets: 'Delle sette crociate principali ch'ebbero luogo nel corso di due' and 'Nella quinta crociata Federico II, la cui attenzione ed attività'. Brunialti (1916, 1921) has the same 'Nella quinta Crociata Federico II salpò da Brindisi'."),
    W("sj-1921-machiavelli-ed", "it", label="Edition of Machiavelli with notes (1921; archive.org title 'Di Niccolò Machiavelli')", author="[editor not identified]",
      work="Di Niccolò Machiavelli [school edition with notes]", year_label="1921", year_sort="1921", genre="School", census_frame="strand_j_sweep", enumerates="partial",
      numbering_shorthand="total 7 ('Gli storici annoverano sette crociate'); F 6 (note)", highest_ordinal="6", organized_by="footnotes", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("in.ernet.dli.2015.509067"), verification_level=S,
      notes="fts snippets: 'Gli storici annoverano sette crociate, seguite nello spazio di tempo dal 1095 al'; Frederick II 'andò in Terra Santa (sesta crociata), conquistò Gerusalemme'. Seven with Frederick sixth is not a coded family; editor and full count not read."),
    # ---------------------------------------------------------------- English
    W("sj-1910-cushman-beginners-philosophy", "us", label="Cushman, A Beginner's History of Philosophy, vol. 1 (Boston: Houghton Mifflin, 1910; also 1918)", author="Herbert Ernest Cushman",
      work="A Beginner's History of Philosophy", year_label="1910 (also 1918)", year_sort="1910", place_publisher="Boston: Houghton Mifflin", genre="Other", census_frame="strand_j_sweep",
      enumerates="no", numbering_shorthand="total 8 ('traditionally spoken of as the eight Crusades')", organized_by="narrative", scheme_family="stated_only", how_verified=FTS,
      url=IA("beginnershistory01cush"), verification_level=S, notes="fts snippet: 'series of surges, traditionally spoken of as the eight Crusades'."),
    W("sj-1912-book-of-knowledge", "us", label="The Book of Knowledge: The Children's Encyclopedia (New York: Grolier, 1912; same wording to 1938, revised wording 1947-62)",
      author="Arthur Mee, Holland Thompson (eds.)", work="The Book of Knowledge", year_label="1912 (also 1919-38; 'Nine Crusades were counted' 1947-62)", year_sort="1912",
      place_publisher="New York: The Grolier Society", genre="Popular history (juvenile)", census_frame="j_ref", enumerates="no",
      numbering_shorthand="total 9 ('Nine Crusades are counted in all')", organized_by="narrative", scheme_family="stated_only", how_verified=ITEM, url=IA("bwb_S0-DGN-136"), verification_level=S,
      notes="Item snippet (1912): 'slave-markets of the Turks, and sold them all. Nine Crusades are counted in all, and though great men were'. Same sentence in the 1919, 1922, 1926, 1927 and 1938 printings (fts); 1947-62 printings read 'Nine Crusades were counted'. No numbered slots found ('Fifth', 'Eighth', 'Ninth' Crusade: no hits). The American edition of Mee's Children's Encyclopaedia."),
    W("sj-1912-gordy-american-beginnings", "us", label="Gordy, American Beginnings in Europe (New York: Scribner, 1912; also 1922)", author="Wilbur Fisk Gordy",
      work="American Beginnings in Europe", year_label="1912 (also 1922)", year_sort="1912", place_publisher="New York: Charles Scribner's Sons", genre="School", census_frame="j_school",
      enumerates="no", numbering_shorthand="total 8 ('as they are commonly numbered')", organized_by="narrative", scheme_family="stated_only", how_verified=FTS,
      url=IA("bwb_T4-AKC-431"), verification_level=S,
      notes="fts snippet: 'There were eight Crusades in all, as they are commonly numbered, the'. A US sixth-grade text."),
    W("sj-1912-mason-missionary-history", "us", label="Mason, Outlines of Missionary History (New York: Doran, 1912; also 1916)", author="Alfred DeWitt Mason",
      work="Outlines of Missionary History", year_label="1912 (also 1916)", year_sort="1912", place_publisher="New York: George H. Doran", genre="Church history",
      census_frame="j_church", enumerates="no", numbering_shorthand="total 7 ('usually reckoned in history seven crusades')", organized_by="narrative",
      scheme_family="stated_only", how_verified=FTS, url=IA("outlinesmissiona00masouoft"), verification_level=S,
      notes="fts snippet: 'There are usually reckoned in history seven crusades, extending over a period of about one hundred'. Protestant missionary textbook."),
    W("sj-1913-funk-wagnalls-standard", "us", label="Funk & Wagnalls New Standard Dictionary of the English Language (New York, 1913), s.v. crusade", author="Funk & Wagnalls (publisher)",
      work="New Standard Dictionary of the English Language", year_label="1913", year_sort="1913", place_publisher="New York: Funk & Wagnalls", headword="crusade",
      genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="L1 7 (1248); 'Some authorities reckon nine crusades'", highest_ordinal="7",
      organized_by="dictionary entry", scheme_family="", signature_match="", how_verified=FTS, url=IA("in.ernet.dli.2015.121020"), verification_level=S,
      notes="fts snippet: 'seventh c. (1248). Some authorities reckon nine crusades. The chief promoters of the crusades were St'. The entry lists the crusades; only the tail was seen."),
    W("sj-1915-lagarde-latin-church", "us", label="Lagarde [Joseph Turmel], The Latin Church in the Middle Ages, trans. A. Alexander (New York: Scribner, 1915)",
      author="André Lagarde (pseudonym of Joseph Turmel); trans. Archibald Alexander", work="The Latin Church in the Middle Ages (International Theological Library)",
      year_label="1915", year_sort="1915", place_publisher="New York: Charles Scribner's Sons", genre="Church history", census_frame="j_church", enumerates="yes",
      numbering_shorthand="total 8 ('Ordinarily eight crusades are counted — a conventional number'); D 5 (1217), F 6", highest_ordinal="6", organized_by="section headings",
      scheme_family="", signature_match="", how_verified=TXT, url=IA("latinchurchinmi00alexgoog"), verification_level=F,
      notes="'Ordinarily eight crusades are counted — a conventional number which is arrived at only by leaving in the shade certain expeditions of secondary importance'; '1st June 1217. It set out, indeed. It was the fifth crusade'; 'Sixth Crusade.— There was one man who was not discouraged, and that man was the Pope'; 'he would support a sixth crusade, the crusade of Frederick II'. Later headings garbled in the OCR. Written in French by a French priest-historian; published first in English."),
    W("sj-1918-hurlbut-story-christian-church", "us", label="Hurlbut, The Story of the Christian Church (Philadelphia: Winston, 1918; unchanged 1933, 1954)", author="Jesse Lyman Hurlbut",
      work="The Story of the Christian Church", year_label="1918 (also 1933, 1954)", year_sort="1918", place_publisher="Philadelphia: John C. Winston", genre="Church history",
      census_frame="j_church", enumerates="yes",
      numbering_shorthand="'The Seven Crusades': C 4 (1201-04), F 5 (1228-29), L1 6 (1248-54), L2 7 (1270-72, with Prince Edward)", highest_ordinal="7",
      organized_by="numbered list and section headings", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("hurlbutsstoryofc0000jess"), verification_level=S,
      notes="Item snippets: '1. The Seven Crusades. (1) First Crusade, 1095-1099'; '(4) Fourth Crusade, 1201-1204 (Constantinople). (5) Fifth Crusade, 1228, 1229. Frederick II. (6) Sixth Crusade, 1248-1254. Louis IX. (7) Seventh Crusade, 1270-1272. St. Louis, Prince Edward, England'. Methodist Sunday-school and college text, reprinted to the 1950s (bwb_P9-ECS-729, 1954). Its Spanish translation is sj-1953-hurlbut-historia-iglesia."),
    W("sj-1931-henderson-mediterranean", "en", label="Henderson, Mediterranean Civilisation (1931)", author="[Henderson; full name not in the metadata]", work="Mediterranean Civilisation",
      year_label="1931", year_sort="1931", genre="Popular history", census_frame="strand_j_sweep", enumerates="no",
      numbering_shorthand="total 8 ('It is customary to reckon eight Crusades — the last one being in 1272')", organized_by="narrative", scheme_family="stated_only",
      how_verified=TXT, url=IA("in.ernet.dli.2015.79564"), verification_level=F,
      notes="'It is customary to reckon eight Crusades — the last one being in 1272 — and they make up one more chapter in the story of the conflict of Europe and Asia'. The end date 1272 puts Edward inside the last."),
    W("sj-1935-columbia-encyclopedia-1", "us", label="The Columbia Encyclopedia in One Volume (New York: Columbia University Press, 1935)", author="Clarke F. Ansley (ed.)",
      work="The Columbia Encyclopedia", edition="1st", year_label="1935", year_sort="1935", place_publisher="New York: Columbia University Press", genre="Reference", census_frame="j_ref",
      enumerates="partial", numbering_shorthand="D 5 (1217)", highest_ordinal="5", organized_by="articles", scheme_family="", signature_match="", how_verified=ITEM,
      url=IA("columbiaencyclop0000clar"), verification_level=S,
      notes="Item snippets: 'III preached a new crusade, and in 1217 this Fifth Crusade was launched, Andrew of Hungary, Leopold of'; 'Andrew took part in the Fifth Crusade (1217)'. No hits for Sixth, Seventh or Eighth Crusade: after the Fifth the article names by leader (as CMH)."),
    W("sj-1950-columbia-encyclopedia-2", "us", label="The Columbia Encyclopedia, 2nd ed. (New York: Columbia University Press, 1950)", author="William Bridgwater, Elizabeth J. Sherwood (eds.)",
      work="The Columbia Encyclopedia", edition="2nd", year_label="1950", year_sort="1950", place_publisher="New York: Columbia University Press", genre="Reference", census_frame="j_ref",
      enumerates="yes", numbering_shorthand="D 5 (1217), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270)", highest_ordinal="8", organized_by="articles",
      scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("columbiaencyclop0000will"), verification_level=S,
      notes="Item snippets: 'Andrew took part (1217) in the Fifth Crusade'; 'The Sixth Crusade, 1228-29, undertaken by Emperor Frederick'; 'This event led to the Seventh Crusade, 1248-54, due solely to the enterprise of Louis'; 'caused Louis IX to undertake the Eighth Crusade, 1270'. Between 1935 and 1950 the Columbia went from numbering to the Fifth to the full modern eight."),
    W("sj-1938-eb14-printing", "en", label="Encyclopaedia Britannica, 14th ed., 1938 printing, vol. 6, Crusades", author="[Ernest Barker, revised]",
      work="Encyclopaedia Britannica, 14th ed. (1938 printing), CRUSADES", edition="14th (1938 printing)", year_label="1938", year_sort="1938", volume="6", headword="CRUSADES",
      place_publisher="London and Chicago: Encyclopaedia Britannica", genre="Reference", census_frame="j_ref", tradition="Britain/US", enumerates="yes",
      numbering_shorthand="D 5 (1218-21), F 6 (1228-29), L1 7, L2 8", highest_ordinal="8", organized_by="section headings", scheme_family="modern_eight", signature_match="modern",
      how_verified=ITEM, url=IA("encyclopaediabri0006vari"), verification_level=S,
      notes="Item snippets: 'THE FIFTH CRUSADE (1218-1221)'; 'THE SIXTH CRUSADE (1228-1229)'; 'THE CRUSADES OF ST. LOUIS The Seventh Crusade.—'; 'The Eighth Crusade.—Charles of Anjou'; 'So ended the eighth crusade—much as the sixth had done'. Same text as EB14 (sd2-1929-eb14-crusades); D2 listed EB 1938 as not reached."),
    W("sj-1950-eb14-printing", "en", label="Encyclopaedia Britannica, 1950 printing, vol. 6, Crusades", author="[Ernest Barker, revised]",
      work="Encyclopaedia Britannica (1950 printing), CRUSADES", edition="14th text (1950 printing)", year_label="1950", year_sort="1950", volume="6", headword="CRUSADES",
      place_publisher="Chicago and London: Encyclopaedia Britannica", genre="Reference", census_frame="j_ref", tradition="Britain/US", enumerates="yes",
      numbering_shorthand="D 5 (1218-21), F 6 (1228-29), L1 7, L2 8", highest_ordinal="8", organized_by="section headings", scheme_family="modern_eight", signature_match="modern",
      how_verified=ITEM, url=IA("encyclopaediabri0006unse_s9u1"), verification_level=S,
      notes="Item snippets identical to the 1938 printing: 'THE FIFTH CRUSADE (1218-1221)'; 'THE SIXTH CRUSADE (1228-1229)'; 'The Seventh Crusade.—'; 'The Eighth Crusade.—Charles of Anjou'. Barker's count stood unchanged in the Britannica to 1950 at least."),
    W("sj-1954-runciman-history-crusades-3", "en", label="Runciman, A History of the Crusades, vol. III (Cambridge, 1954)", author="Steven Runciman",
      work="A History of the Crusades, vol. III: The Kingdom of Acre and the Later Crusades", year_label="1954", year_sort="1954", volume="III",
      place_publisher="Cambridge: Cambridge University Press", genre="Scholarship", census_frame="j_scholar", enumerates="partial",
      numbering_shorthand="C 4, D 5 ('The Fifth Crusade'); F and L1 named ('The Emperor Frederick', 'Crusade of St Louis')", highest_ordinal="5", organized_by="chapter titles",
      scheme_family="", signature_match="", how_verified=ITEM, url=IA("historyofcrusade0003stev"), verification_level=S,
      notes="Item snippets: 'For the Fourth Crusade see below, pp. 107 ff.'; contents 'The Fifth Crusade 132 The Emperor Frederick 171'; map 'The Nile Delta at the time of the Fifth Crusade and the Crusade of St Louis'. No hits for Sixth, Seventh, Eighth or Ninth Crusade. Runciman numbers to the Fifth and names the rest, the British academic practice D2 found in Oman, Previté-Orton and the CMH."),
    W("sj-1962-pernoud-crusades", "en", label="Pernoud, The Crusades, trans. Enid McLeod (London: Secker & Warburg, 1962); French Les Croisades (Paris: Julliard, 1960)",
      author="Régine Pernoud; trans. Enid McLeod", work="The Crusades", year_label="1962 (French original 1960)", year_sort="1962", genre="History (translation)",
      census_frame="j_transl", tradition="France", enumerates="partial",
      numbering_shorthand="D 5 (1217), F 6; the eight called 'of tradition' and rejected", highest_ordinal="6", organized_by="chronology", scheme_family="", signature_match="",
      how_verified=ITEM, url=IA("crusades0000regi"), verification_level=S,
      notes="Item snippets: 'traditional to write and repeat that there were eight Crusades in 200 years. This reckoning cannot'; 'The eight Crusades of tradition were only rather more important [departures]'; chronology 'proclaims the Fifth Crusade, to begin in 1217 with Egypt as first objective'; 'Frederick II at last sets out for Holy Land (Sixth Crusade)'. Imprint and translator from catalog memory, to check; the French original was not read."),
    # ---------------------------------------------------------------- Spanish, Dutch
    W("sj-1920-espasa-41", "es", label="Enciclopedia universal ilustrada europeo-americana (Espasa), vol. 41 (Barcelona: Espasa, c. 1920), chronology", author="Espasa (publisher)",
      work="Enciclopedia universal ilustrada europeo-americana", volume="41", year_label="c. 1920", year_sort="1920", place_publisher="Barcelona: Hijos de J. Espasa", genre="Reference",
      census_frame="j_ref", enumerates="partial", numbering_shorthand="D 5 (1217-21, John of Brienne), L2 8 (1270)", highest_ordinal="8", organized_by="chronological table",
      scheme_family="", signature_match="", how_verified=FTS, url=IA("enciclopediauniversalvol41"), verification_level=S,
      notes="fts snippets (chronology): '1217-1221 Quinta Cruzada: Juan de Briena'; '1270 Octava Cruzada: san Luis IX'. The Cruzadas article itself was not located."),
    W("sj-1953-hurlbut-historia-iglesia", "es", label="Hurlbut, Historia de la Iglesia cristiana (Spanish translation, c. 1953)", author="Jesse Lyman Hurlbut (translated)",
      work="Historia de la Iglesia cristiana", year_label="c. 1953", year_sort="1953", genre="Church history", census_frame="j_transl", tradition="US", enumerates="partial",
      numbering_shorthand="F 5 (Frederick 'en la quinta cruzada'), L2 8 (1270-72)", highest_ordinal="8", organized_by="section headings", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("historia-de-la-iglesia-cristiana-jesse-lyman-hurlbut"), verification_level=S,
      notes="fts snippets: 'en la quinta cruzada se autoproclamó rey de Jerusalén' (Frederick II); 'La octava cruzada (1270-1272) estuvo también bajo la dirección'. The English original has seven with Tunis the seventh (sj-1918-hurlbut-story-christian-church); the translation's 'octava' disagrees with its own 'quinta'. Date and translator not confirmed."),
    W("sj-1949-kleine-wp-encyclopaedie", "nl", label="De kleine W.P. Encyclopaedie (Amsterdam: Elsevier, 1949)", author="G. B. J. Hiltermann (ed.)", work="De kleine W.P. Encyclopaedie",
      year_label="1949", year_sort="1949", place_publisher="Amsterdam: Elsevier", genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="F 5 (1228)",
      highest_ordinal="5", organized_by="map legend", scheme_family="", signature_match="", how_verified=FTS, url=IA("dekleinewpencycl0000gbjh"), verification_level=S,
      notes="fts snippet (map): '1228 FREDERIK II gedurende de Vijfde Kruistocht ... JERUZALEM tot KONING'. The Winkler Prins family; editor from catalog memory, to check."),
]

C4 = lambda wid, ph, loc="item search snippet": (wid, "main", "C", "ordinal", "4", ph, loc, {})
CL = [
    # German
    ("sj-1907-andrae-grundriss", "main", "D", "unnumbered", "", "1218 blieb gleichfalls erfolglos", "fts snippet", {}),
    ("sj-1907-andrae-grundriss", "main", "F", "ordinal", "5", "5. Der fünfte Kreuzzug 1228—1229", "fts snippet", {}),
    ("sj-1907-andrae-grundriss", "main", "L1", "ordinal", "6", "6. Der sechste Kreuzzug um 1250. Jerusalem ging ... Ludwig IX.", "fts snippet", {}),
    ("sj-1907-andrae-grundriss", "main", "L2", "ordinal", "7", "7. Der siebente Kreuzzug 1270", "fts snippet", {}),
    ("sj-1909-hampe-kaisergeschichte", "main", "C", "ordinal", "4", "Nachdem der vierte Kreuzzug sein ursprüngliches Ziel verfehlt hatte", "djvu text, offset 0.765", {}),
    ("sj-1909-hampe-kaisergeschichte", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug (1228 — 29) unterschied sich scharf von seinen Vorgängern durch die Führerrolle eines Gebannten", "djvu text, offset 0.794", {}),
    ("sj-1910-baedeker-palaestina", "main", "D", "ordinal", "5", "Auch der fünfte Kreuzzug, der des Königs Andreas von Ungarn", "fts snippet", {}),
    ("sj-1910-baedeker-palaestina", "alt", "F", "ordinal", "5", "Auf dem fünften Kreuzzug landete Kaiser Friedrich II. in Limassol", "fts snippet", {}),
    ("sj-1910-einhart-deutsche-geschichte", "main", "", "total", "7", "es genügt festzustellen, daß im ganzen sieben Kreuzzüge gezählt werden", "fts snippet", {}),
    ("sj-1913-meyers-reisebuecher-aegypten", "main", "F", "ordinal", "6", "Den sechsten Kreuzzug (1228/29) unternahm der vom Papst gebannte", "fts snippet", {}),
    ("sj-1913-meyers-reisebuecher-aegypten", "main", "L1", "ordinal", "7", "veranlaßte Ludwig IX. von Frankreich zum siebenten Kreuzzug (1248-54)", "fts snippet", {}),
    ("sj-1922-westermann-weltatlas", "main", "D", "ordinal", "5", "Der fünfte Kreuzzug (1217—21) brachte die Kreuzfahrer zwar wieder", "fts snippet", {}),
    ("sj-1923-greven-frankreich-fuenfter-kreuzzug", "main", "D", "ordinal", "5", "Unter dem fünften Kreuzzug — das muß man dazu bemerken — versteht er das Unternehmen, das von Innozenz III. eingeleitet und unter Honorius III. ausgeführt wurde", "Neues Archiv 46 (1926), Nachrichten no. 105", {}),
    ("sj-1926-steinacker-historia-peregrinorum", "main", "D", "ordinal", "5", "um bei der irreführenden, aber hergebrachten Art zu bleiben, mit der man die ununterbrochene Flut der Kreuzfahrer nach ihren größten Wellen gliedert und diese zählt, der fünfte Kreuzzug", "djvu text, offset 0.362", {}),
    ("sj-1927-rgg2", "main", "F", "ordinal", "5", "durch den fünften Kreuzzug, der unter dem Protest des Papstes 1228 von", "item search snippet", {}),
    C4("sj-1931-grosser-brockhaus-15-10", "Der vierte Kreuzzug (1202—04) erreichte das Heil. Land nicht"),
    ("sj-1931-grosser-brockhaus-15-10", "main", "D", "unnumbered", "", "Einigen Erfolg hatte der Kreuzzug (1217-19) des Königs Andreas von Ungarn, wobei 1219 Damiette erobert wurde", "item search snippet", {}),
    ("sj-1931-grosser-brockhaus-15-10", "main", "F", "ordinal", "5", "Den fünften Kreuzzug (1228/29) unternahm Kaiser Friedrich II.", "item search snippet", {}),
    ("sj-1931-grosser-brockhaus-15-10", "main", "L1", "ordinal", "6", "Der sechste Kreuzzug (1248-54), unternommen von Ludwig IX. dem Heiligen", "item search snippet", {}),
    ("sj-1931-grosser-brockhaus-15-10", "main", "L2", "ordinal", "7", "Als siebenter Kreuzzug (1270) wird der Zug Ludwigs IX. gegen Tunis bezeichnet", "item search snippet", {"label": "last"}),
    ("sj-1932-propylaeen-weltgeschichte-3", "main", "F", "ordinal", "5", "Der fünfte Kreuzzug (1228-1229) unterschied sich von den früheren", "item search snippet", {}),
    C4("sj-1939-meyers-lexikon-8-6", "Der sog. Vierte Kreuzzug (1202—04)", "djvu text, offset 0.953"),
    ("sj-1939-meyers-lexikon-8-6", "main", "D", "unnumbered", "", "1218 kam der (Fünfte) Kreuzzug (1217-19), von einem päpstlichen Legaten geleitet", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "main", "F", "ordinal", "5", "Friedrich II. erreichte auf dem Fünften (sechsten) Kreuzzug (1228-29)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "main", "L1", "ordinal", "6", "Sechster (siebenter) Kreuzzug (1248 bis 1254)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "main", "L2", "ordinal", "7", "Siebenter (achter) Kreuzzug (1270)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "alt", "C", "ordinal", "4", "Der sog. Vierte Kreuzzug (1202—04)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "alt", "D", "ordinal", "5", "1218 kam der (Fünfte) Kreuzzug (1217-19)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "alt", "F", "ordinal", "6", "auf dem Fünften (sechsten) Kreuzzug (1228-29)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "alt", "L1", "ordinal", "7", "Sechster (siebenter) Kreuzzug (1248 bis 1254)", "djvu text, offset 0.953", {}),
    ("sj-1939-meyers-lexikon-8-6", "alt", "L2", "ordinal", "8", "Siebenter (achter) Kreuzzug (1270)", "djvu text, offset 0.953", {}),
    ("sj-1939-knaur-weltgeschichte", "main", "", "total", "7", "Man zählt üblicherweise sieben Kreuzzüge; in Wirklichkeit sind damit nur die hervor[ragendsten]", "item search snippet", {}),
    ("sj-1955-sethe-epochen", "main", "L1", "ordinal", "6", "veranlaßte Ludwig zum Sechsten und zum Siebenten Kreuzzug", "fts snippet", {}),
    ("sj-1955-sethe-epochen", "main", "L2", "ordinal", "7", "Auf dem Siebenten starb Ludwig", "fts snippet", {}),
    ("sj-1960-mayer-bibliographie", "main", "L1", "ordinal", "6", "Vom sechsten Kreuzzug bis zum Jahre 1285 2198 Ludwig der Heilige", "item search snippet (section heading)", {}),
    ("sj-1962-loewenstein-deutsche-geschichte", "main", "F", "ordinal", "6", "Dieser Sechste Kreuzzug 1228—1229 ist einer der ungewöhnlichsten", "fts snippet", {}),
    ("sj-1963-matt-paepste", "main", "F", "ordinal", "5", "auf dem fünften Kreuzzug durch einen Vertrag mit seinem Freunde Sultan", "fts snippet", {}),
    ("sj-1963-matt-paepste", "main", "L1", "ordinal", "6", "1248 Der sechste Kreuzzug", "fts snippet (table)", {}),
    ("sj-1963-matt-paepste", "main", "L2", "ordinal", "7", "1270 Der siebente Kreuzzug. 1270, 25.8. Tod König Ludwigs IX.", "fts snippet (table)", {}),
    # French
    ("sj-1910-ducoudray-lecons-18", "main", "", "total", "8", "On ne la compte d'ailleurs pas dans les huit croisades", "djvu text, § 234", {}),
    ("sj-1910-ducoudray-lecons-18", "main", "D", "ordinal", "5", "La cinquième croisade fut, comme la quatrième, une expédition particulière conduite par un chevalier français, de Brienne", "djvu text, § 235", {}),
    ("sj-1910-ducoudray-lecons-18", "main", "F", "ordinal", "6", "La sixième, toute allemande, entreprise par l'empereur Frédéric II", "djvu text, § 235", {}),
    ("sj-1910-ducoudray-lecons-18", "main", "L1", "ordinal", "7", "236.— La septième croisade (1249-1254)", "djvu text, § 236", {}),
    ("sj-1910-ducoudray-lecons-18", "main", "L2", "ordinal", "8", "237.— Huitième croisade; mort de saint Louis devant Tunis", "djvu text, § 237", {"label": "last"}),
    ("sj-1920-albers-hedde-manuel", "main", "D", "ordinal", "5", "Cinquième croisade. Siège de Damiette", "item search snippet (contents)", {}),
    ("sj-1920-albers-hedde-manuel", "main", "L1", "ordinal", "6", "13. Sixième croisade. S. Louis", "item search snippet (contents)", {}),
    ("sj-1920-albers-hedde-manuel", "main", "L2", "ordinal", "7", "firent naître en Europe l'idée d'une septième croisade. En 1266 Clément IV envoya à saint Louis", "item search snippet", {}),
    ("sj-1920-albers-hedde-manuel", "alt", "F", "ordinal", "5", "1228 Cinquième croisade. 1231 Mort de sainte Élisabeth", "item search snippet (chronological table)", {}),
    ("sj-1920-albers-hedde-manuel", "alt", "L1", "ordinal", "6", "1248 Sixième croisade. 1249 Prise de Damiette", "item search snippet (chronological table, 1923 printing)", {}),
    ("sj-1924-malet-nouvelle-histoire-universelle", "main", "", "total", "8", "LES HUIT CROISADES. Il est d'usage de compter huit croisades", "item search snippet", {}),
    C4("sj-1924-malet-nouvelle-histoire-universelle", "QUATRIÈME CROISADE. La Croisade ne devait être à l'origine"),
    ("sj-1924-malet-nouvelle-histoire-universelle", "main", "D", "ordinal", "5", "La cinquième Croisade (1217-1221), dirigée contre l'Égypte", "item search snippet", {}),
    ("sj-1924-malet-nouvelle-histoire-universelle", "main", "F", "ordinal", "6", "La sixième Croisade (1228-1229), ou Croisade de l'Empereur Frédéric", "item search snippet", {}),
    ("sj-1924-malet-nouvelle-histoire-universelle", "main", "L2", "ordinal", "8", "La huitième Croisade, ou Croisade de Tunis (1270)", "fts snippet", {}),
    ("sj-1928-malet-histoire-de-france", "main", "", "total", "8", "Les Huit Croisades. — Il est d'usage de compter huit croisades", "item search snippet", {}),
    ("sj-1928-malet-histoire-de-france", "main", "D", "ordinal", "5", "La cinquième croisade (1217-1221), dirigée contre l'Égypte", "item search snippet", {}),
    ("sj-1928-malet-histoire-de-france", "main", "F", "ordinal", "6", "La sixième croisade (1228-1229), ou croisade de l'empereur Frédéric", "item search snippet", {}),
    ("sj-1928-malet-histoire-de-france", "main", "L1", "ordinal", "7", "La septième (1248-1254) et la huitième croisade (1270)", "fts snippet", {}),
    ("sj-1928-malet-histoire-de-france", "main", "L2", "ordinal", "8", "La septième (1248-1254) et la huitième croisade (1270)", "fts snippet", {}),
    ("sj-1934-boulenger-histoire-abregee-eglise", "main", "", "total", "8", "les historiens comptent généralement huit croisades", "item search snippet", {}),
    ("sj-1934-boulenger-histoire-abregee-eglise", "main", "D", "ordinal", "5", "La cinquième croisade (1217-1221), due à l'initiative d'Innocent", "item search snippet, § 144", {}),
    ("sj-1934-boulenger-histoire-abregee-eglise", "main", "F", "ordinal", "6", "La sixième croisade (1228-1229), entreprise sous le pontificat", "item search snippet", {}),
    ("sj-1934-boulenger-histoire-abregee-eglise", "main", "L1", "ordinal", "7", "Quelle fut l'issue de la septième croisade? Où mourut saint Louis?", "item search snippet (questions)", {}),
    ("sj-1934-boulenger-histoire-abregee-eglise", "main", "L2", "ordinal", "8", "Seize ans plus tard il repartit pour la huitième croisade. Il se dirigea vers Tunis", "fts snippet", {}),
    C4("sj-1939-grousset-epopee", "1199 Innocent entreprit la prédication d'une quatrième croisade"),
    ("sj-1939-grousset-epopee", "main", "D", "ordinal", "5", "XIV LA CINQUIÈME CROISADE UN ROI-CHEVALIER : JEAN DE BRIENNE", "item search snippet (chapter title)", {}),
    ("sj-1939-grousset-epopee", "main", "L2", "ordinal", "8", "L'annonce d'une huitième croisade dirigée par Louis IX rendit quelque espoir", "item search snippet", {}),
    ("sj-1947-histoire-generale-religions-4", "main", "", "total", "8", "On apprend aux écoliers qu'il y a huit croisades comme il y a dans l'Église sept sacrements", "item search snippet", {}),
    ("sj-1952-nouveau-petit-larousse", "main", "L1", "ordinal", "7", "1248 Septième croisade", "fts snippet (chronology)", {}),
    ("sj-1952-nouveau-petit-larousse", "main", "L2", "ordinal", "8", "1270 Huitième croisade. Mort de Saint Louis", "fts snippet (chronology)", {}),
    ("sj-1959-larousse-jeunesse", "main", "", "total", "8", "La tradition distingue huit croisades dans le flot", "fts snippet", {}),
    ("sj-1964-isaac-histoire-5e", "main", "", "total", "8", "En Orient, huit Croisades", "fts snippet", {}),
    # Lavisse-Rambaud (prior row): the custom statement
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "", "total", "8", "Nous avons l'habitude, en France, de compter huit croisades : c'est un chiffre arbitraire", "1912 printing (6th tirage), djvu text offset 0.323 (section III-IV, c. p. 320)", {"verification_level": "full_text"}),
    # Italian
    C4("sj-1931-cognasso-enciclopedia-italiana", "Quarta crociata. - Gli scarsi risultati della terza crociata", "section heading (treccani.it; scan p. 13-14)"),
    ("sj-1931-cognasso-enciclopedia-italiana", "main", "R0122", "ordinal", "5", "Quinta crociata. - Sebbene la quarta crociata avesse preso uno sviluppo inaspettato", "section heading (index: 12 14 f); the section covers 1215-1229", {"shared_with": "D;F"}),
    ("sj-1931-cognasso-enciclopedia-italiana", "main", "L1", "ordinal", "6", "Sesta crociata. - Allora Innocenzo IV, nel concilio di Lione del 1245, proclamò l'urgenza di una nuova crociata", "section heading (index: 12 15 e)", {}),
    ("sj-1931-cognasso-enciclopedia-italiana", "main", "L2", "ordinal", "7", "Settima crociata. - I Latini di Siria rimasero, dopo la partenza di Luigi IX", "section heading (index: 12 15 f); the section ends with Tunis 1270", {"label": "last"}),
    ("sj-1931-cognasso-enciclopedia-italiana", "main", "H6", "unnumbered", "", "Alle operazioni della III crociata si collega ancora l'invio nel 1195 di una flotta siciliana in Palestina, per opera di Enrico VI", "section Terza crociata", {}),
    ("sj-1928-scuola-di-guerra-programma", "main", "D", "ordinal", "5", "Quinta crociata: 1217-1221. — Giovanni di Brienne, re titolare", "fts snippet", {}),
    ("sj-1928-scuola-di-guerra-programma", "main", "F", "ordinal", "6", "Sesta crociata: 1228-1229. — Federico II ottiene dal Sultano", "fts snippet", {}),
    ("sj-1928-scuola-di-guerra-programma", "main", "L1", "ordinal", "7", "Settima crociata: 1248-1254. — Un voto fatto da Luigi IX", "fts snippet", {}),
    ("sj-1928-scuola-di-guerra-programma", "main", "L2", "ordinal", "8", "Ottava crociata: 1268-1270. — San Luigi IX re di Francia intraprende", "fts snippet", {}),
    ("sj-1933-enciclopedia-militare", "main", "B", "ordinal", "6", "Battaglia di Gaza (1239 d. C.). Appartiene alla sesta Crociata", "fts snippet", {}),
    ("sj-1933-enciclopedia-militare", "main", "L1", "ordinal", "7", "Organizzò la settima Crociata (V.) nel 1248", "fts snippet", {}),
    ("sj-1933-enciclopedia-militare", "main", "L2", "ordinal", "8", "Organizzò la settima Crociata (V.) nel 1248, e l'ottava nel 1268", "fts snippet", {}),
    C4("sj-1944-enciclopedia-ecclesiastica-2", "La quarta crociata, intrapresa per iniziativa di Innocenzo III", "djvu text, offset 0.652"),
    ("sj-1944-enciclopedia-ecclesiastica-2", "main", "D", "ordinal", "5", "La quinta crociata (1217-1221), bandita ancora da Innocenzo III nel 1215", "djvu text, offset 0.652", {}),
    ("sj-1944-enciclopedia-ecclesiastica-2", "main", "F", "ordinal", "6", "La sesta crociata (1228-1229)", "djvu text, offset 0.652", {}),
    ("sj-1944-enciclopedia-ecclesiastica-2", "main", "L1", "ordinal", "7", "La settima crociata (1248-1251) venne indetta da Innocenzo IV", "djvu text, offset 0.653", {}),
    ("sj-1944-enciclopedia-ecclesiastica-2", "main", "L2", "ordinal", "8", "L'ottava crociata (1270-1272) fu ancora ... capitanata da S. Luigi IX", "djvu text, offset 0.653", {"label": "last"}),
    ("sj-1948-enciclopedia-cattolica-7", "main", "L1", "ordinal", "6", "Prese parte alla sesta Crociata (1248-50), condividendo con s. Luigi IX", "fts snippet", {}),
    ("sj-1915-randi-adriatico", "main", "", "total", "7", "Delle sette crociate principali ch'ebbero luogo nel corso di due", "fts snippet", {}),
    ("sj-1915-randi-adriatico", "main", "F", "ordinal", "5", "Nella quinta crociata Federico II, la cui attenzione ed attività", "fts snippet", {}),
    ("sj-1921-machiavelli-ed", "main", "", "total", "7", "Gli storici annoverano sette crociate, seguite nello spazio di tempo dal 1095 al", "fts snippet", {}),
    ("sj-1921-machiavelli-ed", "main", "F", "ordinal", "6", "andò in Terra Santa (sesta crociata), conquistò Gerusalemme", "fts snippet", {}),
    # English
    ("sj-1910-cushman-beginners-philosophy", "main", "", "total", "8", "series of surges, traditionally spoken of as the eight Crusades", "fts snippet", {}),
    ("sj-1912-book-of-knowledge", "main", "", "total", "9", "Nine Crusades are counted in all", "item search snippet", {}),
    ("sj-1912-gordy-american-beginnings", "main", "", "total", "8", "There were eight Crusades in all, as they are commonly numbered", "fts snippet", {}),
    ("sj-1912-mason-missionary-history", "main", "", "total", "7", "There are usually reckoned in history seven crusades", "fts snippet", {}),
    ("sj-1913-funk-wagnalls-standard", "main", "L1", "ordinal", "7", "seventh c. (1248)", "fts snippet", {}),
    ("sj-1915-lagarde-latin-church", "main", "", "total", "8", "Ordinarily eight crusades are counted — a conventional number", "djvu text, offset 0.801", {}),
    ("sj-1915-lagarde-latin-church", "main", "D", "ordinal", "5", "a new expedition to the Holy Land would set out on 1st June 1217. It set out, indeed. It was the fifth crusade", "djvu text, offset 0.80", {}),
    ("sj-1915-lagarde-latin-church", "main", "F", "ordinal", "6", "he would support a sixth crusade, the crusade of Frederick II", "djvu text, offset 0.81", {}),
    ("sj-1918-hurlbut-story-christian-church", "main", "", "total", "7", "1. The Seven Crusades. (1) First Crusade, 1095-1099", "item search snippet", {}),
    C4("sj-1918-hurlbut-story-christian-church", "(4) Fourth Crusade, 1201-1204 (Constantinople)"),
    ("sj-1918-hurlbut-story-christian-church", "main", "F", "ordinal", "5", "(5) Fifth Crusade, 1228, 1229. Frederick II.", "item search snippet", {}),
    ("sj-1918-hurlbut-story-christian-church", "main", "L1", "ordinal", "6", "(6) Sixth Crusade, 1248-1254. Louis IX.", "item search snippet", {}),
    ("sj-1918-hurlbut-story-christian-charch".replace("charch", "church"), "main", "L2", "ordinal", "7", "(7) Seventh Crusade, 1270-1272. St. Louis, Prince Edward, England", "item search snippet", {"label": "last"}),
    ("sj-1931-henderson-mediterranean", "main", "", "total", "8", "It is customary to reckon eight Crusades — the last one being in 1272", "djvu text, offset 0.756", {}),
    ("sj-1935-columbia-encyclopedia-1", "main", "D", "ordinal", "5", "in 1217 this Fifth Crusade was launched, Andrew of Hungary, Leopold of", "item search snippet", {}),
    ("sj-1950-columbia-encyclopedia-2", "main", "D", "ordinal", "5", "Andrew took part (1217) in the Fifth Crusade", "item search snippet", {}),
    ("sj-1950-columbia-encyclopedia-2", "main", "F", "ordinal", "6", "The Sixth Crusade, 1228-29, undertaken by Emperor Frederick", "item search snippet", {}),
    ("sj-1950-columbia-encyclopedia-2", "main", "L1", "ordinal", "7", "This event led to the Seventh Crusade, 1248-54, due solely to the enterprise of Louis", "item search snippet", {}),
    ("sj-1950-columbia-encyclopedia-2", "main", "L2", "ordinal", "8", "caused Louis IX to undertake the Eighth Crusade, 1270", "item search snippet", {}),
    ("sj-1938-eb14-printing", "main", "D", "ordinal", "5", "THE FIFTH CRUSADE (1218-1221)", "item search snippet (heading)", {}),
    ("sj-1938-eb14-printing", "main", "F", "ordinal", "6", "THE SIXTH CRUSADE (1228-1229)", "item search snippet (heading)", {}),
    ("sj-1938-eb14-printing", "main", "L1", "ordinal", "7", "THE CRUSADES OF ST. LOUIS The Seventh Crusade.—", "item search snippet (heading)", {}),
    ("sj-1938-eb14-printing", "main", "L2", "ordinal", "8", "The Eighth Crusade.—Charles of Anjou had succeeded", "item search snippet (heading)", {}),
    ("sj-1950-eb14-printing", "main", "D", "ordinal", "5", "THE FIFTH CRUSADE (1218-1221)", "item search snippet (heading)", {}),
    ("sj-1950-eb14-printing", "main", "F", "ordinal", "6", "THE SIXTH CRUSADE (1228-1229)", "item search snippet (heading)", {}),
    ("sj-1950-eb14-printing", "main", "L1", "ordinal", "7", "THE CRUSADES OF ST. LOUIS The Seventh Crusade.—", "item search snippet (heading)", {}),
    ("sj-1950-eb14-printing", "main", "L2", "ordinal", "8", "The Eighth Crusade.—Charles of Anjou had succeeded", "item search snippet (heading)", {}),
    C4("sj-1954-runciman-history-crusades-3", "For the Fourth Crusade see below, pp. 107 ff."),
    ("sj-1954-runciman-history-crusades-3", "main", "D", "ordinal", "5", "The Fifth Crusade 132 The Emperor Frederick 171", "item search snippet (contents)", {}),
    ("sj-1954-runciman-history-crusades-3", "main", "F", "unnumbered", "", "The Emperor Frederick", "item search snippet (contents)", {}),
    ("sj-1954-runciman-history-crusades-3", "main", "L1", "unnumbered", "", "at the time of the Fifth Crusade and the Crusade of St Louis", "item search snippet (map caption)", {}),
    ("sj-1962-pernoud-crusades", "main", "D", "ordinal", "5", "proclaims the Fifth Crusade, to begin in 1217 with Egypt as first objective", "item search snippet (chronology)", {}),
    ("sj-1962-pernoud-crusades", "main", "F", "ordinal", "6", "Frederick II at last sets out for Holy Land (Sixth Crusade)", "item search snippet (chronology)", {}),
    # Spanish, Dutch
    ("sj-1920-espasa-41", "main", "D", "ordinal", "5", "1217-1221 Quinta Cruzada: Juan de Briena", "fts snippet (chronology)", {}),
    ("sj-1920-espasa-41", "main", "L2", "ordinal", "8", "1270 Octava Cruzada: san Luis IX", "fts snippet (chronology)", {}),
    ("sj-1953-hurlbut-historia-iglesia", "main", "F", "ordinal", "5", "en la quinta cruzada se autoproclamó rey de Jerusalén", "fts snippet", {}),
    ("sj-1953-hurlbut-historia-iglesia", "main", "L2", "ordinal", "8", "La octava cruzada (1270-1272) estuvo también bajo la dirección", "fts snippet", {}),
    ("sj-1949-kleine-wp-encyclopaedie", "main", "F", "ordinal", "5", "1228 FREDERIK II gedurende de Vijfde Kruistocht", "fts snippet (map)", {}),
]

# (entry_id, kind, target, expeditions, phrase, verification, note)
REASONS = [
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "disclaimer", "total", "",
     "Nous avons l'habitude, en France, de compter huit croisades : c'est un chiffre arbitraire; il ne tient pas compte des croisades de 1101, 1172, 1179, 1197, 1239, 1240. Les numéros d'ordre ... ne sont donc que des chiffres de convention; nous continuerons cependant à les employer parce qu'ils sont consacrés par l'usage",
     "full_text", "Seignobos's chapter (Histoire générale t. 2, ch. VI). Read in the 1912 printing; the 1893 text is the same chapter. Names the excluded expeditions and keeps the numbers as usage."),
    ("sj-1924-malet-nouvelle-histoire-universelle", "statement_of_custom", "total", "", "Il est d'usage de compter huit croisades", "snippet", "Hachette school text (Malet)."),
    ("sj-1928-malet-histoire-de-france", "statement_of_custom", "total", "", "Il est d'usage de compter huit croisades", "snippet", "Same formula as Malet 1924."),
    ("sj-1934-boulenger-histoire-abregee-eglise", "statement_of_custom", "total", "", "les historiens comptent généralement huit croisades", "snippet", "Catholic school church history."),
    ("sj-1947-histoire-generale-religions-4", "disclaimer", "total", "", "On apprend aux écoliers qu'il y a huit croisades comme il y a dans l'Église sept sacrements", "snippet", "Treats the eight as a classroom convention."),
    ("sj-1959-larousse-jeunesse", "statement_of_custom", "total", "", "La tradition distingue huit croisades dans le flot", "snippet", ""),
    ("sj-1905-reclus-homme-terre", "rejection", "total", "", "il y eut bien plus de six ou huit croisades. Un besoin de classement", "snippet", "Names both counts (six and eight) and rejects counting."),
    ("sj-1939-meyers-lexikon-8-6", "alternative_reckoning", "count", "D;F;L1;L2",
     "1218 kam der (Fünfte) Kreuzzug ... auf dem Fünften (sechsten) Kreuzzug ... Sechster (siebenter) Kreuzzug ... Siebenter (achter) Kreuzzug", "full_text",
     "Main count Frederick-fifth seven; the modern eight in parentheses."),
    ("sj-1939-knaur-weltgeschichte", "statement_of_custom", "total", "", "Man zählt üblicherweise sieben Kreuzzüge; in Wirklichkeit sind damit nur die hervor[ragendsten]", "snippet",
     "Custom stated and qualified (only the outstanding ones)."),
    ("sj-1910-einhart-deutsche-geschichte", "statement_of_custom", "total", "", "daß im ganzen sieben Kreuzzüge gezählt werden", "snippet", ""),
    ("sj-1931-grosser-brockhaus-15-10", "statement_of_custom", "L2", "L2", "Als siebenter Kreuzzug (1270) wird der Zug Ludwigs IX. gegen Tunis bezeichnet", "snippet", "The seventh given as a name in use."),
    ("sj-1926-steinacker-historia-peregrinorum", "disclaimer", "D", "D",
     "um bei der irreführenden, aber hergebrachten Art zu bleiben, mit der man die ununterbrochene Flut der Kreuzfahrer nach ihren größten Wellen gliedert und diese zählt", "full_text",
     "Counting called misleading but traditional."),
    ("sj-1923-greven-frankreich-fuenfter-kreuzzug", "explanation", "D", "D",
     "Unter dem fünften Kreuzzug — das muß man dazu bemerken — versteht er das Unternehmen, das von Innozenz III. eingeleitet und unter Honorius III. ausgeführt wurde", "full_text",
     "The reviewer (Neues Archiv 46, 1926) glosses Greven's fifth because German readers expected Frederick's."),
    ("sj-1915-lagarde-latin-church", "disclaimer", "total", "", "Ordinarily eight crusades are counted — a conventional number which is arrived at only by leaving in the shade certain expeditions of secondary importance", "full_text", ""),
    ("sj-1912-gordy-american-beginnings", "statement_of_custom", "total", "", "There were eight Crusades in all, as they are commonly numbered", "snippet", ""),
    ("sj-1910-cushman-beginners-philosophy", "statement_of_custom", "total", "", "traditionally spoken of as the eight Crusades", "snippet", ""),
    ("sj-1912-mason-missionary-history", "statement_of_custom", "total", "", "There are usually reckoned in history seven crusades", "snippet", ""),
    ("sj-1912-book-of-knowledge", "statement_of_custom", "total", "", "Nine Crusades are counted in all", "snippet", ""),
    ("sj-1913-funk-wagnalls-standard", "alternative_reckoning", "total", "", "Some authorities reckon nine crusades", "snippet", ""),
    ("sj-1931-henderson-mediterranean", "statement_of_custom", "total", "", "It is customary to reckon eight Crusades — the last one being in 1272", "full_text", ""),
    ("sj-1962-pernoud-crusades", "rejection", "total", "", "traditional to write and repeat that there were eight Crusades in 200 years. This reckoning cannot", "snippet", "English translation of Les Croisades (1960)."),
    ("sj-1920-albers-hedde-manuel", "alternative_reckoning", "count", "D;F", "Cinquième croisade. Siège de Damiette ... 1228 Cinquième croisade", "snippet", "Contents and chronology give different fifths."),
    ("sj-1931-cognasso-enciclopedia-italiana", "inclusion_note", "R0122", "D;F", "Quinta crociata. - Sebbene la quarta crociata avesse preso uno sviluppo inaspettato", "full_text",
     "The fifth section runs from 1215 to Frederick II's treaty of Jaffa (1229); no sixth for Frederick."),
]

STEMMA = [
    ("sj-1938-eb14-printing", "sd2-1929-eb14-crusades", "", "", "documented", "Later printing of the 14th edition; same headings and sentences."),
    ("sj-1950-eb14-printing", "sd2-1929-eb14-crusades", "", "", "documented", "Later printing of the 14th-edition text; same headings and sentences."),
    ("sj-1928-malet-histoire-de-france", "sj-1924-malet-nouvelle-histoire-universelle", "", "", "inferred", "Same author and the same sentences ('Il est d'usage de compter huit croisades'; the cinquième and sixième sentences)."),
    ("sj-1953-hurlbut-historia-iglesia", "sj-1918-hurlbut-story-christian-church", "", "", "documented", "Spanish translation."),
    ("sj-1962-pernoud-crusades", "", "", "Régine Pernoud, Les Croisades (Paris: Julliard, 1960)", "documented", "English translation."),
    ("sj-1920-albers-hedde-manuel", "", "", "Petrus Albers, Handboek der algemeene kerkgeschiedenis (Dutch)", "documented", "French adaptation."),
]

REFERENTS = [("R0122", "author_defined", "fifth crusade = D + F (Cognasso, Enciclopedia Italiana 1931)", "1215", "1229", "", "", "sj-1931-cognasso-enciclopedia-italiana", "")]
RLINKS = [("R0122", "comprises", "D", ""), ("R0122", "comprises", "F", "")]

FRAME = [
    ("JR01", "j_ref", "General and church encyclopedias", "Brockhaus 15th ed., Meyers 8th ed., Enciclopedia Italiana, Larousse, Britannica 14th ed., Columbia, Espasa, Enciclopedia ecclesiastica/cattolica, RGG",
     "1905-1965", "German;Italian;French;English;Spanish", "reference", "archive.org (lending copies by item search; open copies by text); treccani.it",
     "sj-1931-grosser-brockhaus-15-10;sj-1939-meyers-lexikon-8-6;sj-1927-rgg2;sj-1931-cognasso-enciclopedia-italiana;sj-1933-enciclopedia-militare;sj-1944-enciclopedia-ecclesiastica-2;sj-1948-enciclopedia-cattolica-7;sj-1952-nouveau-petit-larousse;sj-1959-larousse-jeunesse;sj-1947-histoire-generale-religions-4;sj-1938-eb14-printing;sj-1950-eb14-printing;sj-1935-columbia-encyclopedia-1;sj-1950-columbia-encyclopedia-2;sj-1913-funk-wagnalls-standard;sj-1912-book-of-knowledge;sj-1920-espasa-41;sj-1949-kleine-wp-encyclopaedie",
     "partial", "Session 1: found by ordinal sweep and by targeted item search. Not reached: Larousse du XXe siècle vol. 2 (Croisades), Der Große Herder, Brockhaus 16th ed. (1952-57) K volume, Enciclopedia cattolica vol. 4 Crociate (no hits), Chambers's 1923-27 and 1950, Catholic Encyclopedia 1908 (prior row), Quillet",
     "1", "full"),
    ("JS01", "j_school", "School texts and programmes", "Andrä, Ducoudray, Malet, Malet-Isaac/Isaac, Boulenger, Gordy, Scuola di guerra programme", "1905-1965", "German;French;Italian;English", "school",
     "archive.org", "sj-1907-andrae-grundriss;sj-1910-ducoudray-lecons-18;sj-1924-malet-nouvelle-histoire-universelle;sj-1928-malet-histoire-de-france;sj-1964-isaac-histoire-5e;sj-1912-gordy-american-beginnings;sj-1928-scuola-di-guerra-programma",
     "partial", "Found by sweep; not a census. Official French, German and Italian programmes of 1920-60 not read; the Italian Libro unico di Stato not found", "1", "sample"),
    ("JK01", "j_scholar", "Scholarly syntheses", "Hampe, Propyläen, Greven, MIÖG 1926, Mayer 1960, Bréhier, Grousset, Runciman, Pernoud, Lagarde, Seignobos (prior row)", "1905-1965",
     "German;French;English", "high_narrative", "archive.org", "sj-1909-hampe-kaisergeschichte;sj-1932-propylaeen-weltgeschichte-3;sj-1923-greven-frankreich-fuenfter-kreuzzug;sj-1926-steinacker-historia-peregrinorum;sj-1960-mayer-bibliographie;sj-1939-grousset-epopee;sj-1954-runciman-history-crusades-3;sg-1893-lavisse-rambaud-histoire-generale-t2",
     "partial", "Bréhier 1921 (4th ed.) read: no ordinals beyond cited titles (not added as a row; see findings). Not reached: Grousset Histoire des croisades 1934-36 (only a 1991 reprint on archive.org), Cartellieri, Waas, Erdmann, Setton vol. 1 (1955)", "1", "full"),
    ("JC01", "j_church", "Church histories", "Albers-Hedde, Boulenger, Hurlbut, Mason, Lagarde", "1905-1965", "French;English", "church_manual", "archive.org",
     "sj-1920-albers-hedde-manuel;sj-1934-boulenger-histoire-abregee-eglise;sj-1918-hurlbut-story-christian-church;sj-1912-mason-missionary-history;sj-1915-lagarde-latin-church",
     "partial", "Found by sweep", "2", "sample"),
    ("JT01", "j_transl", "Translations", "Pernoud (English), Hurlbut (Spanish)", "1950-1965", "English;Spanish", "high_narrative", "archive.org",
     "sj-1962-pernoud-crusades;sj-1953-hurlbut-historia-iglesia", "partial", "Translations met in the sweep; Wells in German (1926) and Hitti in French (1950) seen but not coded", "2", "sample"),
]

WA = [  # work_id, frame_id, register, audience, confession, publisher, series, notes
    ("sj-1907-andrae-grundriss", "JS01", "school", "school", "none_stated", "", "", "Snippet"),
    ("sj-1910-ducoudray-lecons-18", "JS01", "school", "school", "none_stated", "Hachette", "", ""),
    ("sj-1924-malet-nouvelle-histoire-universelle", "JS01", "school", "school", "none_stated", "Hachette", "Malet", "Snippet"),
    ("sj-1928-malet-histoire-de-france", "JS01", "school", "school", "none_stated", "Hachette", "Malet", "Snippet"),
    ("sj-1964-isaac-histoire-5e", "JS01", "school", "school", "none_stated", "Hachette", "Collection Jules Isaac", "Snippet"),
    ("sj-1912-gordy-american-beginnings", "JS01", "school", "school", "none_stated", "Scribner", "", "Snippet"),
    ("sj-1928-scuola-di-guerra-programma", "JS01", "programme", "military", "none_stated", "Scuola di guerra", "", "Snippet"),
    ("sj-1931-grosser-brockhaus-15-10", "JR01", "reference", "general", "none_stated", "Brockhaus", "Der Große Brockhaus", "Snippet"),
    ("sj-1939-meyers-lexikon-8-6", "JR01", "reference", "general", "none_stated", "Bibliographisches Institut", "Meyers Lexikon", ""),
    ("sj-1927-rgg2", "JR01", "reference", "clergy", "protestant", "Mohr", "RGG", "Snippet"),
    ("sj-1931-cognasso-enciclopedia-italiana", "JR01", "reference", "general", "none_stated", "Istituto Giovanni Treccani", "Enciclopedia Italiana", ""),
    ("sj-1933-enciclopedia-militare", "JR01", "reference", "military", "none_stated", "", "", "Snippet"),
    ("sj-1944-enciclopedia-ecclesiastica-2", "JR01", "reference", "clergy", "catholic", "", "", ""),
    ("sj-1948-enciclopedia-cattolica-7", "JR01", "reference", "clergy", "catholic", "", "", "Snippet"),
    ("sj-1952-nouveau-petit-larousse", "JR01", "reference", "general", "none_stated", "Larousse", "Petit Larousse", "Snippet"),
    ("sj-1959-larousse-jeunesse", "JR01", "reference", "school", "none_stated", "Larousse", "", "Snippet"),
    ("sj-1947-histoire-generale-religions-4", "JR01", "reference", "general", "none_stated", "Quillet", "", "Snippet"),
    ("sj-1938-eb14-printing", "JR01", "reference", "general", "none_stated", "Encyclopaedia Britannica", "Britannica", "Snippet"),
    ("sj-1950-eb14-printing", "JR01", "reference", "general", "none_stated", "Encyclopaedia Britannica", "Britannica", "Snippet"),
    ("sj-1935-columbia-encyclopedia-1", "JR01", "reference", "general", "none_stated", "Columbia University Press", "Columbia Encyclopedia", "Snippet"),
    ("sj-1950-columbia-encyclopedia-2", "JR01", "reference", "general", "none_stated", "Columbia University Press", "Columbia Encyclopedia", "Snippet"),
    ("sj-1913-funk-wagnalls-standard", "JR01", "reference", "general", "none_stated", "Funk & Wagnalls", "", "Snippet"),
    ("sj-1912-book-of-knowledge", "JR01", "popular", "children", "none_stated", "Grolier", "Book of Knowledge", "Snippet"),
    ("sj-1920-espasa-41", "JR01", "reference", "general", "none_stated", "Espasa", "Enciclopedia universal ilustrada", "Snippet"),
    ("sj-1949-kleine-wp-encyclopaedie", "JR01", "reference", "general", "none_stated", "Elsevier", "Winkler Prins", "Snippet"),
    ("sj-1909-hampe-kaisergeschichte", "JK01", "high_narrative", "general", "none_stated", "Quelle & Meyer", "", ""),
    ("sj-1932-propylaeen-weltgeschichte-3", "JK01", "high_narrative", "general", "none_stated", "Propyläen", "Propyläen-Weltgeschichte", "Snippet"),
    ("sj-1923-greven-frankreich-fuenfter-kreuzzug", "JK01", "erudite", "scholars", "catholic", "Görres-Gesellschaft", "Historisches Jahrbuch", "Catholic learned society's journal"),
    ("sj-1926-steinacker-historia-peregrinorum", "JK01", "erudite", "scholars", "none_stated", "Wagner", "MIÖG", ""),
    ("sj-1960-mayer-bibliographie", "JK01", "erudite", "scholars", "none_stated", "Hahn", "", "Snippet"),
    ("sj-1939-grousset-epopee", "JK01", "high_narrative", "general", "none_stated", "Plon", "", "Snippet"),
    ("sj-1954-runciman-history-crusades-3", "JK01", "high_narrative", "general", "none_stated", "Cambridge University Press", "", "Snippet"),
    ("sj-1920-albers-hedde-manuel", "JC01", "church_manual", "clergy", "catholic", "", "", "Snippet"),
    ("sj-1934-boulenger-histoire-abregee-eglise", "JC01", "church_manual", "school", "catholic", "Vitte", "", "Snippet"),
    ("sj-1918-hurlbut-story-christian-church", "JC01", "church_manual", "general", "protestant", "Winston", "", "Snippet"),
    ("sj-1912-mason-missionary-history", "JC01", "church_manual", "clergy", "protestant", "Doran", "", "Snippet"),
    ("sj-1915-lagarde-latin-church", "JC01", "church_manual", "clergy", "catholic", "Scribner", "International Theological Library", "Author a (modernist) French priest"),
    ("sj-1962-pernoud-crusades", "JT01", "high_narrative", "general", "none_stated", "", "", "Translation; snippet"),
    ("sj-1953-hurlbut-historia-iglesia", "JT01", "church_manual", "general", "protestant", "", "", "Translation; snippet"),
]

FC = "archive.org full-text search (fts), browser console (signed in)"
FI = "archive.org full-text search restricted to one item (filter_map identifier), browser console (signed in)"
LOG = [(FC, q, w, n, ex, added) for q, w, n, ex, added in [
    ('"fünfte Kreuzzug"', "year 1905-1930", "25", "25", "sj-1907-andrae-grundriss; sj-1922-westermann-weltatlas; sj-1910-baedeker-palaestina"),
    ('"fünfte Kreuzzug"', "year 1931-1965", "16", "16", "sj-1932-propylaeen-weltgeschichte-3"),
    ('"fünften Kreuzzug"', "year 1905-1930", "33", "33", "sj-1909-hampe-kaisergeschichte; sj-1927-rgg2; sj-1923-greven-frankreich-fuenfter-kreuzzug; sj-1926-steinacker-historia-peregrinorum"),
    ('"fünften Kreuzzug"', "year 1931-1965", "17", "17", "sj-1931-grosser-brockhaus-15-10; sj-1963-matt-paepste"),
    ('"sechste Kreuzzug" / "sechsten Kreuzzug"', "year 1905-1965", "30", "30", "sj-1913-meyers-reisebuecher-aegypten; sj-1960-mayer-bibliographie; sj-1962-loewenstein-deutsche-geschichte; sj-1939-meyers-lexikon-8-6"),
    ('"siebente Kreuzzug" / "siebenten Kreuzzug" / "siebte Kreuzzug"', "year 1905-1965", "18", "18", "sj-1955-sethe-epochen"),
    ('"achte Kreuzzug" / "achten Kreuzzug"', "year 1905-1965", "8", "8", "none (later books; non-crusade uses)"),
    ('"sieben Kreuzzüge"', "year 1905-1965", "13", "13", "sj-1910-einhart-deutsche-geschichte; sj-1939-knaur-weltgeschichte"),
    ('"acht Kreuzzüge"', "year 1905-1965", "4", "4", "none (Saint-Simon translation; garbled)"),
    ('"cinquième croisade"', "year 1905-1930", "123", "100", "sj-1920-albers-hedde-manuel; sj-1924-malet-nouvelle-histoire-universelle"),
    ('"cinquième croisade"', "year 1931-1965", "131", "100", "sj-1934-boulenger-histoire-abregee-eglise"),
    ('"sixième croisade"', "year 1905-1965", "137", "137", "sj-1928-malet-histoire-de-france"),
    ('"septième croisade"', "year 1905-1930", "121", "100", ""),
    ('"septième croisade"', "year 1931-1965", "164", "100", ""),
    ('"huitième croisade"', "year 1905-1965", "139", "139", "sj-1952-nouveau-petit-larousse; sj-1939-grousset-epopee"),
    ('"huit croisades"', "year 1905-1965", "55", "55", "sj-1910-ducoudray-lecons-18; sj-1947-histoire-generale-religions-4; sj-1959-larousse-jeunesse; sj-1964-isaac-histoire-5e; sj-1905-reclus-homme-terre; sg-1893-lavisse-rambaud-histoire-generale-t2 (1912 printing)"),
    ('"sept croisades"', "year 1905-1965", "13", "13", "none coded (index of Dictionnaire pratique, Jehovah's Witnesses translation)"),
    ('"quinta crociata"', "year 1905-1965", "54", "54", "sj-1931-cognasso-enciclopedia-italiana; sj-1915-randi-adriatico; sj-1944-enciclopedia-ecclesiastica-2"),
    ('"sesta crociata"', "year 1905-1965", "36", "36", "sj-1933-enciclopedia-militare; sj-1948-enciclopedia-cattolica-7; sj-1921-machiavelli-ed"),
    ('"settima crociata" / "ottava crociata"', "year 1905-1965", "32", "32", "sj-1928-scuola-di-guerra-programma"),
    ('"otto crociate" / "sette crociate"', "year 1905-1965", "9", "9", "sj-1915-randi-adriatico; sj-1921-machiavelli-ed"),
    ('"eighth crusade"', "year 1905-1965", "1068", "200", "first 100 per window read"),
    ('"seventh crusade"', "year 1905-1965", "2492", "200", "first 100 per window read"),
    ('"eight crusades" / "seven crusades" / "nine crusades"', "year 1905-1965", "1424", "600", "statements of custom: sj-1910-cushman-beginners-philosophy; sj-1912-gordy-american-beginnings; sj-1912-mason-missionary-history; sj-1912-book-of-knowledge; sj-1913-funk-wagnalls-standard; sj-1915-lagarde-latin-church; sj-1918-hurlbut-story-christian-church; sj-1931-henderson-mediterranean; sj-1962-pernoud-crusades"),
    ('"quinta cruzada" / "octava cruzada"', "year 1905-1965", "83", "83", "sj-1920-espasa-41; sj-1953-hurlbut-historia-iglesia"),
    ('"vijfde kruistocht" / "achtste kruistocht"', "year 1905-1965", "4", "4", "sj-1949-kleine-wp-encyclopaedie"),
    ('"so-called fifth crusade" / "sogenannten fünften Kreuzzug" / "Kreuzzug von Damiette"', "year 1900-1965", "86", "86", "context only"),
    ('"on compte huit croisades" / "zählt man sieben Kreuzzüge" / "si contano otto crociate" and variants', "year 1900-1965", "1", "1", "none new"),
]] + [
    (FI, "ordinals and totals in: Runciman III, Großer Brockhaus 1931 vol. 10, Neuer Brockhaus 1938, Kleiner Brockhaus 1950, EB 1938 and 1950 vol. 6, Enciclopedia cattolica vol. 4, Columbia 1935 and 1950, Pernoud 1962, Grousset 1939, Setton vol. 2, Malet 1924 and 1928, Hurlbut 1918, Book of Knowledge 1912, Mayer 1960, Knaur 1939, Hughes 1937, Boulenger 1934, Histoire générale des religions 1947, Enciclopedia Italiana vols. 10-12",
     "items named", "", "", "see the rows' notes; no hits in Neuer Brockhaus, Kleiner Brockhaus, Enciclopedia cattolica vol. 4"),
    ("treccani.it (built-in browser)", "Crociate (Enciclopedia Italiana, 1931)", "", "1", "1", "sj-1931-cognasso-enciclopedia-italiana"),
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
    if w["work_id"] == "sg-1893-lavisse-rambaud-histoire-generale-t2":
        add_note(w, "notes", "The crusades chapter (ch. VI) is by Charles Seignobos (table of contents). Read again in the 1912 printing (6th tirage; in.ernet.dli.2015.358332): 'Nous avons l'habitude, en France, de compter huit croisades : c'est un chiffre arbitraire ... Les numéros d'ordre donnés aux croisades ne sont donc que des chiffres de convention; nous continuerons cependant à les employer parce qu'ils sont consacrés par l'usage.' Added as a total claim and a reason row.")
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
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 4001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal, extra.get("referent_text", ""))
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
SJ.mkdir(exist_ok=True)
FCOLS = ["frame_id", "frame", "author", "work", "editions_targeted", "language", "register_provisional", "where_available", "existing_work_ids", "status", "notes", "tier", "read_plan"]
ACOLS = ["work_id", "frame_id", "register", "audience", "confession", "publisher", "series", "notes"]
write(SJ / "frame.csv", FCOLS, [dict(zip(FCOLS, r)) for r in FRAME])
write(SJ / "work_attrs.csv", ACOLS, [dict(zip(ACOLS, r)) for r in WA])

lcols, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
