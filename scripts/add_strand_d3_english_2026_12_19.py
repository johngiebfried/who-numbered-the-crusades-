"""Strand D3: when and how the modern crusade slots reached English print, 1800-1850 (19 December 2026).
Findings: notes/findings/2026-12-19-strand-d3-english-1800-1850.md.

Question (gap item 5): Strands D and D2 put the earliest English modern eight in Greene (New York, 1851), a translation of
Ansart and Rendu. Did the modern eight reach English earlier, and by which route: Mills, translations of Michaud, school
books, reference works?

Answer: earlier, and through chronological tables and translated French and German handbooks, not through Mills or Michaud.
Koch's seven (C 4, D 5, F 6, L1 7) is in English from 1828 (Crichton's Edinburgh translation of Koch; the SDUK British
Almanac Companion's chronology). The full modern eight, with Tunis the eighth, is in English from 1840 (Riddle, London,
quoting Koch; Talboys's Oxford tables), then in the 1841 London translation of Desmichels's Precis and in C. S. Henry's
New York Guizot of 1842, whose table follows Desmichels's "interval" layout.

Reads: archive.org full-text search (fts) and djvu text fetched from the container (archive.org allowed), 19 Dec 2026.
No HathiTrust. Id ranges reserved for this thread: works sd3-, claims c08001-c08499, reasons r601-r649, referents R0170-R0179.
Rerunnable: rows already present are skipped. Then run make_datapackage.py, derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-19", "Claude", "[2026-12-19 D3]"
IA = lambda i: f"https://archive.org/details/{i}"
FIRST_CLAIM = 8001
LAST_CLAIM = 8499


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


IAV = "archive.org djvu text fetched in the container, 19 Dec 2026; imprint from OCR title page and archive.org metadata"
COMMON = dict(language="English", census_frame="strand_d3_sweep", research_pass="strand_d3", verification_level="full_text")

# ---------------------------------------------------------------- new works
W = [
    dict(work_id="sd3-1826-clarke-vestigia", label="S. R. Clarke, Vestigia Anglicana (London: Underwood, 1826)", author="Stephen Reynolds Clarke",
         work="Vestigia Anglicana; or, Illustrations of the more interesting and debatable points in the history of England", year_label="1826", year_sort="1826",
         place_publisher="London: T. and G. Underwood", language="English", tradition="Britain", genre="School", enumerates="partial",
         numbering_shorthand="F 6 ('what was called the sixth crusade')", highest_ordinal="6", organized_by="question and answer", scheme_family="other", signature_match="no",
         quote="In what was called the sixth crusade, Jerusalem was restored to the Christians by the Soldan of Egypt",
         how_verified=IAV, url=IA("vestigiaanglica00clargoog"), title_page_checked="partly", title_page_note="imprint from archive.org metadata", pub_country="England",
         notes="Earliest English F 6 found in this pass that is not a Mills-type D+F sixth: the sixth is the crusade that recovered Jerusalem by treaty (1229). 'What was called' marks it as received usage. Also numbers the first to third. Copy also vestigiaanglican01clar."),
    dict(work_id="sd3-1826-hunt-little-world", label="C. M. Hunt, The Little World of Knowledge (1826)", author="Charlotte Matilda Hunt", work="The Little World of Knowledge",
         year_label="1826", year_sort="1826", language="English", tradition="Britain", genre="School", enumerates="yes",
         numbering_shorthand="H6 4 (Teutonic Knights, Celestine III), C 5 (1198), D 6 (1217), F 7, L1 8, L2 9 'ninth and last'", highest_ordinal="9", organized_by="running text",
         scheme_family="nine_F7", signature_match="no",
         quote="The fourth crusade was undertaken by the Teutonic Knights ... The fifth crusade, 1198 ... The sixth crusade was undertaken 1217 ... The seventh crusade was undertaken by the emperor Frederic II ... The eighth crusade was undertaken by Louis IX ... The ninth and last crusade was renewed by the same",
         how_verified=IAV, url=IA("littleworldknow00huntgoog"), title_page_checked="no", title_page_note="date and author from archive.org metadata; place not recorded",
         notes="A children's compendium with Rees's nine (Frederick seventh, Tunis ninth and last), the count of Rees's Cyclopaedia (sa-1808-rees). The fourth is Henry VI's (Celestine III, the German expedition of 1197) described as the Teutonic Knights' crusade."),
    dict(work_id="sd3-1828-koch-crichton-revolutions", label="Koch, History of the Revolutions in Europe, tr. Andrew Crichton (Edinburgh: Constable, 1828)",
         author="Christophe-Guillaume Koch; tr. Andrew Crichton", work="History of the Revolutions in Europe, from the subversion of the Roman Empire in the West, till the abdication of Bonaparte",
         edition="1st English ed., Constable's Miscellany vols. 33-35", year_label="1828", year_sort="1828", place_publisher="Edinburgh: Constable and Co.; London: Hurst, Chance and Co.",
         volume="1", pages="195-196", language="English", tradition="Britain", genre="Universal history (translation)", enumerates="yes",
         numbering_shorthand="total 7 ('Six grand crusades succeeded to the first'); E2 2, E3 3, C 4, D 5, F 6, L1 7 'seventh and last'", highest_ordinal="7",
         organized_by="running text", scheme_family="near_modern", signature_match="near_modern", differing_slots="eighth",
         quote="Six grand crusades succeeded to the first ... The fourth was undertaken (1202) ... The fifth crusade (1217) was conducted by Andrew, King of Hungary ... The Emperor Frederic II. undertook the sixth (1228) ... The seventh and last grand crusade was undertaken by Louis IX.",
         how_verified=IAV, url=IA("historyrevoluti01cricgoog"), title_page_checked="yes_ocr",
         title_page_note="OCR title page: FROM THE FRENCH OF C. W. KOCH. BY ANDREW CRICHTON. IN THREE VOLUMES. VOL. I. EDINBURGH: PRINTED FOR CONSTABLE AND CO. AND HURST, CHANCE AND CO. LONDON. 1828",
         pub_country="Scotland", channel="translation of Koch's Tableau (French; German-born author)",
         notes="FIRST ENGLISH KOCH: eleven years before the 1839 London edition already in the corpus (sb-1839-koch-schoell-crichton), with the same slots. The 1828 OCR keeps the word the 1839 OCR lost: 'Six grand crusades succeeded to the first', so Koch's total is seven. Tunis is not counted: after Mansoura 'there was no longer' any crusading. The earliest English book found with D 5 and F 6 together."),
    dict(work_id="sd3-1828-british-almanac-companion", label="SDUK, The Companion to the Almanac for 1828, chronology (London: Charles Knight, 1828)",
         author="Society for the Diffusion of Useful Knowledge", work="The British Almanac ... The Companion to the Almanac", year_label="1828", year_sort="1828",
         place_publisher="London: Charles Knight (for the SDUK)", language="English", tradition="Britain", genre="Chronology", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7; Tunis 1270 unnumbered", highest_ordinal="7", organized_by="dated chronology", scheme_family="near_modern",
         signature_match="near_modern", differing_slots="eighth",
         quote="1202 Fourth Crusade under Boniface, Marq. of Montferat ... 1217 Fifth Crusade, under Andrew, king of Hungary ... 1228 Sixth Crusade, under the emperor Frederic II. ... 1248 Seventh Crusade, under Saint Louis, king of France ... 1270 Saint Louis dies before Tunis",
         how_verified=IAV + "; two scans (sim_british-almanac-companion_1828; britishalmanac182800sociuoft)", url=IA("sim_british-almanac-companion_1828"),
         title_page_checked="partly", title_page_note="year from the serial issue; publisher from the series", pub_country="England",
         notes="Koch's seven in the SDUK's cheap annual, the same year as Crichton's Koch. Copied verbatim into the Bengal Almanac (1829, 1833-35), James Bell's System of Geography (Glasgow, 1829-32), the New York Annual Register (1830, 1835) and A. G. Hamilton's New Key (1850, with 1203 for 1202): one chronology, several imprints, not separate witnesses."),
    dict(work_id="sd3-1831-vater-cunningham-tables", label="Vater, Tables of Ecclesiastical History, abstracted by Francis Cunningham (Boston: Gray and Bowen, 1831)",
         author="Johann Severin Vater; abstracted by Francis Cunningham", work="Tables of Ecclesiastical History, from the origin of Christianity to the present time",
         year_label="1831", year_sort="1831", place_publisher="Boston: Gray and Bowen", language="English", tradition="Germany (in English)", genre="Chronology",
         enumerates="partial", numbering_shorthand="E1 1, E2 2, E3 3, a 'fourth' at 1190 (column placement unclear), D 5 (1217), F 6 (1228)", highest_ordinal="6",
         organized_by="synchronistic table", scheme_family="other", signature_match="no",
         quote="1096. First crusade ... 1147. Second crusade ... 1189. Third crusade. 1190. Fourth crusade. Crusades to Livonia ... 1217. Fifth crusade. 1228. Sixth crusade.",
         how_verified=IAV, url=IA("tablesecclesias01cunngoog"), title_page_checked="yes_ocr",
         title_page_note="OCR title page: ABSTRACTED FROM VATER'S SYNCHRONISTISCHEN TAFELN, BY FRANCIS CUNNINGHAM. BOSTON: GRAY AND BOWEN. MDCCCXXXI", pub_country="US",
         channel="translation of a German synchronistic table (Vater, Halle)",
         notes="Vater's German church-history tables carry D 5 and F 6. The table's columns run together in OCR: the '1190 Fourth crusade' may belong to a misplaced date (1197 or 1202), so the fourth is coded without a referent. James Murdock's New Haven Mosheim (1832, instituteseccle05murdgoog) reprints the same table ('1217. Fifth crusade, 1228, Sixth crusade'). A German lead for the Mosheim-Koch chain: Vater, Synchronistische Tafeln der Kirchengeschichte (Halle, 1803; 4th ed. cited in the preface)."),
    dict(work_id="sd3-1831-scott-tales-france", label="Walter Scott, Tales of a Grandfather: History of France (Edinburgh, 1831)", author="Walter Scott",
         work="Tales of a Grandfather; being stories taken from the History of France", year_label="1831", year_sort="1831", place_publisher="Edinburgh: Cadell",
         language="English", tradition="Britain", genre="Popular history (juvenile)", enumerates="partial", numbering_shorthand="L2 8 'the eighth, and proved the last'; L1 'his first crusade' (relative)",
         highest_ordinal="8", organized_by="narrative", scheme_family="other", signature_match="no",
         quote="This expedition, which formed the eighth, and proved the last crusade, was in its outset assailed by a tempest ... When the eighth crusade had nearly come to a melancholy termination",
         how_verified=IAV, url=IA("talesagrandfath01lockgoog"), title_page_checked="no", title_page_note="date from archive.org metadata; Cadell imprint by bibliography, not seen", pub_country="Scotland",
         notes="Tunis eighth and last, the slot the Moreri eight and the modern eight share, so the row does not decide between them. The passage was reprinted wherever Scott's prose was: Prose Works (1834-46), Waverley edition (1834), Sadler's school edition (1834), and copied into M. Russell's History of France (1837)."),
    dict(work_id="sd3-1835-bradford-atlas", label="T. G. Bradford, A Comprehensive Atlas, chronology (Boston: Ticknor, 1835)", author="Thomas Gamaliel Bradford",
         work="A Comprehensive Atlas, geographical, historical and commercial", year_label="1835", year_sort="1835", place_publisher="Boston: William D. Ticknor; New York: Wiley and Long",
         language="English", tradition="US", genre="Chronology", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7", highest_ordinal="7",
         organized_by="dated chronology", scheme_family="near_modern", signature_match="near_modern", differing_slots="eighth",
         quote="1202 Fourth Crusade; Capture of Constantinople ... 1217 Fifth Crusade; 1228, Sixth Crusade led by the emperor Frederic II. 1248 Seventh Crusade under St. Louis.",
         how_verified=IAV + "; three copies agree", url=IA("McGillLibrary-rbsc_comprehensive-atlas_G1019B721835-18787"), title_page_checked="partly",
         title_page_note="imprint from archive.org metadata", pub_country="US",
         notes="Koch's seven in an American atlas chronology; the wording follows the SDUK chronology of 1828. The same chronology is in the Popular Cyclopedia of History (Hartford?, 1835, 1844-45; popularcyclopedi00duri)."),
    dict(work_id="sd3-1840-riddle-ecclesiastical-chronology", label="J. E. Riddle, Ecclesiastical Chronology (London: Longman, 1840)", author="Joseph Esmond Riddle",
         work="Ecclesiastical Chronology; or, Annals of the Christian Church from its foundation to the present time", year_label="1840", year_sort="1840",
         place_publisher="London: Longman, Orme, Brown, Green and Longmans", language="English", tradition="Britain", genre="Church history", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8 'Eighth (and last)' (with Edward)", highest_ordinal="8", organized_by="dated chronology",
         scheme_family="modern_eight", signature_match="modern",
         quote="The Fourth Crusade, undertaken chiefly by French and Venetians ... The Fifth Crusade, under Andrew II. King of Hungary ... 1228 The Sixth Crusade, under the Emperor Frederic II. ... The Seventh Crusade (under St. Louis of France) ... Eighth (and last) Crusade under Louis of France, and Prince (afterwards King) Edward of England",
         how_verified=IAV + "; three copies agree (ecclesiasticalc01riddgoog, ecclesiasticalc00riddgoog, ecclesiasticalch00ridd)", url=IA("ecclesiasticalc01riddgoog"),
         title_page_checked="partly", title_page_note="imprint from archive.org metadata", pub_country="England",
         notes="EARLIEST ENGLISH MODERN EIGHT FOUND (19 Dec 2026), eleven years before Greene 1851. Riddle quotes Koch repeatedly in the text, by name ('(Koch.)'), and his preface names the German synchronistic tables of Walch, Semler, Seiler, Schrockh and Vater. His eight is Koch's seven plus Tunis as 'Eighth (and last)', the step Choiseul took in French in 1809."),
    dict(work_id="sd3-1840-talboys-chronological-tables", label="[D. A. Talboys], Chronological Tables of Modern History (Oxford: Talboys, 1840)", author="D. A. Talboys (publisher-compiler)",
         work="Chronological Tables of Modern History, from the overthrow of the Roman Empire in the West to the present time", year_label="1840", year_sort="1840",
         place_publisher="Oxford: D. A. Talboys; London: 113 Fleet Street", language="English", tradition="Britain", genre="Chronology", enumerates="yes",
         numbering_shorthand="Crusades column: C 4, D 5, F 6, L1 7, L2 8 'eighth and last'; England column: B 6 (Richard of Cornwall), L1 7, L2 8", highest_ordinal="8",
         organized_by="synchronistic table (parallel columns)", scheme_family="modern_eight", signature_match="modern",
         quote="THE FOURTH CRUSADE, 1202 ... THE FIFTH CRUSADE, 1217, 18, by Andrew II., king of Hungary ... THE SIXTH CRUSADE, 1228, under Frederic II. ... THE SEVENTH CRUSADE, 1248, under St. Louis ... EIGHTH AND LAST CRUSADE, 1270, under St. Louis, who dies before Tunis",
         how_verified=IAV + "; two copies: b33543045 (1840 title page) and b30449364 (catalogued under Annales antiquitatis, Oxford 1835, with which the modern tables are bound)",
         url=IA("b33543045"), title_page_checked="yes_ocr", title_page_note="OCR title page: OXFORD: PRINTED AND PUBLISHED BY D. A. TALBOYS. AND 113, FLEET STREET, LONDON. MDCCCXL", pub_country="England",
         notes="A modern eight in the 'Crusades, Palestine, Syria and Egypt' column, while the England column of the same page calls Richard of Cornwall's expedition of 1240 'THE SIXTH CRUSADE' (Barons' crusade sixth, then Louis IX seventh and eighth): two counts on one page, coded main and alt. The companion Annales antiquitatis (1835) preface names Heeren, Gatterer, Hubler, Bredow, Dumbeck, Blair, Bell and Vehse's Tafeln der Geschichte as sources: the German table tradition again."),
    dict(work_id="sd3-1841-desmichels-jones-manual", label="Des Michels, A Manual of the History of the Middle Ages, tr. T. G. Jones (London: D. Nutt, 1841)",
         author="C.-O. Desmichels; tr. T. G. Jones", work="A Manual of the History of the Middle Ages, from the invasion of the barbarians to the fall of Constantinople",
         year_label="1841", year_sort="1841", place_publisher="London: D. Nutt; Whittaker and Co.", pages="197-210 (Part II, chs. I-II)", language="English", tradition="Britain",
         genre="School", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8 'Eighth and last'; numbered 'intervals' between them",
         highest_ordinal="8", organized_by="numbered headings with intervals", scheme_family="modern_eight", signature_match="modern",
         quote="Fourth Crusade, 1202-1204 ... Fifth Crusade, 1217-1221.-Chiefs: John of Brienne ... and Andrew II. ... Fifth Interval, 1221-1228 ... Sixth Crusade, 1228-1229.-Chief: Frederick II. ... Seventh Crusade, 1248-1254 ... Eighth and last Crusade, 1270.-Chiefs: Saint Louis, Charles of Anjou, and prince Edward of England",
         how_verified=IAV, url=IA("amanualhistorym00michgoog"), title_page_checked="yes_ocr",
         title_page_note="OCR title page: TRANSLATED FROM THE FRENCH WORK OF DES MICHELS. BY T. G. JONES. LONDON: D. NUTT, 158, FLEET STREET. WHITTAKER AND CO., AVE MARIA LANE. 1841",
         pub_country="England", channel="French Universite textbook (Desmichels, Precis de l'histoire du moyen age) in translation",
         notes="DESMICHELS IN ENGLISH, 1841: the French programme textbook that carried the modern eight into French schools (sb-1823, sb-1827) translated for English schools. Translator's preface: the original 'has passed through several editions', and English schools lack a manual of the Middle Ages to go with Heeren's. Not in Strands D or D2. Oxford copy (Google KH4DAAAAQAAJ)."),
    dict(work_id="sd3-1842-guizot-henry-general-history", label="Guizot, General History of Civilization in Europe, ed. C. S. Henry (New York: Appleton, 1842), editor's crusade table",
         author="Francois Guizot; [tr. William Hazlitt]; notes by Caleb Sprague Henry", work="General History of Civilization in Europe, from the fall of the Roman Empire to the French Revolution",
         edition="American edition with occasional notes by C. S. Henry (preface June 1842); also 3rd American ed. 1843, 1846, 1850, 1876", year_label="1842", year_sort="1842",
         place_publisher="New York: D. Appleton", pages="189-192 (note 20 to lecture 8)", language="English", tradition="US", genre="Universal history (translation)", enumerates="yes",
         numbering_shorthand="total 8 ('Eight crusades are enumerated'); E1 1 ... C 4, D 5, F 6, L1 7, L2 8 (with Edward); numbered intervals", highest_ordinal="8",
         organized_by="chronological table in an editor's note", scheme_family="modern_eight", signature_match="modern",
         quote="The following chronological table may serve to put before the student's eye a connected outline of the principal facts. Eight crusades are enumerated.",
         how_verified=IAV + "; 1842 copy generalhistoryc02hazlgoog read, other printings agree", url=IA("generalhistoryc02hazlgoog"), title_page_checked="partly",
         title_page_note="preface signed 'C. S. H. University of New-York, June, 1842'; imprint from archive.org metadata", pub_country="US",
         channel="editor's note modelled on Desmichels's Precis (interval layout)",
         notes="Henry's table is not Guizot's: Guizot's lectures number nothing. Its layout (First Crusade ... Interval between the First and Second Crusades ... Fifth Interval, 1221-1228, 'Nothing remarkable took place in Syria' ... Eighth Crusade, 1270, with Charles of Anjou and Prince Edward) matches Desmichels's Precis, as Jones's 1841 translation shows, but the wording differs from Jones ('Leaders' for 'Chiefs'), so Henry translated from the French himself or adapted another version. The same note sends readers to Mills, Gibbon, Robertson, Wilken, Heeren and Michaud. Appleton and Henry also issued Taylor's Manual in 1844 (sd2-1844-taylor-manual-us) with Louis IX's Egyptian crusade 'the ninth': the same editor printed two counts two years apart."),
    dict(work_id="sd3-1844-white-elements", label="Henry White, Elements of Universal History, ed. J. S. Hart (Philadelphia: Lea and Blanchard, 1844)",
         author="Henry White; American ed. by John Seely Hart", work="Elements of Universal History, on a new and systematic plan", year_label="1844 (American ed.; British original not read)",
         year_sort="1844", place_publisher="Philadelphia: Lea and Blanchard", language="English", tradition="Britain/US", genre="School", enumerates="yes",
         numbering_shorthand="C 4 (1202), D 5 (1217), F 6 (1228), L1 7 (1248), L2 8 (1270)", highest_ordinal="8", organized_by="dated headings with review questions",
         scheme_family="modern_eight", signature_match="modern",
         quote="Fifth Crusade, 1217.-This expedition was undertaken by the king of Hungary, Andrew II. ... Sixth Crusade, 1228.-The failure of the fifth crusade incited the pope ... Seventh Crusade, 1248 ... Eighth Crusade, 1270",
         how_verified=IAV + "; also 1847, 1849, 1850 Philadelphia printings", url=IA("elementsofuniver01whit"), title_page_checked="partly",
         title_page_note="Hart's American preface dated Philadelphia, January 1844; imprint from metadata", pub_country="US",
         notes="A British schoolbook by Henry White (1812-1880, educated in Paris), reissued in Philadelphia; review questions ask for 'The fifth crusade? The sixth crusade? The seventh crusade? The eighth crusade?'. Reading list cites Michaud's History of the Crusades vol. III for the Children's Crusade, but Michaud's own count is the Moreri eight, so White's slots are not Michaud's. The British first edition (Edinburgh? c. 1843) was not found on archive.org."),
    dict(work_id="sd3-1844-willard-system-chron-table", label="Emma Willard, A System of Universal History, in Perspective (New York: Barnes, 1844), chronological table",
         author="Emma Willard", work="A System of Universal History, in Perspective", edition="printing of 1844 (A. S. Barnes); the 1835 Hartford first edition lacks the table",
         year_label="1844", year_sort="1844", place_publisher="New York: A. S. Barnes and Co.", language="English", tradition="US", genre="School", enumerates="yes",
         numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 'Eighth and last' (with Edward)", highest_ordinal="8", organized_by="chronological table",
         scheme_family="modern_eight", signature_match="modern",
         quote="1202 Fourth Crusade ... 1217 Fifth Crusade, by Andrew II. of Hungary, (fruitless,) ... 1228 Sixth Crusade, by Frederic II. of Germany ... 1248 Seventh Crusade, by Louis IX. (Saint,) ... 1270 Eighth and last Crusade, by St. Louis and Edward I.",
         how_verified=IAV + "; 1835 Hartford text (systemofuniversa00will, asystemuniversa00willgoog) checked: no table, only 'a fourth crusade'",
         url=IA("systemofuniversa00will_0"), title_page_checked="partly", title_page_note="imprint from archive.org metadata; also Universal History in Perspective 1845 (universalhistory02will)",
         pub_country="US",
         notes="Willard's 1835 text (sd-1835-willard-universal) numbers only 'a fourth crusade'; the chronological table added by 1844 has the full modern eight. Between the two printings the leading American female-seminary history acquired the modern eight."),
    dict(work_id="sd3-1846-tytler-turner-elements", label="A. F. Tytler, Elements of General History, new ed. by Brandon Turner (London: Adam Scott, 1846)",
         author="Alexander Fraser Tytler; ed. Brandon Turner", work="Elements of General History, Ancient and Modern", edition="new edition with additions to the author's text",
         year_label="1846", year_sort="1846", place_publisher="London: Adam Scott", language="English", tradition="Britain", genre="School", enumerates="yes",
         numbering_shorthand="text: C 4, D 5, F 6 (editor's brackets), L2 8 'eighth and last'; table: F+B 6 (1240), L1 7, L2 8", highest_ordinal="8",
         organized_by="running text with bracketed additions; chronological table", scheme_family="modern_eight", signature_match="modern",
         quote="[The fifth crusade 1217 was conducted by Andrew II., king of Hungary, and landed in Egypt, but was fruitless. The emperor Frederick II. undertook the sixth crusade in 1228 ...]",
         how_verified=IAV, url=IA("elementsgeneral01tytlgoog"), title_page_checked="yes_ocr",
         title_page_note="OCR title page: A NEW EDITION, WITH CONSIDERABLE ADDITIONS TO THE AUTHOR'S TEXT ... EDITED BY THE REV. BRANDON TURNER. LONDON: PRINTED FOR ADAM SCOTT ... 1846",
         pub_country="England",
         notes="Tytler's own text (sd2-1801-tytler-elements) has C 4, a Damietta fifth and 'the last crusade under Lewis IX'. Turner's bracketed addition replaces it with Koch's D 5 and F 6, and the text calls the 1270 expedition 'the eighth and last crusade'. The chronological table disagrees: '1240 Sixth Crusade under Frederic II. and Richard Earl of Cornwall', then the seventh under St Louis and '1270 The eighth and last Crusade'."),
    dict(work_id="sd3-1846-johnson-memoria", label="L. D. Johnson, Memoria Cyclopedia; or, The Art of Memory (Taunton, Mass., 1846)", author="Lorenzo Dow Johnson",
         work="Memoria Cyclopedia, or, The art of memory: applied to technicalities and numbers", year_label="1846 (also Memoria Technica, Boston: Gould, Kendall and Lincoln, 1847)",
         year_sort="1846", place_publisher="Taunton, Mass.: S. O. Dunbar", language="English", tradition="US", genre="School", enumerates="yes",
         numbering_shorthand="E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8", highest_ordinal="8", organized_by="mnemonic date list", scheme_family="modern_eight", signature_match="modern",
         quote="4 The fourth crusade undertaken ... 8 The fifth crusade ... 10 The sixth crusade, by Frederick II. ... 12 The seventh crusade, by Louis IX. ... 17 Louis IX. set on foot the eighth crusade, in which he died",
         how_verified=IAV + "; 1847 Boston edition (memoriatechnicao00john_1) has the same list", url=IA("gpl_1796666"), title_page_checked="partly", title_page_note="imprint from archive.org metadata",
         pub_country="US",
         notes="A mnemonic drill book: the modern eight as dates to memorize. Robert and William Pike's Mnemonics (Boston?, 1848; mnemonicsapplie00pikegoog) has the same list to the seventh (1202, 1217, 1228, 1248)."),
    dict(work_id="sd3-1847-parker-glossary-table", label="[Gough and Parker], A Glossary of Terms used in British Heraldry, chronological table (Oxford: J. H. Parker, 1847)",
         author="[Henry Gough]; publ. John Henry Parker", work="A Glossary of Terms used in British Heraldry, with a chronological table", year_label="1847", year_sort="1847",
         place_publisher="Oxford: John Henry Parker", language="English", tradition="Britain", genre="Reference", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5, F 6, L1 7, L2 8 'eighth and last'", highest_ordinal="8", organized_by="chronological table", scheme_family="modern_eight", signature_match="modern",
         quote="1202. The fourth crusade sets out from Venice ... 1217. The fifth crusade, under Andrew II., king of Hungary ... 1228. The sixth crusade, under the emperor Frederick II. ... 1248. The seventh crusade, under S. Louis ... 1270. The eighth and last crusade, led on by Louis IX.",
         how_verified=IAV, url=IA("aglossarytermsu11parkgoog"), title_page_checked="partly", title_page_note="imprint from archive.org metadata", pub_country="England",
         notes="The Oxford antiquarian press, 1847: the modern eight as a dating aid for heraldry."),
    dict(work_id="sd3-1829-london-encyclopaedia", label="The London Encyclopaedia (London: Tegg, 1829), art. CRUSADES", author="Thomas Curtis (ed.)", work="The London Encyclopaedia, or Universal Dictionary",
         year_label="1829", year_sort="1829", place_publisher="London: Thomas Tegg", headword="CRUSADES", language="English", tradition="Britain", genre="Reference", enumerates="yes",
         numbering_shorthand="H6 4 (1195), C 5 (1198), D+F 6 (1228, Damietta), L1 7 (1249), L2 8 (1270)", highest_ordinal="8", organized_by="numbered paragraphs I-VIII",
         scheme_family="moreri_eight", signature_match="no",
         quote="IV. The fourth crusade was undertaken, in 1195, by the emperor Henry VI. ... V. The fifth crusade was published by pope Innocent III. in 1198 ... VI. The sixth crusade began in 1228; in which the Christians took the town of Damietta ... VIII. The eighth crusade, in 1270",
         how_verified=IAV, url=IA("londonencyclopae06curt"), title_page_checked="partly", title_page_note="imprint from archive.org metadata", pub_country="England",
         notes="The Britannica's Moreri-type text (sa-1797-eb3) in a cheap rival. The same paragraphs are in Hurd's New Universal History of Religious Rites (1799; Manchester 1811) and in Cobbin's revisions of Mangnall's Questions (Griffin, undated): the eighteenth-century Moreri eight kept circulating in British reference and school books through the 1840s alongside the new tables."),
]

# ---------------------------------------------------------------- claims: (work, count, referent, type, ordinal, phrase, locator, extra)
KC, BA, RI, TB, DJ, GH = ("sd3-1828-koch-crichton-revolutions", "sd3-1828-british-almanac-companion", "sd3-1840-riddle-ecclesiastical-chronology",
                          "sd3-1840-talboys-chronological-tables", "sd3-1841-desmichels-jones-manual", "sd3-1842-guizot-henry-general-history")
WH, WI, TT, JO, PA, LE = ("sd3-1844-white-elements", "sd3-1844-willard-system-chron-table", "sd3-1846-tytler-turner-elements",
                          "sd3-1846-johnson-memoria", "sd3-1847-parker-glossary-table", "sd3-1829-london-encyclopaedia")
HU, CL_, VA, SC, BR = ("sd3-1826-hunt-little-world", "sd3-1826-clarke-vestigia", "sd3-1831-vater-cunningham-tables", "sd3-1831-scott-tales-france", "sd3-1835-bradford-atlas")
CL = [
    (CL_, "main", "E3", "ordinal", "3", "The third crusade, in which King Richard acted so conspicuous a part", "c. 76% of text (OCR)", {}),
    (CL_, "main", "F", "ordinal", "6", "In what was called the sixth crusade, Jerusalem was restored to the Christians by the Soldan of Egypt", "c. 78% of text (OCR)", {}),
    (HU, "main", "E2", "ordinal", "2", "the French king, Louis VII., undertook the second crusade in 1147", "c. 65% of text (OCR)", {}),
    (HU, "main", "H6", "ordinal", "4", "The fourth crusade was undertaken by the Teutonic Knights, an order ordained by Celestin III.", "c. 65% (OCR)", {}),
    (HU, "main", "C", "ordinal", "5", "The fifth crusade, 1198, was excited by an illiterate priest of the neighbourhood of Paris", "c. 65% (OCR)", {}),
    (HU, "main", "D", "ordinal", "6", "The sixth crusade was undertaken 1217, under the pontificate of Honorius III.", "c. 65% (OCR)", {}),
    (HU, "main", "F", "ordinal", "7", "The seventh crusade was undertaken by the emperor Frederic II., who set out about 1228", "c. 65% (OCR)", {}),
    (HU, "main", "L1", "ordinal", "8", "The eighth crusade was undertaken by Louis IX., king of France, in consequence of a vow", "c. 66% (OCR)", {}),
    (HU, "main", "L2", "ordinal", "9", "The ninth and last crusade was renewed by the same valiant but unfortunate monarch", "c. 66% (OCR)", {"label": "last"}),
    (KC, "main", "", "total", "7", "Six grand crusades succeeded to the first", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "E2", "ordinal", "2", "Conrad III., Emperor of Germany, and Louis VII., King of France, undertook the second (1147)", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "E3", "ordinal", "3", "The third (1189) was headed by the Emperor Frederic I.", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "C", "ordinal", "4", "The fourth was undertaken (1202), at the pressing instigation of Innocent III.", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "D", "ordinal", "5", "The fifth crusade (1217) was conducted by Andrew, King of Hungary", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "F", "ordinal", "6", "The Emperor Frederic II. undertook the sixth (1228)", "vol. 1, p. 195 (OCR)", {}),
    (KC, "main", "L1", "ordinal", "7", "The seventh and last grand crusade was undertaken by Louis IX. King of France (1248)", "vol. 1, p. 196 (OCR)", {"label": "last"}),
    (BA, "main", "E1", "ordinal", "1", "1096 First Crusade", "chronology (OCR)", {}),
    (BA, "main", "E2", "ordinal", "2", "1147 Second Crusade under Conrad III. and Louis VII.", "chronology (OCR)", {}),
    (BA, "main", "E3", "ordinal", "3", "1189 Third Crusade under Frederic I., Philip II., and Richard Coeur de Lion", "chronology (OCR)", {}),
    (BA, "main", "C", "ordinal", "4", "1202 Fourth Crusade under Boniface. Marq. of Montferat", "chronology (OCR)", {}),
    (BA, "main", "D", "ordinal", "5", "1217 Fifth Crusade, under Andrew, king of Hungary", "chronology (OCR)", {}),
    (BA, "main", "F", "ordinal", "6", "1228 Sixth Crusade, under the emperor Frederic II.", "chronology (OCR)", {}),
    (BA, "main", "L1", "ordinal", "7", "1248 Seventh Crusade, under Saint Louis, king of France", "chronology (OCR)", {}),
    (BA, "main", "L2", "unnumbered", "", "1270 Saint Louis dies before Tunis", "chronology (OCR)", {}),
    (VA, "main", "E1", "ordinal", "1", "1096. First crusade", "table, 11th century (OCR)", {}),
    (VA, "main", "E2", "ordinal", "2", "1147. Second crusade", "table, 12th century (OCR)", {}),
    (VA, "main", "E3", "ordinal", "3", "1189. Third crusade", "table, 12th century (OCR)", {}),
    (VA, "main", "", "ordinal", "4", "1190. Fourth crusade. Crusades to Livonia", "table, 12th century (OCR; columns run together)", {"referent_text": "fourth crusade at '1190' in OCR; date column misaligned, referent not decided"}),
    (VA, "main", "D", "ordinal", "5", "1217. Fifth crusade", "table, 13th century (OCR)", {}),
    (VA, "main", "F", "ordinal", "6", "1228. Sixth crusade", "table, 13th century (OCR)", {}),
    (SC, "main", "L1", "relative", "1", "during the miseries of his father's first crusade", "Louis IX chapter (OCR)", {}),
    (SC, "main", "L2", "ordinal", "8", "This expedition, which formed the eighth, and proved the last crusade", "Louis IX chapter (OCR)", {"label": "last"}),
    (BR, "main", "E1", "ordinal", "1", "1096 First Crusade", "chronology (OCR)", {}),
    (BR, "main", "E2", "ordinal", "2", "1147 Second Crusade", "chronology (OCR)", {}),
    (BR, "main", "E3", "ordinal", "3", "1189 Third Crusade under ... Coeur de Lion", "chronology (OCR)", {}),
    (BR, "main", "C", "ordinal", "4", "1202 Fourth Crusade; Capture of Constantinople", "chronology (OCR)", {}),
    (BR, "main", "D", "ordinal", "5", "1217 Fifth Crusade", "chronology (OCR)", {}),
    (BR, "main", "F", "ordinal", "6", "1228, Sixth Crusade led by the emperor Frederic II.", "chronology (OCR)", {}),
    (BR, "main", "L1", "ordinal", "7", "1248 Seventh Crusade under St. Louis", "chronology (OCR)", {}),
    (RI, "main", "E1", "ordinal", "1", "The First Crusade, under Godfrey of Bouillon, Hugh of Vermandois, Robert of Normandy", "1096 (OCR)", {}),
    (RI, "main", "E2", "ordinal", "2", "Second Crusade, under the Emperor Conrad, and the King of France, Louis VII.", "1147 (OCR)", {}),
    (RI, "main", "E3", "ordinal", "3", "Hence originates The Third Crusade", "1189 (OCR)", {}),
    (RI, "main", "C", "ordinal", "4", "The Fourth Crusade, undertaken chiefly by French and Venetians; diverted from its object", "1202 (OCR)", {}),
    (RI, "main", "D", "ordinal", "5", "The Fifth Crusade, under Andrew II. King of Hungary. Unimportant. No permanent results.", "1217 (OCR)", {}),
    (RI, "main", "F", "ordinal", "6", "1228 The Sixth Crusade, under the Emperor Frederic II. Peace for ten years concluded", "1228 (OCR)", {}),
    (RI, "main", "L1", "ordinal", "7", "The Seventh Crusade (under St. Louis of France)", "1248 (OCR)", {}),
    (RI, "main", "L2", "ordinal", "8", "Eighth (and last) Crusade under Louis of France, and Prince (afterwards King) Edward of England", "1270 (OCR)", {"label": "last"}),
    (RI, "main", "E", "included", "", "Eighth (and last) Crusade under Louis of France, and Prince (afterwards King) Edward of England", "1270 (OCR)", {"shared_with": "L2"}),
    (TB, "main", "E1", "ordinal", "1", "1096 First Crusade-Peter the Hermit and Walter the Pennyless set out", "1096 (OCR)", {}),
    (TB, "main", "E2", "ordinal", "2", "The second Crusade, 1146, in which Conrad, emperor of Germany, and Louis VII. join", "1146-47 (OCR)", {}),
    (TB, "main", "E3", "ordinal", "3", "The third Crusade, 1189. In this, Richard Coeur de Lion, Philip Augustus, and Frederic", "1189 (OCR)", {}),
    (TB, "main", "C", "ordinal", "4", "THE FOURTH CRUSADE, 1202. French, Germans, and Venetians set out under the Marquis Montserrat", "Crusades column, 13th century (OCR)", {}),
    (TB, "main", "D", "ordinal", "5", "THE FIFTH CRUSADE, 1217, 18, by Andrew II., king of Hungary-fruitless", "Crusades column (OCR)", {}),
    (TB, "main", "F", "ordinal", "6", "THE SIXTH CRUSADE, 1228, under Frederic II. (excommunicated)-he obtains the restitution of Jerusalem", "Crusades column (OCR)", {}),
    (TB, "main", "L1", "ordinal", "7", "THE SEVENTH CRUSADE, 1248, under St. Louis of France-he sails to Egypt", "Crusades column (OCR)", {}),
    (TB, "main", "L2", "ordinal", "8", "EIGHTH AND LAST CRUSADE, 1270, under St. Louis, who dies before Tunis-our Edward I. deliver[s Acre]", "Crusades column (OCR)", {"label": "last"}),
    (TB, "alt", "B", "ordinal", "6", "1240 Richard, earl of Cornwall, the king's brother, heads THE SIXTH CRUSADE, and redeems Jerusalem", "England column (OCR)", {}),
    (TB, "alt", "L1", "ordinal", "7", "1248 The king sets out on THE SEVENTH CRUSADE", "France column (OCR)", {}),
    (TB, "alt", "L2", "ordinal", "8", "1270 Louis sets out on THE EIGHTH AND LAST CRUSADE, and dies before Tunis", "France column (OCR)", {"label": "last"}),
    (TB, "alt", "E", "ordinal", "8", "1270 Prince Edward joins the eighth crusade", "England column (OCR)", {}),
    (DJ, "main", "E1", "ordinal", "1", "First Crusade, 1096-1100.-The principal chiefs of the expedition were Godfrey of Bouillon", "p. 198 (OCR)", {}),
    (DJ, "main", "E2", "ordinal", "2", "Second Crusade, 1147-1149.-Chiefs:-The Emperor Conrad III., and Louis the Young", "p. 200 (OCR)", {}),
    (DJ, "main", "E3", "ordinal", "3", "Third Crusade, 1189-1193.-Chiefs:-The Emperor Frederick Barbarossa, Philip Augustus", "p. 201 (OCR)", {}),
    (DJ, "main", "C", "ordinal", "4", "Fourth Crusade, 1202-1204. Chiefs: Baudoin IX. count of Flanders, Boniface II., Marquess of Montferat", "p. 202 (OCR)", {}),
    (DJ, "main", "D", "ordinal", "5", "Fifth Crusade, 1217-1221.-Chiefs: John of Brienne, king of Jerusalem, and Andrew II., king of Hungary", "pp. 205-206 (OCR)", {}),
    (DJ, "main", "F", "ordinal", "6", "Sixth Crusade, 1228-1229.-Chief: Frederick II. Under the pontificate of Gregory IX.", "p. 206 (OCR)", {}),
    (DJ, "main", "L1", "ordinal", "7", "Seventh Crusade, 1248-1254.-Chiefs: Saint Louis and the French princes", "pp. 206-207 (OCR)", {}),
    (DJ, "main", "L2", "ordinal", "8", "Eighth and last Crusade, 1270.-Chiefs: Saint Louis, Charles of Anjou, and prince Edward of England", "p. 207 (OCR)", {"label": "last"}),
    (DJ, "main", "E", "included", "", "Eighth and last Crusade, 1270.-Chiefs: Saint Louis, Charles of Anjou, and prince Edward of England", "p. 207 (OCR)", {"shared_with": "L2"}),
    (GH, "main", "", "total", "8", "Eight crusades are enumerated.", "p. 189, note 20 (OCR)", {}),
    (GH, "main", "E1", "ordinal", "1", "First Crusade.-A. D. 1096-1100. Urban II. Pope.", "p. 189 (OCR)", {}),
    (GH, "main", "E2", "ordinal", "2", "Second Crusade.-1147-1149. Eugene III. Pope.", "p. 189 (OCR)", {}),
    (GH, "main", "E3", "ordinal", "3", "Third Crusade.-1189-1193. Clement III. Pope.", "p. 190 (OCR)", {}),
    (GH, "main", "C", "ordinal", "4", "Fourth Crusade.-1202-1204. Innocent III. Pope. Leaders, Baldwin IX. count of Flanders", "p. 190 (OCR)", {}),
    (GH, "main", "D", "ordinal", "5", "Fifth Crusade.-1217-1221. Honorius III. Pope.", "p. 191 (OCR)", {}),
    (GH, "main", "F", "ordinal", "6", "Sixth Crusade.-1228-1229. Gregory IX. Pope. Leader, Frederick II.", "p. 191 (OCR)", {}),
    (GH, "main", "L1", "ordinal", "7", "Seventh Crusade.-1248-1254. Innocent IV. Pope. Leaders, St. Louis (IX.) and the French princes", "p. 191 (OCR)", {}),
    (GH, "main", "L2", "ordinal", "8", "Eighth Crusade.-1270. Clement IV. Pope. Leaders, Louis IX.; Charles of Anjou; Edward, prince of England", "p. 192 (OCR)", {}),
    (GH, "main", "E", "included", "", "Eighth Crusade.-1270 ... Leaders, Louis IX.; Charles of Anjou; Edward, prince of England, afterwards Edward I.", "p. 192 (OCR)", {"shared_with": "L2"}),
    (WH, "main", "C", "ordinal", "4", "The warriors engaged in the Fourth Crusade, 1202, were diverted", "thirteenth century, Greek Empire (OCR)", {}),
    (WH, "main", "D", "ordinal", "5", "Fifth Crusade, 1217.-This expedition was undertaken by the king of Hungary, Andrew II.", "thirteenth century (OCR)", {}),
    (WH, "main", "F", "ordinal", "6", "Sixth Crusade, 1228.-The failure of the fifth crusade incited the pope to press the fulfilment", "thirteenth century (OCR)", {}),
    (WH, "main", "L1", "ordinal", "7", "Seventh Crusade, 1248.-Cardinal Eudes of Chateauroux was the means of giving birth to this war", "p. 285 (OCR)", {}),
    (WH, "main", "L2", "ordinal", "8", "Eighth Crusade, 1270.-A chimerical hope of converting the King of Tunis led Louis", "thirteenth century (OCR)", {}),
    (WI, "main", "C", "ordinal", "4", "1202 Fourth Crusade. Alexius Angelus asks the crusaders to reinstate his father", "chronological table (OCR)", {}),
    (WI, "main", "D", "ordinal", "5", "1217 Fifth Crusade, by Andrew II. of Hungary, (fruitless,)", "chronological table (OCR)", {}),
    (WI, "main", "F", "ordinal", "6", "1228 Sixth Crusade, by Frederic II. of Germany, who makes himself king of Jerusalem", "chronological table (OCR)", {}),
    (WI, "main", "L1", "ordinal", "7", "1248 Seventh Crusade, by Louis IX. (Saint,)-fruitless", "chronological table (OCR)", {}),
    (WI, "main", "L2", "ordinal", "8", "1270 Eighth and last Crusade, by St. Louis and Edward I.", "chronological table (OCR)", {"label": "last"}),
    (WI, "main", "E", "included", "", "1270 Eighth and last Crusade, by St. Louis and Edward I.", "chronological table (OCR)", {"shared_with": "L2"}),
    (TT, "main", "C", "ordinal", "4", "A fourth crusade, undertaken at the pressing instigation of Pope Innocent III., was fitted out in 1202", "text, c. 48% (OCR)", {}),
    (TT, "main", "D", "ordinal", "5", "[The fifth crusade 1217 was conducted by Andrew II., king of Hungary, and landed in Egypt, but was fruitless.", "text, c. 48% (OCR), editor's brackets", {}),
    (TT, "main", "F", "ordinal", "6", "The emperor Frederick II. undertook the sixth crusade in 1228, and procured the restitution of Jerusalem]", "text, c. 48% (OCR), editor's brackets", {}),
    (TT, "main", "L2", "ordinal", "8", "embarked in the eighth and last crusade with Louis IX., in 1270", "text, c. 50% (OCR)", {"label": "last"}),
    (TT, "alt", "", "ordinal", "6", "1240 Sixth Crusade under Frederic II. and Richard Earl of Cornwall", "chronological table (OCR)", {"referent_text": "table's sixth: Frederick II and Richard of Cornwall together, dated 1240"}),
    (TT, "alt", "L1", "ordinal", "7", "The seventh Crusade under St. Louis", "chronological table (OCR)", {}),
    (TT, "alt", "L2", "ordinal", "8", "1270 The eighth and last Crusade.-St. Louis dies before Tunis", "chronological table (OCR)", {"label": "last"}),
    (JO, "main", "E2", "ordinal", "2", "95 The second crusade", "Period XVI list (OCR)", {}),
    (JO, "main", "E3", "ordinal", "3", "100 The third crusade undertaken", "Period XVI list (OCR)", {}),
    (JO, "main", "C", "ordinal", "4", "4 The fourth crusade undertaken", "13th-century list (OCR)", {}),
    (JO, "main", "D", "ordinal", "5", "8 The fifth crusade", "13th-century list (OCR)", {}),
    (JO, "main", "F", "ordinal", "6", "10 The sixth crusade, by Frederick II.", "13th-century list (OCR)", {}),
    (JO, "main", "L1", "ordinal", "7", "12 The seventh crusade, by Louis IX.", "13th-century list (OCR)", {}),
    (JO, "main", "L2", "ordinal", "8", "17 Louis IX. set on foot the eighth crusade, in which he died", "13th-century list (OCR)", {}),
    (PA, "main", "E1", "ordinal", "1", "1096. The commencement of the first crusade", "chronological table, p. ix (OCR)", {}),
    (PA, "main", "E2", "ordinal", "2", "1146. The second crusade excited by S. Bernard", "chronological table (OCR)", {}),
    (PA, "main", "E3", "ordinal", "3", "The third crusade. The chief leaders were the emperor Frederick Barbarossa", "chronological table (OCR)", {}),
    (PA, "main", "C", "ordinal", "4", "1202. The fourth crusade sets out from Venice", "chronological table, p. xi (OCR)", {}),
    (PA, "main", "D", "ordinal", "5", "1217. The fifth crusade, under Andrew II., king of Hungary", "chronological table (OCR)", {}),
    (PA, "main", "F", "ordinal", "6", "1228. The sixth crusade, under the emperor Frederick II., who in 1229 took Jerusalem", "chronological table (OCR)", {}),
    (PA, "main", "L1", "ordinal", "7", "1248. The seventh crusade, under S. Louis, king of France", "chronological table, p. xii (OCR)", {}),
    (PA, "main", "L2", "ordinal", "8", "1270. The eighth and last crusade, led on by Louis IX. (afterwards canonized) king of France, and prince Edward", "chronological table (OCR)", {"label": "last"}),
    (PA, "main", "E", "included", "", "1270. The eighth and last crusade, led on by Louis IX. ... and prince Edward", "chronological table (OCR)", {"shared_with": "L2"}),
    (LE, "main", "E2", "ordinal", "2", "II. The second crusade, in 1144, was headed by the emperor Conrad III.", "art. CRUSADES (OCR)", {}),
    (LE, "main", "E3", "ordinal", "3", "III. The third crusade, in 1188, immediately followed the taking of Jerusalem by Saladin", "art. CRUSADES (OCR)", {}),
    (LE, "main", "H6", "ordinal", "4", "IV. The fourth crusade was undertaken, in 1195, by the emperor Henry VI.", "art. CRUSADES (OCR)", {}),
    (LE, "main", "C", "ordinal", "5", "V. The fifth crusade was published by pope Innocent III. in 1198", "art. CRUSADES (OCR)", {}),
    (LE, "main", "D", "ordinal", "6", "VI. The sixth crusade began in 1228; in which the Christians took the town of Damietta", "art. CRUSADES (OCR)", {}),
    (LE, "main", "F", "ordinal", "6", "VI. The sixth crusade began in 1228", "art. CRUSADES (OCR)", {}),
    (LE, "main", "L1", "ordinal", "7", "VII. The seventh crusade was headed, in 1249, by St. Lewis, who took the town of Damietta", "art. CRUSADES (OCR)", {}),
    (LE, "main", "L2", "ordinal", "8", "VIII. The eighth crusade, in 1270, was headed by the same prince", "art. CRUSADES (OCR)", {}),
]

STEMMA = [
    (KC, "sb-1771-koch-tableau", "", "", "documented", "Title page: 'From the French of C. W. Koch. By Andrew Crichton' (Edinburgh, 1828)"),
    (DJ, "sb-1827-desmichels-precis", "", "", "documented", "Title page: 'Translated from the French work of Des Michels. By T. G. Jones' (London, 1841); French edition used not stated"),
    (GH, "sb-1827-desmichels-precis", "", "", "inferred", "Henry's table follows Desmichels's layout (numbered crusades alternating with numbered 'intervals', 'Fifth Interval, 1221-1228') and slots; wording independent of Jones 1841"),
    (RI, KC, "", "", "inferred", "Riddle quotes Koch by name throughout (in Crichton's English); his slots are Koch's seven with Tunis added as 'Eighth (and last)'"),
    (BR, BA, "", "", "inferred", "Same chronology entries and order, 1202-1248 (Bradford adds 'Capture of Constantinople'; 'led by the emperor Frederic II.')"),
    (LE, "sa-1797-eb3", "", "", "inferred", "Same numbered paragraphs (Henry VI fourth 1195, Innocent III fifth 1198, sixth 1228 with Damietta) as the Britannica's article"),
]

REASONS = [
    ("r601", "1842", "General History of Civilization in Europe (American ed.)", "C. S. Henry", "en", GH, "statement_of_custom", "total", "",
     "The following chronological table may serve to put before the student's eye a connected outline of the principal facts. Eight crusades are enumerated.",
     "full_text", "Strand D3 2026-12-19", "Passive 'are enumerated': the eight is presented as the received count, not argued. Earliest English 'eight crusades' statement attached to the modern slots found."),
    ("r602", "1826", "Vestigia Anglicana", "S. R. Clarke", "en", CL_, "statement_of_custom", "ordinal", "F",
     "In what was called the sixth crusade, Jerusalem was restored to the Christians", "full_text", "Strand D3 2026-12-19",
     "'What was called': Frederick II's crusade as the sixth is reported as usage."),
]

LOG = [
    ("archive.org full text (fts), container", '"eighth crusade"', "1800-1850", "148", "all", "sd3-1831-scott-tales-france; sd3-1842-guizot-henry-general-history; sd3-1844-white-elements; sd3-1846-johnson-memoria; Mills, Russell, Mackay, Milner, Wallen known"),
    ("archive.org full text (fts), container", '"sixth crusade"', "1800-1850", "400", "200", "sd3-1828-british-almanac-companion; sd3-1835-bradford-atlas; sd3-1840-riddle-ecclesiastical-chronology; sd3-1840-talboys-chronological-tables; sd3-1841-desmichels-jones-manual; sd3-1831-vater-cunningham-tables; sd3-1826-clarke-vestigia; sd3-1826-hunt-little-world; sd3-1847-parker-glossary-table"),
    ("archive.org full text (fts), container", '"fifth crusade" (classified by 120 characters of context: Andrew/1217/Damietta = D)', "1800-1850", "505", "500", "sd3-1828-koch-crichton-revolutions; sd3-1846-tytler-turner-elements; many Gibbon-note and Damietta-fifth hits (D 5 is common in English from Gibbon on)"),
    ("archive.org full text (fts), container", '"sixth crusade" (F context only)', "1790-1827", "", "all", "none with D 5 and F 6 together; F 6 only in EB-text copies (Hurd 1799/1811, Baptist Magazine 1818: H6 4, C 5, D+F 6) and Clarke 1826"),
    ("archive.org full text (fts), container", '"seventh crusade" (L1 or F context)', "1790-1834", "", "all", "sd3-1829-london-encyclopaedia; Americana chronological table (known); Waddington's church history uses F 7"),
    ("archive.org full text (fts), container", '"eighth and last crusade"', "1800-1850", "28", "all", "sd3-1844-willard-system-chron-table; sd3-1840-talboys-chronological-tables; Riddle; Parker; Tytler-Turner"),
    ("archive.org full text (fts), container", '"eight crusades"', "1800-1850", "37", "all", "sd3-1842-guizot-henry-general-history; others are totals without slots (Buck's Theological Dictionary line 'the eight crusades murdered', copied widely)"),
    ("archive.org full text (fts), container", '"seven crusades"', "1800-1850", "71", "all", "none (apocalyptic 'seven thunders = seven crusades' readings; Gibbon)"),
    ("archive.org advancedsearch, container", "creator:michaud AND language:english, 1800-1860", "1800-1860", "", "all", "none before Robson 1852 (the '1839 abridged' item is a modern product, already excluded in D2)"),
    ("archive.org advancedsearch, container", "Willard, System of Universal History, 1835-1850", "1835-1850", "8", "all", "sd3-1844-willard-system-chron-table (1835 Hartford edition lacks the table)"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] in have:
        continue
    row = {c: "" for c in wcols}
    for k, v in COMMON.items():
        row[k] = v
    row.update(w)
    row["checked_on"] = TODAY
    works.append(row)
for w in works:
    if w["work_id"] == "sb-1839-koch-schoell-crichton":
        add_note(w, "notes", "The 1828 first English edition (sd3-1828-koch-crichton-revolutions, Edinburgh: Constable) has the same passage with the lost word readable: 'Six grand crusades succeeded to the first', so the total is seven.")
    if w["work_id"] == "sd-1851-greene-middle-ages":
        add_note(w, "notes", "No longer the earliest English modern eight: Riddle (London, 1840), Talboys's Oxford tables (1840), the Desmichels translation (London, 1841) and C. S. Henry's Guizot (New York, Appleton, 1842) are earlier. Greene remains an early American school text from a French programme book.")
    if w["work_id"] == "sd-1835-willard-universal":
        add_note(w, "notes", "The 1844 New York printing adds a chronological table with the full modern eight (sd3-1844-willard-system-chron-table).")
    if w["work_id"] == "sd2-1801-tytler-elements":
        add_note(w, "notes", "Brandon Turner's 1846 London edition (sd3-1846-tytler-turner-elements) replaces the Damietta fifth with Koch's D 5 and F 6 in brackets and calls the 1270 expedition 'the eighth and last'.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
used = {int(c["claim_id"][1:]) for c in claims}
nxt = max([n for n in used if FIRST_CLAIM <= n <= LAST_CLAIM] + [FIRST_CLAIM - 1]) + 1
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal, extra.get("referent_text", ""))
    if k in existing:
        continue
    assert nxt <= LAST_CLAIM and nxt not in used, nxt
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    existing.add(k)
    used.add(nxt)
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

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
