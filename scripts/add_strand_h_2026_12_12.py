"""Strand H (German diffusion and the Frederick-fifth seven, 1780-1914), session 1, 12 December 2026.
Findings: notes/findings/2026-12-12-strand-h-session-1.md. Protocol: notes/strand-h-protocol.md.

Reads: archive.org full-text search (fts) hit snippets and archive.org in-book search (fulltext/inside.php) of BSB/MDZ and
Google scans, fetched with a web-fetch tool that returns a model's summary of the page, not the raw text. Quotes below are
the OCR wording as reported back, long s normalized; no page images were viewed. "leaf n" is the archive.org leaf (IIIF
canvas) number from the in-book search, not the printed page. The workspace cannot reach archive.org, MDZ or zeno.org
directly; Google Books was not reachable (API quota). Current schema: claims point at referents (referent_id).
Claim ids start at c02001 so that they do not collide with the open Strand G pull request (c01648-c01734).
Rerunnable: rows already present are skipped. Then run derive_from_claims.py, make_datapackage.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-12", "Claude", "[2026-12-12 H]"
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

INS = ("archive.org in-book search (fulltext/inside.php) of the OCR, read through a summarizing web-fetch tool (12 Dec 2026); "
       "imprint and date from archive.org metadata; page images not viewed")
FTS = "archive.org full-text search hit snippet only (12 Dec 2026); book not opened"
TPN = "Imprint and date from archive.org metadata (BSB catalog record) only"

def W(wid, **k):
    base = dict(work_id=wid, language="German", research_pass="strand_h", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base

# ---------------------------------------------------------------- works
WORKS = [
    W("sh-1807-koch-gemaehlde-de", label="Koch, Gemählde der Revolutionen in Europa, Bd. 1 (Berlin: Sander, 1807)", author="Christophe-Guillaume Koch (German translation; translator not named in the record)",
      work="Gemählde der Revolutionen in Europa, seit dem Umsturze des Römischen Kaiserthums im Occident, bis auf unsere Zeiten", edition="German translation of the Tableau des révolutions de l'Europe", year_label="1807", year_sort="1807",
      place_publisher="Berlin: Sander", volume="1", language="German", tradition="Germany", genre="History (translation)", census_frame="h_transl", enumerates="partial",
      numbering_shorthand="D 5, L1 7 'letzten'; F unnumbered in the table (1228)", highest_ordinal="7", organized_by="chronological table and narrative", scheme_family="near_modern", signature_match="near_modern",
      differing_slots="L2", how_verified=INS, url=IA("10406237bsb"), verification_level="full_text",
      notes="Koch's seven in German in 1807: the 1217 expedition is the fifth and Louis IX's of 1248 'the seventh and last'. Table (leaves 82-83) lists '1217 Kreuzzug des Andreas', '1228 Kreuzzug Kaiser Friedrichs II.', '1248 Kreuzzug Ludwigs des Heiligen' without numbers; a line before them reads '[V]ierter großer Kreuzzug' (OCR damaged, referent not secured, not coded). Bears on notes/findings/2026-11-schoell-koch.md: Koch's seven predates Schöll's 1823 revision, unless the translator changed it. The French 1807 edition is not read. [W:translation_of=Koch, Tableau des révolutions de l'Europe (Paris, 1807?)]"),
    W("sh-1826-saint-maurice-kreuzzuege-de-2", label="Saint-Maurice, Die Geschichte der Kreuzzüge, Bd. 2 (1826)", author="Charles R. E. de Saint-Maurice (German translation)", work="Die Geschichte der Kreuzzüge",
      edition="German translation; translator and place not recorded", year_label="1826", year_sort="1826", volume="2", tradition="Germany", genre="History (translation)", census_frame="h_transl", enumerates="partial",
      numbering_shorthand="E2 2, E3 3, H6 4, C 5 (headings)", highest_ordinal="5", organized_by="chapter headings", scheme_family="moreri_eight", signature_match="no", differing_slots="C;D",
      how_verified=INS, url=IA("11695242bsb") + " ; duplicate scan " + IA("11690417bsb"), verification_level="full_text",
      notes="Moréri-type slots in a French popular history put into German: 'Vierter Kreuzzug' heads Henry VI's expedition (leaves 50-56: Heinrich VI., Henri de Champagne), 'Fünfter Kreuzzug' (leaf 56) the 1202-04 expedition (Constantinople, leaves 63-84). Vol. 3 (the later crusades) not read. Translation route carries the old French scheme, not the modern one."),
    W("sh-1830-wilken-kreuzzuege-6", label="Wilken, Geschichte der Kreuzzüge, Bd. 6 (Leipzig, 1830)", author="Friedrich Wilken", work="Geschichte der Kreuzzüge nach morgenländischen und abendländischen Berichten",
      year_label="1830", year_sort="1830", place_publisher="Leipzig: Vogel", volume="6", tradition="Germany", genre="Scholarship", census_frame="h_scholar", enumerates="no", numbering_shorthand="none: expeditions named by leader",
      scheme_family="none", how_verified=INS, url=IA("10716945bsb"), verification_level="full_text",
      notes="The standard German scholarly history (1807-32) does not number in the volume on Damietta and Frederick II: 23 hits for 'Kreuzzug', none with an ordinal; 'den letzten ägyptischen Kreuzzug' (leaf 472) is relative. Like Raumer 1823 (1823-friedrich-von-raumer), German scholarship named, the reference and school books numbered. Vols. 1-5 and 7 not searched."),
    W("sh-1847-braconnier-schwab-geographie", label="Braconnier, Anwendung der Geographie auf die Geschichte, bearb. F. Schwab, Bd. 1 (Freiburg: Wagner, 1847)", author="Édouard Braconnier; adapted 'für Deutsche' by Franz Schwab",
      work="Anwendung der Geographie auf die Geschichte. Für Deutsche bearbeitet", edition="German adaptation of a French school book", year_label="1847", year_sort="1847", place_publisher="Freiburg im Breisgau: Fr. Wagner", volume="1",
      tradition="Germany", genre="School", census_frame="h_transl;h_school", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 'achte und letzte'", highest_ordinal="8",
      organized_by="running text", scheme_family="modern_eight", signature_match="modern", how_verified=INS, url=IA("10483316bsb"), verification_level="full_text",
      notes="Earliest German-language modern eight found in this strand, and it is an adaptation of a French book, printed by a Catholic Freiburg house. The French original's title and date not identified. [W:translation_of=Braconnier, French original not identified]"),
    W("sh-1836-ritter-kirchengeschichte-2", label="Ritter, Handbuch der Kirchengeschichte, Bd. 2 (1836)", author="Joseph Ignaz Ritter", work="Handbuch der Kirchengeschichte", edition="2nd ed. (volume 2)", year_label="1836", year_sort="1836", volume="2",
      tradition="Germany", genre="Church history", census_frame="h_church", enumerates="partial", numbering_shorthand="E2 2, E3 3; nothing higher", highest_ordinal="3", organized_by="narrative", how_verified=INS, url=IA("10027195bsb"),
      verification_level="full_text", notes="Catholic church history (Bonn). The crusade narrative names the second and third and stops; Frederick II's 1227 crusade is unnumbered. Compare the 1851 edition, which adds a numbered survey with C 4, D 5, F 6."),
    W("sh-1851-ritter-kirchengeschichte-1", label="Ritter, Handbuch der Kirchengeschichte, Bd. 1 (Bonn: Marcus, 1851)", author="Joseph Ignaz Ritter", work="Handbuch der Kirchengeschichte", edition="5th ed. (volume 1)", year_label="1851", year_sort="1851",
      place_publisher="Bonn: Marcus", volume="1", tradition="Germany", genre="Church history", census_frame="h_church", enumerates="partial", numbering_shorthand="E2 2, E3 3, C 4, D 5, F 6; L1 unnumbered", highest_ordinal="6",
      organized_by="numbered survey paragraph", scheme_family="near_modern", signature_match="near_modern", differing_slots="L1;L2", how_verified=INS, url=IA("10027199bsb") + " ; 1854 printing " + IA("10027201bsb"), verification_level="full_text",
      notes="Catholic Bonn church history, leaf 550: a survey of the crusades runs to 'Der sechste Kreuzzug. Friedrich II.'; Louis IX's 1248 expedition (leaf 571) is unnumbered and Tunis was not found. The 1854 printing carries the same heading (fts snippet). Edition number from the catalog sequence, not checked."),
    W("sh-1853-brockhaus-10-9", label="Brockhaus, Allgemeine deutsche Real-Encyklopädie (Conversations-Lexikon), 10th ed., Bd. 9 (1853), art. Kreuzzüge", author="F. A. Brockhaus (publisher)",
      work="Allgemeine deutsche Real-Encyklopädie für die gebildeten Stände: Conversations-Lexikon", edition="10th ed. (15 vols.)", year_label="1853", year_sort="1853", place_publisher="Leipzig: Brockhaus", volume="9", headword="Kreuzzüge",
      tradition="Germany", genre="Reference", census_frame="h_ref", enumerates="partial", numbering_shorthand="E3 3, D 4 'gewöhnlich', F 5 'sogenannten'; C, L1, L2 unnumbered", highest_ordinal="5", organized_by="running text",
      scheme_family="german_six", signature_match="no", how_verified=INS, url=IA("10400796bsb"), verification_level="full_text",
      notes="Brockhaus counts the 1217 expedition 'usually' as the fourth and Frederick's as the 'so-called fifth'; the 1202-04 expedition is only 'ein neuer Kreuzzug', Louis IX's two expeditions are unnumbered. Same wording as the 11th edition and Meyer 1865."),
    W("sh-1865-meyer-neues-cl-10", label="Meyer, Neues Konversations-Lexikon, Bd. 10 (Hildburghausen, 1865), art. Kreuzzüge", author="Bibliographisches Institut (Meyer)", work="Neues Konversations-Lexikon: ein Wörterbuch des allgemeinen Wissens",
      edition="Bd. 10, Kirschlorbeer-Macedonianer", year_label="1865", year_sort="1865", place_publisher="Hildburghausen: Bibliographisches Institut", volume="10", headword="Kreuzzüge", tradition="Germany", genre="Reference",
      census_frame="h_ref", enumerates="partial", numbering_shorthand="E2 2, E3 3, D 4 'gewöhnlich'; C and L2 unnumbered; L1 ordinal unreadable in OCR", highest_ordinal="4", organized_by="running text",
      scheme_family="german_six", signature_match="no", how_verified=INS, url=IA("bub_gb_UiBCAAAAcAAJ"), verification_level="full_text",
      notes="Shares Brockhaus's sentence for the 1217 expedition ('den man gewöhnlich als den vierten rechnet'). Louis IX's 1248 crusade carries an ordinal the OCR destroys ('zum mr ten Kreuzzug'); needs the page image."),
    W("sh-1866-brockhaus-11-9", label="Brockhaus, Allgemeine deutsche Real-Encyklopädie (Conversations-Lexikon), 11th ed., Bd. 9 (1866), art. Kreuzzüge", author="F. A. Brockhaus (publisher)",
      work="Allgemeine deutsche Real-Encyklopädie für die gebildeten Stände: Conversations-Lexikon", edition="11th ed., Bd. 9, Konradin-Mauer", year_label="1866", year_sort="1866", place_publisher="Leipzig: Brockhaus", volume="9", headword="Kreuzzüge",
      tradition="Germany", genre="Reference", census_frame="h_ref", enumerates="yes", numbering_shorthand="E2 2, E3 3, D 4 'gewöhnlich', F 5 'sog.', L1 6, L2 7; C unnumbered", highest_ordinal="7", organized_by="running text",
      scheme_family="other", signature_match="no", how_verified=INS, url=IA("bub_gb_lxdJAAAAcAAJ"), verification_level="full_text",
      notes="The 1853 text extended: Louis IX's 1248 crusade 'den sechsten Kreuzzug', Tunis 'wird als der siebente Kreuzzug bezeichnet'. A seven built on german_six (D 4, F 5, L1 6) with Tunis added and 1202-04 left out; neither german_six nor frederick_fifth_seven as the codebook defines them. [R:family=german_six+L2 7] Family code is a decision for the author."),
    W("sh-1890-meyers-4-10", label="Meyers Konversations-Lexikon, 4th ed., Bd. 10 (1890 'Neuer Abdruck'), art. Kreuzzüge", author="Bibliographisches Institut (Meyer)", work="Meyers Konversations-Lexikon: eine Encyklopädie des allgemeinen Wissens",
      edition="4th ed., reprint", year_label="1890 (4th ed. 1885-92)", year_sort="1890", place_publisher="Leipzig: Bibliographisches Institut", volume="10", headword="Kreuzzüge", tradition="Germany", genre="Reference", census_frame="h_ref",
      enumerates="yes", numbering_shorthand="E2 2, E3 3, C 4 'sogen.', F 5, L1 6, L2 7; D set aside", highest_ordinal="7", organized_by="section headings and running text", scheme_family="frederick_fifth_seven", signature_match="no",
      how_verified=INS, url=IA("meyerskonversati10meye"), verification_level="full_text",
      notes="Section heading 'Kreuzzüge (dritter bis siebenter Kreuzzug; Folgen der K.)'. After the Children's Crusade (1212) and Andrew II's expedition (1217-18), which it sets aside, 'folgt als fünfter Kreuzzug der Zug Friedrichs II. 1228-29'. Meyer had switched from the Brockhaus D-fourth (1865) to the Frederick-fifth seven by the 4th edition."),
    W("sh-1909-meyers-6-11", label="Meyers Großes Konversations-Lexikon, 6th ed., Bd. 11 (1909), art. Kreuzzüge", author="Bibliographisches Institut (Meyer)", work="Meyers Großes Konversations-Lexikon",
      edition="6th ed.", year_label="1909 (6th ed. 1902-08; printing of 1909)", year_sort="1909", place_publisher="Leipzig and Vienna: Bibliographisches Institut", volume="11", headword="Kreuzzüge", tradition="Germany", genre="Reference",
      census_frame="h_ref", enumerates="yes", numbering_shorthand="E2 2, E3 3, C 4 'sogen.', F 5, L1 6, L2 7; D unnumbered", highest_ordinal="7", organized_by="running text and chronological table",
      scheme_family="frederick_fifth_seven", signature_match="no", how_verified=INS, url=IA("meyersgroeskonve0011unse"), verification_level="full_text",
      notes="Same text as the 4th edition; the 1217-18 and 1218-22 expeditions are unnumbered; the table at leaf 42 has '1228-29 Fünfter Kreuzzug. Kaiser Friedrich II. in Jerusalem.' The edition is the Meyers 1905 text on zeno.org (not reached)."),
    W("sh-1905-herder-3-5", label="Herders Konversations-Lexikon, 3rd ed., Bd. 5 (Freiburg, 1905), art. Kreuzzüge", author="Herder (publisher)", work="Herders Konversations-Lexikon", edition="3rd ed., Bd. 5, Kom-Mir",
      year_label="1905", year_sort="1905", place_publisher="Freiburg im Breisgau: Herder", volume="5", headword="Kreuzzüge", tradition="Germany", genre="Reference", census_frame="h_ref", enumerates="yes",
      numbering_shorthand="E2 2, F 6 reported ('von einigen'), L1 7 (or 6), L2 8; D and C not numbered in the text read; 'gew. 6 bis 8'", highest_ordinal="8", organized_by="running text",
      scheme_family="other", signature_match="no", how_verified=INS, url=IA("herders-konversations-lexikon-5.-kom-mir.-1905"), verification_level="full_text",
      notes="Catholic Freiburg encyclopedia (leaves 137-138): 'Die Zählung der Kreuzzüge ist eine verschiedene (gew. 6 bis 8)'; Frederick II's crusade 'von einigen als 6. Kreuzzug gezählt'; Louis IX's first '7. bzw. 6. Kreuzzug'; Tunis '8. Kreuzzug'. The modern eight is offered beside the German seven, which it treats as the default for Frederick. Whether a '5.' stands at Damietta (1219-21) was not confirmed. Compare Herder 1854 (no numbers)."),
    W("sh-1859-assmann-handbuch-2-2", label="Assmann, Handbuch der allgemeinen Geschichte, Bd. 2, Abt. 2 (Braunschweig: Vieweg, 1859)", author="Wilhelm Assmann", work="Handbuch der allgemeinen Geschichte für höhere Lehranstalten und zum Selbstunterricht",
      edition="2,2 (Mittelalter)", year_label="1859", year_sort="1859", place_publisher="Braunschweig: Vieweg", volume="2,2", tradition="Germany", genre="School", census_frame="h_school", enumerates="yes",
      numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 (contents and headings)", highest_ordinal="8", organized_by="contents and numbered section headings", scheme_family="modern_eight", signature_match="modern",
      how_verified=INS, url=IA("11414763bsb"), verification_level="full_text",
      notes="A German Gymnasium handbook with the full modern eight in its contents (leaf 7) and headings (leaves 13, 45). No French source named in the hits. The second German modern eight found, twelve years after Braconnier-Schwab; independent of translation as far as the text shows."),
    W("sh-1894-jaeger-weltgeschichte-2", label="Jäger, Weltgeschichte in vier Bänden, Bd. 2 (Bielefeld: Velhagen & Klasing, 1894)", author="Oskar Jäger", work="Weltgeschichte: in vier Bänden",
      year_label="1894", year_sort="1894", place_publisher="Bielefeld and Leipzig: Velhagen & Klasing", volume="2", tradition="Germany", genre="Universal history", census_frame="h_school", enumerates="yes",
      numbering_shorthand="E2 2, E3 3, C 4, F 5 'nach der herkömmlichen Zählung', L1 6, L2 7 'letzten'", highest_ordinal="7", organized_by="section headings and running text", scheme_family="frederick_fifth_seven", signature_match="no",
      how_verified=INS, url=IA("11622928bsb"), verification_level="full_text",
      notes="Statement of custom twice: the 1147 expedition is 'der zweite Kreuzzug nach der herkömmlichen Zählung'; Frederick's is 'der fünfte nach der herkömmlichen Zählung'; Tunis is what one 'den siebenten und letzten Kreuzzug zu nennen pflegt (1270)'. A Gymnasium director's universal history treats the Frederick-fifth seven as the inherited German count in 1894."),
    W("sh-1903-weiss-weltgeschichte-5", label="Weiß, Weltgeschichte, Bd. 5 (1903)", author="Johann Baptist von Weiß", work="Weltgeschichte", edition="later edition (Graz: Styria; edition not checked)", year_label="1903", year_sort="1903",
      place_publisher="Graz and Leipzig: Styria (publisher from catalog knowledge, not from the record)", volume="5", tradition="Germany", genre="Universal history", census_frame="h_school;h_church", enumerates="yes",
      numbering_shorthand="C 4 'sogenannte', F 5, L1 6, L2 7; rejects 6-7-8 for Frederick and Louis", highest_ordinal="7", organized_by="section headings", scheme_family="frederick_fifth_seven", signature_match="no",
      how_verified=INS + "; headings for the sixth and seventh from fts snippets", url=IA("weltgeschichte0005drjo"), verification_level="full_text",
      notes="Catholic Austrian universal history. Leaf 14: the numbering of Frederick's and Louis IX's crusades 'als sechsten, siebenten und achten Kreuzzug' is 'längst allgemein aufgegeben' and 'nur mehr geeignet ... den Leser zu verwirren'; he counts Frederick's as the fifth and Louis IX's as sixth and seventh. In 1903 a German-language author calls the modern eight's later slots obsolete. Paraphrase of leaf 14 is the fetch tool's; read the page image before quoting."),
    W("sh-1891-roehricht-fuenfter-kreuzzug", label="Röhricht, Studien zur Geschichte des fünften Kreuzzuges (Innsbruck: Wagner, 1891)", author="Reinhold Röhricht", work="Studien zur Geschichte des fünften Kreuzzuges",
      year_label="1891", year_sort="1891", place_publisher="Innsbruck: Wagner", tradition="Germany", genre="Scholarship", census_frame="h_scholar", enumerates="partial", numbering_shorthand="D 5 (title)", highest_ordinal="5",
      organized_by="book title", how_verified="Title from archive.org metadata (BSB record); in-book search for the heading on Andrew II", url=IA("11623115bsb"), verification_level="contents",
      notes="The leading German crusade scholar gives the 1217-21 expedition (Andrew II, Damietta) the number five in a book title; inside, the chapter heads are 'Der Kreuzzug des Königs Andreas II. von Ungarn (1217)' and 'Der Kreuzzug von Damiette'. German scholarship adopts D 5 while the reference works keep Frederick fifth (Meyers 1890, 1909). His 1879 'Quinti belli sacri scriptores minores' not checked."),
    # ---- snippet-level rows (full-text search highlights only; not for rates)
    W("sh-1833-bayerischer-elementarschueler", label="Der bayerische Elementarschüler (1833; also 1839, 1841, 1848)", author="anon.", work="Der bayerische Elementarschüler oder das Wissenswertheste vom Menschen",
      year_label="1833 (later printings 1839, 1841, 1848)", year_sort="1833", tradition="Germany", genre="School", census_frame="strand_h_sweep;h_school", enumerates="partial", numbering_shorthand="L1 6 'letzten'",
      highest_ordinal="6", scheme_family="german_six", signature_match="no", how_verified=FTS, url=IA("10759020bsb") + " ; " + IA("10759021") + " ; " + IA("10759022bsb") + " ; " + IA("10759026bsb"), verification_level="snippet",
      notes="Same sentence in four printings and in an 1837 school method book (10762161): 'Den sechsten und letzten Kreuzzug führte 1248 Ludwig der Heilige'. Placed in german_six by the 'sixth and last' at 1248; the D and F slots not read."),
    W("sh-1835-neuestes-conversationslexikon-4", label="Neuestes Conversationslexikon für alle Stände, Bd. 4 (1835)", author="anon.", work="Neuestes Conversationslexikon für alle Stände", year_label="1835", year_sort="1835", volume="4",
      tradition="Germany", genre="Reference", census_frame="strand_h_sweep;h_ref", enumerates="partial", numbering_shorthand="L1 6 'letzten'", highest_ordinal="6", scheme_family="german_six", signature_match="no", how_verified=FTS,
      url=IA("11717721bsb"), verification_level="snippet", notes="Snippet: Louis IX 'der Heilige von Frankreich den sechsten und letzten Kreuzzug'. A small reference work with the Brockhaus-type count, 1835."),
    W("sh-1856-geschichte-deutschen-volkes-katholiken", label="Geschichte des deutschen Volkes für Schule und Haus, bearbeitet von mehreren Katholiken (1856)", author="'mehrere Katholiken'", work="Geschichte des deutschen Volkes für Schule und Haus",
      year_label="1856", year_sort="1856", tradition="Germany", genre="School", census_frame="strand_h_sweep;h_school", enumerates="partial", numbering_shorthand="D 5, F 6", highest_ordinal="6", scheme_family="", signature_match="",
      how_verified=FTS, url=IA("10015811bsb"), verification_level="snippet", notes="Snippets: a fifth crusade under Andrew II (1217) and 'Der sechste Kreuzzug, 1228 von dem ...' (Frederick II). Modern slots in a Catholic school book; L1 and L2 not seen."),
    W("sh-1895-sickenberger-deutsche-geschichte", label="Sickenberger, Deutsche Geschichte für Schule und Haus: Mittelalter (1895)", author="Hermann Sickenberger", work="Deutsche Geschichte für Schule und Haus: Mittelalter", year_label="1895", year_sort="1895",
      tradition="Germany", genre="School", census_frame="strand_h_sweep;h_school", enumerates="partial", numbering_shorthand="D 5, F 6", highest_ordinal="6", how_verified=FTS, url=IA("11609167bsb") + " ; " + IA("11834769bsb"),
      verification_level="snippet", notes="Snippets: 'Fünfter Kreuzzug 1217-1221', Damietta 1219; 'Der sechste Kreuzzug 1227-1229 war ein deutsches ...'. Modern slots in a Bavarian school book."),
    W("sh-1871-essen-handbuechlein", label="Essen, Handbüchlein der Kirchengeschichte, zum Schulgebrauche (1871)", author="Ludwig von Essen", work="Handbüchlein der Kirchengeschichte, zum Schulgebrauche entworfen", year_label="1871", year_sort="1871",
      tradition="Germany", genre="Church history", census_frame="strand_h_sweep;h_church", enumerates="partial", numbering_shorthand="F 6", highest_ordinal="6", how_verified=FTS, url=IA("11006293bsb"), verification_level="snippet",
      notes="Snippet: 'Der sechste Kreuzzug fand Statt im Jahre 1228'. Catholic school church history by a Monsignore; F 6 is the modern slot."),
    W("sh-1880-corvin-held-weltgeschichte", label="Corvin and Held, Illustrierte Weltgeschichte für das Volk (Leipzig: Spamer, 1880 printing)", author="Otto von Corvin; F. W. A. Held", work="Illustrierte Weltgeschichte für das Volk", year_label="1880", year_sort="1880",
      place_publisher="Leipzig: Otto Spamer", tradition="Germany", genre="Popular history", census_frame="strand_h_sweep", enumerates="partial", numbering_shorthand="F 6", highest_ordinal="6", how_verified=FTS, url=IA("bub_gb_7UDTAAAAMAAJ"),
      verification_level="snippet", notes="Snippet: heading 'Der sechste Kreuzzug' before Frederick II's expedition. Liberal popular history; F 6. The 1897 Spamer illustrated world history (WA308...SPAMERS) has 'Der sechste Kreuzzug (1248-54)' instead (snippet), so the Spamer house itself was not consistent."),
    W("sh-1868-alzog-grundriss", label="Alzog, Grundriss der Universal-Kirchengeschichte (1868)", author="Johann Baptist Alzog", work="Grundriss der Universal-Kirchengeschichte, zunächst für akademische Vorlesungen", year_label="1868", year_sort="1868",
      tradition="Germany", genre="Church history", census_frame="strand_h_sweep;h_church", enumerates="partial", numbering_shorthand="L2 7 'letzten'", highest_ordinal="7", how_verified=FTS, url=IA("ra545197600alzouoft"), verification_level="snippet",
      notes="Snippet: Louis IX 'unternimmt 1270 den siebenten und letzten Kreuzzug nach Tunis'. Catholic church history in the Frederick-fifth or Gibbon family (L2 7); compare the English translation of the Manual (sd2-1912-alzog-manual: F 5, L1 6, L2 7)."),
    W("sh-1889-absolutorialaufgaben-bayern-2", label="Die Absolutorialaufgaben in Bayern, Bd. 2 (c. 1889)", author="anon.", work="Die Absolutorialaufgaben in Bayern", year_label="c. 1889 (archive.org description)", year_sort="1889", volume="2",
      tradition="Germany", genre="School", census_frame="strand_h_sweep;h_school", enumerates="partial", numbering_shorthand="L1 7 'letzten'", highest_ordinal="7", how_verified=FTS, url=IA("11560839bsb"), verification_level="snippet",
      notes="Bavarian school-leaving examination answers: Louis IX 'im Jahre 1248 den siebenten und letzten Kreuzzug unternommen'. Koch's count (L1 seventh and last) in an exam crib; not read further."),
    W("sh-1890-welter-hechelmann-auszug", label="Auszug aus Welters Lehrbuch der Weltgeschichte, ed. A. Hechelmann (1890)", author="Theodor Bernhard Welter; ed. A. Hechelmann", work="Auszug aus Welters Lehrbuch der Weltgeschichte für Schulen",
      year_label="1890", year_sort="1890", tradition="Germany", genre="School", census_frame="strand_h_sweep;h_school", enumerates="partial", numbering_shorthand="L1 6, L2 7", highest_ordinal="7", how_verified=FTS, url=IA("11623269bsb"),
      verification_level="snippet", notes="Snippets: 'der sechste Kreuzzug (1248)', 'der siebente Kreuzzug (1270)', and a dated list of crusades with 1228 among them. Catholic Münster school series; L1 6 and L2 7 fit the Frederick-fifth seven."),
    W("sh-1793-dialogen-vater-sohn", label="Dialogen zwischen Vater und Sohn über die Philosophie der Religion (1793)", author="anon.", work="Dialogen zwischen Vater und Sohn über die Philosophie der Religion", year_label="1793", year_sort="1793",
      tradition="Germany", genre="Other", census_frame="strand_h_sweep", enumerates="partial", numbering_shorthand="L1 7, L2 8 (Louis IX 'den siebenten und achten'); a sixth under Innocent III", highest_ordinal="8", scheme_family="moreri_eight", signature_match="no",
      how_verified=FTS, url=IA("00066490bsb"), verification_level="snippet",
      notes="Snippets: Louis IX as 'dieser gottselige Monarch den siebenten und achten Kreuzzug'; Innocent III 'announced the sixth crusade'. Moréri-type (L1 7, L2 8 with a sixth under Innocent III), not a modern eight: no threat to Desmichels."),
    W("sh-1792-raff-geschichte", label="Raff, [Geschichte für Kinder / Lehrbuch] (1792)", author="Georg Christian Raff", work="[title truncated in record: 'M. Georg Christian Raff's, ordentlichen Lehrers der Geschichte ...']", year_label="1792", year_sort="1792",
      tradition="Germany", genre="School", census_frame="strand_h_sweep", enumerates="partial", numbering_shorthand="L2 6 'letzten'", highest_ordinal="6", scheme_family="other", signature_match="no", how_verified=FTS, url=IA("11252563bsb"),
      verification_level="snippet", notes="Snippet: 'Im Jahr 1270 unternahm er den sechsten und letzten Kreuzzug' (Louis IX at Tunis). A six that ends at Tunis; title of the book not resolved from the record."),
]

# ---------------------------------------------------------------- claims (work, count, referent, type, ordinal, phrase, locator, extra)
L = lambda n: f"leaf {n} (archive.org in-book search)"
SN = "archive.org fts snippet"
CL = [
    ("sh-1807-koch-gemaehlde-de", "main", "D", "ordinal", "5", "Den fünften Kreuzzug, der im J. 1217 Statt [fand]", L(294), {}),
    ("sh-1807-koch-gemaehlde-de", "main", "F", "unnumbered", "", "1228 Kreuzzug Kaiser Friedrichs II.", L(82) + ", chronological table", {}),
    ("sh-1807-koch-gemaehlde-de", "main", "L1", "ordinal", "7", "im Jahre 1248, den siebenten und letzten Kreuzzug nach dem Orient unternahm", L(295), {"label": "last"}),
    ("sh-1826-saint-maurice-kreuzzuege-de-2", "main", "E2", "ordinal", "2", "Zweiter Kreuzzug.", L(2) + ", heading", {}),
    ("sh-1826-saint-maurice-kreuzzuege-de-2", "main", "E3", "ordinal", "3", "Dritter Kreuzzug.", L(22) + ", heading", {}),
    ("sh-1826-saint-maurice-kreuzzuege-de-2", "main", "H6", "ordinal", "4", "Vierter Kreuzzug. ... So glücklich dieser vierte Kreuzzug auch angefangen hatte", L(50) + "-56, heading and close; Heinrich VI. on leaves 49-53", {"notes": "[Q:slot-by-context] referent from the chapter's content (Henry VI, Henri de Champagne), not from a date in the heading"}),
    ("sh-1826-saint-maurice-kreuzzuege-de-2", "main", "C", "ordinal", "5", "Fünfter Kreuzzug.", L(56) + ", heading; Constantinople leaves 63-84", {"notes": "[Q:slot-by-context]"}),
    ("sh-1847-braconnier-schwab-geographie", "main", "C", "ordinal", "4", "Bei dem vierten Kreuzzug gründete der Graf von Flandern und Hennegau, Balduin, zu Konstantinopel", L(237) + "; also leaf 563 'Der vierte Kreuzzug schifft sich auf Venedigs Schiffen ein'", {}),
    ("sh-1847-braconnier-schwab-geographie", "main", "D", "ordinal", "5", "den fünften Kreuzzug an, der so schmachvoll erniedrigend, so unglücklich für die christlichen Heere ausfiel", L(179) + "; fts snippet ties the fifth to the 1217 expedition", {"notes": "referent from the fts snippet and the wording (the Damietta disaster); the in-book hit itself names no leader"}),
    ("sh-1847-braconnier-schwab-geographie", "main", "F", "ordinal", "6", "Der sechste Kreuzzug, angeführt von Kaiser Friedrich II. gewann den Kreuzfahrern Jerusalem", L(44), {}),
    ("sh-1847-braconnier-schwab-geographie", "main", "L1", "ordinal", "7", "unternahm dieser heilige König den siebenten Kreuzzug (1248)", L(281) + "; also leaf 564", {}),
    ("sh-1847-braconnier-schwab-geographie", "main", "L2", "ordinal", "8", "Der achte und letzte Kreuzzug, durch den unglücklichen Ludwig den Heiligen, König von Frankreich", L(44) + "; also leaves 281, 610", {"label": "last"}),
    ("sh-1836-ritter-kirchengeschichte-2", "main", "E2", "ordinal", "2", "Er brachte den zweiten großen Kreuzzug zu Stande, den Ludwig VII. von Frankreich und Konrad III. anführten.", L(298), {}),
    ("sh-1836-ritter-kirchengeschichte-2", "main", "E3", "ordinal", "3", "so scheiterte auch der dritte Kreuzzug.", L(308), {}),
    ("sh-1836-ritter-kirchengeschichte-2", "main", "F", "unnumbered", "", "im August 1227 den Kreuzzug anzutreten", L(313), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "E2", "ordinal", "2", "Den zweiten Kreuzzug, 1148, veranlaßte der Verlust von Edessa", L(550), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "E3", "ordinal", "3", "Dritter Kreuzzug, 1189.", L(550), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "C", "ordinal", "4", "Der vierte Kreuzzug ging 1202 von Venedig aus", L(550), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "D", "ordinal", "5", "Den fünften Kreuzzug führte der König von Ungarn, Andreas II., 1217 zu Wasser aus", L(550), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "F", "ordinal", "6", "Der sechste Kreuzzug. Friedrich II., der Enkel Barbarossa's", L(550), {}),
    ("sh-1851-ritter-kirchengeschichte-1", "main", "L1", "unnumbered", "", "der durch Ludwig IX. im Jahre darauf unternommene Kreuzzug endigte mit Gefangennehmung des Königs", L(571), {}),
    ("sh-1853-brockhaus-10-9", "main", "E3", "ordinal", "3", "hatte den dritten Kreuzzug zur Folge", L(227), {}),
    ("sh-1853-brockhaus-10-9", "main", "C", "unnumbered", "", "Ein neuer Kreuzzug", L(227), {}),
    ("sh-1853-brockhaus-10-9", "main", "D", "ordinal", "4", "den man gewöhnlich als den vierten rechnet", L(227), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1853-brockhaus-10-9", "main", "F", "ordinal", "5", "1228 wirklich den sogenannten fünften Kreuzzug, landete zu Acre", L(227) + "; fts snippet", {"notes": "[Q:so-called]"}),
    ("sh-1853-brockhaus-10-9", "main", "L2", "unnumbered", "", "einen neuen Kreuzzuge", L(752), {}),
    ("sh-1865-meyer-neues-cl-10", "main", "E2", "ordinal", "2", "Den zweiten Kreuzzug veranlaßte die 1144 erfolgte Eroberung Edessa's durch die Türken", L(353), {}),
    ("sh-1865-meyer-neues-cl-10", "main", "E3", "ordinal", "3", "veranlaßte den dritten Kreuzzug", L(353), {}),
    ("sh-1865-meyer-neues-cl-10", "main", "D", "ordinal", "4", "den man gewöhnlich als den vierten rechnet", L(354), {"notes": "[Q:statement_of_custom] the 1217 expedition of Andrew II; the 1202-04 expedition is not numbered"}),
    ("sh-1865-meyer-neues-cl-10", "main", "L2", "unnumbered", "", "einem neuen Kreuzzug", L(354), {}),
    ("sh-1866-brockhaus-11-9", "main", "E2", "ordinal", "2", "Den zweiten Kreuzzug veranlaßte die 1144 ...", L(83), {}),
    ("sh-1866-brockhaus-11-9", "main", "E3", "ordinal", "3", "hatte den dritten Kreuzzug zur Folge", L(83), {}),
    ("sh-1866-brockhaus-11-9", "main", "C", "unnumbered", "", "Ein neuer Kreuzzug", L(83), {}),
    ("sh-1866-brockhaus-11-9", "main", "D", "ordinal", "4", "den man gewöhnlich als den vierten rechnet", L(83), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1866-brockhaus-11-9", "main", "F", "ordinal", "5", "sog. fünften Kreuzzug", L(83), {"notes": "[Q:so-called]"}),
    ("sh-1866-brockhaus-11-9", "main", "L1", "ordinal", "6", "welcher den sechsten Kreuzzug unternahm", L(83), {}),
    ("sh-1866-brockhaus-11-9", "main", "L2", "ordinal", "7", "wird als der siebente Kreuzzug bezeichnet", L(83), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1890-meyers-4-10", "main", "E2", "ordinal", "2", "Den zweiten Kreuzzug veranlaßte die 1144 erfolgte Eroberung Edessas durch die Türken", L(242), {}),
    ("sh-1890-meyers-4-10", "main", "E3", "ordinal", "3", "Die Veranlassung zum dritten Kreuzzug (1189 bis 1193) war die Eroberung von Jerusalem", L(243), {}),
    ("sh-1890-meyers-4-10", "main", "C", "ordinal", "4", "Der sogen. vierte Kreuzzug (1202 — 1204) hatte ursprünglich Ägypten zum Ziel.", L(243), {"notes": "[Q:so-called]"}),
    ("sh-1890-meyers-4-10", "main", "D", "unnumbered", "", "[setting aside the Children's Crusade 1212 and Andrew II's expedition to Syria 1217-18]", L(243) + " (paraphrase by the fetch tool; wording not secured)", {"notes": "[Q:exclusion]"}),
    ("sh-1890-meyers-4-10", "main", "F", "ordinal", "5", "folgt als fünfter Kreuzzug der Zug Friedrichs II. 1228 – 29", L(243), {}),
    ("sh-1890-meyers-4-10", "main", "L1", "ordinal", "6", "den sechsten Kreuzzug (1248-54), den er in schwerer Krankheit gelobt hatte", L(243), {}),
    ("sh-1890-meyers-4-10", "main", "L2", "ordinal", "7", "den siebenten Kreuzzug zunächst nach Tunis", L(243), {}),
    ("sh-1909-meyers-6-11", "main", "E2", "ordinal", "2", "Den zweiten Kreuzzug veranlaßte die am 23. Dez. 1143 ...", L(779), {}),
    ("sh-1909-meyers-6-11", "main", "E3", "ordinal", "3", "Die Veranlassung zum dritten Kreuzzug (1189 bis 1193)", L(779), {}),
    ("sh-1909-meyers-6-11", "main", "C", "ordinal", "4", "Der sogen. vierte Kreuzzug (1202-04)", L(779), {"notes": "[Q:so-called]"}),
    ("sh-1909-meyers-6-11", "main", "D", "unnumbered", "", "den erfolglosen Zügen des Königs Andreas II. von Ungarn nach Syrien (1217 — 18)", L(779), {}),
    ("sh-1909-meyers-6-11", "main", "F", "ordinal", "5", "1228-29 Fünfter Kreuzzug. Kaiser Friedrich II. in Jerusalem.", L(42) + ", chronological table (article text at leaf 780 garbled)", {}),
    ("sh-1909-meyers-6-11", "main", "L1", "ordinal", "6", "den sechsten Kreuzzug (1248 — 54)", L(780), {}),
    ("sh-1909-meyers-6-11", "main", "L2", "ordinal", "7", "den siebenten Kreuzzug zunächst nach Tunis", L(780), {}),
    ("sh-1905-herder-3-5", "main", "E2", "ordinal", "2", "zum 2. Kreuzzug (1147)", L(137), {}),
    ("sh-1905-herder-3-5", "reported", "F", "ordinal", "6", "von einigen als 6. Kreuzzug gezählt", L(138), {"notes": "[Q:attributed_to=einige]"}),
    ("sh-1905-herder-3-5", "main", "L1", "ordinal", "7", "Apr. 1250 (7. bzw. 6. Kreuzzug)", L(138), {"notes": "[Q:alternative] main 7, alt 6"}),
    ("sh-1905-herder-3-5", "alt", "L1", "ordinal", "6", "Apr. 1250 (7. bzw. 6. Kreuzzug)", L(138), {}),
    ("sh-1905-herder-3-5", "main", "L2", "ordinal", "8", "starb dort an der Lagerseuche (8. Kreuzzug)", L(138), {}),
    ("sh-1905-herder-3-5", "main", "D", "unnumbered", "", "eroberten 1219 Damiette, mußten es aber nach einer Niederlage bei Mansurah 1221 wieder aufgeben", L(138) + "; whether a '5.' stands nearby was not confirmed", {}),
    ("sh-1859-assmann-handbuch-2-2", "main", "C", "ordinal", "4", "Der vierte Kreuzzug 1204", L(7) + ", contents; heading '4. Der vierte Kreuzzug.' leaf 45", {}),
    ("sh-1859-assmann-handbuch-2-2", "main", "D", "ordinal", "5", "Der fünfte Kreuzzug 1217 ff.", L(7) + ", contents", {}),
    ("sh-1859-assmann-handbuch-2-2", "main", "F", "ordinal", "6", "Der sechste Kreuzzug 1228 fg.", L(7) + ", contents", {}),
    ("sh-1859-assmann-handbuch-2-2", "main", "L1", "ordinal", "7", "Der siebente Kreuzzug (1248 — 1252)", L(13) + "; contents leaf 7 'Der siebente Kreuzzug 1248 ff.'", {}),
    ("sh-1859-assmann-handbuch-2-2", "main", "L2", "ordinal", "8", "Der achte Kreuzzug (1270)", L(13), {}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "E2", "ordinal", "2", "der zweite Kreuzzug nach der herkömmlichen Zählung (1147–49)", L(298), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "E3", "ordinal", "3", "Dieser dritte Kreuzzug (1188-1192)", L(324), {}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "C", "ordinal", "4", "Der vierte Kreuzzug.", L(350) + ", heading", {}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "F", "ordinal", "5", "Dieser Kreuzzug — der fünfte nach der herkömmlichen Zählung — von einem Exkommunizierten unternommen", L(358), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "L1", "ordinal", "6", "Sechster Kreuzzug.", L(391) + ", running head or side heading (OCR '2.' for the date)", {}),
    ("sh-1894-jaeger-weltgeschichte-2", "main", "L2", "ordinal", "7", "den siebenten und letzten Kreuzzug zu nennen pflegt (1270)", L(392), {"label": "last", "notes": "[Q:statement_of_custom]"}),
    ("sh-1903-weiss-weltgeschichte-5", "main", "C", "ordinal", "4", "Der vierte Kreuzzug ... der sogenannte vierte Kreuzzug", L(488) + ", heading and text", {"notes": "[Q:so-called]"}),
    ("sh-1903-weiss-weltgeschichte-5", "main", "F", "ordinal", "5", "den Kreuzzug Friedrichs II. als den fünften ... bezeichnete", L(14) + "; heading 'Der fünfte Kreuzzug' leaf 526", {}),
    ("sh-1903-weiss-weltgeschichte-5", "main", "L1", "ordinal", "6", "die Kreuzzüge Ludwigs IX. aber als sechsten und siebenten", L(14) + "; fts snippet 'Der sechste Kreuzzug 1248.'", {}),
    ("sh-1903-weiss-weltgeschichte-5", "main", "L2", "ordinal", "7", "die Kreuzzüge Ludwigs IX. aber als sechsten und siebenten", L(14) + "; fts snippet 'Der siebente Kreuzzug. Palästina und Tunis'", {}),
    ("sh-1903-weiss-weltgeschichte-5", "reported", "L2", "ordinal", "8", "die Bezeichnung als sechsten, siebenten und achten Kreuzzug ... längst allgemein aufgegeben", L(14), {"notes": "[Q:rejection] the count the author rejects; 'sechsten' presumably Frederick's"}),
    ("sh-1891-roehricht-fuenfter-kreuzzug", "main", "D", "ordinal", "5", "Studien zur Geschichte des fünften Kreuzzuges", "title (archive.org metadata); heading 'Der Kreuzzug des Königs Andreas II. von Ungarn (1217)' " + L(32), {}),
    ("sh-1833-bayerischer-elementarschueler", "main", "L1", "ordinal", "6", "Den sechsten und letzten Kreuzzug führte 1248 Ludwig der Heilige", SN, {"label": "last"}),
    ("sh-1835-neuestes-conversationslexikon-4", "main", "L1", "ordinal", "6", "der Heilige von Frankreich den sechsten und letzten Kreuzzug", SN, {"label": "last"}),
    ("sh-1856-geschichte-deutschen-volkes-katholiken", "main", "D", "ordinal", "5", "[fünfte Kreuzzug] ... Andreas II (1217)", SN + " (paraphrased highlight)", {}),
    ("sh-1856-geschichte-deutschen-volkes-katholiken", "main", "F", "ordinal", "6", "Der sechste Kreuzzug, 1228 von dem", SN, {}),
    ("sh-1895-sickenberger-deutsche-geschichte", "main", "D", "ordinal", "5", "Fünfter Kreuzzug 1217-1221", SN, {}),
    ("sh-1895-sickenberger-deutsche-geschichte", "main", "F", "ordinal", "6", "Der sechste Kreuzzug 1227–1229 war ein deutsches", SN, {}),
    ("sh-1871-essen-handbuechlein", "main", "F", "ordinal", "6", "Der sechste Kreuzzug fand Statt im Jahre 1228", SN, {}),
    ("sh-1880-corvin-held-weltgeschichte", "main", "F", "ordinal", "6", "Der sechste Kreuzzug. Noch vor Ablauf ...", SN + " (Frederick II context)", {}),
    ("sh-1868-alzog-grundriss", "main", "L2", "ordinal", "7", "unternimmt 1270 den siebenten und letzten Kreuzzug nach Tunis", SN, {"label": "last"}),
    ("sh-1889-absolutorialaufgaben-bayern-2", "main", "L1", "ordinal", "7", "im Jahre 1248 den siebenten und letzten Kreuzzug unternommen", SN, {"label": "last"}),
    ("sh-1890-welter-hechelmann-auszug", "main", "L1", "ordinal", "6", "der sechste Kreuzzug (1248)", SN, {}),
    ("sh-1890-welter-hechelmann-auszug", "main", "L2", "ordinal", "7", "der siebente Kreuzzug (1270)", SN, {}),
    ("sh-1793-dialogen-vater-sohn", "main", "L1", "ordinal", "7", "dieser gottselige Monarch den siebenten und achten Kreuzzug", SN, {}),
    ("sh-1793-dialogen-vater-sohn", "main", "L2", "ordinal", "8", "dieser gottselige Monarch den siebenten und achten Kreuzzug", SN, {}),
    ("sh-1792-raff-geschichte", "main", "L2", "ordinal", "6", "Im Jahr 1270 unternahm er den sechsten und letzten Kreuzzug", SN, {"label": "last"}),
]

# ---------------------------------------------------------------- reasons (kind, target, expeditions, phrase, work_id, verification)
REASONS = [
    ("sh-1853-brockhaus-10-9", "statement_of_custom", "fourth", "D", "den man gewöhnlich als den vierten rechnet", "full_text", "Brockhaus 10th ed.; 1202-04 left unnumbered. Same sentence in the 11th ed. (1866) and in Meyer 1865."),
    ("sh-1866-brockhaus-11-9", "statement_of_custom", "seventh", "L2", "wird als der siebente Kreuzzug bezeichnet", "full_text", "Tunis added as seventh to the Brockhaus D-fourth count."),
    ("sh-1890-meyers-4-10", "exclusion", "fifth", "CH;D", "folgt als fünfter Kreuzzug der Zug Friedrichs II.", "full_text", "Sets aside the Children's Crusade and Andrew II's expedition before counting Frederick as fifth (paraphrase of the setting-aside clause by the fetch tool)."),
    ("sh-1894-jaeger-weltgeschichte-2", "statement_of_custom", "fifth", "F", "der fünfte nach der herkömmlichen Zählung", "full_text", "Also 'der zweite Kreuzzug nach der herkömmlichen Zählung' and Tunis as what one 'den siebenten und letzten Kreuzzug zu nennen pflegt'."),
    ("sh-1903-weiss-weltgeschichte-5", "rejection", "count", "F;L1;L2", "die Bezeichnung als sechsten, siebenten und achten Kreuzzug längst allgemein aufgegeben", "full_text", "Rejects the modern eight's later slots as obsolete and confusing; uses Frederick 5, Louis 6 and 7. Leaf 14; read the image before quoting."),
    ("sh-1905-herder-3-5", "alternative_reckoning", "count", "F;L1;L2", "Die Zählung der Kreuzzüge ist eine verschiedene (gew. 6 bis 8)", "full_text", "Frederick 'von einigen als 6. Kreuzzug gezählt'; Louis IX '7. bzw. 6.'; Tunis 8."),
]

# ---------------------------------------------------------------- stemma
STEMMA = [
    ("sh-1865-meyer-neues-cl-10", "sh-1853-brockhaus-10-9", "", "", "inferred", "Same sentence for the 1217 expedition ('den man gewöhnlich als den vierten rechnet'), 1202-04 likewise unnumbered; Meyer's Neues Konversations-Lexikon copying Brockhaus's 10th edition. Not compared line by line."),
    ("sh-1866-brockhaus-11-9", "sh-1853-brockhaus-10-9", "", "", "inferred", "Next edition of the same work; same sentences, with L1 6 and Tunis 7 added."),
    ("sh-1909-meyers-6-11", "sh-1890-meyers-4-10", "", "", "inferred", "Next edition of the same work; same sentences ('Der sogen. vierte Kreuzzug', 'den siebenten Kreuzzug zunächst nach Tunis')."),
    ("sh-1807-koch-gemaehlde-de", "", "", "Koch, Tableau des révolutions de l'Europe (Paris: Schoell, 1807), French edition not read", "documented", "German translation of Koch's Tableau (catalog record; translator not named)."),
    ("sh-1847-braconnier-schwab-geographie", "", "", "Braconnier, French original (title and date not identified)", "documented", "Title: 'für Deutsche bearbeitet von Franz Schwab'."),
]

# ---------------------------------------------------------------- frame and work attributes
FR = [
    ("HR01", "h_ref", "Brockhaus", "Conversations-Lexikon / Real-Encyklopädie", "1809, 1817-19, 1824, 1827, 1833-37, 1843-48, 1851-55, 1864-68, 1875-79, 1882-87, 1892-95, 1901-04, 1911 Kleines", "German", "reference", "archive.org (BSB scans; volumes not labelled), zeno.org (1809, 1837, 1911; not reached this session)", "1837-brockhaus-bilder-conversations-lexikon;sh-1853-brockhaus-10-9;sh-1866-brockhaus-11-9;1911-brockhaus-kleines-konversations-lexikon", "partial", "10th (1853) and 11th (1866) read; 1809 and 7th-9th editions (1827-48) not located by volume; 14th ed. 1892 vol. 10 (brockhauskonvers10leip) not indexed for in-book search", "1", "full"),
    ("HR02", "h_ref", "Meyer", "Das große Conversations-Lexicon; Neues Konversations-Lexikon; Meyers Konversations-Lexikon", "1840-55; 1857-60, 1861-67; 3rd 1874-78; 4th 1885-92; 5th 1893-97; 6th 1902-08", "German", "reference", "archive.org", "sh-1865-meyer-neues-cl-10;sh-1890-meyers-4-10;sh-1909-meyers-6-11", "partial", "1865, 1890 (4th), 1909 (6th) read; 1840s and 3rd/5th editions not", "1", "full"),
    ("HR03", "h_ref", "Pierer", "Universal-Lexikon", "1822-36 (1st), 1840-46, 1849-52, 1857-65 (4th), 1867, 1875, 1888-93", "German", "reference", "zeno.org (4th ed. read from a stored copy); archive.org", "1857-pierer-universal-lexikon-4th-ed", "partial", "4th ed. reconfirmed (D 4, F 5, L1 6; C 'gewöhnlich gar nicht gerechnet'); other editions not located", "1", "full"),
    ("HR04", "h_ref", "Herder", "Conversations-Lexikon / Konversations-Lexikon", "1854-57; 1875-79 (2nd); 1902-07 (3rd)", "German", "reference", "zeno.org (1854); archive.org (3rd ed.)", "1854-herder-conversations-lexikon;sh-1905-herder-3-5", "partial", "3rd ed. read; 2nd ed. not located", "1", "full"),
    ("HR05", "h_ref", "Ersch and Gruber", "Allgemeine Encyklopädie der Wissenschaften und Künste", "Sect. 2, entry Kreuzzüge (volume not identified)", "German", "reference", "archive.org; MDZ", "", "not_reached", "Volume with Kreuzzüge not identified (Sect. 2 ran Kreuz- in the 1880s?)", "1", "check"),
    ("HR06", "h_ref", "Rotteck and Welcker", "Staats-Lexikon", "1834-43; 1845-48; 1856-66", "German", "reference", "archive.org", "", "not_reached", "Not searched; Wagener's Staats- und Gesellschafts-Lexikon (1859) has 'Im Jahre 1248 begann der sechste Kreuzzug' (fts snippet, staatsundgesell05wagegoog), not coded", "1", "check"),
    ("HR07", "h_ref", "Wetzer and Welte", "Kirchen-Lexikon", "1847-60; 1882-1903", "German", "reference", "archive.org", "", "not_reached", "Not searched", "1", "check"),
    ("HR08", "h_ref", "Damen; Neuestes Conversationslexikon; Bilder-Atlas", "smaller reference works", "1834-49", "German", "reference", "archive.org; zeno.org", "1834-damen-conversations-lexikon;sh-1835-neuestes-conversationslexikon-4", "partial", "Bilder-Atlas zum Conversations-Lexikon 1849 (10914866bsb) has Louis IX's 'sixth crusade' (snippet), not coded", "2", "sample"),
    ("HS01", "h_school", "German school and Geschichte manuals", "Grundrisse, Leitfäden, Lehrbücher, Tabellen, 1790-1914", "", "German", "school", "archive.org fts (BSB scans)", "sb-de-1834-fiedler-tafeln;sh-1859-assmann-handbuch-2-2;sh-1894-jaeger-weltgeschichte-2;sh-1833-bayerischer-elementarschueler;sh-1895-sickenberger-deutsche-geschichte;sh-1890-welter-hechelmann-auszug;sh-1889-absolutorialaufgaben-bayern-2", "partial", "Found through the ordinal sweep, so biased toward books that number; Ploetz, Pütz, Dittmar, Weber, Dielitz, Eckertz, Stacke, Andrä read only as snippets or earlier", "1", "sample"),
    ("HC01", "h_church", "Catholic and Protestant church histories", "Ritter, Alzog, Hagenbach, Kurtz, Essen, Schmidt, Wilmers", "1826-1914", "German", "church_manual", "archive.org", "sh-1836-ritter-kirchengeschichte-2;sh-1851-ritter-kirchengeschichte-1;sh-1868-alzog-grundriss;sh-1871-essen-handbuechlein", "partial", "Hagenbach (1860-86, 'fünfte Kreuzzug' headings) and Kurtz (1899) seen as snippets only", "1", "sample"),
    ("HK01", "h_scholar", "Wilken; Raumer; Kugler; Röhricht", "scholarly crusade histories", "1807-1898", "German", "high_narrative", "archive.org", "sh-1830-wilken-kreuzzuege-6;1823-friedrich-von-raumer;1880-bernhard-kugler;sh-1891-roehricht-fuenfter-kreuzzug", "partial", "Wilken vol. 6 only; Kugler 1891 ed. (11622942bsb, 'Fünfter Kreuzzug' heading) not re-read; Röhricht's Geschichte der Kreuzzüge im Umriss (1898) not read", "1", "full"),
    ("HT01", "h_transl", "Translations and adaptations from French", "Koch; Saint-Maurice; Braconnier-Schwab; Michaud (Ungewitter)", "1807-1847", "German", "high_narrative", "archive.org", "sh-1807-koch-gemaehlde-de;sh-1826-saint-maurice-kreuzzuege-de-2;sh-1847-braconnier-schwab-geographie;1831-michaud-ungewitter-de", "partial", "German translations of Desmichels or Bouillet not found; not searched by catalog", "1", "full"),
]
WA = [
    ("sh-1807-koch-gemaehlde-de", "HT01", "high_narrative", "general", "unknown", "Sander (Berlin)", "", "Translation"),
    ("sh-1826-saint-maurice-kreuzzuege-de-2", "HT01", "popular", "general", "unknown", "", "", "Translation"),
    ("sh-1830-wilken-kreuzzuege-6", "HK01", "high_narrative", "scholarly", "protestant", "Vogel (Leipzig)", "", "Author Protestant (Berlin university librarian); coded from author"),
    ("sh-1847-braconnier-schwab-geographie", "HT01", "school", "school", "catholic", "Fr. Wagner (Freiburg)", "", "Freiburg Catholic milieu; coded from place and publisher, provisional"),
    ("sh-1836-ritter-kirchengeschichte-2", "HC01", "church_manual", "school;scholarly", "catholic", "", "Ritter", "Catholic theologian (Bonn, Breslau)"),
    ("sh-1851-ritter-kirchengeschichte-1", "HC01", "church_manual", "school;scholarly", "catholic", "Marcus (Bonn)", "Ritter", ""),
    ("sh-1853-brockhaus-10-9", "HR01", "reference", "general", "none_stated", "Brockhaus", "Brockhaus", ""),
    ("sh-1865-meyer-neues-cl-10", "HR02", "reference", "general", "none_stated", "Bibliographisches Institut", "Meyer", ""),
    ("sh-1866-brockhaus-11-9", "HR01", "reference", "general", "none_stated", "Brockhaus", "Brockhaus", ""),
    ("sh-1890-meyers-4-10", "HR02", "reference", "general", "none_stated", "Bibliographisches Institut", "Meyer", ""),
    ("sh-1909-meyers-6-11", "HR02", "reference", "general", "none_stated", "Bibliographisches Institut", "Meyer", ""),
    ("sh-1905-herder-3-5", "HR04", "reference", "general", "catholic", "Herder", "Herder", "Catholic publisher"),
    ("sh-1859-assmann-handbuch-2-2", "HS01", "school", "school", "unknown", "Vieweg", "", ""),
    ("sh-1894-jaeger-weltgeschichte-2", "HS01", "lecture_compendium", "general;school", "protestant", "Velhagen & Klasing", "", "Author a Prussian Gymnasium director; coded from author"),
    ("sh-1903-weiss-weltgeschichte-5", "HS01", "lecture_compendium", "general", "catholic", "Styria", "", "Catholic Graz historian"),
    ("sh-1891-roehricht-fuenfter-kreuzzug", "HK01", "erudite", "scholarly", "protestant", "Wagner (Innsbruck)", "", "Author a Protestant Berlin Gymnasium teacher; coded from author"),
    ("sh-1833-bayerischer-elementarschueler", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1835-neuestes-conversationslexikon-4", "HR08", "reference", "general", "unknown", "", "", "Snippet only"),
    ("sh-1856-geschichte-deutschen-volkes-katholiken", "HS01", "school", "school", "catholic", "", "", "Title: 'von mehreren Katholiken'"),
    ("sh-1895-sickenberger-deutsche-geschichte", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1871-essen-handbuechlein", "HC01", "church_manual", "school", "catholic", "", "", "Author 'Monsgr.'"),
    ("sh-1880-corvin-held-weltgeschichte", "", "popular", "general", "none_stated", "Otto Spamer", "", "Snippet only"),
    ("sh-1868-alzog-grundriss", "HC01", "church_manual", "scholarly", "catholic", "", "Alzog", "Snippet only"),
    ("sh-1889-absolutorialaufgaben-bayern-2", "HS01", "school", "school", "unknown", "", "", "Exam answers; snippet only"),
    ("sh-1890-welter-hechelmann-auszug", "HS01", "school", "school", "catholic", "", "Welter", "Münster Catholic series; snippet only"),
    ("sh-1793-dialogen-vater-sohn", "", "popular", "general", "unknown", "", "", "Snippet only"),
    ("sh-1792-raff-geschichte", "", "school", "school", "unknown", "", "", "Snippet only"),
]

# ---------------------------------------------------------------- search log (corpus, query, filter, hits, examined, added)
FC = "archive.org full-text search (fts), via web-fetch tool"
LOG = [
    (FC, '"fünfte Kreuzzug"', "year 1780-1914", "145", "77 (first page as returned)", "snippets classified; see findings"),
    (FC, '"Fünfter Kreuzzug"', "none (pre-1915 kept)", "227", "60", "snippets classified"),
    (FC, '"sechste Kreuzzug"', "year 1780-1914", "44", "44", "sh-1871-essen-handbuechlein; sh-1880-corvin-held-weltgeschichte; sh-1856-geschichte-deutschen-volkes-katholiken; sh-1895-sickenberger-deutsche-geschichte"),
    (FC, '"sechsten Kreuzzug"', "none (1780-1914 kept)", "108", "60", ""),
    (FC, '"siebente Kreuzzug"', "year 1780-1914", "29", "29", "sh-1890-welter-hechelmann-auszug"),
    (FC, '"achte Kreuzzug"', "year 1780-1914", "4", "4", "sh-1859-assmann-handbuch-2-2"),
    (FC, '"achten Kreuzzug"', "year 1780-1914", "4", "4", "sh-1847-braconnier-schwab-geographie; sh-1793-dialogen-vater-sohn"),
    (FC, '"achter Kreuzzug"', "year 1780-1914", "", "0", "server error; not run"),
    (FC, '"Sechster Kreuzzug"; "siebenten Kreuzzug"; "den vierten Kreuzzug"', "year 1780-1914", "", "0", "server errors; not run"),
    (FC, '"sechsten und letzten Kreuzzug"', "none", "8", "8", "sh-1833-bayerischer-elementarschueler; sh-1835-neuestes-conversationslexikon-4; sh-1792-raff-geschichte"),
    (FC, '"siebenten und letzten Kreuzzug"', "none", "5", "5", "sh-1807-koch-gemaehlde-de; sh-1889-absolutorialaufgaben-bayern-2; sh-1894-jaeger-weltgeschichte-2; sh-1868-alzog-grundriss"),
    (FC, '"vierte Kreuzzug"', "year 1800-1914", "515", "69", "no reference work among the first page"),
    (FC, '"gewöhnlich als den vierten"', "none", "3", "3", "sh-1853-brockhaus-10-9; sh-1866-brockhaus-11-9"),
    (FC, '"sogenannten fünften Kreuzzug"', "none", "3", "3", "Brockhaus 1853; Hessel, Bologna 1910 (not coded)"),
    ("archive.org scrape API", "title Real-Encyklopädie gebildeten Stände; title Konversations-Lexikon 1840-1914; creator Wilken; creator Ritter", "", "c. 120 items", "lists", "volume identification for Brockhaus 1827-48 failed (no volume field)"),
    ("archive.org in-book search (fulltext/inside.php)", "Kreuzzug (and follow-ups) in 17 items", "", "", "17", "the full_text rows of this script"),
    ("zeno.org", "Pierer-1857 Kreuzzüge (stored copy); Meyers-1905, Brockhaus-1809 Kreuzzüge", "", "1 of 3", "1", "robots.txt unreachable for the other two"),
    ("Google Books API", '"fünfte Kreuzzug"', "", "", "0", "quota exhausted (HTTP 429); not reached"),
    ("de.wikisource.org", "MKL1888:Kreuzzüge", "", "", "0", "not reachable through the fetch tool"),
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
    if w["work_id"] == "1857-pierer-universal-lexikon-4th-ed":
        add_note(w, "notes", "Strand H: reread on zeno.org (stored copy): headings Vierter (1217-21), Fünfter (1227-43), Sechster (1248-71); 1202-04 'öfter der vierte genannt, aber ... gewöhnlich gar nicht gerechnet'; Balduin's campaigns 1104-18 'Einige nennen dies den zweiten Kreuzzug'.")
    if w["work_id"] == "sb-de-1834-fiedler-tafeln":
        add_note(w, "notes", "Strand H: still the earliest German Frederick-fifth seven found; the archive.org ordinal sweep 1780-1833 has no 'fünfte Kreuzzug' for Frederick before it.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 2001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, count, ref, ctype, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add((wid, count, ref, ctype, ordinal))
write(DATA / "claims.csv", ccols, claims)

rcols, reasons = read(DATA / "reasons" / "reasons.csv")
rhave = {(r["entry_id"], r["kind"]) for r in reasons}
rn = 101  # r101+ to stay clear of the open Strand G pull request
for wid, kind, target, exps, phrase, ver, note in REASONS:
    if (wid, kind) in rhave:
        continue
    while f"r{rn}" in {r["reason_id"] for r in reasons}:
        rn += 1
    w = WV[wid]
    reasons.append(dict(reason_id=f"r{rn}", year=w["year_sort"], work=w["work"], author=w["author"], language="de", entry_id=wid, kind=kind, target=target,
                        expeditions_affected=exps, phrase=phrase, verification=ver, source="Strand H", notes=note))
write(DATA / "reasons" / "reasons.csv", rcols, reasons)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SH = DATA / "strand_h"
SH.mkdir(exist_ok=True)
fcols = ["frame_id", "frame", "author", "work", "editions_targeted", "language", "register_provisional", "where_available", "existing_work_ids", "status", "notes", "tier", "read_plan"]
write(SH / "frame.csv", fcols, [dict(zip(fcols, r)) for r in FR])
acols = ["work_id", "frame_id", "register", "audience", "confession", "publisher", "series", "notes"]
write(SH / "work_attrs.csv", acols, [dict(zip(acols, r)) for r in WA])

lc, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:  # append: some older rows are ragged
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
