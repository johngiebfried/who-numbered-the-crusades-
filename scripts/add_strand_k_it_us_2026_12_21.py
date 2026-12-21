"""Strand K: Italian and US school-book cells (protocol amendment of 21 December 2026), coded.

Input: the draw written by scripts/strand_k_draw.py (one JSON per cell; the directory is given on the command line,
default /tmp/kdraw). The screening decisions and codings below were made by reading the head of each pre-screened
item (title page, preface) and then the crusade passages of each kept book in the archive.org OCR text.

Writes: data/strand_k/draw.csv rows for the 24 new cells (every pre-screened item with its decision),
data/strand_k/universe.csv rows (counts per rule), new work rows (rk-, research_pass strand_k, census_frame k_school)
and claims c07401-c07599 (kept apart from PR 38's c07164-c07277). Books already in works.csv get k_school added.
Rerunnable. Then run make_datapackage.py, derive_from_claims.py, validate.py and strand_k_rates.py.

Coding scope: ordinals from the fourth up, stated totals and 'last' were coded for every kept book; E1-E3 only where
the passage read showed them. The rate (numbers past the Third) does not depend on E1-E3.
MIT License.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TODAY, CODER = "2026-12-21", "Claude"
FIRST, LAST = 7401, 7599
LANG = {"it": "Italian", "us": "English (US)"}

# Screening: identifier -> (decision, reason, work_id). Pre-screened items not listed are 'out' with the reason in OUT.
IN = {
    # Italian
    "bub_gb_H50xq-DMCScC": ("in", "youth series 'Bellezze della storia' (Durdent), for the memory of the young", "rk-1819-durdent-bellezze-turchia"),
    "bub_gb_hq_JKpF6gSsC": ("in", "'Opera destinata alla istruzione della gioventù' (Nougaret, Bellezze)", "rk-1821-nougaret-bellezze-sicilia"),
    "bub_gb_zee1DTBFhyUC": ("in", "'Opera destinata alla istruzione della gioventù' (Durdent, Bellezze)", "rk-1822-durdent-bellezze-portogallo"),
    "bub_gb_aB2gpxQ-LjEC": ("in", "Ségur, universal history for the education of youth (Italian translation)", "rk-1834-segur-storia-francia-it"),
    "bub_gb__j4uh9q9zpwC": ("in", "'compilata per uso dei Seminari' (Henrion, church history)", "rk-1840-henrion-storia-chiesa-it"),
    "bub_gb_fdz-mczua04C": ("in", "course in lessons, 'sussidio necessario alle scuole' (Marmocchi)", "rk-1845-marmocchi-corso-geografia-storica"),
    "bub_gb_5Q8anruAld0C": ("in", "Lévi Alvarès for schools, trans. Della Latta (Scuole Pie)", "si-1845-levi-alvares-elementi-it"),
    "storiaditalia00gattgoog": ("in", "'ad uso delle scuole elementari e popolari' (Gatta)", "rk-1865-gatta-storia-italia"),
    "bub_gb_07gYRGgFUuIC": ("in", "'per uso delle scuole' (Sforzosi, Manuali storici ad uso delle scuole)", "rk-1873-sforzosi-compendio-storia-italia"),
    "bub_gb_3BNM3-zK7poC": ("in", "'secondo i programmi ministeriali per gli esami di licenza liceale' (De Angeli)", "rk-1870-de-angeli-compendio-storia-universale"),
    "storiadelmedioev00zalluoft": ("in", "school history of the Middle Ages (Zalla)", "si-1890-zalla-storia-medio-evo"),
    # US
    "sacredprofanehis00tuck": ("in", "catechism 'to give the youth under my care' (Tucker)", "rk-1806-tucker-sacred-profane-history"),
    "generalhistoryof01gugg_0": ("in", "'for Catholic colleges and reading circles' (Guggenberger; title page 1900, catalogued 1800)", "rk-1900-guggenberger-general-history-christian-era"),
    "elementsofgenera09wood": ("in", "college text: 'an aid to the students' (Tytler, Philadelphia reprint)", "rk-1813-tytler-elements-philadelphia"),
    "flowersmodernhi00adamgoog": ("in", "'for the improvement and entertainment of youth' (Adams)", "rk-1813-adams-flowers-modern-history"),
    "in.ernet.dli.2015.92228": ("in", "'for examination of students' (Frost, Outlines of universal history)", "rk-1832-frost-outlines-universal-history"),
    "historyofenglan00russ": ("in", "'designed for the use of schools' (Russell, History of England)", "rk-1839-russell-history-england"),
    "elementsofhistor05worc": ("in", "'books used in most of the schools in this country' (Worcester)", "rk-1833-worcester-elements-history"),
    "historyoffrancef02russ": ("in", "'arranged for the use of schools' (Russell, History of France)", "rk-1839-russell-history-france"),
    "peterparleysuni00parlgoog": ("in_not_kept", "Peter Parley for parents and teachers", ""),
    "questionsadapted02grim": ("in", "question book for teachers (Grimshaw's History of England)", "rk-1847-grimshaw-questions-history-england"),
    "modernhistoryfro00fred": ("in", "college text (Fredet, professor at St Mary's College, Baltimore)", "rk-1842-fredet-modern-history"),
    "elementsunivers01hartgoog": ("in", "'for the use of schools' (Hart, Elements of universal history)", "rk-1849-hart-elements-universal-history"),
    "elementsofhistor00worc": ("in", "ordered by the Boston School Committee (Worcester, new ed.)", "rk-1854-worcester-elements-history"),
    "historyoffrancef01russ": ("in", "'for the use of schools, with questions for the examination of students' (Russell)", "rk-1854-russell-history-france"),
    "compendiumofanci00kernuoft": ("in", "'adapted to the use of schools and academies' (Kerney)", "rk-1855-kerney-compendium-history"),
    "childshistoryofe00dickrich": ("in", "child's history (Dickens, New York: Harper)", "rk-1854-dickens-childs-history-england"),
    "handbookofmediae00ptrich": ("in_not_kept", "college handbook (Pütz)", ""),
    "manualofmodernhi00tayluoft": ("in", "college manual (W. C. Taylor, revised American ed.)", "rk-1861-taylor-manual-modern-history"),
    "peterparleysuni02hawtgoog": ("in", "Peter Parley's universal history, for families", "rk-1866-parley-universal-history"),
    "schoolhistoryen00beragoog": ("in", "school history (Berard)", "rk-1862-berard-school-history-england"),
    "manualofmediaeva00thal": ("in", "manual for students (Thalheimer)", "rk-1874-thalheimer-manual-mediaeval-modern"),
    "manualofgeneralh01ande": ("in", "school manual (Anderson)", "sd2-1870-anderson-manual"),
    "illustratedschoo03quac": ("in", "school history (Quackenbos)", "rk-1879-quackenbos-school-history-world"),
    "historyofworld00keig": ("in", "for the youthful reader (Keightley, Philadelphia)", "rk-1875-keightley-history-world"),
    "outlinesofworlds00swinrich": ("in_not_kept", "for public and high schools (Swinton)", ""),
    "frpopularhistory01guizuoft": ("in_not_kept", "told to children (Guizot, popular history)", ""),
    "parleyscommonsc00goodgoog": ("in_not_kept", "common school history (Parley)", ""),
    "briefhistoryofan01stee": ("in", "Barnes's school series (Steele)", "rk-1883-steele-brief-history-peoples"),
    "historychristia01smitgoog": ("in", "Student's series (P. Smith, American edition)", "rk-1885-smith-students-ecclesiastical-history"),
    "childshistoryoff00yonguoft": ("in", "for young readers (Yonge)", "rk-1881-yonge-childs-history-france"),
    "elementsofuniver00cott": ("in", "for higher institutes (Cottinger)", "rk-1884-cottinger-elements-universal-history"),
    "historyfrancetr01elizgoog": ("in_not_kept", "told to grandchildren (Guizot-de Witt)", ""),
    "outlinesmedival00myergoog": ("in_not_kept", "text-book for high schools (Myers)", ""),
    "schoolhistoryoff00ande": ("in", "school history of France", "rk-1897-school-history-france"),
    "historyoffrance0000duru": ("in", "Duruy abridged and translated for classes", "rk-1896-duruy-history-france-en"),
    "bwb_T3-CBT-006": ("in", "Duruy translated 'for school use'", "rk-1891-duruy-history-middle-ages-en"),
    "ahandbookenglis01guesgoog": ("in", "college lectures (Guest, Boston)", "rk-1893-guest-handbook-english-history"),
    "mediaevalandmod00myergoog": ("in", "college text (Myers)", "rk-1905-myers-mediaeval-modern-history"),
    "ahistoryengland01terrgoog": ("in", "school history (Terry, Chicago)", "rk-1901-terry-history-england"),
    "historyofengland00andruoft": ("in", "Allyn and Bacon's series of school histories (Andrews)", "rk-1903-andrews-history-england"),
    "historyofengland02thal": ("in", "'for the use of schools' (Thalheimer)", "rk-1903-thalheimer-history-england"),
    "englishhistoryfo03higg": ("in", "for students (Higginson and Channing)", "rk-1914-higginson-english-history-americans"),
    "historyofengland02thom": ("in", "college text (Thomas)", "rk-1913-thomas-history-england"),
    "bwb_S0-EHH-259": ("in", "school book (Harding, Lake History Stories)", "rk-1912-harding-story-middle-ages"),
    "civilizationduri00ada": ("in", "college text (Adams, Yale)", "rk-1914-adams-civilization-middle-ages"),
    "shorthistoryeng00andrgoog": ("in_not_kept", "school histories series (Andrews)", ""),
    "newmedivalmode00hardrich": ("in_not_kept", "for schools (Harding)", ""),
}
OUT = {
    "bub_gb_eW5nBgTomEgC": "learned universal history (Hardion-Linguet)", "bub_gb_MaJp_0pIZy8C": "learned universal history (Hardion-Linguet)",
    "bub_gb_4aRSfpp5ojEC": "learned history (Botta)", "bub_gb_IOeiDbTfemsC": "learned history (Botta)",
    "gri_33125008674166": "not a history book (arms catalogue)", "bub_gb_-Ykd4uGDhH8C": "learned history (Cantù)",
    "bub_gb_AAD33Kb34RQC": "learned history (Müller)", "bub_gb_XDWnB_Qj3SgC": "learned history (Guicciardini)",
    "bub_gb_YRyrmRYbjOMC": "learned history (Cantù; ancient volume)", "bub_gb_QbrQxNJD9dkC": "learned history (Botta)",
    "bub_gb_rIx1kN-eQTsC": "biographies (Cantù)", "bub_gb_aR56WYbvq1EC": "tables and indexes (Cantù)",
    "bub_gb_7WE7AAAAcAAJ": "popular encyclopedia text (Balbo)", "bub_gb_FWKi2ZFiW2oC": "learned history (Müller)",
    "bub_gb_aECCx8o76ZcC": "documents (Cantù)", "bub_gb_VR52GZcMkPQC": "learned church history (Rohrbacher)",
    "bub_gb_V8mOgxmqzTAC": "academy speech", "bub_gb_tlYPgxSvSiIC": "popular history (La Farina)",
    "ilcomunedivercel01mand": "local study", "ilmedioevostudii00dand": "learned studies",
    "bub_gb_fP4Vkbm8298C": "essays (Balbo)", "bub_gb_L91Ev7GH5BgC": "learned history (Cantù)",
    "bub_gb_j2329XNzuMAC": "popular text (Balbo)", "bub_gb_IXKw6yyGgTAC": "art history lectures",
    "bub_gb_io3Qjys6IrQC": "history of medicine", "bub_gb_hfoEY6zNtbgC": "literary history",
    "bub_gb_yCwRIvWAf00C": "learned church history (Rohrbacher)", "miscellaneadist03lombgoog": "source edition",
    "bibliografiastor00bran": "bibliography", "bub_gb_aJ9UHDX6teMC": "scope (1815-1850)",
    "bub_gb_Apob-4hNmlQC": "documents", "storiaditalianel02zamp": "learned history (Zamponi), no school purpose on reading",
    "storiauniversale0202cantuoft": "learned history (Cantù)", "bub_gb_YBSDTBxc77AC": "popular text (Balbo)",
    "bub_gb_MWZFW323z1kC": "historiography (Rosa)", "bub_gb_VURZho0VcSQC": "scope (ancient history)",
    "bub_gb_mS9LF5pYI4MC": "learned history (Guglielmotti)", "bub_gb_BPpK0e6ReQQC": "learned history (Gregorovius)",
    "storiadellacitt02greggoog": "learned history (Gregorovius)", "bub_gb_1td72Ntn6VMC": "learned history (Cognetti), no school purpose shown",
    "fontiperlastori42isti": "source edition", "lecronacheitalia00balz": "learned study", "romanellamemori02grafgoog": "learned study",
    "nnc1_0315315207_1105": "learned history (Cantù)", "ilromanopontific01marc": "learned history", "bullettinodellis10romeuoft": "journal",
    "monumentiartisti00rahn": "art history", "balan-storia-d-italia-c-1-v-4": "learned history (Balan)",
    "lafigurazionesto12lunguoft": "lectures on Dante", "storiageneraled02veccgoog": "naval history",
    "bibliografiadiro00calv": "bibliography", "gri_33125007829688": "learned study", "storiadellacitta02greg_0": "learned history (Gregorovius)",
    "medioevolatinotr00illi": "libretto", "CresciniMusicaFrancese": "musicology", "centenariodellan11amar": "festschrift",
    "dellastoriadital01balb": "scholarly edition (Balbo)", "050BalboDellaStoriaDItalia1Si021": "scholarly edition (Balbo)",
    "historicalletter00incolv": "newspaper letters", "humeandsmollett02robigoog": "abridgement; marker in author's list only",
    "ahistoryengland02lindgoog": "learned history (Lingard)", "elementsofgeogra00worc_1": "geography book",
    "festivalsgamesam00smituoft": "not a history book", "generalhistoryof03guiz": "lectures (Guizot)",
    "modernhistory00pottgoog": "learned history", "scandinaviaanci02wheagoog": "learned history",
    "socialhistorygr02goodgoog": "scope (Stuarts)", "literatureancie01goodgoog": "literature",
    "lighttruthcollec00lewi": "polemical history", "b21719895": "medicine", "lecturesonhistor00schl": "literature (Schlegel)",
    "lecturesonhistor00stepuoft": "lectures (Stephen)", "modernhistoryfro02lord": "scope (from Luther)",
    "ageneralhistory00rebogoog": "freemasonry", "researchesondan01patogoog": "learned study", "adescriptiveand06ewbagoog": "machines",
    "greeceancientmod00feltiala": "lectures", "generalhistory04darruoft": "learned church history (Darras)",
    "martinshistoryf06martgoog": "scope (Louis XIV)", "lecturesofmediev0000tren": "lectures (Trench)",
    "generalhistorycy00macoiala": "freemasonry", "lecturesonhisto00frosgoog": "literature (Schlegel)",
    "errorschainshowf00dobbuoft": "polemical", "54930290R.nlm.nih.gov": "medicine", "jstor-982361": "article", "cu31924022262533": "music",
    "libraryofworldsbe36warn": "anthology", "viewstateeurope03hallgoog": "learned history (Hallam)", "bwb_T5-AES-059": "libraries",
    "masterpiecesofwo0015unse": "anthology", "riseearlyconstit00laurrich": "history of education", "historyofengland0002leck": "scope (18th c.)",
    "youngpeopleshist00morr": "scope (19th c.)", "historyofeuroped0001hall": "learned history (Hallam)", "historianshistor027449mbp": "compilation",
    "topicalstudiesqu00conw": "history of education", "libraryofworldsbv25warn": "anthology", "queenvictoriaher00coul": "scope (Victoria)",
    "cu31924012466433": "medicine", "historyofengland01inne": "learned history (Innes)", "parallelsourcepr00dun": "source book",
    "cu31924030560027": "history of education",
}

V = {"it": "archive.org OCR text read (container)", "us": "archive.org OCR text read (container)"}


def W(wid, ident, cell, author, work, year, place, lang, enum, fam, quote, note="", highest="", shorthand=""):
    return dict(work_id=wid, label=f"{author}, {work} ({year})", author=author, work=work, year_label=str(year),
                year_sort=str(year)[:4], place_publisher=place, language="Italian" if lang == "it" else "English",
                tradition="Italy" if lang == "it" else "US", enumerates=enum, scheme_family=fam, quote=quote,
                highest_ordinal=highest, numbering_shorthand=shorthand,
                how_verified=f"{V[lang]}; Strand K school draw, cell {cell}", url=f"https://archive.org/details/{ident}",
                title_page_checked="yes_ocr", notes=f"[2026-12-21, Strand K k_school draw, cell {cell}, drawn item {ident}] {note}".strip())


WORKS = [
    W("rk-1819-durdent-bellezze-turchia", "bub_gb_H50xq-DMCScC", "it1810", "René-Jean Durdent", "Bellezze della storia di Turchia", 1819, "Naples: Agnello Nobile", "it", "no", "none", "", "crusades mentioned without ordinals"),
    W("rk-1821-nougaret-bellezze-sicilia", "bub_gb_hq_JKpF6gSsC", "it1820", "P. J.-B. Nougaret", "Bellezze della storia di Sicilia e di Napoli", 1821, "Naples", "it", "no", "none", ""),
    W("rk-1822-durdent-bellezze-portogallo", "bub_gb_zee1DTBFhyUC", "it1820", "René-Jean Durdent", "Bellezze della storia del Portogallo", 1822, "Naples: Agnello Nobile", "it", "no", "none", ""),
    W("rk-1834-segur-storia-francia-it", "bub_gb_aB2gpxQ-LjEC", "it1830", "Louis-Philippe de Ségur", "Storia universale ... Storia di Francia, vol. IX (t. XXVII)", 1834, "Naples: Pietà de' Turchini", "it", "no", "none", "", "coded from the drawn volume only"),
    W("rk-1840-henrion-storia-chiesa-it", "bub_gb__j4uh9q9zpwC", "it1840", "Mathieu-Richard-Auguste Henrion", "Storia universale della Chiesa ... per uso dei Seminari", 1840, "Lugano?: Tip. della Minerva ticinese", "it", "partial", "none", "durante questa prima crociata", "only 'prima crociata' and Louis IX's own first/second", "1"),
    W("rk-1845-marmocchi-corso-geografia-storica", "bub_gb_fdz-mczua04C", "it1840", "Francesco Costantino Marmocchi", "Corso di geografia storica antica, del medio evo e moderna", 1845, "Florence: V. Batelli", "it", "partial", "none", "all'epoca della prima Crociata", "", "1"),
    W("rk-1865-gatta-storia-italia", "storiaditalia00gattgoog", "it1860", "Matteo Gatta", "Storia d'Italia ad uso delle scuole elementari e popolari", 1865, "Milan: S. Muggiani", "it", "no", "none", ""),
    W("rk-1873-sforzosi-compendio-storia-italia", "bub_gb_07gYRGgFUuIC", "it1870", "Luigi Sforzosi", "Compendio della storia d'Italia ... per uso delle scuole", 1873, "Florence: G. Barbèra", "it", "yes", "", "il fatto principale di questo tempo fu la quarta crociata", "", "4", "C 4"),
    W("rk-1870-de-angeli-compendio-storia-universale", "bub_gb_3BNM3-zK7poC", "it1870", "Felice De Angeli", "Compendio di storia universale secondo i programmi ministeriali", 1870, "Milan: F. Vallardi", "it", "yes", "", "§ 8. La quarta crociata. Innocenzo fu anche il promotore della IV crociata", "numbers 1-4 only; later crusades unnumbered", "4", "E1 1, E2 2, E3 3, C 4"),
    W("rk-1806-tucker-sacred-profane-history", "sacredprofanehis00tuck", "us1800", "[Tucker]", "Sacred and profane history epitomized", 1806, "Philadelphia", "us", "partial", "none", "By whom was the third crusade undertaken?", "", "3"),
    W("rk-1900-guggenberger-general-history-christian-era", "generalhistoryof01gugg_0", "us1800", "A. Guggenberger", "A General History of the Christian Era, vol. 1", 1900, "St. Louis: B. Herder", "us", "yes", "gibbon_seven", "The Sixth Crusade, 1248-1252", "Misdated in the archive.org metadata (1800); title page and imprimatur 1900, kept in cell us1800 per amendment 2. Fourth = 1197-1204 (German crusade with 1202-04); F told as 'the adventure of Frederic II', unnumbered; seventh 1270.", "7", "C 4, D 5, L1 6, L2 7"),
    W("rk-1813-tytler-elements-philadelphia", "elementsofgenera09wood", "us1810", "Alexander Fraser Tytler", "Elements of General History, Ancient and Modern", 1813, "Philadelphia", "us", "yes", "", "The object of a fifth crusade was to lay waste Egypt", "text D 5 and 'last crusade under Lewis IX'; the chronological table has 'The fifth Crusade under St. Lewis' (L1 5)", "5", "C 4, D 5; table L1 5"),
    W("rk-1813-adams-flowers-modern-history", "flowersmodernhi00adamgoog", "us1810", "John Adams", "The Flowers of Modern History", 1813, "Albany", "us", "no", "none", ""),
    W("rk-1832-frost-outlines-universal-history", "in.ernet.dli.2015.92228", "us1830", "John Frost (ed.)", "Outlines of Universal History", 1832, "Philadelphia", "us", "yes", "", "The fifth crusade was chiefly composed of Germans ... Andrew", "", "5", "C 4, D 5"),
    W("rk-1839-russell-history-england", "historyofenglan00russ", "us1830", "John Russell", "History of England ... for the use of schools", 1839, "Philadelphia", "us", "no", "none", ""),
    W("rk-1833-worcester-elements-history", "elementsofhistor05worc", "us1830", "Joseph Emerson Worcester", "Elements of History, Ancient and Modern", 1833, "Boston", "us", "yes", "", "collected an army ... in a fourth crusade", "chart: 'Last Crusade under St. Louis IX'", "4", "C 4"),
    W("rk-1839-russell-history-france", "historyoffrancef02russ", "us1830", "John Russell", "History of France ... arranged for the use of schools", 1839, "Philadelphia", "us", "yes", "", "This eighth and last crusade", "", "8", "L2 8"),
    W("rk-1847-grimshaw-questions-history-england", "questionsadapted02grim", "us1840", "[William Grimshaw]", "Questions adapted to Grimshaw's History of England", 1847, "Philadelphia", "us", "no", "none", ""),
    W("rk-1842-fredet-modern-history", "modernhistoryfro00fred", "us1840", "Peter Fredet", "Modern History", 1842, "Baltimore", "us", "no", "none", ""),
    W("rk-1849-hart-elements-universal-history", "elementsunivers01hartgoog", "us1840", "[Hart]", "Elements of Universal History", 1849, "Philadelphia", "us", "yes", "modern_eight", "The fifth crusade ? The sixth crusade ? The seventh crusade ? The eighth crusade ?", "headings: Fourth Crusade 1203, Fifth Crusade 1217 (Andrew II), Sixth Crusade 1228 (Frederick II), [Seventh], Crusade 1270; review questions run fourth to eighth", "8", "C 4, D 5, F 6, L1 7, L2 8"),
    W("rk-1854-worcester-elements-history", "elementsofhistor00worc", "us1850", "Joseph Emerson Worcester", "Elements of History, Ancient and Modern, new ed.", 1854, "Boston: W. J. Reynolds", "us", "yes", "", "collected an army ... in a fourth crusade", "", "4", "C 4"),
    W("rk-1854-russell-history-france", "historyoffrancef01russ", "us1850", "John Russell", "History of France ... for the use of schools", 1854, "Philadelphia", "us", "yes", "", "This eighth and last crusade", "", "8", "L2 8"),
    W("rk-1855-kerney-compendium-history", "compendiumofanci00kernuoft", "us1850", "M. J. Kerney", "A Compendium of Ancient and Modern History", 1855, "Baltimore", "us", "yes", "moreri_eight", "1270 Eighth and last Crusade", "Fourth 1195 Henry [VI]; Fifth 1202-04; Sixth = Damietta, Frederick II told inside; Seventh 1248", "8", "H6 4, C 5, D 6, L1 7, L2 8"),
    W("rk-1854-dickens-childs-history-england", "childshistoryofe00dickrich", "us1850", "Charles Dickens", "A Child's History of England", 1854, "New York: Harper", "us", "no", "none", ""),
    W("rk-1861-taylor-manual-modern-history", "manualofmodernhi00tayluoft", "us1860", "W. C. Taylor", "A Manual of Modern History (revised American ed.)", 1861, "New York", "us", "yes", "", "Six principal crusades followed the first great movement", "total 7 stated; review questions ask 'Who led the ninth crusade?' (unclear, not coded)", "7", "C 4, D 5; total 7"),
    W("rk-1866-parley-universal-history", "peterparleysuni02hawtgoog", "us1860", "Peter Parley [S. G. Goodrich]", "Peter Parley's Universal History", 1866, "New York", "us", "no", "none", "Last crusade begun 1248", "first crusade and 'last crusade' only (chronology)"),
    W("rk-1862-berard-school-history-england", "schoolhistoryen00beragoog", "us1860", "A. B. Berard", "School History of England", 1862, "New York: A. S. Barnes", "us", "no", "none", ""),
    W("rk-1874-thalheimer-manual-mediaeval-modern", "manualofmediaeva00thal", "us1870", "M. E. Thalheimer", "A Manual of Mediaeval and Modern History", 1874, "Cincinnati", "us", "yes", "modern_eight", "Sixth Crusade. Frederic II, King of Jerusalem 75 Seventh Crusade, led by Louis IX", "the Eighth Crusade (Louis IX's Tunis expedition with Prince Edward); 'Last Crusade. Capture of Acre' is a heading", "8", "C 4, D 5, F 6, L1 7, L2 8"),
    W("rk-1879-quackenbos-school-history-world", "illustratedschoo03quac", "us1870", "John D. Quackenbos", "Illustrated School History of the World", 1879, "New York", "us", "yes", "gibbon_seven", "Sixth and Seventh Crusades (1249-1254, 1269-1272)", "Frederick II 1228 told between fifth and sixth, unnumbered", "7", "C 4, D 5, L1 6, L2 7"),
    W("rk-1875-keightley-history-world", "historyofworld00keig", "us1870", "Thomas Keightley", "The History of the World", 1875, "Philadelphia", "us", "yes", "", "1248 The fifth Crusade", "text C 4; table L1 5", "5", "C 4, L1 5"),
    W("rk-1883-steele-brief-history-peoples", "briefhistoryofan01stee", "us1880", "J. Dorman Steele and Esther B. Steele", "A Brief History of Ancient, Mediaeval, and Modern Peoples", 1883, "New York: A. S. Barnes", "us", "yes", "modern_eight", "The Seventh and Eighth Crusades (1249, 1270) were conducted by Saint Louis", "'The Eight Crusades' in the outline", "8", "C 4, D 5, F 6, L1 7, L2 8"),
    W("rk-1885-smith-students-ecclesiastical-history", "historychristia01smitgoog", "us1880", "Philip Smith", "The Student's Ecclesiastical History, pt. II", 1885, "New York: Harper", "us", "yes", "moreri_eight_variant", "This last Crusade is variously reckoned the Seventh or the Eighth", "Henry VI's crusade fourth; 'Unsuccessful Sixth Crusade to Egypt' (1217-19); 'The Seventh Crusade. Louis IX. in Egypt'. American reprint of a British text.", "7", "H6 4, D 6, L1 7"),
    W("rk-1881-yonge-childs-history-france", "childshistoryoff00yonguoft", "us1880", "Charlotte M. Yonge", "Child's History of France", 1881, "New York", "us", "no", "none", ""),
    W("rk-1884-cottinger-elements-universal-history", "elementsofuniver00cott", "us1880", "H. M. Cottinger", "Elements of Universal History for Higher Institutes", 1884, "Boston", "us", "no", "none", ""),
    W("rk-1897-school-history-france", "schoolhistoryoff00ande", "us1890", "[Anderson?]", "A School History of France", 1897, "New York", "us", "yes", "", "he found at Venice the army of the fourth crusade", "", "4", "C 4"),
    W("rk-1896-duruy-history-france-en", "historyoffrance0000duru", "us1890", "Victor Duruy (abridged and translated)", "A History of France", 1896, "New York", "us", "yes", "", "Joinville shows in his Memoirs of the seventh crusade", "Fourth Crusade (1202-1204); 'Last Crusade of St. Louis'", "7", "C 4, L1 7"),
    W("rk-1891-duruy-history-middle-ages-en", "bwb_T3-CBT-006", "us1890", "Victor Duruy (translated)", "The History of the Middle Ages", 1891, "New York: Henry Holt", "us", "yes", "modern_eight", "Seventh and Eighth Crusades (1248 and 1270)", "Andrew II the fifth; 'The sixth crusade was more successful' (Frederick II)", "8", "C 4, D 5, F 6, L1 7, L2 8"),
    W("rk-1893-guest-handbook-english-history", "ahandbookenglis01guesgoog", "us1890", "M. J. Guest", "A Handbook of English History", 1893, "Boston", "us", "no", "none", "The last Crusade"),
    W("rk-1905-myers-mediaeval-modern-history", "mediaevalandmod00myergoog", "us1900", "Philip Van Ness Myers", "Mediaeval and Modern History", 1905, "Boston: Ginn", "us", "yes", "modern_eight", "The last four expeditions — the Fifth, Sixth, Seventh, and Eighth", "Fifth 1216-20 (Hungary, Cyprus), Sixth 1227-29 Frederick II, Seventh Louis IX", "8", "C 4, D 5, F 6, L1 7, L2 8"),
    W("rk-1901-terry-history-england", "ahistoryengland01terrgoog", "us1900", "Benjamin Terry", "A History of England", 1901, "Chicago", "us", "no", "none", ""),
    W("rk-1903-andrews-history-england", "historyofengland00andruoft", "us1900", "Charles M. Andrews", "A History of England", 1903, "Boston: Allyn and Bacon", "us", "no", "none", "to join Louis IX, his uncle, on the last crusade"),
    W("rk-1903-thalheimer-history-england", "historyofengland02thal", "us1900", "M. E. Thalheimer", "A History of England for the Use of Schools", 1903, "New York", "us", "yes", "", "to take part in the Eighth Crusade", "", "8", "L2 8"),
    W("rk-1914-higginson-english-history-americans", "englishhistoryfo03higg", "us1910", "T. W. Higginson and E. Channing", "English History for Americans", 1914, "New York", "us", "no", "none", ""),
    W("rk-1913-thomas-history-england", "historyofengland02thom", "us1910", "Allen C. Thomas", "A History of England", 1913, "Boston", "us", "yes", "", "This is generally known as the eighth and last crusade", "What is known as the fourth crusade (1202-1204)", "8", "C 4, L2 8"),
    W("rk-1912-harding-story-middle-ages", "bwb_S0-EHH-259", "us1910", "Samuel B. Harding", "The Story of the Middle Ages", 1912, "Chicago/New York: Scott, Foresman", "us", "yes", "frederick_fifth_seven", "The Sixth Crusade was led by the good King, St. Louis of France", "Fifth = Jerusalem recovered by treaty (Frederick II)", "6", "C 4, F 5, L1 6"),
    W("rk-1914-adams-civilization-middle-ages", "civilizationduri00ada", "us1910", "George Burton Adams", "Civilization during the Middle Ages, rev. ed.", 1914, "New York: Scribner", "us", "yes", "", "eight crusades, as they are commonly reckoned", "", "4", "C 4; total 8"),
]

C = []  # work, referent, type, ordinal, phrase


def add(w, *rows):
    for r in rows:
        C.append((w,) + r)


add("rk-1873-sforzosi-compendio-storia-italia", ("C", "ordinal", "4", "il fatto principale di questo tempo fu la quarta crociata"))
add("rk-1870-de-angeli-compendio-storia-universale", ("E1", "ordinal", "1", "In esso fu proclamata la prima crociata"),
    ("E2", "ordinal", "2", "per far bandire la seconda crociata da S. Bernardo"), ("E3", "ordinal", "3", "Terza crociata e morte di Federico I"),
    ("C", "ordinal", "4", "§ 8. La quarta crociata. Innocenzo fu anche il promotore della IV crociata"))
add("rk-1840-henrion-storia-chiesa-it", ("E1", "ordinal", "1", "durante questa prima crociata"))
add("rk-1845-marmocchi-corso-geografia-storica", ("E1", "ordinal", "1", "Geografia Storica dell'Asia Occidentale all'epoca della prima Crociata"))
add("rk-1806-tucker-sacred-profane-history", ("E1", "ordinal", "1", "the fruits of this first crusade"), ("E2", "ordinal", "2", "the principal agents in the second crusade"),
    ("E3", "ordinal", "3", "By whom was the third crusade undertaken?"))
add("rk-1900-guggenberger-general-history-christian-era", ("E1", "ordinal", "1", "§ 3. THE FIRST CRUSADE, 1095-1099"), ("E2", "ordinal", "2", "§ 7. THE SECOND CRUSADE, 1147-1149"),
    ("E3", "ordinal", "3", "THE THIRD CRUSADE, 1189-1192"), ("C", "ordinal", "4", "§ 3. THE DIVERSION OF THE FOURTH CRUSADE TO CONSTANTINOPLE"),
    ("D", "ordinal", "5", "559. The Fifth Crusade, 1217-1221"), ("L1", "ordinal", "6", "576. The Sixth Crusade, 1248-1252"),
    ("L2", "ordinal", "7", "Seventh Crusade, 1270-12[..] (chronological tables)"))
add("rk-1813-tytler-elements-philadelphia", ("E2", "ordinal", "2", "The second crusade set out from the west in 1146"), ("E3", "ordinal", "3", "In this third crusade the emperor Frederick died"),
    ("C", "ordinal", "4", "A fourth crusade was fitted out in 1202"), ("D", "ordinal", "5", "The object of a fifth crusade was to lay waste Egypt"),
    ("L1", "ordinal", "5", "1248 The fifth Crusade under St. Lewis (chronological table)"))
add("rk-1832-frost-outlines-universal-history", ("C", "ordinal", "4", "as the fourth crusade was then preparing to set out for Asia"),
    ("D", "ordinal", "5", "1216. The fifth crusade was chiefly composed of Germans ... Andrew"))
add("rk-1833-worcester-elements-history", ("C", "ordinal", "4", "collected an army to act against the Mahometans in a fourth crusade"))
add("rk-1849-hart-elements-universal-history", ("C", "ordinal", "4", "Fourth Crusade, 1203"), ("D", "ordinal", "5", "Fifth Crusade, 1217.— This expedition was undertaken by the king of Hungary"),
    ("F", "ordinal", "6", "Sixth Crusade, 1228.— The failure of the fifth crusade incited the pope"), ("L1", "ordinal", "7", "The seventh crusade? (review questions)"),
    ("L2", "ordinal", "8", "The eighth crusade? (review questions); heading 'Crusade, 1270'"))
add("rk-1854-worcester-elements-history", ("C", "ordinal", "4", "collected an army to act against the Mahometans in a fourth crusade"))
add("rk-1839-russell-history-france", ("L2", "ordinal", "8", "This eighth and last crusade"))
add("rk-1854-russell-history-france", ("L2", "ordinal", "8", "This eighth and last crusade"))
add("rk-1855-kerney-compendium-history", ("H6", "ordinal", "4", "A fourth Crusade was undertaken about the year 1195, in which Henry IV. [sic], emperor of Germany"),
    ("C", "ordinal", "5", "22. The Fifth Crusade ... Boniface, marquis of Montferrat, and Baldwin"), ("D", "ordinal", "6", "26. The Sixth Crusade ... John of Brienne ... Damietta"),
    ("L1", "ordinal", "7", "1248 Seventh Crusade."), ("L2", "ordinal", "8", "1270 Eighth and last Crusade."))
add("rk-1861-taylor-manual-modern-history", ("", "total", "7", "Six principal crusades followed the first great movement"),
    ("C", "ordinal", "4", "The fourth crusade was undertaken at the instigation of Innocent III (a.d. 1202)"), ("D", "ordinal", "5", "The fifth crusade was conducted by the king of Hungary"))
add("rk-1874-thalheimer-manual-mediaeval-modern", ("E2", "ordinal", "2", "The Second Crusade"), ("E3", "ordinal", "3", "The Third Crusade, Richard Coeur de Lion"),
    ("C", "ordinal", "4", "The Fourth Crusade 71 Capture of Constantinople"), ("D", "ordinal", "5", "Fifth Crusade. Germans in Egypt"),
    ("F", "ordinal", "6", "Sixth Crusade. Frederic II, King of Jerusalem"), ("L1", "ordinal", "7", "Seventh Crusade, led by Louis IX of France"),
    ("L2", "ordinal", "8", "The news in Europe of the fall of Antioch occasioned an Eighth Crusade"))
add("rk-1879-quackenbos-school-history-world", ("C", "ordinal", "4", "Fourth Crusade (1202-1204)"), ("D", "ordinal", "5", "Fifth Crusade (1216-1220)"),
    ("L1", "ordinal", "6", "Sixth and Seventh Crusades (1249-1254, 1269-1272)"), ("L2", "ordinal", "7", "Sixth and Seventh Crusades (1249-1254, 1269-1272)"))
add("rk-1875-keightley-history-world", ("C", "ordinal", "4", "as the fourth crusade was then preparing to set out for Asia"), ("L1", "ordinal", "5", "1248 The fifth Crusade (chronological table)"))
add("rk-1883-steele-brief-history-peoples", ("", "total", "8", "1-8. The Eight Crusades"), ("C", "ordinal", "4", "The Fourth Crusade (1202)"),
    ("D", "ordinal", "5", "The Fifth Crusade (1218), led by the King of Hungary"), ("F", "ordinal", "6", "The Sixth Crusade (1228) was a pacific one"),
    ("L1", "ordinal", "7", "The Seventh and Eighth Crusades (1249, 1270) were conducted by Saint Louis"), ("L2", "ordinal", "8", "The Seventh and Eighth Crusades (1249, 1270)"))
add("rk-1885-smith-students-ecclesiastical-history", ("H6", "ordinal", "4", "His Ecclesiastical Policy — The Fourth Crusade — Deaths of Henry and Celestine"),
    ("D", "ordinal", "6", "Unsuccessful Sixth Crusade to Egypt"), ("L1", "ordinal", "7", "The Seventh Crusade. Louis IX. in Egypt"))
add("rk-1897-school-history-france", ("C", "ordinal", "4", "he found at Venice the army of the fourth crusade"))
add("rk-1896-duruy-history-france-en", ("C", "ordinal", "4", "Fourth Crusade (1202-1204)"), ("L1", "ordinal", "7", "Joinville shows in his Memoirs of the seventh crusade"))
add("rk-1891-duruy-history-middle-ages-en", ("E2", "ordinal", "2", "Second Crusade (1147)"), ("E3", "ordinal", "3", "Third Crusade (1189)"),
    ("C", "ordinal", "4", "Fourth Crusade (1201-1204)"), ("D", "ordinal", "5", "Andrew II, King of Hungary, conducted the fifth crusade"),
    ("F", "ordinal", "6", "The sixth crusade was more successful ... The Emperor Frederick II"), ("L1", "ordinal", "7", "Seventh and Eighth Crusades (1248 and 1270)"),
    ("L2", "ordinal", "8", "Seventh and Eighth Crusades (1248 and 1270)"))
add("rk-1905-myers-mediaeval-modern-history", ("", "total", "8", "The last four expeditions — the Fifth, Sixth, Seventh, and Eighth"),
    ("E2", "ordinal", "2", "III. The Second Crusade (1147-1149)"), ("E3", "ordinal", "3", "IV. The Third Crusade (1189-1192)"), ("C", "ordinal", "4", "V. The Fourth Crusade (1202-1204)"),
    ("D", "ordinal", "5", "The Fifth Crusade (1216-1220) was led by the kings of Hungary and Cyprus"),
    ("F", "ordinal", "6", "The Sixth Crusade (1227-1229), headed by Frederick II"), ("L1", "ordinal", "7", "The Seventh Crusade ... was under the lead of Louis IX"),
    ("L2", "ordinal", "8", "the Fifth, Sixth, Seventh, and Eighth"))
add("rk-1903-thalheimer-history-england", ("L2", "ordinal", "8", "to take part in the Eighth Crusade"))
add("rk-1913-thomas-history-england", ("C", "ordinal", "4", "What is known as the fourth crusade (1202-1204)"), ("L2", "ordinal", "8", "This is generally known as the eighth and last crusade"))
add("rk-1912-harding-story-middle-ages", ("C", "ordinal", "4", "The Fourth Crusade takes Constantinople (1204)"),
    ("F", "ordinal", "5", "As a result of the Fifth Crusade, Jerusalem was recovered for a while; but this was accomplished through a treaty"),
    ("L1", "ordinal", "6", "The Sixth Crusade was led by the good King, St. Louis of France"))
add("rk-1914-adams-civilization-middle-ages", ("", "total", "8", "eight crusades, as they are commonly reckoned"), ("C", "ordinal", "4", "the fourth crusade assembled"))


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def draw_rows(src):
    dcols, drows = read(DATA / "strand_k" / "draw.csv")
    ucols, urows = read(DATA / "strand_k" / "universe.csv")
    have_cells = {r["cell"] for r in urows}
    for p in sorted(src.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        cell = f"{c['l']}{c['d']}"
        if cell in have_cells:
            continue
        lang = LANG[c["l"]]
        st = Counter(e["status"] for e in c["examined"])
        kept = 0
        cnt = Counter()
        for d in c["drawn"]:
            dec, why, wid = IN.get(d["id"], ("out", OUT.get(d["id"], "not a school book on reading"), ""))
            if dec == "in" and kept >= 4:
                dec, wid = "in_not_kept", ""
            status = {"in": "kept", "in_not_kept": "in_not_kept", "out": "out"}[dec]
            if status == "kept":
                kept += 1
            cnt[status] += 1
            drows.append(dict(cell=cell, language=lang, decade=c["d"], rank=d["rank"], identifier=d["id"], title=d["title"][:200],
                              date=d["date"][:4], status=status, school_marker="yes",
                              screen=(f"in: {why}" if dec != "out" else f"out: {why}") + (" (5th in cell: not kept)" if status == "in_not_kept" else ""),
                              work_id=wid, notes="5th or later eligible item in the cell" if status == "in_not_kept" else ""))
        b = 1914 if c["d"] == 1910 else c["d"] + 9
        urows.append(dict(cell=cell, language=lang, decade=c["d"], date_from=f"{c['d']}-01-01", date_to=f"{b}-12-31",
                          universe_n=c["universe_n"], queried_on=TODAY, examined=len(c["examined"]),
                          no_school_marker=st["no_school_marker"], not_british=st["not_us"], imprint_not_found=st["imprint_not_found"],
                          no_text=st["no_text"] + st["fetch_error"], crusades_lt3=st["crusades_lt3"], duplicate=st["dup_title_in_cell"],
                          prescreened=len(c["drawn"]), kept=cnt["kept"], kept_uncoded=0, in_not_kept=cnt["in_not_kept"],
                          notes=f"stop rule: {c['stop']}; container run (scripts/strand_k_draw.py)" + ("; US cell: not_british column counts non-US imprints" if c["l"] == "us" else "")
                          + (f"; {st['fetch_error']} fetch errors counted under no_text" if st["fetch_error"] else "")))
    write(DATA / "strand_k" / "draw.csv", dcols, drows)
    write(DATA / "strand_k" / "universe.csv", ucols, urows)


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/kdraw")
    if src.exists():
        draw_rows(src)
    wcols, works = read(DATA / "works.csv")
    ccols, claims = read(DATA / "claims.csv")
    have = {w["work_id"]: w for w in works}
    for item in WORKS:
        if item["work_id"] in have:
            continue
        row = {c: "" for c in wcols}
        row.update(research_pass="strand_k", census_frame="k_school", genre="School", verification_level="full_text", checked_on=TODAY)
        row.update({k: v for k, v in item.items() if k in wcols})
        works.append(row)
        have[item["work_id"]] = row
    for wid in ("si-1845-levi-alvares-elementi-it", "si-1890-zalla-storia-medio-evo", "sd2-1870-anderson-manual"):
        w = have[wid]
        if "k_school" not in w["census_frame"]:
            w["census_frame"] = (w["census_frame"] + ";" if w["census_frame"] else "") + "k_school"
    key = {(c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"]) for c in claims}
    used = {int(c["claim_id"][1:]) for c in claims if c["claim_id"][1:].isdigit()}
    nxt = max([n for n in used if FIRST <= n <= LAST] or [FIRST - 1]) + 1
    added = 0
    for (w, ref, typ, o, phrase) in C:
        assert w in have, w
        if (w, ref, typ, o) in key:
            continue
        assert nxt <= LAST
        cell = next((x["notes"].split("cell ")[1].split(",")[0] for x in WORKS if x["work_id"] == w), "")
        row = {c: "" for c in ccols}
        row.update(claim_id=f"c{nxt:05d}", work_id=w, count="main", referent_id=ref, claim_type=typ, ordinal=o, phrase=phrase,
                   locator=f"archive.org OCR text ({have[w]['url'].rsplit('/', 1)[-1]})", evidence_scope="claim",
                   verification_level="full_text", checked_on=TODAY, coder=CODER, notes=f"Strand K school draw {cell}")
        claims.append(row)
        nxt += 1
        added += 1
    write(DATA / "works.csv", wcols, works)
    write(DATA / "claims.csv", ccols, claims)
    print(f"claims +{added}")


if __name__ == "__main__":
    main()
