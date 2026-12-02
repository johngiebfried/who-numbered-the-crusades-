"""Strand C blind sweep of 2 December 2026: new works, claims, agents and reasons.

The sweep searched the signature strings (sixth / eighth crusade, eight crusades, in French, English,
German, Italian and Spanish, with long-s and OCR spellings) in two full-text corpora for 1750-1822:
archive.org (full-text search API) and the Munich Digitization Center (MDZ search API). Every pre-1823
hit was triaged; the works below are those whose count was read and is not already in works.csv.
Beck 1790, already in the record from a search highlight, is read in full and corrected.

Rerunnable: rows and claims already present are skipped. Then run derive_from_claims.py,
d2_analyses.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-02", "Claude"
SRC = "strand_c"
FRAME = "strand_c_sweep"

# ---------------------------------------------------------------- works
# Only the fields that carry information; the rest are blank. Slot columns are derived from claims.
WORKS = [
    dict(work_id="sc-1774-eon-loisirs", label="Chevalier d'Éon, Les loisirs du chevalier d'Éon, vol. 3",
         author="Charles d'Éon de Beaumont", work="Les loisirs du chevalier d'Éon de Beaumont, sur divers sujets importans d'administration",
         year_label="1774", year_sort="1774", place_publisher="Amsterdam", volume="3", pages="107-114",
         language="French", tradition="France", genre="Church and national history", enumerates="partial",
         numbering_shorthand="H6 4, C 5, CH 6", organized_by="numbered sections", scheme_family="other",
         signature_match="no", differing_slots="C,D,F,L1,L2",
         how_verified="archive.org djvu text (browser); lesloisirsduchev03eond", url="https://archive.org/details/lesloisirsduchev03eond",
         verification_level="full_text",
         notes="Ecclesiastical-history digression with headed sections PREMIERE to SIXIEME CROISADE. The sixth is the Children's Crusade (1212), the only count in the record that numbers it. Opens 'la dernière commença en 1255'. Read to the sixth only; the sections after it not read. The 1772 Brussels Académie Mémoires hit with the same headings (mmoiresdelacad1217acad) is a misdated archive.org item and not used."),
    dict(work_id="sc-1780-mosheim-schlegel-tafeln", label="Mosheim, Vollständige Kirchengeschichte, ed. Schlegel, vol. 4, chronological tables",
         author="Johann Lorenz von Mosheim; ed. and tr. Johann Rudolph Schlegel",
         work="Vollständige Kirchengeschichte des Neuen Testaments, vol. 4 (chronologische Tabellen)",
         year_label="1780", year_sort="1780", place_publisher="Heilbronn and Rothenburg ob der Tauber: Eckebrecht", volume="4",
         pages="tables (MDZ bsb10026432, canvases 772-774)", language="German", tradition="Germany", genre="Church and national history",
         enumerates="yes", numbering_shorthand="H6 4, D 6, L1 7, L2 8", organized_by="chronological table",
         scheme_family="moreri_eight_variant", signature_match="no", differing_slots="C,D,F",
         how_verified="MDZ page OCR (browser)", url="https://www.digitale-sammlungen.de/en/view/bsb10026432",
         verification_level="full_text",
         notes="Schlegel's synchronistic tables, not Mosheim's text. The fifth is not printed in the table; 1228 Frederick II appears in the emperors' column without a number. Moréri slots with the sixth at 1217. Copies bsb11684851 and bsb10026443 have the same tables."),
    dict(work_id="sc-1790-sartori-abriss", label="Anselm Sartori (ed.), Abriß der Allgemeinen Kirchengeschichte, vol. 6",
         author="Anselm Sartori OSB (ed.)", work="Abriß der Allgemeinen Kirchengeschichte, vol. 6 (das eilfte Jahrhundert)",
         year_label="1790", year_sort="1790", place_publisher="Augsburg: Wolff", volume="6", pages="135-173 (Kreuzzüge oder heilige Kriege)",
         language="German", tradition="Germany", genre="Church and national history", enumerates="yes",
         numbering_shorthand="H6 4, C 5, D 6, L1 7, L2 8", organized_by="numbered sections",
         scheme_family="moreri_eight_variant", signature_match="no", differing_slots="C,D,F,L1,L2",
         how_verified="MDZ page OCR (browser); headings read in full", url="https://www.digitale-sammlungen.de/en/view/bsb11344729",
         verification_level="full_text",
         notes="Catholic church history (Ettenheimmünster). Headed sections 'Erster' to 'Achter Kreuzzug im Jahre Christi 1270'; the sixth is dated 1216 and Frederick II has no section. Volume 7 (1792) refers back to 'dem Artikel: achter Kreuzzug'. Copies bsb10022836, bsb11285651, bsb11339807, bsb11684916."),
    dict(work_id="sc-1790-gregory-christian-church", label="George Gregory, An History of the Christian Church, vol. 2",
         author="George Gregory", work="An History of the Christian Church, from the Earliest Periods to the Present Time",
         year_label="1790", year_sort="1790", place_publisher="London", volume="2", pages="chapter contents, thirteenth century, ch. I",
         language="English", tradition="Britain", pub_country="England", genre="Church and national history", enumerates="partial",
         numbering_shorthand="C 4, F 5, L1 6", organized_by="chapter contents",
         scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="F,L1",
         how_verified="archive.org djvu text (browser); chapter contents only",
         url="https://archive.org/details/bim_eighteenth-century_an-history-of-the-christ_gregory-g-george_1790_2",
         verification_level="full_text",
         notes="Chapter argument: 'Fourth Crusade—Conquest of Constantinople by the Crusaders—Fifth Crusade under Frederic II.—Sixth Crusade under Lewis IX.' Same in the 1795 edition. C 4 with F 5 places the row in frederick_fifth_seven (codebook rule), thirty years before the Paris programme of 1820. The chapter text and Louis IX's second crusade not read. The narrative Gregory follows (Du Pin, Jortin, Mosheim are cited on the same pages) not established."),
    dict(work_id="sc-1792-cronologia-crociate", label="Cronologia delle crociate (Naples, 1792)",
         author="[anonymous]", work="Cronologia delle crociate dedicata a S. E. il cavaliere D. Giovanni Acton",
         year_label="1792", year_sort="1792", place_publisher="Naples: Vincenzo Orsini",
         pages="Parte prima, §§ I-VIII", language="Italian", tradition="Italy", genre="History", enumerates="yes",
         numbering_shorthand="H6 4, C 5, D 6, L1 7, L2 8", organized_by="numbered sections",
         scheme_family="moreri_eight_variant", signature_match="no", differing_slots="C,D,F,L1,L2",
         how_verified="archive.org djvu text (browser)", url="https://archive.org/details/bub_gb_lFmhlxOqVGEC",
         verification_level="full_text",
         notes="Sections by crusade with start and end years, after Fleury and Echard. Fourth 1195-1197 (Celestine III); fifth 1198-1212; sixth 1213-1217 (Andrew II), kept apart from the fifth on purpose (reason r44); seventh 1244-1250, 'la prima di S. Luigi'; eighth 1267-1270, 'seconda di S. Luigi'. Frederick II has no section. 'Otto crociate' is the book's own total; a second part counts crusades against Albigensians and others."),
    dict(work_id="sc-1796-krause-begebenheiten", label="J. C. Krause, Geschichte der wichtigsten Begebenheiten des heutigen Europa, vol. 4, pt. 3",
         author="Johann Christoph Krause (continuing Julius August Remer)",
         work="Geschichte der wichtigsten Begebenheiten des heutigen Europa, vol. 4, pt. 3",
         year_label="1796", year_sort="1796", place_publisher="Halle: Hemmerde und Schwetschke", volume="4.3",
         pages="349-365 and index", language="German", tradition="Germany", genre="History", enumerates="yes",
         numbering_shorthand="C 4, D 5, F 6, L1 7, L2 7", organized_by="numbered sections",
         scheme_family="near_modern", signature_match="near_modern", differing_slots="L2",
         how_verified="MDZ page OCR (browser), canvases 345-385 and index", url="https://www.digitale-sammlungen.de/en/view/bsb11248746",
         verification_level="full_text",
         notes="Modern slots 4-6 in a Halle handbook for schoolmasters, 26 years before Desmichels. Both of Louis IX's crusades are 'seventh': the margin of §27 (1248) reads 'letzter', the index 'letzter (eigentlich siebender) Kreuzzug 354', and the 1270 crusade is 'siebenter Kreuzzug (letzter) 365' with 'dem siebenten Kreuzzuge noch einige Zeilen widmen'. A footnote at §25 says the account has so far followed Gibbon chiefly. Henry VI not numbered in the pages read."),
    dict(work_id="sc-1812-dippoldt-skizzen", label="Hans Carl Dippoldt, Skizzen der allgemeinen Geschichte, vol. 2",
         author="Hans Carl Dippoldt", work="Skizzen der allgemeinen Geschichte: Vorlesungen gehalten in Danzig im Winter 1811",
         year_label="1812", year_sort="1812", place_publisher="Berlin: Hitzig", volume="2", pages="MDZ canvases 123-125",
         language="German", tradition="Germany", genre="History", enumerates="yes",
         numbering_shorthand="C 4, D 5, F 6", organized_by="narrative",
         scheme_family="near_modern", signature_match="near_modern", differing_slots="L1,L2",
         how_verified="MDZ page OCR (browser)", url="https://www.digitale-sammlungen.de/en/view/bsb10031693",
         verification_level="full_text",
         notes="Public lectures, Danzig, winter 1811; published after the author's death. Koch's slots 4-6 in running prose; Louis IX's two crusades told without numbers."),
    dict(work_id="sc-1817-marchangy-gaule-poetique", label="Marchangy, La Gaule poétique (1817), note",
         author="Louis-Antoine-François de Marchangy", work="La Gaule poétique, ou l'histoire de France considérée dans ses rapports avec la poésie",
         year_label="1817", year_sort="1817", place_publisher="Paris", language="French", tradition="France", genre="History",
         enumerates="partial", numbering_shorthand="L2 8", organized_by="note",
         scheme_family="stated_only", signature_match="no",
         how_verified="MDZ search snippet and page OCR (browser); bsb10094147", url="https://www.digitale-sammlungen.de/en/view/bsb10094147",
         verification_level="full_text",
         notes="A footnote: eight crusades, the first in 1095, the eighth ending with Saint Louis's death in 1270. No other ordinal in the volume read around it (canvases 140-200)."),
    dict(work_id="sc-1819-vater-tafeln", label="J. S. Vater, Synchronistische Tafeln der Kirchengeschichte",
         author="Johann Severin Vater", work="Synchronistische Tafeln der Kirchengeschichte",
         year_label="1819", year_sort="1819", place_publisher="Halle: Buchhandlung des Hallischen Waisenhauses",
         pages="MDZ canvases 113-114", language="German", tradition="Germany", genre="Church and national history", enumerates="yes",
         numbering_shorthand="H6 4, D 5, F 6", organized_by="chronological table",
         scheme_family="other", signature_match="no", differing_slots="C,L1,L2",
         how_verified="MDZ page OCR (browser)", url="https://www.digitale-sammlungen.de/en/view/bsb10939591",
         verification_level="full_text",
         notes="Henry VI's expedition fourth, so the 1202 expedition drops out of the count; D 5 (1217) and F 6 (1228) as in Koch. OCR of the H6 cell is garbled. Copy bsb11438734 the same."),
    dict(work_id="sc-1820-giroud-beautes-croisades", label="P.-F.-F.-J. Giroud, Beautés de l'histoire des croisades",
         author="Pierre-François-Félix-Joseph Giroud", work="Beautés de l'histoire des croisades et des différens ordres religieux et militaires",
         year_label="1820", year_sort="1820", place_publisher="Paris: A. Eymery", language="French", tradition="France",
         genre="Popular history (juvenile)", enumerates="yes", numbering_shorthand="H6 4, C 5, D+F+B 6, L1 7, L2 8",
         organized_by="headings and table of contents", scheme_family="moreri_eight", signature_match="no",
         differing_slots="C,D,F,L1,L2",
         how_verified="archive.org djvu text (browser)", url="https://archive.org/details/beautsdelhistoi00girogoog",
         verification_level="full_text",
         notes="The Moréri eight in a popular crusade history two years before Desmichels. The sixth 'embrasse un espace de vingt-cinq ans' from the Lateran Council to Theobald and Richard of Cornwall."),
    dict(work_id="sc-1821-prezziner-storia-chiesa", label="Giovanni Prezziner, Storia della chiesa, vol. 6",
         author="Giovanni Prezziner", work="Storia della chiesa dalla promulgazione del Vangelo fino all'anno 1818, vol. 6",
         year_label="1821", year_sort="1821", place_publisher="Florence: Ciardetti", volume="6", pages="191-256 and index",
         language="Italian", tradition="Italy", genre="Church and national history", enumerates="yes",
         numbering_shorthand="C 4, D 5, F 6, L1 7", organized_by="index",
         scheme_family="near_modern", signature_match="near_modern", differing_slots="L2",
         how_verified="MDZ page OCR (browser)", url="https://www.digitale-sammlungen.de/en/view/bsb10026912",
         verification_level="full_text",
         notes="Koch's seven in Florence, 1821. The fifth and seventh are named in the text; the fourth and sixth in the index, the sixth at p. 209, where Frederick II lands at Acre. The 1270 crusade is told without a number and called the last; Edward ('Odoardo') unnumbered."),
    dict(work_id="sc-1802-beck-anleitung", label="C. D. Beck, Anleitung zur Kenntniß der allgemeinen Welt- und Völker-Geschichte, vol. 3",
         author="Christian Daniel Beck", work="Anleitung zur Kenntniß der allgemeinen Welt- und Völker-Geschichte für Studirende, vol. 3",
         year_label="1802", year_sort="1802", place_publisher="Leipzig: Weidmann", volume="3", pages="MDZ canvas 377",
         language="German", tradition="Germany", genre="History", enumerates="partial", numbering_shorthand="F 5 or 6 (reported)",
         organized_by="narrative", scheme_family="", signature_match="",
         how_verified="MDZ page OCR (browser)", url="https://www.digitale-sammlungen.de/en/view/bsb10031038",
         verification_level="full_text",
         notes="Twelve years after his Entwurf numbered Frederick II's crusade seventh, Beck reports that it is given as the fifth or the sixth, citing Gibbon (reason r43). His own count in this volume not read."),
]
for w in WORKS:
    w.setdefault("source_tables", "")
    w.update(census_frame=FRAME, research_pass=SRC, checked_on=TODAY, title_page_checked=w.get("title_page_checked", "no"))

# ---------------------------------------------------------------- claims
# (work_id, count, expedition_id, claim_type, ordinal, phrase, locator, extras)
CL = [
    ("sc-1774-eon-loisirs", "main", "E1", "ordinal", "1", "PREMIERE CROISADE", "p. 107 (archive.org djvu text)", {}),
    ("sc-1774-eon-loisirs", "main", "E2", "ordinal", "2", "SECONDE CROISADE. Elle fut très malheureuse", "archive.org djvu text", {}),
    ("sc-1774-eon-loisirs", "main", "E3", "ordinal", "3", "TROISIEME CROISADE. Saladin ayant remporté", "archive.org djvu text", {}),
    ("sc-1774-eon-loisirs", "main", "H6", "ordinal", "4", "QUATRIEME CROISADE. Elle dut sa naissance & ses progrès au zèle de l'empereur Henri VI", "p. 113 (archive.org djvu text)", {}),
    ("sc-1774-eon-loisirs", "main", "C", "ordinal", "5", "CINQUIEME CROISADE. Ce fut un nommé Fouques curé de Neuilli", "p. 113 (archive.org djvu text)", {}),
    ("sc-1774-eon-loisirs", "main", "CH", "ordinal", "6", "SIXIEME CROISADE. Si cette sixième croisade fut très malheureuse ... une infinité de jeunes gens", "p. 114 (archive.org djvu text)", {}),

    ("sc-1780-mosheim-schlegel-tafeln", "main", "H6", "ordinal", "4", "Vierter Kreuzzug unter Heinrich VI.", "canvas 772 (MDZ bsb10026432)", {}),
    ("sc-1780-mosheim-schlegel-tafeln", "main", "D", "ordinal", "6", "1217. Sechster Kreuzzug.", "canvas 773", {}),
    ("sc-1780-mosheim-schlegel-tafeln", "main", "F", "unnumbered", "", "1228. Erobert Jerusalem und wird König daselbst", "canvas 773 (emperors' column)", {}),
    ("sc-1780-mosheim-schlegel-tafeln", "main", "L1", "ordinal", "7", "1249. Siebenter Kreuzzug unter Anführung Ludwigs IX. oder des Heiligen", "canvas 773", {}),
    ("sc-1780-mosheim-schlegel-tafeln", "main", "L2", "ordinal", "8", "Achter Kreuzzug Ludwig IX.", "canvas 774", {}),

    ("sc-1790-sartori-abriss", "main", "E1", "ordinal", "1", "Erster Kreuzzug", "p. 135 (MDZ bsb11344729, canvas 145)", {}),
    ("sc-1790-sartori-abriss", "main", "E2", "ordinal", "2", "Zweiter Kreuzzug im Jahre Christi 1147", "canvas 154", {}),
    ("sc-1790-sartori-abriss", "main", "E3", "ordinal", "3", "Dritter Kreuzzug im Jahre Christi 1189", "canvas 159", {}),
    ("sc-1790-sartori-abriss", "main", "H6", "ordinal", "4", "Vierter Kreuzzug im Jahre Christi 1195", "canvas 165", {}),
    ("sc-1790-sartori-abriss", "main", "C", "ordinal", "5", "Fünfter Kreuzzug. im Jahre Christi 1202", "p. 159 (canvas 169)", {}),
    ("sc-1790-sartori-abriss", "main", "D", "ordinal", "6", "Sechster Kreuzzug im Jahre Christi 1216", "p. 165 (canvas 175)", {}),
    ("sc-1790-sartori-abriss", "main", "L1", "ordinal", "7", "Siebender Kreuzzug im Jahre Christi 1248", "p. 169 (canvas 179)", {}),
    ("sc-1790-sartori-abriss", "main", "L2", "ordinal", "8", "Achter Kreuzzug im Jahre Christi 1270", "canvas 183", {}),

    ("sc-1790-gregory-christian-church", "main", "C", "ordinal", "4", "Fourth Crusade—Conquest of Constantinople by the Crusaders", "vol. 2, ch. I (13th century), argument (archive.org djvu text)", {}),
    ("sc-1790-gregory-christian-church", "main", "F", "ordinal", "5", "Fifth Crusade under Frederic II.", "vol. 2, ch. I, argument", {}),
    ("sc-1790-gregory-christian-church", "main", "L1", "ordinal", "6", "Sixth Crusade under Lewis IX. of France", "vol. 2, ch. I, argument", {}),
    ("sc-1790-gregory-christian-church", "main", "D", "absent", "", "Rome still continued to animate the languishing zeal of the European princes ... a new expedition undertaken; which was to be commanded by the Emperor Frederic II.", "vol. 2, ch. I, text after the 1202-04 section (archive.org djvu text)", {"notes": "Damietta and Andrew II not mentioned between the Fourth and Frederick II's expedition"}),
    ("sc-1790-gregory-christian-church", "main", "L2", "unnumbered", "", "He therefore resolved upon a new expedition ... Lewis was the last of the European princes who embarked in the holy war", "vol. 2, ch. I, text (archive.org djvu text)", {}),

    ("sc-1792-cronologia-crociate", "main", "E1", "ordinal", "1", "Dell'origine, e del progresso della prima Crociata", "§ I (archive.org djvu text)", {}),
    ("sc-1792-cronologia-crociate", "main", "E2", "ordinal", "2", "lo costituì Commissario di quella seconda crociata", "§ II", {}),
    ("sc-1792-cronologia-crociate", "main", "E3", "ordinal", "3", "La terza crociata cominciò nell'anno 1187", "§ III", {}),
    ("sc-1792-cronologia-crociate", "main", "H6", "ordinal", "4", "La quarta crociata cominciò nell'anno 1195. e terminò nell'anno 1197", "§ IV", {}),
    ("sc-1792-cronologia-crociate", "main", "C", "ordinal", "5", "La quinta crociata fu sotto l'Imperio di Alessio III ... principiò dall'1198 e proseguì fino all'anno 1212", "§ V", {}),
    ("sc-1792-cronologia-crociate", "main", "D", "ordinal", "6", "La sesta crociata cominciò ... nell'anno 1213, e proseguì fino all'anno 1217", "§ VI, p. 54", {}),
    ("sc-1792-cronologia-crociate", "main", "L1", "ordinal", "7", "La settima crociata, che si dice la prima di S. Luigi Re di Francia, principiò nell'anno 1244", "§ VII, p. 60", {}),
    ("sc-1792-cronologia-crociate", "main", "L2", "ordinal", "8", "L'Ottava crociata fu nell'anno 1267, e terminò nel 1270", "§ VIII", {}),
    ("sc-1792-cronologia-crociate", "main", "", "total", "8", "Oltre di queste otto crociate", "after § VIII", {}),

    ("sc-1796-krause-begebenheiten", "main", "C", "ordinal", "4", "die sonderbare Wendung, welche der vierte Kreuzzug mit der Eroberung Constantinopels nahm", "p. 351 (MDZ bsb11248746, canvas 363)", {}),
    ("sc-1796-krause-begebenheiten", "main", "D", "ordinal", "5", "Auf dem lateranischen Concilium 1215 glaubte er einen fünften Kreuzzug anordnen zu können ... Andreas von Ungarn (1217)", "p. 351 (canvas 363)", {}),
    ("sc-1796-krause-begebenheiten", "main", "F", "ordinal", "6", "26. sechster [margin] ... Kaiser Friedrich II sollte freylich wohl der Lage der Dinge eine andre Wendung gegeben haben", "p. 353, §26 and margin (canvas 365); index 'sechster Kreuzzug 353'", {}),
    ("sc-1796-krause-begebenheiten", "main", "L1", "ordinal", "7", "letzter (eigentlich siebender) Kreuzzug 354", "index; p. 354, §27 margin 'letzter' (canvas 366)", {"label": "last"}),
    ("sc-1796-krause-begebenheiten", "main", "L2", "ordinal", "7", "siebenter Kreuzzug (letzter) 365; müssen wir dem siebenten Kreuzzuge noch einige Zeilen widmen. Ludwig IX", "index; p. 365 (canvas 377)", {"label": "last"}),

    ("sc-1812-dippoldt-skizzen", "main", "E2", "ordinal", "2", "bewog Ludwig den siebenten und Kaiser Konrad den dritten zum zweiten Kreuzzug", "canvas 123 (MDZ bsb10031693)", {}),
    ("sc-1812-dippoldt-skizzen", "main", "E3", "ordinal", "3", "Den dritten machte die Eroberung von Jerusalem durch Saladin", "canvas 123", {}),
    ("sc-1812-dippoldt-skizzen", "main", "C", "ordinal", "4", "Merkwürdig war der vierte Kreuzzug, wo die Helden, an deren Spitze der Markgraf Bonifaz von Montferrat stand", "canvas 123", {}),
    ("sc-1812-dippoldt-skizzen", "main", "D", "ordinal", "5", "zum fünften Kreuzzug auf, durch welchen König Andreas von Ungarn ... wenig bezweckten", "canvas 124", {}),
    ("sc-1812-dippoldt-skizzen", "main", "F", "ordinal", "6", "Zu dem sechsten Kreuzzug entschloß sich Kaiser Friedrich der zweite", "canvas 124", {}),
    ("sc-1812-dippoldt-skizzen", "main", "L1", "unnumbered", "", "hatte, zur Sühne für eine Blutschuld, einen Kreuzzug gelobt", "canvas 124", {}),
    ("sc-1812-dippoldt-skizzen", "main", "L2", "unnumbered", "", "Tunis im Jahre 1270", "canvas 125", {}),

    ("sc-1817-marchangy-gaule-poetique", "main", "", "total", "8", "On compte huit Croisades", "note (MDZ bsb10094147, canvas 162)", {}),
    ("sc-1817-marchangy-gaule-poetique", "main", "L2", "ordinal", "8", "la huitième se termina par la mort de saint Louis, en 1270", "note (canvas 162)", {}),

    ("sc-1819-vater-tafeln", "main", "H6", "ordinal", "4", "Vierter [Haupt-]Kreuzzug ... HEINRICH VI.", "canvas 113 (MDZ bsb10939591); OCR garbled", {}),
    ("sc-1819-vater-tafeln", "main", "D", "ordinal", "5", "1217. Fünfter Kreuzzug.", "canvas 114", {}),
    ("sc-1819-vater-tafeln", "main", "F", "ordinal", "6", "1228. Sechster Kreuzzug.", "canvas 114", {}),

    ("sc-1820-giroud-beautes-croisades", "main", "E1", "ordinal", "1", "Pierre-l'Hermite prêche la première croisade", "table des matières (archive.org djvu text)", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "E2", "ordinal", "2", "Cette seconde croisade fut beaucoup plus malheureuse que la première", "p. 151", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "E3", "ordinal", "3", "Troisième croisade. Mort de Frédéric Barberousse", "table des matières, p. 193", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "H6", "ordinal", "4", "Quatrième croisade. Les Allemands rompent la trêve conclue par Richard avec Saladin", "heading and table, p. 215", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "C", "ordinal", "5", "Innocent III fait prêcher la cinquième croisade", "table des matières", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "D", "ordinal", "6", "Sixième croisade ordonnée par le concile général de Latran. Expédition d'André II, roi de Hongrie", "table des matières, p. 241", {"shared_with": "F;B"}),
    ("sc-1820-giroud-beautes-croisades", "main", "F", "ordinal", "6", "aussi cette sixième croisade n'eut aucun résultat important ... Frédéric II", "text", {"shared_with": "D;B"}),
    ("sc-1820-giroud-beautes-croisades", "main", "B", "ordinal", "6", "La sixième croisade, qui embrasse un espace de vingt-cinq ans, se termina par le voyage ... de Thibaut IV", "text", {"shared_with": "D;F"}),
    ("sc-1820-giroud-beautes-croisades", "main", "L1", "ordinal", "7", "Publication de la septième croisade. Départ de saint Louis", "heading", {}),
    ("sc-1820-giroud-beautes-croisades", "main", "L2", "ordinal", "8", "Clément IV, firent prêcher la huitième croisade par toute l'Europe", "text", {}),

    ("sc-1821-prezziner-storia-chiesa", "main", "E2", "ordinal", "2", "seconda Crociata pe' Luoghi santi 64", "index (MDZ bsb10026912, canvas 334)", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "E3", "ordinal", "3", "terza Crociata pe' Luoghi santi 102", "index", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "C", "ordinal", "4", "quarta Crociata e fondazione dell'impero latino a Costantinopoli 146", "index", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "D", "ordinal", "5", "la quinta Crociata, che intraprendevasi per l'oriente ... Andrea re d'Ungheria", "p. 191 (canvas 195)", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "F", "ordinal", "6", "sesta Crociata 209. 237", "index; p. 209 (canvas 213): Frederick II lands at Acre", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "L1", "ordinal", "7", "avrebbe aggrandita la settima Crociata", "p. 240 (canvas 244); index 'settima Crociata 239'", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "L2", "unnumbered", "", "è memoranda quella intrapresa da Lodovico IX ... l'ultima fu che s'intraprese", "pp. 255-256 (canvases 259-260)", {}),
    ("sc-1821-prezziner-storia-chiesa", "main", "E", "unnumbered", "", "Odoardo principe ereditario d'Inghilterra ... come crocesignato", "p. 256 (canvas 260)", {}),

    ("sc-1802-beck-anleitung", "reported", "F", "ordinal", "5", "Man giebt dieß als den fünften, auch wohl sechsten, Kreuzzug an", "canvas 377 (MDZ bsb10031038)", {}),
    ("sc-1802-beck-anleitung", "reported", "F", "ordinal", "6", "Man giebt dieß als den fünften, auch wohl sechsten, Kreuzzug an", "canvas 377 (MDZ bsb10031038)", {}),

    # Beck 1790, read in full: the record had H6 4 and C 5 from a search highlight
    ("sb-de-1790-beck-entwurf", "main", "E1", "ordinal", "1", "Erster Kreuzzug 1096. Gottfried von Bouillon", "p. 19 (MDZ bsb10582876)", {}),
    ("sb-de-1790-beck-entwurf", "main", "E2", "ordinal", "2", "Zweyte Cruciate. Ludwig VII.", "p. 19", {}),
    ("sb-de-1790-beck-entwurf", "main", "E3", "ordinal", "3", "Dritter Kreuzzug 1189. ff. Kaiser Friedrich I.", "p. 19", {}),
    ("sb-de-1790-beck-entwurf", "main", "H6", "ordinal", "4", "Vierter Kreuzzug von Deutschen 1196", "p. 20", {}),
    ("sb-de-1790-beck-entwurf", "main", "C", "ordinal", "5", "Fünfter Kreuzzug französischer Ritter und Venetianer 1202", "p. 20", {}),
    ("sb-de-1790-beck-entwurf", "main", "CH", "unnumbered", "", "Nachspiel eines Kreuzzugs von Kindern 1212", "p. 21", {}),
    ("sb-de-1790-beck-entwurf", "main", "D", "ordinal", "6", "Sechste Cruciate. Andreas, K. von Ungarn. Wilhelm, Graf von Holland", "p. 21", {}),
    ("sb-de-1790-beck-entwurf", "main", "F", "ordinal", "7", "Siebenter Kreuzzug. Kaiser Friedrich II. excommunicirt 1228", "p. 21", {}),
    ("sb-de-1790-beck-entwurf", "main", "B", "ordinal", "8", "Achter Kreuzzug. Theobald, Kön. von Navarra. Richard, Graf von Cornwall", "p. 21", {}),
    ("sb-de-1790-beck-entwurf", "main", "L1", "ordinal", "9", "Neunter Kreuzzug. Ludwig IX. Kön. von Frankreich 1248., gefangen 1250", "p. 21", {"shared_with": "L2"}),
    ("sb-de-1790-beck-entwurf", "main", "L2", "ordinal", "9", "Sein Zug gegen Tunis 1270", "p. 21, under the ninth", {"shared_with": "L1"}),
]

REASONS = [
    dict(reason_id="r43", year="1802", work="Anleitung zur Kenntniß der allgemeinen Welt- und Völker-Geschichte, vol. 3",
         author="Christian Daniel Beck", language="de", entry_id="sc-1802-beck-anleitung", kind="alternative_reckoning",
         target="fifth; sixth", expeditions_affected="F",
         phrase="Man giebt dieß als den fünften, auch wohl sechsten, Kreuzzug an", verification="full_text",
         source="MDZ bsb10031038, canvas 377",
         notes="On Frederick II's crusade, citing Gibbon X. 365. Beck's own Entwurf (1790) had numbered it seventh."),
    dict(reason_id="r44", year="1792", work="Cronologia delle crociate", author="[anonymous]", language="it",
         entry_id="sc-1792-cronologia-crociate", kind="alternative_reckoning", target="fifth+sixth", expeditions_affected="C;D",
         phrase="Gli scrittori uniscono la quinta crociata colla sesta", verification="full_text",
         source="archive.org bub_gb_lFmhlxOqVGEC, § V",
         notes="The compiler keeps the sixth (1213-1217) apart because he writes a chronology: 'noi che scriviamo una cronologia delle crociate'."),
]

AGENTS = [
    ("eon-de-beaumont-charles", "Charles d'Éon de Beaumont"), ("schlegel-johann-rudolph", "Johann Rudolph Schlegel"),
    ("sartori-anselm", "Anselm Sartori"), ("gregory-george", "George Gregory"), ("krause-johann-christoph", "Johann Christoph Krause"),
    ("remer-julius-august", "Julius August Remer"), ("dippoldt-hans-carl", "Hans Carl Dippoldt"),
    ("marchangy-louis-antoine-francois", "Louis-Antoine-François de Marchangy"), ("vater-johann-severin", "Johann Severin Vater"),
    ("giroud-pierre-francois", "Pierre-François-Félix-Joseph Giroud"), ("prezziner-giovanni", "Giovanni Prezziner"),
]
WORK_AGENTS = [
    ("sc-1774-eon-loisirs", "eon-de-beaumont-charles", "author"),
    ("sc-1780-mosheim-schlegel-tafeln", "von-mosheim-johann-lorenz", "author"),
    ("sc-1780-mosheim-schlegel-tafeln", "schlegel-johann-rudolph", "editor"),
    ("sc-1790-sartori-abriss", "sartori-anselm", "editor"),
    ("sc-1790-gregory-christian-church", "gregory-george", "author"),
    ("sc-1796-krause-begebenheiten", "krause-johann-christoph", "author"),
    ("sc-1796-krause-begebenheiten", "remer-julius-august", "author"),
    ("sc-1812-dippoldt-skizzen", "dippoldt-hans-carl", "author"),
    ("sc-1817-marchangy-gaule-poetique", "marchangy-louis-antoine-francois", "author"),
    ("sc-1819-vater-tafeln", "vater-johann-severin", "author"),
    ("sc-1820-giroud-beautes-croisades", "giroud-pierre-francois", "author"),
    ("sc-1821-prezziner-storia-chiesa", "prezziner-giovanni", "author"),
    ("sc-1802-beck-anleitung", "beck-christian-daniel", "author"),
]
CITATIONS = [  # Krause says he follows Gibbon; Beck 1802 cites Gibbon
    ("sc-1796-krause-begebenheiten", "follows", "says the account has so far followed Gibbon chiefly",
     "footnote at §25, p. 349 (MDZ canvas 361): 'Bisher bin ich vorzüglich Gibbons ...'"),
    ("sc-1802-beck-anleitung", "cites", "cited for the statement that Frederick II's crusade is given as fifth or sixth",
     "'Gibbon X. 365' (MDZ canvas 377)"),
]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
nw = 0
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
        nw += 1
for w in works:  # Beck 1790 read in full
    if w["work_id"] == "sb-de-1790-beck-entwurf" and w["verification_level"] != "full_text":
        w.update(verification_level="full_text", enumerates="yes", scheme_family="other", signature_match="no",
                 numbering_shorthand="H6 4, C 5, D 6, F 7, B 8, L1+L2 9", differing_slots="C,D,F,L1,L2",
                 how_verified="MDZ page OCR (browser), pp. 19-21", url="https://www.digitale-sammlungen.de/en/view/bsb10582876",
                 place_publisher="Leipzig: Weidmann", pages="19-21", highest_ordinal="9", checked_on=TODAY,
                 notes=w["notes"] + " | [2026-12-02] Read in full (MDZ bsb10582876): the count runs on to a ninth, D 6, F 7, B 8, "
                       "L1 9 with Tunis under it; formerly coded moreri_eight from the first two slots. A nine with the Barons' "
                       "Crusade eighth; no code fits ('other'). Beck's Anleitung (1802) reports Frederick's crusade as fifth or sixth (r43).")
for w in works:  # Gregory 1790: chapter text read the same day
    if w["work_id"] == "sc-1790-gregory-christian-church" and w["scheme_family"] == "frederick_fifth_seven":
        w.update(scheme_family="other", enumerates="yes", numbering_shorthand="C 4, F 5, L1 6",
                 differing_slots="D,F,L1,L2", pages="ch. I (13th century): argument and text",
                 how_verified="archive.org djvu text (browser); chapter argument and text",
                 notes="Chapter argument: 'Fourth Crusade—Conquest of Constantinople by the Crusaders—Fifth Crusade under Frederic II.—Sixth Crusade under Lewis IX.' Same in the 1795 edition. The text, read the same day, numbers nothing: it never mentions Damietta or Andrew II, calls Frederick's crusade 'a new expedition' and Louis IX's of 1270 'a new expedition', and ends 'Lewis was the last of the European princes who embarked in the holy war'. The six is the narrative's sequence counted in the argument, not a seven with Frederick fifth: Damietta is absent, not merged or set aside, and Tunis has no number. Coded other (first coded frederick_fifth_seven by the C 4 + F 5 rule from the argument alone). Gibbon is cited for the 1204 revolution; the argument's wording not found in any other pre-1823 archive.org item.")
write(DATA / "works.csv", wcols, works)

ccols, claims = read(DATA / "claims.csv")
W = {w["work_id"]: w for w in works}
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"])
existing = {key(c): c for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
na = npin = 0
for wid, count, exp, ctype, ordinal, phrase, loc, extras in CL:
    k = (wid, count, exp, ctype, ordinal)
    vl = W[wid]["verification_level"]
    if k in existing:
        c = existing[k]
        if c["checked_on"] != TODAY:
            c.update(phrase=phrase, locator=loc, evidence_scope="claim", checked_on=TODAY, coder=CODER, verification_level=vl)
            npin += 1
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype, ordinal=ordinal,
             phrase=phrase, locator=loc, evidence_scope="claim", verification_level=vl, checked_on=TODAY, coder=CODER)
    c.update(extras)
    claims.append(c)
    existing[k] = c
    nxt += 1
    na += 1
write(DATA / "claims.csv", ccols, claims)
# highest_ordinal of the new rows, from their main-count ordinal claims
hi = {}
for c in claims:
    if c["count"] == "main" and c["claim_type"] in ("ordinal", "total") and c["ordinal"].isdigit():
        hi[c["work_id"]] = max(hi.get(c["work_id"], 0), int(c["ordinal"]))
for w in works:
    if w["research_pass"] == SRC and not w["highest_ordinal"] and w["work_id"] in hi:
        w["highest_ordinal"] = str(hi[w["work_id"]])
write(DATA / "works.csv", wcols, works)

rcols, reasons = read(DATA / "reasons" / "reasons.csv")
rh = {r["reason_id"] for r in reasons}
with open(DATA / "reasons" / "reasons.csv", "a", newline="", encoding="utf-8") as f:  # append: keep the file's quoting
    w = csv.DictWriter(f, fieldnames=rcols, lineterminator="\n")
    w.writerows({c: r.get(c, "") for c in rcols} for r in REASONS if r["reason_id"] not in rh)

acols, agents = read(DATA / "agents.csv")
ah = {a["agent_id"] for a in agents}
for aid, name in AGENTS:
    if aid not in ah:
        agents.append({"agent_id": aid, "name": name, "kind": "person", "wikidata": "", "notes": "added in the Strand C sweep, 2 Dec 2026; no Wikidata match attempted"})
agents.sort(key=lambda a: a["agent_id"])
write(DATA / "agents.csv", acols, agents)

wacols, was = read(DATA / "work_agents.csv")
wah = {(r["work_id"], r["agent_id"]) for r in was}
seq = {}
for wid, aid, role in WORK_AGENTS:
    seq[wid] = seq.get(wid, 0) + 1
    if (wid, aid) not in wah:
        was.append({"work_id": wid, "agent_id": aid, "role": role, "attribution": "stated", "seq": str(seq[wid])})
write(DATA / "work_agents.csv", wacols, was)

ctcols, cits = read(DATA / "citations.csv")
ch = {(c.get("citing_work_id"), c.get("cited_agent_id")) for c in cits}
for wid, rel, note, ev in CITATIONS:
    if (wid, "gibbon-edward") not in ch:
        row = {c: "" for c in ctcols}
        row.update(citing_work_id=wid, cited_agent_id="gibbon-edward", relation=rel, relation_note=note,
                   evidence=ev, confidence="documented")
        cits.append({k: row.get(k, "") for k in ctcols})
write(DATA / "citations.csv", ctcols, cits)
print(f"{nw} works added, {na} claims added, {npin} claims pinned")
