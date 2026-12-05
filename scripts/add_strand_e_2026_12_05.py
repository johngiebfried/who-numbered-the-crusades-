"""Strand E, session 1 (5 December 2026): the origin works and the division test.

Reads were made in the browser (archive.org djvu text, in-book search and IIIF page images; see
scripts/browser/strand_e.js). This script writes what was read into works.csv, claims.csv and the
Strand E companion tables (data/strand_e/claim_loci.csv, claim_attrs.csv, work_attrs.csv,
divisions.csv), plus agents, work_agents and reasons.

Rerunnable: works, claims and companion rows already present are skipped or refreshed. Then run
derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SE = DATA / "strand_e"
TODAY, CODER = "2026-12-05", "Claude"
SRC, FRAME = "strand_e", "strand_e"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


IIIF = "https://iiif.archive.org/iiif/{id}${leaf}/full/,1400/0/default.jpg"
FUL = "fullerholywarre"

# ---------------------------------------------------------------- works (new rows)
WORKS = [
    dict(work_id="se-1676-maimbourg-croisades", label="Maimbourg, Histoire des croisades, 4 vols (archive.org copies dated 1676-1679)",
         author="Louis Maimbourg SJ", work="Histoire des croisades pour la délivrance de la Terre Sainte",
         edition="12mo, 4 vols (Livres I-III, IV-VI, VII-IX, X-XII)", year_label="1676-1679 (volumes as dated by archive.org; title pages not checked)",
         year_sort="1676", place_publisher="Paris (from the archive.org records)", volume="1-4",
         pages="Sommaire des livres of each volume; vol. 2 end (Livre VI); vol. 3 p. 10, p. 79; vol. 4 Table des matières",
         language="French", tradition="France", genre="History", census_frame="e_canon", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3, H6 4", organized_by="books (Livres I-XII) with summaries",
         scheme_family="", signature_match="no", differing_slots="",
         how_verified="archive.org djvu text and in-book search (browser); Livre VII summary and vol. 3 p. 10 viewed on the page image",
         url="https://archive.org/details/bub_gb_GJ7SMdbBEQIC", verification_level="full_text", title_page_checked="no",
         title_page_note="Dates are archive.org metadata: vol. 1 bub_gb_CNb-dU5hXKYC (1677), vol. 2 bub_gb_sR6rSgXD8A0C (1679), vol. 3 bub_gb_GJ7SMdbBEQIC (1676), vol. 4 bub_gb_6fy2aWCtvRMC (1678); probably volumes of more than one printing",
         research_pass=SRC,
         notes="Numbers only the first four expeditions and only in passing: 'la fin de cette première Croisade' (vol. 1 summary and end of Livre III), 'la seconde Croisade' (vol. 4 index, twice), 'la troisième Croisade' (vol. 3 p. 79, of Conrad of Montferrat), and 'cette quatrième Croisade' for Henry VI's expedition (Livre VII summary; vol. 3 p. 10, 1196). Volume 2 ends Livre VI and the first part: 'ce qui donna lieu à une nouvelle Croisade, qui fut encore suivie de trois autres, qu'on verra dans la suite de cette Histoire. Fin du second Tome.' That implies seven crusades (three told, one new, three more) but states no total and numbers none after the fourth; not coded as a total (implied ordinals are not coded, decision of 28 Nov 2026). The fourth unit begins exactly at Livre VII, the first book of the second part. No ordinal from the fifth up in any volume (OCR, long-s spellings included)."),
    dict(work_id="se-1685-maimbourg-nalson", label="Maimbourg, The History of the Crusade, trans. John Nalson (1685)",
         author="Louis Maimbourg; trans. John Nalson", work="The History of the Crusade; or, The Expeditions of the Christian Princes for the Conquest of the Holy Land",
         year_label="1685", year_sort="1685", place_publisher="London", language="English", tradition="Britain", pub_country="England",
         genre="History (translation)", census_frame="e_canon", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, H6 4", organized_by="parts and books with summaries",
         signature_match="no", how_verified="archive.org djvu text (browser), EEBO-derived scan",
         url="https://archive.org/details/bim_early-english-books-1641-1700_the-history-of-the-crusa_maimbourg-louis_1685",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Translation; not evidence for the French. The contents summaries carry the numbers: 'which concluded this first Crusade', 'till the time of the Second Crusade', 'The extreme Violence of King Richard ... which gives occasion to a fourth Crusade. P. 186', then 'PART III. BOOK I. The little disposition which was found in Europe to this fourth Crusade'. The end of Part II keeps the count: 'which gave occasion to a new Crusade, which was also followed by three others, as in the ensuing History may be seen.' 'Crusades' also means crusaders here ('the return of the Crusades', 'diverse new Crusades had come to joyn themselves'): the noun is not yet only a count noun for expeditions."),
]

M94 = "bim_early-english-books-1641-1700_the-great-historical-ge_moreri-louis_1694"
WORKS += [
    dict(work_id="se-1683-moreri-3e", label="Moréri, Le grand dictionaire historique, 3rd ed., vol. 1 (1683)",
         author="Louis Moréri", work="Le grand dictionaire historique, ou le mélange curieux de l'histoire sacrée et profane",
         edition="Troisième édition, corrigée, & divisée en deux tomes", year_label="1683", year_sort="1683",
         place_publisher="Lyon: Jean Girin & Barthélemy Rivière; Paris: Denis Thierry", volume="1", pages="1038",
         headword="(CROISADE absent)", language="French", tradition="France", genre="Reference", census_frame="e_reference_gaps",
         enumerates="no", organized_by="", scheme_family="none", signature_match="no",
         how_verified="archive.org djvu text and in-book search (browser); p. 1038 viewed on the page image",
         url="https://archive.org/details/bub_gb_IbA-AAAAcAAJ", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="Title page in the text layer: 'Troisième Edition, corrigée, & divisée en deux Tomes ... A Lyon, chez Jean Girin, & Barthélemy Rivière ... et se vend à Paris, chez Denis Thierry ... M.DC.LXXXIII'",
         research_pass=SRC,
         notes="No CROISADE article: on p. 1038 (leaf n1063, image viewed) CROESUS is followed directly by CROISSANT. Crusades appear only inside other entries. With the 1689 Supplement (sa-1689-moreri) this dates the numbered article between 1683 and 1689, after Moréri's death (1680). The 1681 copy on archive.org (bub_gb_Q9tPAAAAcAAJ) is the G-Z volume and the 1691 (Gallica mirror) and 1694 (bub_gb_Fs1MAAAAcAAJ) copies are other volumes; none reaches CROISADE."),
    dict(work_id="se-1694-moreri-english", label="The Great Historical, Geographical and Poetical Dictionary (London, 1694)",
         author="Louis Moréri; with collections by Edmund Bohun", work="The Great Historical, Geographical and Poetical Dictionary; being a curious miscellany of sacred and prophane history",
         year_label="1694", year_sort="1694", place_publisher="London: Henry Rhodes, Luke Meredith, John Harris and Thomas Newborough",
         pages="art. Croisade, leaves n385-n387", headword="Croisade", language="English", tradition="Britain", pub_country="England",
         genre="Reference", census_frame="e_reference", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, H6 4, C 5, D+F+B 6, L1 7, L2 8; 'Eight in all'", organized_by="run-in sequence in one entry",
         scheme_family="moreri_eight", signature_match="no", differing_slots="fourth,fifth,sixth,seventh",
         how_verified="archive.org djvu text (browser); the opening of the entry (total, first to third) viewed on the page images",
         url=f"https://archive.org/details/{M94}", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="Imprint in the text layer: 'Printed for Henry Rhodes, near Bride-Lane ...; Luke Meredith ...; John Harris ...; and Thomas Newborough ..., MDCXCIV'; the title adds the 'Historical and Geographical Collections of Edmond Bohun, Esq.'",
         research_pass=SRC,
         notes="The earliest stated total of eight in the record: 'Croisade, a name given the Christian Expeditions against the Infidels for the Conquest of the Holy Land, because they who engaged themselves in the Undertaking, wore a Cross on their Cloths, and had one in their Standards. There were Eight in all; the first in 1096' (catchword 'Eight' at the foot of leaf n385, image viewed). The French source, the 1689 Supplement, opens without a total ('Voicy quelle fut l'occasion de la première Croisade'); the total appears to be the English compiler's. Seven years before Basnage's 'On compte 8. Croisades' (1701). The units run on in the text, not as headed sections: 'The Second in 1144', 'The Third in 1188', 'The Fourth was undertaken in 1195 by the Emperor Henry the VIth', 'The Fifth Croisade was published by Pope Innocent III's order in 1198', 'The Sixth took the Town of Damietta' (then Frederick II in 1228 and Richard of Cornwall's 'good English Croisade' of 1240 inside it), 'The Seventh was led by St. Lewis', 'the Eighth Croisade in 1270'. Elsewhere the dictionary uses 'Croisado' for crusaders and 'Croisade' for a papal crusade grant in Spain."),
]

NEG = "OCR search of the whole volume for ordinal + expeditio/cruciata/profectio/peregrinatio/passagium/bellum sacrum, long-s and u/v spellings; no page image viewed; a negative at OCR level only"
WORKS += [
    dict(work_id="se-1677-hofmann-lexicon", label="J. J. Hofmann, Lexicon universale (1677)", author="Johann Jacob Hofmann",
         work="Lexicon universale historico-geographico-chronologico-poetico-philologicum", year_label="1677", year_sort="1677",
         place_publisher="Basel", volume="1-2", language="Latin", tradition="Switzerland", genre="Reference", census_frame="e_reference",
         enumerates="no", scheme_family="none", signature_match="no", how_verified="archive.org djvu text (browser): " + NEG,
         url="https://archive.org/details/bub_gb_zSxfck1ntLYC", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="No CRUCIATA entry and no numbered crusade found in either volume (bub_gb_zSxfck1ntLYC, bub_gb_ZdbXNUqM1bMC). The 1698 edition adds a short CRUCIATA entry that defines the word only (se-1698-hofmann-lexicon)."),
    dict(work_id="se-1698-hofmann-lexicon", label="J. J. Hofmann, Lexicon universale, editio absolutissima (1698)", author="Johann Jacob Hofmann",
         work="Lexicon universale, historiam sacram et profanam omnis aevi ... editio absolutissima", year_label="1698", year_sort="1698",
         place_publisher="Leiden", volume="1-4", headword="CRUCIATA", language="Latin", tradition="Switzerland", genre="Reference",
         census_frame="e_reference", enumerates="no", scheme_family="none", signature_match="no",
         how_verified="archive.org djvu text and in-book search (browser): " + NEG, url="https://archive.org/details/bub_gb_BagYszrYwvYC",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="CRUCIATA (vol. 1, leaf n1072, OCR): 'CRUCIATA, Gall. la Croisade, ex Romana consuetudine ...', used not only of the wars against Turks and Saracens but also of Montfort's war; a definition, no list and no numbers. Cross-references point to 'de Bello Sacro'. Place from the catalog records (Leiden: Hackius et al.), not checked."),
    dict(work_id="se-1682-pufendorf-einleitung", label="Pufendorf, Einleitung zu der Historie der vornehmsten Reiche und Staaten (1682)",
         author="Samuel Pufendorf", work="Einleitung zu der Historie der vornehmsten Reiche und Staaten, so itziger Zeit in Europa sich befinden",
         year_label="1682", year_sort="1682", place_publisher="(imprint garbled in the text layer; not read)",
         language="German", tradition="Germany", genre="School", census_frame="e_school", enumerates="no", scheme_family="none", signature_match="no",
         how_verified="archive.org djvu text of the MDZ copy (browser), first edition", url="https://archive.org/details/11343463bsb",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="Numbers no crusade. The French chapter: 'Man fieng auch umb dieselbige Zeit an die Züge in das Heilige Land zu thun ... welche Raserey bey zweyhundert Jahr währete', with 'dieser Heil. Krieg' for the whole; each later expedition is 'einen Zug in das heilige Land' under its ruler (Conrad III, Frederick I, Henry VI, Frederick II in 1228, Louis IX at Damietta). 'Croisade' appears only for the crusade preached against Peter of Aragon and for Portuguese 'Crusaden' coins. Dedicated to Ernst Ludwig of Hesse (text layer); the most widely used history textbook of Protestant Europe."),
    dict(work_id="se-1695-pufendorf-english", label="Pufendorf, An Introduction to the History of the Principal Kingdoms and States of Europe (1695)",
         author="Samuel Pufendorf; English translation", work="An Introduction to the History of the Principal Kingdoms and States of Europe",
         year_label="1695", year_sort="1695", place_publisher="London", language="English", tradition="Britain", pub_country="England",
         genre="School", census_frame="e_school", enumerates="partial", signature_match="no",
         how_verified="archive.org djvu text (browser), EEBO-derived scan",
         url="https://archive.org/details/bim_early-english-books-1641-1700_an-introduction-to-the-h_pufendorf-samuel_1695",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Translation; not evidence for the German. Adds one ordinal the German lacks: 'About the same time the first Expedition was undertaken into the Holy Land, which Extravagancy continued for near 200 Years after' (German: 'die Züge in das Heilige Land'). Otherwise 'an Expedition into the Holy Land' for each."),
    dict(work_id="se-1549-herold-bello-sacro", label="B. J. Herold, De bello sacro continuatae historiae libri VI (1549)", author="Basilius Johannes Herold",
         work="De bello sacro continuatae historiae libri VI (with William of Tyre)", year_label="1549", year_sort="1549", place_publisher="Basel",
         language="Latin", tradition="Switzerland", genre="History", census_frame="e_pre1639", enumerates="no", scheme_family="none", signature_match="no",
         how_verified="archive.org djvu text (browser): " + NEG, url="https://archive.org/details/bub_gb_UOzpfUQD59oC",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Pre-1639 check for H3: no crusade ordinal in the continuation (six books)."),
    dict(work_id="se-1584-reineck-chronicon", label="R. Reineck (ed.), Chronicon Hierosolymitanum (1584)", author="Reiner Reineck (ed.)",
         work="Chronicon Hierosolymitanum, id est, de bello sacro historia, exposita libris XII", year_label="1584", year_sort="1584",
         place_publisher="Helmstedt", language="Latin", tradition="Germany", genre="History", census_frame="e_pre1639", enumerates="no",
         scheme_family="none", signature_match="no", how_verified="archive.org djvu text (browser): " + NEG,
         url="https://archive.org/details/chroniconhierosolymitanumrein", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Found in the pre-1639 search and added to the check: twelve books on the 'bellum sacrum', no crusade ordinal."),
    dict(work_id="se-1611-bongars-gesta", label="J. Bongars (ed.), Gesta Dei per Francos (1611)", author="Jacques Bongars (ed.)",
         work="Gesta Dei per Francos, sive orientalium expeditionum et regni Francorum Hierosolimitani historia", year_label="1611", year_sort="1611",
         place_publisher="Hanau", volume="1-2", language="Latin", tradition="France", genre="History", census_frame="e_pre1639", enumerates="no",
         scheme_family="none", signature_match="no", how_verified="archive.org djvu text (browser): " + NEG,
         url="https://archive.org/details/GestaDeiPerFrancosSiveOrientaliuT1et2", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Bongars's own apparatus numbers nothing; the title's unit is 'orientales expeditiones'. 'Prima expeditio' occurs only inside the medieval texts he edits (William of Tyre: 'dux Godefridus prima expeditione'; 'qui primam expeditionem secutus'; Guibert: 'expeditio prima'), the medieval habit of calling 1096-99 the first expedition. The preface's 'primam peregrinationem' is Peter the Hermit's earlier pilgrimage."),
]
HUB = "10032499bsb"
WORKS += [
    dict(work_id="se-1702-huebner-kurtze-fragen", label="Johann Hübner, Kurtze Fragen aus der Politischen Historia, Theil I (1702 copy)",
         author="Johann Hübner", work="Kurtze Fragen aus der Politischen Historia, biß auf gegenwärtige Zeit continuiret, und mit einer nützlichen Einleitung vor die Anfänger auch vollständigem Register vermehret, Theil I",
         year_label="1702 (archive.org copy of Theil I; first edition 1697)", year_sort="1702", place_publisher="(imprint not read)", volume="1",
         pages="600-601 (Das V. Buch, III. Stück vom Käyserthum im Orient, Fragen XV-XVI)", language="German", tradition="Germany",
         genre="School", census_frame="e_school", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, F 4, L1 5; 'ihrer Fünffe'",
         organized_by="question and answer", scheme_family="other", signature_match="no", differing_slots="fourth,fifth,sixth,seventh,eighth",
         how_verified="archive.org djvu text of the MDZ copy (browser); pp. 600-601 viewed on the page images",
         url=f"https://archive.org/details/{HUB}", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="A school question book (Hübner was rector of the Merseburg gymnasium). Question XV, 'Was sind in solcher Zeit vor Züge nach dem Gelobten Lande gethan worden?', answers that hardly a year passed without new expeditions, 'Dennoch aber / wenn man die Haupt-Expeditiones rechnen will / so sind ihrer Fünffe gewesen': 1099 under Henry IV (Godfrey), 1147 under Conrad III with Louis VII, 1189 under Frederick Barbarossa with Philip II and Richard I, 'Der vierdte Zug geschahe Anno 1230. zur Zeit Käysers FRIDERICI II.', 'Der fünffte Zug geschahe Anno 1248 ... Die Haupt-Person war LUDOVICUS IX.' Each Zug is its own paragraph. A German five with Frederick II fourth and Louis IX fifth, the shape of the universal table in Stein's atlas of 1842 (sb-de-1842-stein-atlas-universal); a candidate for that table's source. Henry VI, 1202-04, Damietta, the Barons' Crusade, Tunis and Edward are not counted among the 'Haupt-Expeditiones'. The 1701 and 1715 archive.org copies are other Theile."),
    dict(work_id="se-1708-huebner-lexicon", label="Johann Hübner (ed.), Reales Staats-, Zeitungs- und Conversations-Lexicon (1708)",
         author="Johann Hübner (preface)", work="Reales Staats-, Zeitungs- und Conversations-Lexicon", year_label="1708", year_sort="1708",
         place_publisher="Leipzig: Gleditsch (catalog; not read)", headword="Croisade", language="German", tradition="Germany", genre="Reference",
         census_frame="e_reference", enumerates="partial", numbering_shorthand="total 8; first end of 11th century; last 1270 under Louis IX",
         organized_by="", scheme_family="stated_only", signature_match="no",
         how_verified="archive.org djvu text of MDZ copies (browser): 1708 (10541372bsb) and 1713 (11245539bsb), same text", url="https://archive.org/details/10541372bsb",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="'Croisade, ein Verbündniß, krafft dessen man in der Römisch-Catholischen Kirche das Zeichen des Creutzes auf seine Kleider gehefftet hat, mit dem Vorsatz, wider die Ungläubigen oder so genannten Ketzer zu Felde zu ziehen. Man zehlet 8. Croisaden, deren die erste gegen das Ende des XI. Seculi geschehen, die letzte aber trug sich 1270 zu, und praesidirte selbige Ludwig der Heilige, König [in Franckreich].' 'Creutz-Zug' and 'Creutzfahrten' are cross-referred to Croisade. Confirms at full text the 1704 row known only from Maier (sa-de-1704-huebner). Same author as the school book that counts five (se-1702-huebner-kurtze-fragen): the reference work repeats the French total, the school book has its own count."),
]
ATTRS_B_H = [
    dict(work_id="se-1702-huebner-kurtze-fragen", frame_id="ES08", register="school", audience="college", confession="protestant", division_match="n/a",
         narrates_post3="2", prior_known="no", notes="Question-and-answer book for gymnasium pupils"),
    dict(work_id="se-1708-huebner-lexicon", frame_id="ERF07", register="reference", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
]
HL = lambda leaf: [("narrative", f"p. 60{0 if leaf == 711 else 1}, leaf n{leaf} (answer to question XV)", "yes", f"https://iiif.archive.org/iiif/{HUB}${leaf}/full/full/0/default.jpg")]
CL_H = [
    ("se-1702-huebner-kurtze-fragen", "main", "", "total", "5", "Dennoch aber / wenn man die Haupt-Expeditiones rechnen will / so sind ihrer Fünffe gewesen", "p. 600, Frage XV", {}, HL(711), "Expeditiones", ""),
    ("se-1702-huebner-kurtze-fragen", "main", "E1", "ordinal", "1", "Der erste Zug geschahe Anno 1099. zur Zeit Käysers HENRICI IV. als GODOFREDUS von BOUILLON die Armee commandirte", "p. 600", {}, HL(711), "Zug", "ordinal+name"),
    ("se-1702-huebner-kurtze-fragen", "main", "E2", "ordinal", "2", "Der andre Zug geschahe Anno 1147. zur Zeit Käysers CONRADI III. welchem der König in Franckreich Ludovicus VII. auch mit beywohnte", "p. 600", {}, HL(711), "Zug", "ordinal+name"),
    ("se-1702-huebner-kurtze-fragen", "main", "E3", "ordinal", "3", "Der dritte Zug geschah Anno 1189. zur Zeit Käysers FRIDERICI BARBAROSSAE", "p. 601", {}, HL(712), "Zug", "ordinal+name"),
    ("se-1702-huebner-kurtze-fragen", "main", "F", "ordinal", "4", "Der vierdte Zug geschahe Anno 1230. zur Zeit Käysers FRIDERICI II. in welchem Jerusalem zwar wieder erobert / aber auch bald wieder verlohren ward", "p. 601", {}, HL(712), "Zug", "ordinal+name"),
    ("se-1702-huebner-kurtze-fragen", "main", "L1", "ordinal", "5", "Der fünffte Zug geschahe Anno 1248. kurtz vor dem grossen Interregno in Deutschland. Die Haupt-Person war LUDOVICUS IX. oder SANCTUS, König in Franckreich", "p. 601", {}, HL(712), "Zug", "ordinal+name"),
    ("se-1708-huebner-lexicon", "main", "", "total", "8", "Man zehlet 8. Croisaden / deren die erste gegen das Ende des XI. Seculi geschehen, die letzte aber trug sich 1270 zu", "art. Croisade", {}, [("narrative", "art. Croisade", "no", "")], "Croisaden", ""),
    ("se-1708-huebner-lexicon", "main", "L2", "unnumbered", "", "die letzte aber trug sich 1270 zu, und praesidirte selbige Ludwig der Heilige", "art. Croisade", {"label": "last"}, [("narrative", "art. Croisade", "no", "")], "", "leader_name"),
]
ATTRS_B = ATTRS_B_H + [
    dict(work_id="se-1677-hofmann-lexicon", frame_id="ERF01", register="reference", audience="scholars", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1698-hofmann-lexicon", frame_id="ERF01", register="reference", audience="scholars", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1682-pufendorf-einleitung", frame_id="ES23", register="school", audience="court;general", confession="protestant", division_match="n/a", narrates_post3="5", prior_known="no",
         notes="Dedication to a prince; preface addresses young readers"),
    dict(work_id="se-1695-pufendorf-english", frame_id="ES23", register="school", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1549-herold-bello-sacro", frame_id="EP01", register="erudite", audience="scholars", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1584-reineck-chronicon", frame_id="EP01", register="erudite", audience="scholars", confession="protestant", division_match="n/a", prior_known="no",
         notes="Added during the pre-1639 search"),
    dict(work_id="se-1611-bongars-gesta", frame_id="EP03", register="erudite", audience="scholars", confession="protestant", division_match="n/a", prior_known="no"),
]
PUF = "se-1682-pufendorf-einleitung"
CL_B = [
    (PUF, "main", "H6", "unnumbered", "", "Er starb Anno 1198. da er einen Zug nach dem heiligen Lande vorhatte / und bereits eine Armee voraus geschickt", "German chapter, Henry VI", {}, [("narrative", "Henry VI", "no", "")], "Zug", "leader_name"),
    (PUF, "main", "F", "unnumbered", "", "Anno 1228. [zog er] in Palaestinam, und bekam Jerusalem wieder aus der Saracenen Hände", "German chapter, Frederick II", {}, [("narrative", "Frederick II", "no", "")], "", "date"),
    (PUF, "main", "L1", "unnumbered", "", "Und da sich der König nach Damiata zuruck ziehen wolte / ward er unterwegens angegriffen ... und er selbst gefangen", "French chapter, Louis IX", {}, [("narrative", "Louis IX", "no", "")], "", "leader_name"),
    (PUF, "main", "E", "unnumbered", "", "Ihm folgte sein Sohn Eduard / so damahls im Heiligen Lande war", "English chapter, Henry III", {}, [("narrative", "Henry III", "no", "")], "", "leader_name"),
    ("se-1695-pufendorf-english", "main", "E1", "ordinal", "1", "About the same time the first Expedition was undertaken into the Holy Land, which Extravagancy continued for near 200 Years after",
     "French chapter (OCR offset 415467)", {"notes": "translator's addition; the German has no ordinal"}, [("narrative", "French chapter", "no", "")], "Expedition", "ordinal"),
]

# Updates to existing rows
WORK_UPDATES = {
    "sa-1689-moreri": dict(
        label="Moréri, Supplement ou troisième volume du Grand dictionnaire historique (1689)",
        work="Supplement ou troisième volume du grand dictionnaire historique, ou mélange curieux de l'histoire sacrée et profane",
        edition="Supplément, tome III", year_label="1689", place_publisher="Paris: Denys Thierry", volume="3", pages="411-415 (leaves n424-n430)",
        headword="CROISADE", title_page_checked="yes_ocr",
        title_page_note="Title page in the text layer: 'SUPPLEMENT OU TROISIEME VOLUME DU GRAND DICTIONNAIRE HISTORIQUE ... TOME TROISIEME. A Paris, chez Denys Thierry ... M.DC.LXXXIX'",
        census_frame="e_reference_gaps", checked_on=TODAY,
        notes_add="[2026-12-05, Strand E] The copy read is the Supplement (tome III, Paris: Denys Thierry, 1689), not a regular edition. Its preface says it both adds to the articles of the first two volumes and supplies new subjects; CROISADE is one of the new ones. The 3rd edition (1683) has no CROISADE article (se-1683-moreri-3e), so the numbered article dates from 1683-1689, after Moréri's death. The article opens 'CROISADE: on a donné ce nom aux Expéditions que les Chrétiens ont entreprises contre les Infidèles ... Voicy quelle fut l'occasion de la première Croisade', with no total, and has centred section headings 'PREMIERE CROISADE' (p. 411, image viewed) to 'HUITIEME & DERNIERE CROISADE', the eighth opening with the Venetian-Genoese war of 1255. The Gallica OCR negative for the 1689 Supplément recorded under sr-1674-moreri-1st was an OCR failure."),
    "sr-1674-moreri-1st": dict(checked_on=TODAY,
        notes_add="[2026-12-05, Strand E] Correction: the 1689 Supplément does have the numbered CROISADE article (archive.org bub_gb_6qg-AAAAcAAJ, recorded as sa-1689-moreri); the Gallica OCR missed it. The 1683 third edition has no CROISADE article (page image viewed; se-1683-moreri-3e). The 1674 first edition remains unread on the page."),

    "1639-thomas-fuller": dict(
        author="Thomas Fuller", work="The Historie of the Holy Warre", year_label="1639", place_publisher="Cambridge: Thomas Buck for John Williams",
        pages="'A Chronologicall Table', leaves n309-n327; text leaf n283", organized_by="chronological table", enumerates="yes",
        numbering_shorthand="E1 1, 1101 2, E2 3, E3 4;5, H6 6, C 7, D 8, F 9, B 10;11, L1 12, L2+E 13, last (Henry of Mecklenburg)",
        highest_ordinal="13", scheme_family="other", signature_match="no", differing_slots="C,D,F,L1,L2",
        how_verified="archive.org djvu text, in-book search and IIIF page images of the table (browser)",
        url="https://archive.org/details/fullerholywarre", verification_level="full_text", title_page_checked="no",
        census_frame="e_canon", checked_on=TODAY,
        notes_add="[2026-12-05, Strand E] Read on the page images. The numbers stand in the right-hand column ('Holy Warre, & Kings of Jerusalem') of the 'Chronologicall Table' at the end: 1. VOYAGE under Godfrey; 2. under severall Princes & Prelates (1101); 3. under Conrade the Emperour & Lewis King of France; 4. under Frederick surnamed Barbarossa; 5. under Rich. of Engl. and Philip of Fran.; 6. under Henry Duke of Saxonie; 7. under Baldwine Earl of Flanders; 8. under Andrew King of Hungarie; 9. under Frederick; 10. under Theobald King of Navarre; 11. under Richard Earl of Cornwall; 12. under S. Lewis King of France; 13. under S. Lewis King of France, Charles of Sicilie, and our Prince Edward; then 'The last VOYAGE under Henry Duke of Mechlenburg'. The Children's Crusade is in the table unnumbered. The narrative uses the same numbers only twice ('In the first voyage', 'In the third voyage, Conrade the Emperour', leaf n283). Books follow the kingdom of Jerusalem, not the voyages: Book II opens at Godfrey's election (1099), Book III after the fall of Jerusalem (1187), Book IV after Frederick II's crusade (p. 165). The 1651 edition's table has the same numbered voyages (OCR, not image-checked). Earlier slots (H6 6 ... L2 13) were parsed from shorthand; B was 10 only and is now 10 and 11, and E is now 13 with L2."),
}

# ---------------------------------------------------------------- claims
# (work_id, count, expedition_id, claim_type, ordinal, phrase, locator, extras, loci, unit_term, naming_mode)
# loci: list of (locus, page, image_checked, image_url)
def fl(leaf):
    return ("table", f"leaf n{leaf}", "yes", IIIF.format(id=FUL, leaf=leaf))


CL = [
    ("1639-thomas-fuller", "main", "E1", "ordinal", "1", "1. VOYAGE under Godfrey Duke of Bouillon. | In the first voyage went forth (as the most conscionable counters report) three hundred thousand",
     "Chronologicall Table, leaf n309; text leaf n283", {}, [fl(309), ("narrative", "leaf n283", "no", "")], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "", "ordinal", "2", "2. VOYAGE under severall Princes & Prelates", "Chronologicall Table, leaf n309",
     {"referent_text": "crusade of 1101"}, [fl(309)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "E2", "ordinal", "3", "3. VOYAGE under Conrade the Emperour, & Lewis King of France. | In the third voyage, Conrade the Emperour led forth no fewer then two hundred thousand foot",
     "Chronologicall Table, leaf n313; text leaf n283", {}, [fl(313), ("narrative", "leaf n283", "no", "")], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "E3", "ordinal", "4", "4. VOYAGE under Frederick surnamed Barbarossa", "Chronologicall Table, leaf n317",
     {"notes": "Fuller splits the Third Crusade: Barbarossa 4, Richard and Philip 5"}, [fl(317)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "E3", "ordinal", "5", "5. VOYAGE under Rich. of Engl. Philip of Fran.", "Chronologicall Table, leaf n317",
     {}, [fl(317)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "H6", "ordinal", "6", "6. VOYAGE under Henry Duke of Saxonie", "Chronologicall Table, leaf n319", {}, [fl(319)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "C", "ordinal", "7", "7. VOYAGE under Baldwine Earl of Flanders, but by the Pope diverted against the Grecian usurping Emperour",
     "Chronologicall Table, leaf n319", {}, [fl(319)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "CH", "unnumbered", "", "An army of children going to the Holy warre wofully perish by the way", "Chronologicall Table, leaf n319",
     {}, [fl(319)], "", "description"),
    ("1639-thomas-fuller", "main", "D", "ordinal", "8", "8. VOYAGE under Andrew King of Hungarie", "Chronologicall Table, leaf n321", {}, [fl(321)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "F", "ordinal", "9", "9. VOYAGE under Frederick, who crowned himself King of Jerusalem", "Chronologicall Table, leaf n321", {}, [fl(321)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "B", "ordinal", "10", "10. VOYAGE under Theobald King of Navarre", "Chronologicall Table, leaf n323",
     {"notes": "Fuller numbers the two halves of the Barons' Crusade separately: Theobald 10, Richard of Cornwall 11"}, [fl(323)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "B", "ordinal", "11", "11. VOYAGE under Richard Earl of Cornwall", "Chronologicall Table, leaf n323", {}, [fl(323)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "L1", "ordinal", "12", "12. VOYAGE under S. Lewis King of France", "Chronologicall Table, leaf n323", {}, [fl(323)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "L2", "ordinal", "13", "13. VOYAGE under S. Lewis King of France, Charles of Sicilie, and our Prince Edward", "Chronologicall Table, leaf n325",
     {"shared_with": "E"}, [fl(325)], "VOYAGE", "ordinal+name"),
    ("1639-thomas-fuller", "main", "E", "ordinal", "13", "13. VOYAGE under S. Lewis King of France, Charles of Sicilie, and our Prince Edward", "Chronologicall Table, leaf n325",
     {"shared_with": "L2"}, [fl(325)], "VOYAGE", "ordinal+name"),
    # Maimbourg, French
    ("se-1676-maimbourg-croisades", "main", "E1", "ordinal", "1", "la Victoire des Chrétiens, qui fut la fin de cette première Croisade | la fin de cette première Croisade",
     "vol. 1 (bub_gb_CNb-dU5hXKYC), Sommaire des livres, Livre III; end of Livre III", {},
     [("summary", "vol. 1, Sommaire, Livre III", "no", ""), ("narrative", "vol. 1, end of Livre III", "no", "")], "Croisade", "ordinal"),
    ("se-1676-maimbourg-croisades", "main", "E2", "ordinal", "2", "Vézelay en Bourgogne, & l'assemblée qui s'y tint pour la seconde Croisade, 2. t. | Concile de Chartres pour la seconde Croisade",
     "vol. 4 (bub_gb_6fy2aWCtvRMC), Table des matières", {}, [("index", "vol. 4, Table des matières (V, C)", "no", "")], "Croisade", "ordinal"),
    ("se-1676-maimbourg-croisades", "main", "E3", "ordinal", "3", "ce fameux Marquis Conrad, Prince de Tyr, qui aquit tant d'honneur par les belles choses qu'il fit durant la troisième Croisade",
     "vol. 3 (bub_gb_GJ7SMdbBEQIC), Livre VII, p. 79 (1201)", {"notes": "An aside; the index of vol. 4 has 'la troisième Croisade' once more (OCR)"},
     [("narrative", "vol. 3, p. 79", "no", "")], "Croisade", "ordinal"),
    ("se-1676-maimbourg-croisades", "main", "H6", "ordinal", "4", "Le peu de disposition qu'il y avoit dans l'Europe pour cette quatrième Croisade. Le Pape prend resolution enfin de s'adresser à l'Empereur Henri Sixième. | voulut emploier ... sa propre vie, au service de Jesus-Christ, dans cette quatrième Croisade",
     "vol. 3, Sommaire des livres, Livre VII (leaf n14); p. 10, 1196 (leaf n33)", {},
     [("summary", "vol. 3, Sommaire, Livre VII", "yes", IIIF.format(id="bub_gb_GJ7SMdbBEQIC", leaf=14)),
      ("narrative", "vol. 3, p. 10", "yes", IIIF.format(id="bub_gb_GJ7SMdbBEQIC", leaf=33))], "Croisade", "ordinal"),
    ("se-1676-maimbourg-croisades", "main", "C", "unnumbered", "", "L'Etat où se trouvoit la Ville de Constantinople, quand elle fut assiegée par les François, & par les Venitiens Croisez",
     "vol. 3, Sommaire, Livre VIII", {}, [("summary", "vol. 3, Sommaire, Livre VIII", "no", "")], "", "description"),
    ("se-1676-maimbourg-croisades", "main", "D", "unnumbered", "", "L'Empereur Frideric envoye un secours très considerable à Damiéte",
     "vol. 4, Sommaire, Livre X", {}, [("summary", "vol. 4, Sommaire, Livre X", "no", "")], "", "place"),
    ("se-1676-maimbourg-croisades", "main", "L2", "unnumbered", "", "La resolution qu'on prend d'attaquer Tunis, & pourquoy",
     "vol. 4, Sommaire, Livre XII", {}, [("summary", "vol. 4, Sommaire, Livre XII", "no", "")], "", "place"),
    ("se-1676-maimbourg-croisades", "main", "E", "unnumbered", "", "Le Prince Edouard d'Angleterre s'en sauve par le vœu qu'il fait d'aller à la Terre Sainte; son voyage, ses emplois",
     "vol. 4, Sommaire, Livre XII", {}, [("summary", "vol. 4, Sommaire, Livre XII", "no", "")], "voyage", "leader_name"),
    # Maimbourg, English
    ("se-1685-maimbourg-nalson", "main", "E1", "ordinal", "1", "the Victory of the Christians, which concluded this first Crusade", "contents summaries, Part I",
     {}, [("summary", "contents, Part I", "no", "")], "Crusade", "ordinal"),
    ("se-1685-maimbourg-nalson", "main", "E2", "ordinal", "2", "An Abridgement of the History of the Kingdom of Jerusalem till the time of the Second Crusade", "contents summaries, Part I",
     {}, [("summary", "contents, Part I", "no", "")], "Crusade", "ordinal"),
    ("se-1685-maimbourg-nalson", "main", "H6", "ordinal", "4", "The extreme Violence of King Richard ... which gives occasion to a fourth Crusade. P. 186. | PART III. BOOK I. The little disposition which was found in Europe to this fourth Crusade",
     "contents summaries, end of Part II and Part III, Book I", {}, [("summary", "contents, Part II end; Part III, Book I", "no", "")], "Crusade", "ordinal"),
]

M89 = "bub_gb_6qg-AAAAcAAJ"
H = lambda leaf: ("book_title", f"leaf n{leaf}", "no", "")
CL += [
    # Moréri, Supplement 1689: section headings
    ("sa-1689-moreri", "main", "E1", "ordinal", "1", "PREMIERE CROISADE. En 1080. pendant les divisions des Grecs", "art. CROISADE, p. 411 (leaf n424)", {},
     [("book_title", "p. 411, leaf n424", "yes", IIIF.format(id=M89, leaf=424))], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "E2", "ordinal", "2", "SECONDE CROISADE. La seconde Croisade se fit en 1144. après la prise de la ville d'Edesse", "art. CROISADE (leaf n425)", {},
     [H(425)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "E3", "ordinal", "3", "TROISIEME CROISADE. La troisième Croisade se fit en 1188. après la prise de Jerusalem par Saladin", "art. CROISADE (leaves n426-n427)", {},
     [H(426)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "H6", "ordinal", "4", "", "", {}, [H(428)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "C", "ordinal", "5", "", "", {}, [H(428)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "D", "ordinal", "6", "", "", {}, [H(429)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "L1", "ordinal", "7", "SEPTIEME CROISADE. La nouvelle de cette défaite, & du danger où étoient les Chrétiens d'Acre ayant été portée au Pape, le firent resoudre à convoquer un Concile General", "art. CROISADE (leaf n430)", {},
     [H(430)], "Croisade", "ordinal"),
    ("sa-1689-moreri", "main", "L2", "ordinal", "8", "HUITIEME & DERNIERE CROISADE. L'an 1255. les Venitiens & les Genois qui étoient en Syrie se firent une cruelle guerre ... le dessein d'une nouvelle Croisade", "art. CROISADE (leaf n430)",
     {"label": "last"}, [H(430)], "Croisade", "ordinal"),
    # The Great Historical Dictionary, London 1694
    ("se-1694-moreri-english", "main", "", "total", "8", "Croisade, a name given the Christian Expeditions against the Infidels ... There were Eight in all", "art. Croisade, leaves n385-n386", {},
     [("narrative", "leaves n385-n386", "yes", IIIF.format(id=M94, leaf=385))], "Croisade", ""),
    ("se-1694-moreri-english", "main", "E1", "ordinal", "1", "There were Eight in all; the first in 1096, at the solicitation of the Greek Emperor and the Patriarch of Jerusalem", "leaf n386", {},
     [("narrative", "leaf n386", "yes", IIIF.format(id=M94, leaf=386))], "Croisade", "ordinal"),
    ("se-1694-moreri-english", "main", "E2", "ordinal", "2", "The Second in 1144, after the taking of the Town of Edessa from the Christians, by Sanguin", "leaf n386", {},
     [("narrative", "leaf n386", "yes", IIIF.format(id=M94, leaf=386))], "Croisade", "ordinal"),
    ("se-1694-moreri-english", "main", "E3", "ordinal", "3", "The Third in 1188, after the taking of Jerusalem by Saladin Soldan of Egypt", "leaf n386", {},
     [("narrative", "leaf n386", "yes", IIIF.format(id=M94, leaf=386))], "Croisade", "ordinal"),
    ("se-1694-moreri-english", "main", "H6", "ordinal", "4", "The Fourth was undertaken in 1195 by the Emperor Henry the VIth", "leaf n386", {}, [("narrative", "leaf n386", "no", "")], "", "ordinal+name"),
    ("se-1694-moreri-english", "main", "C", "ordinal", "5", "The Fifth Croisade was published by Pope Innocent III's order in 1198", "leaf n386", {}, [("narrative", "leaf n386", "no", "")], "Croisade", "ordinal+name"),
    ("se-1694-moreri-english", "main", "D", "ordinal", "6", "The Sixth took the Town of Damietta, but were forc'd to surrender it again", "leaf n386", {}, [("narrative", "leaf n386", "no", "")], "", "ordinal"),
    ("se-1694-moreri-english", "main", "F", "included", "", "The Emperor Frederick in 1228 went to the Holy Land, and the next year made a Peace with the Soldan for ten years", "leaves n386-n387",
     {"shared_with": "D"}, [("narrative", "leaves n386-n387", "no", "")], "", "leader_name"),
    ("se-1694-moreri-english", "main", "B", "included", "", "About 1240 Richard Count of Cornwall ... arriv'd in Palestina, with a good English Croisade", "leaf n387",
     {"shared_with": "D"}, [("narrative", "leaf n387", "no", "")], "Croisade", "leader_name"),
    ("se-1694-moreri-english", "main", "L1", "ordinal", "7", "The Seventh was led by St. Lewis, who appeared before Damietta after the Feasts of Whitsuntide 1249", "leaf n387", {}, [("narrative", "leaf n387", "no", "")], "", "ordinal+name"),
    ("se-1694-moreri-english", "main", "L2", "ordinal", "8", "This same Prince put himself at the Head of the Eighth Croisade in 1270", "leaf n387", {}, [("narrative", "leaf n387", "no", "")], "Croisade", "ordinal+name"),
]

# ---------------------------------------------------------------- divisions (H3)
DIV = [
    ("1639-thomas-fuller", 1, "Book I (pp. 1-42)", "leaf n22", "E1 (voyage 1, inside the book; the book opens on the background of the war)"),
    ("1639-thomas-fuller", 2, "Book II (p. 43): 'Godfrey of Bouillon chosen king'", "leaf n64", "voyages 2, 3 begin inside the book"),
    ("1639-thomas-fuller", 3, "Book III (p. 109), after 'Jerusalem wonne by the Turk' (1187) closes Book II", "about leaf n130", "voyages 4-9 begin inside the book"),
    ("1639-thomas-fuller", 4, "Book IIII (p. 165): 'Frederick battered with the Popes force'", "leaf n186", "voyages 10-13 and the last begin inside the book; Frederick's voyage 9 ends Book III"),
    ("1639-thomas-fuller", 5, "Book V (p. 229): 'A Supplement of the Historie of the Holy Warre'", "leaf n250", "none"),
    ("se-1676-maimbourg-croisades", 1, "Livre I (vol. 1)", "vol. 1", "E1 begins with the book (Council of Clermont, 1095)"),
    ("se-1676-maimbourg-croisades", 3, "Livre III (vol. 1), ends 'la fin de cette première Croisade'", "vol. 1", "E1 ends with the book; E2 (preaching of 1146-47) begins inside it"),
    ("se-1676-maimbourg-croisades", 4, "Livre IV (vol. 2), opens in January 1148 on the march through Laodicea", "vol. 2", "none (E2 continues across the division)"),
    ("se-1676-maimbourg-croisades", 7, "Livre VII (vol. 3, first book of the second part), opens 1195: 'cette quatrième Croisade'", "vol. 3, Sommaire leaf n14; p. 1", "H6 (the fourth) begins with the book and the part"),
    ("se-1676-maimbourg-croisades", 8, "Livre VIII (vol. 3): siege of Constantinople", "vol. 3", "C (unnumbered) told inside Livres VII-IX"),
    ("se-1676-maimbourg-croisades", 10, "Livre X (vol. 4): Damietta", "vol. 4", "D, F (unnumbered)"),
    ("se-1676-maimbourg-croisades", 12, "Livre XII (vol. 4): Louis IX after captivity, Tunis, Edward", "vol. 4", "L2, E (unnumbered)"),
    ("sa-1689-moreri", 1, "art. CROISADE, eight centred section headings, PREMIERE to HUITIEME & DERNIERE CROISADE", "p. 411", "each numbered unit is a section; the sections are the units (division_match all by construction)"),
    ("se-1694-moreri-english", 1, "art. Croisade, one run-in paragraph sequence ('The Second in 1144', 'The Third in 1188' ...)", "leaf n385", "no divisions: the English text runs the 1689 sections on as sentences"),
]

# ---------------------------------------------------------------- work attributes (rows for works not yet in work_attrs)
ATTRS = [
    dict(work_id="se-1683-moreri-3e", frame_id="ER01", register="reference", audience="general", confession="catholic",
         division_match="n/a", narrates_post3="0", prior_known="no", notes="No CROISADE article."),
    dict(work_id="se-1694-moreri-english", frame_id="ERF02", register="reference", audience="general", confession="protestant",
         division_match="n/a", loci_agree="", narrates_post3="8", prior_known="no",
         notes="English Moréri, London 1694 (Anglican imprint); register coded from the title page in the text layer before the entry was read."),
    dict(work_id="1639-thomas-fuller", frame_id="EC01", register="high_narrative", audience="general", confession="protestant",
         division_match="none", loci_agree="yes", narrates_post3="8", prior_known="no",
         notes="Register coded from title page and format before reading. The numbers live in the chronological table; the narrative repeats two of them."),
    dict(work_id="se-1676-maimbourg-croisades", frame_id="EC02", register="high_narrative", audience="court;general", confession="catholic",
         division_match="some", loci_agree="yes", narrates_post3="7", prior_known="yes",
         notes="The fourth begins at Livre VII and the second part; the first ends at the end of Livre III; the second crosses Livres III-IV. Prior knowledge: 'cette quatrième Croisade' (1686 Gallica row)."),
    dict(work_id="se-1685-maimbourg-nalson", frame_id="EC02", register="high_narrative", audience="general", confession="protestant",
         division_match="some", loci_agree="", narrates_post3="", prior_known="no",
         notes="Translation (Nalson, Church of England). Numbers only in the contents summaries read."),
]

AGENTS = [("nalson-john", "John Nalson")]
WORK_AGENTS = [("se-1676-maimbourg-croisades", "maimbourg-louis", "author"),
               ("se-1685-maimbourg-nalson", "maimbourg-louis", "author"),
               ("se-1685-maimbourg-nalson", "nalson-john", "translator")]


# ---------------------------------------------------------------- the blind sweep, 1600-1750: works read in context
# Found by the ordinal sweep (scripts/browser/strand_e.js, E.sweep(1600, 1750); hits triaged in
# data/strand_e/sweep_hits.csv). Read in the archive.org djvu text; no page images unless said.
IA = "https://archive.org/details/"
WORKS += [
    dict(work_id="se-1694-corneille-arts", label="Thomas Corneille, Le dictionnaire des arts et des sciences, t. I (1694)",
         author="Thomas Corneille", work="Le dictionnaire des arts et des sciences", year_label="1694", year_sort="1694",
         place_publisher="Paris: veuve de Jean-Baptiste Coignard and Jean-Baptiste Coignard", volume="1 (A-L)", pages="285-286", headword="CROISADE",
         language="French", tradition="France", genre="Reference", census_frame="strand_e_sweep", enumerates="partial",
         numbering_shorthand="total 8; H6 4, C 5, L2 8", scheme_family="moreri_eight", signature_match="no",
         how_verified="archive.org djvu text of two copies (browser): gri_33125008462679 (t. I) and fre_b2062755 (microfiche); in-book search failed on this item; the article was found on the page images by text offset: p. 285 (leaf 296), image viewed for the opening and the fourth",
         url=IA + "gri_33125008462679", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="'LE DICTIONNAIRE DES ARTS ET DES SCIENCES Par M. D. C. de l'Académie Françoise. TOME PREMIER. A-L. A PARIS, Chez la Veuve de JEAN BAPTISTE COIGNARD ... MDCLXXXXIV'",
         research_pass=SRC,
         notes="The supplement to the Académie dictionary of 1694. 'CROISADE, s. f. Ligue sainte, dans laquelle on prend la marque de la Croix sur ses habits, pour aller faire la guerre aux Infidelles ou aux Heretiques. Acad. Fr. Il y a eu huit Croisades, dont la premiere se fit sur la fin du onzième siecle.' The definition is credited to the Académie; the history is Corneille's and follows Moréri's 1689 article: 'La quatrième Croisade fut entreprise en 1195 après la mort de Saladin, par l'Empereur Henry VI', 'Le Pape Innocent III fit publier la cinquième Croisade en la mesme année', 'Le Roy Saint Louis prit encore la Croix pour la huitième Croisade. Il s'embarqua à Aigues-morte au commencement de Juillet 1270'. The French statement of the total of eight, the same year as the English Moréri (se-1694-moreri-english); found by the blind sweep."),
    dict(work_id="se-1716-fleury-discours-croisades", label="Claude Fleury, discourse on the crusades, in Histoire ecclésiastique, t. XVIII (Brussels 1716)",
         author="Claude Fleury", work="Histoire ecclésiastique, tome XVIII, with the 'Discours sur l'histoire ecclésiastique' on the crusades at its head",
         edition="Brussels reprint", year_label="1716 (Brussels copy; Paris first printing of this discourse not dated here)", year_sort="1716",
         place_publisher="Brussels: Eugène Henry Fricx", volume="18", language="French", tradition="France", genre="History",
         census_frame="e_canon", enumerates="partial", numbering_shorthand="E1 1, E2 2, E3 3, C 4", scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser): Brussels t. XVIII (bub_gb_2wb8zmkskKEC); the same discourse in Paris t. XVIII (Mariette, 1719 title page; histoireecclsias18fleu) and in the collected Discours (Paris 1747; bub_gb_AiyJp5f5WEsC)",
         url=IA + "bub_gb_2wb8zmkskKEC", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="'HISTOIRE ECCLESIASTIQUE Par Mr. FLEURY ... TOME DIX-HUITIEME. A BRUXELLES, Chez Eugene Henry Fricx ... 1716'",
         research_pass=SRC,
         notes="The discourse headed 'CROISADES' numbers in passing: 'la premiere Croisade', 'la seconde Croisade conduite par le Roi Louis le Jeune avec Conrad', and 'ce qui arriva cinquante ans après à la quatrième Croisade, ne justifia que trop leurs soupçons. Je parle de celle où les François entraînez par les Vénitiens ...' (the 1747 Discours text; the clause on the Venetians is read there). The fourth is 1202-04, as in the modern count; 'la troisième croisade' appears for the Saladin tithe (1747 text). Fleury's sommaires do not number crusades globally: the Brussels t. XVIII sommaire has 'Seconde croisade de saint Louis' (person-relative). Gibbon cites Fleury's discourse. Not the same scheme as Rondet's index to Fleury (sr-1758-fleury-rondet-table), which follows Moréri. The date of the discourse's first Paris printing is still open (EC04)."),
    dict(work_id="se-1746-henault-abrege", label="[Charles-Jean-François Hénault], Nouvel abrégé chronologique de l'histoire de France, 2nd ed. (1746)",
         author="Charles-Jean-François Hénault (anonymous)", work="Nouvel abrégé chronologique de l'histoire de France", edition="seconde édition, revue, corrigée, augmentée",
         year_label="1746 (2nd ed.; 1st ed. 1744 not read)", year_sort="1746", place_publisher="Paris: Prault père", language="French", tradition="France",
         genre="Chronology", census_frame="e_chronology", enumerates="yes", numbering_shorthand="E1 1, E2 2, E3 3, C 4, L1 5, L2 6 ('sixième & dernière')",
         highest_ordinal="6", organized_by="chronological table", scheme_family="other", signature_match="no", differing_slots="L1,L2",
         how_verified="archive.org djvu text (browser) of the 1746 copy (bub_gb_eETLBETqgwAC); the 1749 edition (bub_gb_TTvwLeLqudsC) has the same numbers",
         url=IA + "bub_gb_eETLBETqgwAC", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="'NOUVEL ABRÉGÉ CHRONOLOGIQUE DE L'HISTOIRE DE FRANCE ... SECONDE ÉDITION ... A PARIS, De l'Imprimerie de Prault pere ... M. DCC. XLVI'",
         research_pass=SRC,
         notes="A French six, by year entries under the kings: 'Premiere Croisade résolue au Concile de Clermont' (Philip I), 'cette seconde Croisade' (Louis VII), 'Philippe & Richard s'embarquent aussi pour la troisième Croisade', '1204. 1205. Quatrième Croisade; Thibaud Comte de Champagne, Baudouin Comte de Flandre ...' (1749: 'Boniface de Montferrat chef de l'entreprise'), 'Cinquième Croisade. S. Louis part pour la Terre Sainte le 12 Juin 1248', '1269. 70. Sixième & derniere Croisade projettée dès l'an 1267'. The French royal frame counts the crusades the kings of France went on or that French barons led: Henry VI, Damietta and Frederick II have no number. The German (1760) and Italian (1757) translations are in the frame (ET08), unread."),
    dict(work_id="se-1699-hermant-conciles", label="Jean Hermant, Histoire des conciles (Rouen 1699)",
         author="Jean Hermant", work="Histoire des conciles, où l'on verra en abregé ce qui s'est passé de plus considerable dans l'Eglise",
         edition="nouvelle édition, augmentée", year_label="1699", year_sort="1699", place_publisher="Rouen: Jean-Baptiste Besongne",
         language="French", tradition="France", genre="Church history", census_frame="strand_e_sweep", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3, H6 4", scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser), bub_gb_9dKvl_HuI7UC", url=IA + "bub_gb_9dKvl_HuI7UC", verification_level="full_text",
         title_page_checked="yes_ocr", research_pass=SRC,
         notes="Chapter titles in the history of the councils: 'CHAPITRE XX. Urbain II seconde les desseins de Pierre L'hermite, & tient des Conciles. Premiere Croisade'; 'CHAPITRE XXI. Seconde Croisade. Perte des armées Chrétiennes par la perfidie des Grecs'; 'Chap. XXII. Troisième Croisade, dans laquelle les Chrétiens remportent de grands avantages'; 'Chap. XXIII. Quatrième Croisade. Mort de Saladin', whose text reads 'La mort de Saladin qui arriva tôt après, encouragea derechef les Chrétiens à entreprendre une quatrième Croisade. Henry VI mit sur pied pour ce sujet trois grandes armées'. Then Lateran IV: the count stops. Henry VI fourth, the Moréri slot, in a Catholic history ten years after the 1689 article."),
    dict(work_id="se-1706-echard-roman-history-4", label="The Roman History from the Restitution of the Western Empire by Charlemagne, vol. IV (London 1706; Echard series)",
         author="Laurence Echard (series; authorship of this volume not checked)", work="The Roman History from the Restitution of the Western Empire by Charlemagne, to the Taking of Constantinople by the Turks",
         year_label="1706", year_sort="1706", place_publisher="London (imprint not read)", volume="4", language="English", tradition="Britain",
         genre="History", census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="E1 1, E2 2, E3 3 (reported: Philip and Richard 4)",
         scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser), ECCO copy bim_eighteenth-century_the-roman-history-from-t_echard-laurence_1706_4",
         url=IA + "bim_eighteenth-century_the-roman-history-from-t_echard-laurence_1706_4", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="'The first Croisade which we are about to treat of was esteem'd invincible'; 'his Treachery to Conrade in the second Croisade'; 'The next Year was Famous for the Third Croisade; the Chief of which were Frederick Barbarossa ... Richard the First, King of England, and Phillip the Second, King of France; though the Expedition of these Two Monarchs is reckon'd by some Writers to make the Fourth Croisade.' The earliest statement found that counts disagree, in 1706: the 'some Writers' who split the third are Fuller's camp (1639). The index uses 'first Crusade'. A volume of a series begun by Echard; whether this volume is a translation was not checked."),
    dict(work_id="se-1742-broughton-dictionary", label="Thomas Broughton, An Historical Dictionary of All Religions, vol. I (London 1742)",
         author="Thomas Broughton", work="An Historical Dictionary of All Religions from the Creation of the World to this Present Time", year_label="1742", year_sort="1742",
         place_publisher="London (imprint not read)", volume="1", headword="Crusade", language="English", tradition="Britain", genre="Reference",
         census_frame="strand_e_sweep", enumerates="yes", numbering_shorthand="total 8; E1 1, E2 2, E3 3, H6 4, L2 8 (middle not read)", scheme_family="moreri_eight",
         signature_match="no", how_verified="archive.org djvu text (browser), ECCO copy", url=IA + "bim_eighteenth-century_an-historical-dictionary_broughton-thomas_1742_1",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="'There were eight of these Crusades, or holy wars. The first was in the year 1096'; 'The second Crusade, in the year 1144, was headed by the Emperor Conrad III, and Lewis VII'; 'The third Crusade, in the year 1188'; 'The fourth Crusade was undertaken, in the year 1195, by the Emperor Henry VIth, after Saladin's death'; 'The eighth Crusade, in 1270, was headed by the same prince'. Moréri's eight with Moréri's dates (1144, 1188). The English original of the German translation already coded (sa-de-1756-broughton-lexicon: C 5, D+F 6, L1 7); the fifth to seventh were not reread here."),
    dict(work_id="se-1687-jurieu-accomplishment", label="Pierre Jurieu, The Accomplishment of the Scripture Prophecies (London 1687, English translation)",
         author="Pierre Jurieu", work="The Accomplishment of the Scripture Prophecies, or the Approaching Deliverance of the Church", edition="English translation",
         year_label="1687 (translation of L'accomplissement des prophéties, 1686, not read)", year_sort="1687", place_publisher="London (imprint not read)",
         language="English", tradition="Britain", genre="Other", census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="C 5",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), EEBO copy",
         url=IA + "bim_early-english-books-1641-1700_the-accomplishment-of-th_jurieu-pierre_1687", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="'Written in French by Mr. PETER JURIEU, one of the present Ministers of the French Church at Rotterdam'", research_pass=SRC,
         notes="Translation: not evidence for the French original. In the argument on the persecution of the Waldensians and Albigensians: 'Innocent III published the fifth Croisade at the end of the twelfth Century, and at the same time gave sentence of death against the poor Albigenses'. Innocent III's crusade of 1198 as fifth, the slot of Moréri's 1689 article, two years before that article; the count behind it is not given. Jurieu's French text of 1686 is to be checked."),
    dict(work_id="se-1744-torchet-marine", label="Jean-Baptiste Torchet de Boismêlé, Histoire générale de la marine, t. I (Paris 1744)",
         author="Jean-Baptiste Torchet de Boismêlé", work="Histoire générale de la marine", year_label="1744", year_sort="1744",
         place_publisher="Paris: Pierre Prault and Antoine Boudet", volume="1", language="French", tradition="France", genre="History",
         census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="C 5", scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser), bub_gb_Uf1to0bsP5wC", url=IA + "bub_gb_Uf1to0bsP5wC", verification_level="full_text",
         title_page_checked="yes_ocr", research_pass=SRC,
         notes="'Les Vénitiens remirent à une occasion plus favorable l'humiliation de Zara: ils la trouvèrent dans la cinquième Croisade' (the 1202-04 expedition fifth, Moréri's slot); 'La marine eut peu de part aux premieres croisades'."),
]
ATTRS += [
    dict(work_id="se-1694-corneille-arts", frame_id="", register="reference", audience="general", confession="catholic", division_match="n/a", narrates_post3="8", prior_known="no",
         notes="Found by the sweep; not in the frame (the frame has Corneille's 1708 geographical dictionary, ERF04)"),
    dict(work_id="se-1716-fleury-discours-croisades", frame_id="EC04", register="philosophical", audience="clergy;general", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id="se-1746-henault-abrege", frame_id="ET08", register="chronology_table", audience="general", confession="catholic", division_match="n/a", narrates_post3="2", prior_known="no"),
    dict(work_id="se-1699-hermant-conciles", frame_id="", register="erudite", audience="clergy", confession="catholic", division_match="some", prior_known="no",
         notes="Chapters are councils and crusades; each numbered crusade has its own chapter up to the fourth"),
    dict(work_id="se-1706-echard-roman-history-4", frame_id="", register="high_narrative", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1742-broughton-dictionary", frame_id="", register="reference", audience="general", confession="protestant", division_match="n/a", narrates_post3="8", prior_known="yes",
         notes="Prior knowledge: the German translation of 1756"),
    dict(work_id="se-1687-jurieu-accomplishment", frame_id="", register="church_manual", audience="general", confession="protestant", division_match="n/a", prior_known="no",
         notes="Huguenot prophecy polemic; the register list has no 'polemic' value, church_manual is the nearest"),
    dict(work_id="se-1744-torchet-marine", frame_id="", register="erudite", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
]
N = lambda p: [("narrative", p, "no", "")]
T = lambda p: [("toc", p, "no", "")]
CL += [
    ("se-1694-corneille-arts", "main", "", "total", "8", "Il y a eu huit Croisades, dont la premiere se fit sur la fin du onzième siecle", "t. I, s.v. CROISADE, p. 285 (leaf 296)", {}, [("narrative", "p. 285, leaf 296", "yes", "https://iiif.archive.org/iiif/gri_33125008462679$296/full/,1400/0/default.jpg")], "Croisades", ""),
    ("se-1694-corneille-arts", "main", "H6", "ordinal", "4", "La quatrième Croisade fut entreprise en 1195 après la mort de Saladin, par l'Empereur Henry VI", "t. I, s.v. CROISADE, p. 285 (leaf 296)", {}, [("narrative", "p. 285, leaf 296", "yes", "https://iiif.archive.org/iiif/gri_33125008462679$296/full/,1400/0/default.jpg")], "Croisade", "ordinal+name"),
    ("se-1694-corneille-arts", "main", "C", "ordinal", "5", "Le Pape Innocent III fit publier la cinquième Croisade en la mesme année", "t. I, s.v. CROISADE", {}, N("s.v. CROISADE"), "Croisade", "ordinal+name"),
    ("se-1694-corneille-arts", "main", "L2", "ordinal", "8", "Le Roy Saint Loüis prit encore la Croix pour la huitième Croisade. Il s'embarqua à Aigues-morte au commencement de Juillet 1270", "t. I, s.v. CROISADE", {}, N("s.v. CROISADE"), "Croisade", "ordinal+name"),
    ("se-1716-fleury-discours-croisades", "main", "E1", "ordinal", "1", "Les armées s'étant assemblées & mises en marche à la premiere Croisade, l'execution ne répondit pas aux intentions", "discourse 'Croisades'", {}, N("discourse"), "Croisade", "ordinal"),
    ("se-1716-fleury-discours-croisades", "main", "E2", "ordinal", "2", "La seconde Croisade conduite par le Roi Louis le Jeune avec Conrad", "discourse 'Croisades'", {}, N("discourse"), "Croisade", "ordinal+name"),
    ("se-1716-fleury-discours-croisades", "main", "E3", "ordinal", "3", "cet exemple de la troisième croisade fut suivi dans toutes les autres", "discourse 'Croisades' (1747 Discours text, p. offset 468408)", {"notes": "read in the 1747 collected Discours; the Brussels OCR misses it"}, N("discourse"), "croisade", "ordinal"),
    ("se-1716-fleury-discours-croisades", "main", "C", "ordinal", "4", "ce qui arriva cinquante ans après à la quatrième Croisade, ne justifia que trop leurs soupçons. Je parle de celle où les François entraînez par les Vénitiens", "discourse 'Croisades'", {}, N("discourse"), "Croisade", "description"),
    ("se-1746-henault-abrege", "main", "E1", "ordinal", "1", "Premiere Croisade résoluë au Concile de Clermont, sous le Pontificat d'Urbain II", "Philippe I", {}, N("reign of Philippe I"), "Croisade", "ordinal"),
    ("se-1746-henault-abrege", "main", "E2", "ordinal", "2", "à juger de cette seconde Croisade par la premiere", "Louis VII", {}, N("reign of Louis VII"), "Croisade", "ordinal"),
    ("se-1746-henault-abrege", "main", "E3", "ordinal", "3", "Philippe & Richard s'embarquent aussi pour la troisième Croisade", "Philippe II", {}, N("reign of Philippe II"), "Croisade", "ordinal+name"),
    ("se-1746-henault-abrege", "main", "C", "ordinal", "4", "1204. 1205. Quatrième Croisade; Thibaud Comte de Champagne, Baudouin Comte de Flandre, Eudes Duc de Bourgogne, &c. y vont", "Philippe II, 1204-05, p. 115 (leaf 128)", {}, [("narrative", "p. 115, leaf 128", "yes", "https://iiif.archive.org/iiif/bub_gb_eETLBETqgwAC$128/full/,1000/0/default.jpg")], "Croisade", "ordinal+name"),
    ("se-1746-henault-abrege", "main", "L1", "ordinal", "5", "Cinquième Croisade. S. Louis part pour la Terre Sainte le 12 Juin 1248", "Louis IX, 1248", {}, N("reign of Louis IX"), "Croisade", "ordinal+name"),
    ("se-1746-henault-abrege", "main", "L2", "ordinal", "6", "1269. 70. Sixième & derniere Croisade projettée dès l'an 1267", "Louis IX, 1269-70, p. 132 (leaf 145)", {"label": "last"}, [("narrative", "p. 132, leaf 145", "yes", "https://iiif.archive.org/iiif/bub_gb_eETLBETqgwAC$145/full/,1000/0/default.jpg")], "Croisade", "ordinal"),
    ("se-1699-hermant-conciles", "main", "E1", "ordinal", "1", "CHAPITRE XX. Urbain II seconde les desseins de Pierre L'hermite, & tient des Conciles. Premiere Croisade", "ch. XX", {}, [("book_title", "ch. XX", "no", ""), ("toc", "Table", "no", "")], "Croisade", "ordinal"),
    ("se-1699-hermant-conciles", "main", "E2", "ordinal", "2", "CHAPITRE XXI. Seconde Croisade. Perte des armées Chrétiennes par la perfidie des Grecs", "ch. XXI", {}, [("book_title", "ch. XXI", "no", ""), ("toc", "Table", "no", "")], "Croisade", "ordinal"),
    ("se-1699-hermant-conciles", "main", "E3", "ordinal", "3", "Chap. XXII. Troisième Croisade, dans laquelle les Chrétiens remportent de grands avantages", "ch. XXII (Table)", {}, T("Table"), "Croisade", "ordinal"),
    ("se-1699-hermant-conciles", "main", "H6", "ordinal", "4", "La mort de Saladin qui arriva tôt après, encouragea derechef les Chrétiens à entreprendre une quatrième Croisade. Henry VI mit sur pied pour ce sujet trois grandes armées", "ch. XXIII", {}, [("narrative", "ch. XXIII", "no", ""), ("toc", "Table: 'Chap. XXIII. Quatrième Croisade. Mort de Saladin'", "no", "")], "Croisade", "ordinal+name"),
    ("se-1706-echard-roman-history-4", "main", "E1", "ordinal", "1", "The first Croisade which we are about to treat of was esteem'd invincible", "vol. IV", {}, N("vol. IV"), "Croisade", "ordinal"),
    ("se-1706-echard-roman-history-4", "main", "E2", "ordinal", "2", "his Treachery to Conrade in the second Croisade", "vol. IV", {}, N("vol. IV"), "Croisade", "ordinal+name"),
    ("se-1706-echard-roman-history-4", "main", "E3", "ordinal", "3", "The next Year was Famous for the Third Croisade; the Chief of which were Frederick Barbarossa", "vol. IV", {}, N("vol. IV"), "Croisade", "ordinal+name"),
    ("se-1706-echard-roman-history-4", "reported", "", "ordinal", "4", "though the Expedition of these Two Monarchs is reckon'd by some Writers to make the Fourth Croisade", "vol. IV",
     {"referent_text": "Richard I and Philip II's expedition, 1190-92"}, N("vol. IV"), "Croisade", "ordinal+name"),
    ("se-1742-broughton-dictionary", "main", "", "total", "8", "There were eight of these Crusades, or holy wars. The first was in the year 1096", "vol. I, s.v. Crusade", {}, N("s.v. Crusade"), "Crusades", ""),
    ("se-1742-broughton-dictionary", "main", "E2", "ordinal", "2", "The second Crusade, in the year 1144, was headed by the Emperor Conrad III, and Lewis VII", "s.v. Crusade", {}, N("s.v. Crusade"), "Crusade", "ordinal+name"),
    ("se-1742-broughton-dictionary", "main", "E3", "ordinal", "3", "The third Crusade, in the year 1188, immediately followed the taking of Jerusalem by Saladin", "s.v. Crusade", {}, N("s.v. Crusade"), "Crusade", "date"),
    ("se-1742-broughton-dictionary", "main", "H6", "ordinal", "4", "The fourth Crusade was undertaken, in the year 1195, by the Emperor Henry VIth, after Saladin's death", "s.v. Crusade", {}, N("s.v. Crusade"), "Crusade", "ordinal+name"),
    ("se-1742-broughton-dictionary", "main", "L2", "ordinal", "8", "The eighth Crusade, in 1270, was headed by the same prince", "s.v. Crusade", {}, N("s.v. Crusade"), "Crusade", "ordinal+name"),
    ("se-1687-jurieu-accomplishment", "main", "C", "ordinal", "5", "Innocent III published the fifth Croisade at the end of the twelfth Century", "part on the Waldensians and Albigensians", {}, N("Albigensians"), "Croisade", "pope"),
    ("se-1744-torchet-marine", "main", "C", "ordinal", "5", "Les Vénitiens remirent à une occasion plus favorable l'humiliation de Zara: ils la trouverent dans la cinquième Croisade", "t. I", {}, N("t. I"), "Croisade", "description"),
    # Rondet's general table to Fleury and Fabre: full text
    ("sr-1758-fleury-rondet-table", "main", "E3", "ordinal", "3", "1189. Troisième croisade. 14. Prise d'Acre par les croisés", "chronological table of the Infidels, LXXIV.14", {}, T("chronological table"), "croisade", "ordinal"),
    ("sr-1758-fleury-rondet-table", "main", "H6", "ordinal", "4", "1196. Quatrième croisade", "chronological table, LXXIV.57", {}, T("chronological table"), "croisade", "date"),
    ("sr-1758-fleury-rondet-table", "main", "C", "ordinal", "5", "1198. Cinquième croisade. XVI. LXXV.6", "chronological table, LXXV.6", {}, T("chronological table"), "croisade", "date"),
    ("sr-1758-fleury-rondet-table", "main", "D", "ordinal", "6", "1217. Sixième croisade. 17. Alcaçar en Portugal prise sur les Maures par les croisés ... Prise de Damiette par les croisés", "chronological table, LXXVII.17", {}, T("chronological table"), "croisade", "date"),
    ("sr-1758-fleury-rondet-table", "main", "B", "ordinal", "7", "Conquêtes de S. Ferdinand sur les Maures. 45. Septième croisade. 47. Cordoue reprise sur les Maures", "chronological table, LXXX.47 (between 1234 and 1236)",
     {"notes": "placed between entries dated 1234 and 1236: Gregory IX's call that became the Barons' Crusade; Frederick II (LXXIX.1) has no number"}, T("chronological table"), "croisade", "date"),
    ("sr-1758-fleury-rondet-table", "main", "E2", "ordinal", "2", "Seconde croisade. ... Le mauvais succès de la seconde croisade", "chronological table, LXIX.11", {}, T("chronological table"), "croisade", "ordinal"),
]
WORK_UPDATES.update({
    "sr-1724-lenfant-concile-pise": dict(
        place_publisher="Amsterdam: Pierre Humbert", volume="2 (bound after t. I in the archive.org item)", pages="t. II, Livre IV (1411), §§ XI-XIX, pp. 63-66 (archive.org leaves c. 527-530; pp. 65-66 = leaves 529-530, images viewed)",
        genre="Church history", enumerates="yes", numbering_shorthand="E1 1, 1101 2, E2 3, E3 4, H6 5, C+D 6, L1 7, L2 8", scheme_family="other", signature_match="no",
        how_verified="archive.org djvu text and in-book search (browser), histoireduconci00lenfgoog", url="https://archive.org/details/histoireduconci00lenfgoog",
        verification_level="full_text", census_frame="roots_1675_1771;e_canon", checked_on=TODAY,
        notes_add="[2026-12-05, Strand E] Read in full text. John XXIII's crusade against Ladislas (1411) prompts a digression on the origin and history of the crusades, with numbered sections in the book summary ('XII. Premiere Croisade ... XIX. Huitième Croisade') and marginal heads in the text. The eight: the first (Urban II); 'La seconde, qui se fit en 1101 sous ce Pape' (Paschal II, the crusade of 1101); 'La troisième en 1145 sous Eugène III' (Conrad, misread 'Othon' in the OCR, and Louis VII); 'La quatrième fut entreprise sur la fin du XII. Siècle sous le Pape Lucius III' (Frederick, Philip, Richard); 'On rapporte à l'an 1195 une cinquième Croisade ordonnée par Celestin III ... Pagi ne parle point de cette Croisade'; then Innocent III's crusade (Zara, Constantinople, Lateran 1215), 'continuée sous Honoré III ... puis sous Grégoire IX', split by the crusade for Baldwin II: 'C'est la Sixième'; 'La Septième fut ordonnée par Innocent IV dans le Concile de Lyon tenu en 1245' (Louis IX); 'La huitième Croisade se fit par ordre de Clement IV en 1268' (Louis IX, 1270). The count is by pope, after Bzovius, Pagi and Duchesne's Histoire des papes, all cited. A Huguenot eight that is neither Fuller's nor Moréri's: it keeps Fuller's 1101 and Moréri's 1195 and folds 1202-1229 into one."),
    "sr-1758-fleury-rondet-table": dict(
        work="Table générale des matières contenues dans les XXXVI volumes de l'Histoire ecclésiastique de M. Fleury & du P. Fabre", place_publisher="Paris: Saillant, Desaint and others (OCR)",
        enumerates="yes", genre="Reference", highest_ordinal="7", numbering_shorthand="E2 2, E3 3, H6 4, C 5, D 6, B 7 (F, L1, L2 unnumbered)", scheme_family="other", signature_match="no",
        how_verified="archive.org djvu text (browser), histoireecclesi08fabrgoog (archive.org date 1741 is wrong: the title names 36 volumes with Fabre's)",
        url="https://archive.org/details/histoireecclesi08fabrgoog", verification_level="full_text", title_page_checked="yes_ocr", checked_on=TODAY,
        notes_add="[2026-12-05, Strand E] Read in full text. The numbers are in the table's chronological list of the Christians' wars with the Infidels: 'Seconde croisade' (LXIX), '1189 Troisième croisade', '1196 Quatrième croisade' (Henry VI), '1198 Cinquième croisade', '1217 Sixième croisade' (with Damietta), 'Septième croisade' (LXXX.47, between 1234 and 1236). Frederick II's treaty and Louis IX's Damietta are listed unnumbered; Louis's 1270 is 'Seconde croisade de S. Louis' as in Fleury's own sommaires. Moréri's order up to the sixth, then the Barons' Crusade seventh. Fleury's own discourse makes 1202-04 the fourth (se-1716-fleury-discours-croisades); the index does not follow the text it indexes."),
})
# Italian hits of the sweep
GT = "se-1722-gran-teatro-storico"
GI = lambda leaf, page: [("margin", f"p. {page}, leaf {leaf}", "yes", "https://iiif.archive.org/iiif/bub_gb_Xz3nPjpna8UC${}/full/,1000/0/default.jpg".format(leaf))]
WORKS += [
    dict(work_id=GT, label="Gran teatro storico, o sia Storia universale sacra e profana, t. III (Venice 1722; Italian from the French, from the German)",
         author="anonymous (translated)", work="Gran teatro storico, o sia Storia universale sacra, e profana dalla creazione del mondo sino al principio del decimo ottavo secolo",
         edition="Italian translation", year_label="1722 (t. III; Italian translation of a French translation of a German original, neither read)", year_sort="1722",
         place_publisher="Venice: Giovambatista Albrizzi", volume="3", pages="Periodo IV, cap. X ('Della Storia de' Turchi, e Crociate'), pp. 278-296",
         language="Italian", tradition="Italy", genre="Universal history (translation)", census_frame="strand_e_sweep", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3 (Barbarossa), E3 4 (Richard and Philip), H6 5, C 6, D 7, L1 8, L2 'l'ultima'", highest_ordinal="8",
         organized_by="marginal heads", scheme_family="other", signature_match="no", differing_slots="H6,C,D,L1,L2",
         how_verified="archive.org djvu text and page images (browser), bub_gb_Xz3nPjpna8UC; margins for the fourth, fifth and sixth viewed",
         url=IA + "bub_gb_Xz3nPjpna8UC", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="'Scritta prima in lingua Tedesca, tradotta poi nella Franzese, ed ora nell'Italiana favella. TOMO TERZO ... IN VENEZIA MDCCXXII. Per Giovambatista Albrizzi'",
         research_pass=SRC,
         notes="Translation: evidence for this edition only. The numbers count 'Crociate capitali', principal crusades, in the margins: 'la seconda Capitale nel numero' (text), 'Terza Capitale Crociata' (1187-89, Barbarossa, p. 278), 'La quarta Crociata Capitale' beside Richard and Philip's voyage (p. 280, image), 'Quinta capital Crociata' beside Henry VI's expedition after Saladin's death (p. 283, image), 'Sesta Crociata capitale' beside 1202-04 (p. 285, image), 'Il Concilio Lateranese conchiude la settima Crociata' (p. 286; Damietta, with Frederick II told after it unnumbered), 'L'ottava Crociata Capitale sotto Lodovico Santo' (1248), and Tunis as 'l'ultima Crociata, che si registra fra le Storie'. The text itself closes Richard's part with 'questa terza Crociata Capitale', so margin and text disagree on the split. The qualifier 'capitale' is the Italian translator's: the French intermediary (se-1703-grand-theatre-historique) has plain 'Croisade' in the same margins, and in the text 'cette quatriéme Croisade' where the Italian has 'terza'. Fuller's split of the third, Moréri's Henry VI, then the Damietta seventh: no other row has this sequence. The first crusade's armies are numbered separately ('La quinta sotto Roberto Normanno', leaf 203)."),
    dict(work_id="se-1718-uomo-di-un-libro", label="L'uomo di un libro, ovvero Libreria intiera (Venice 1718; Italian translation)",
         author="Noël Eudes de L'Arche (catalog attribution, not checked)", work="L'uomo di un libro, ovvero Libreria intiera in un solo piccolo libro",
         edition="Italian translation", year_label="1718", year_sort="1718", place_publisher="Venice: Giovanni Manfrè", language="Italian", tradition="Italy",
         genre="Universal history (translation)", census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="E1 1, E3 3, C 4",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), bub_gb_kyU-Px76iV0C", url=IA + "bub_gb_kyU-Px76iV0C",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="A one-volume compendium of all knowledge. Part IV, ch. VIII: Urban II at Clermont 'fu risoluto di far la prima Crociata'; 'Per le premure di Clemente III s'intraprese una terza Crociata, dove Federico ... si annegò nel fiume Cidno'; 'Innocenzo III impegna a ripigliare una quarta Crociata, le di cui prime esecuzioni furono il ristabilimento di Alessio III[!] in Costantinopoli'. The 1202-04 expedition fourth, as in Fleury (1716) and Hénault (1746). Translation: the original and its date are to be identified."),
]
ATTRS += [
    dict(work_id=GT, frame_id="", register="high_narrative", audience="general", confession="unknown", division_match="none", narrates_post3="7", prior_known="no",
         notes="Translation of a translation; numbers only in the margins of one long chapter"),
    dict(work_id="se-1718-uomo-di-un-libro", frame_id="", register="popular", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
]
CL += [
    (GT, "main", "E2", "ordinal", "2", "una nuova Crociata (che fu la seconda Capitale nel numero)", "cap. X", {}, N("cap. X"), "Crociata", "ordinal"),
    (GT, "main", "E3", "ordinal", "3", "Terza Capitale Crociata", "p. 278 (margin)", {}, [("margin", "p. 278", "no", "")], "Crociata", "ordinal"),
    (GT, "main", "", "ordinal", "4", "La quarta Crociata Capitale", "p. 280, margin beside Richard and Philip", {"referent_text": "Richard I and Philip II's expedition, 1190-92", "notes": "the text closes this part with 'questa terza Crociata Capitale'"}, GI(291, 280), "Crociata", "ordinal"),
    (GT, "main", "H6", "ordinal", "5", "Quinta capital Crociata", "p. 283, margin beside Henry VI", {}, GI(294, 283), "Crociata", "ordinal"),
    (GT, "main", "C", "ordinal", "6", "Sesta Crociata capitale", "p. 285, margin beside 1202", {}, GI(296, 285), "Crociata", "ordinal"),
    (GT, "main", "D", "ordinal", "7", "Il Concilio Lateranese conchiude la settima Crociata", "p. 286 (margin)", {}, [("margin", "p. 286", "no", "")], "Crociata", "ordinal"),
    (GT, "main", "L1", "ordinal", "8", "L'ottava Crociata Capitale sotto Lodovico Santo", "c. p. 292 (margin)", {}, [("margin", "c. p. 292", "no", "")], "Crociata", "ordinal+name"),
    (GT, "main", "L2", "unnumbered", "", "Questa è l'ultima Crociata, che si registra fra le Storie", "c. p. 295", {"label": "last"}, N("c. p. 295"), "Crociata", "description"),
    ("se-1718-uomo-di-un-libro", "main", "E1", "ordinal", "1", "fu risoluto di far la prima Crociata", "Parte IV", {}, N("Parte IV"), "Crociata", "ordinal"),
    ("se-1718-uomo-di-un-libro", "main", "E3", "ordinal", "3", "Per le premure di Clemente III s'intraprese una terza Crociata, dove Federico ... si annegò nel fiume Cidno", "Parte IV, cap. VIII", {}, N("Parte IV, cap. VIII"), "Crociata", "pope"),
    ("se-1718-uomo-di-un-libro", "main", "C", "ordinal", "4", "Innocenzo III impegna a ripigliare una quarta Crociata, le di cui prime esecuzioni furono il ristabilimento di Alessio III in Costantinopoli", "Parte IV, cap. VIII", {}, N("Parte IV, cap. VIII"), "Crociata", "pope"),
]

# Latin hits of the sweep: Miraeus's ten (1622) and its copies
MF = "se-1622-miraeus-fasti"
MFI = lambda leaf, page, img="yes": [("narrative", f"p. {page}, leaf {leaf}", img, f"https://iiif.archive.org/iiif/bub_gb_EzqohWBS38sC${leaf}/full/,1000/0/default.jpg" if img == "yes" else ""),
                                     ("margin", f"p. {page}, leaf {leaf}", img, f"https://iiif.archive.org/iiif/bub_gb_EzqohWBS38sC${leaf}/full/,1000/0/default.jpg" if img == "yes" else "")]
WORKS += [
    dict(work_id=MF, label="Aubertus Miraeus, Fasti Belgici et Burgundici (Brussels 1622)",
         author="Aubertus Miraeus (Aubert Le Mire)", work="Fasti Belgici et Burgundici", year_label="1622", year_sort="1622",
         place_publisher="Brussels: Joannes Pepermannus", pages="412-416 (leaves 443-447), under 15 July", language="Latin", tradition="Southern Netherlands",
         genre="Church and national history", census_frame="strand_e_sweep", enumerates="yes",
         numbering_shorthand="E1 1, 1101 2, E2 3, E3 4, H6 5, C 6, D 7, F 8, L1 9, L2 10", highest_ordinal="10", organized_by="calendar entry with marginal numerals",
         scheme_family="other", signature_match="no", differing_slots="H6,C,D,F,L1,L2",
         how_verified="archive.org djvu text and page images (browser), bub_gb_EzqohWBS38sC; pp. 412-416 viewed",
         url=IA + "bub_gb_EzqohWBS38sC", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="The oldest numbered series of the crusades in the record, seventeen years before Fuller. A calendar of Belgian and Burgundian saints and memorials; under 15 July, 'Memoria captae urbis Hierosolymitanae, per Godefridum Bullonium, & alios Principes nostrates', Miraeus lists the 'Sacras expeditiones, quas Cruciatas vocant, contra Saracenos & Haereticos': 'PRIMA an. 1096 contra Saracenos Urbano II Pontifice suscepta est' (margin 'I. Expeditio Cruciata', p. 412, image); 'SECUNDA expeditionem an. 1101 Insubres, Germani ac Galli susceperunt'; 'TERTIAM an. 1146 Eugenius Papa per S. Bernardum ... publicavit' (Conrad, Louis VII, Thierry of Flanders); 'QUARTA an. 1188 contra Saladinum' (Frederick, Philip of France, Leopold of Austria, Philip of Flanders; Richard is not named); 'QUINTA sub Coelestino Papa an. 1195 ductu Henrici Imperatoris'; 'SEXTA, sub Innocentio III Papa, Constantinopolim Latinis subdidit'; 'SEPTIMA sub Honorio III an. 1217 ductore Andrea Hungarorum Rege'; 'OCTAVA an. 1228 a Foederico II Imp. instituitur'; 'NONA sub Innocentio IV an. 1245 duce S. Ludovico Galliae Rege ... Damiata tunc expugnata' (pp. 415, image, margins VII, VIII, IX); 'DECIMA an. 1268 ab eodem Ludovico Rege suscepta ... Medio in cursu Tuneti moritur Ludovicus' (p. 416, image; margin 'X.'). Later expeditions under Nicholas IV to Pius II are 'publicatae, sed irrito fere conatu' and unnumbered; the Barons' Crusade and Edward are absent. Every expedition counted is tied to a pope and to Belgian participants. Copied, with citation, by Besold (1636: 'decem Cruciatas expeditiones recenset'), and reused by Miraeus in the second edition of his Origines equestrium (1638). Its first five are Lenfant's (1724) and Fuller's first four plus his split; whether either knew Miraeus is not shown; Fuller's text layer names neither Miraeus nor Besold."),
    dict(work_id="se-1638-miraeus-origines", label="Aubertus Miraeus, Origines equestrium sive militarium ordinum, 2nd ed. (Cologne 1638)",
         author="Aubertus Miraeus (Aubert Le Mire)", work="Origines equestrium sive militarium ordinum libri duo", edition="altera auctior et correctior",
         year_label="1638 (2nd ed.; the 1609 first edition has no crusade chapter in its text layer)", year_sort="1638", place_publisher="Cologne: Joannes Kinckius",
         pages="lib. II, cap. XVII", language="Latin", tradition="Southern Netherlands", genre="Church and national history", census_frame="strand_e_sweep", enumerates="yes",
         numbering_shorthand="E1 1, 1101 2, E2 3, E3 4, H6 5, C 6, D 7, F 8, L1 9, L2 10", highest_ordinal="10", organized_by="chapter list",
         scheme_family="other", signature_match="no", differing_slots="H6,C,D,F,L1,L2",
         how_verified="archive.org djvu text (browser), bub_gb_AQKdre_NUTQC; the 1609 edition (ita-bnc-mag-00001167-001) checked in its text layer and index",
         url=IA + "bub_gb_AQKdre_NUTQC", verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="Chapter XVII, 'Cruciatae expeditiones a Europaeis contra Saracenos institutae', repeats the ten of the Fasti Belgici (1622) almost word for word, without the Belgian marginal numerals: 'Prima ann. 1096', 'Secundam expeditionem anno 1101', 'Tertiam anno 1146', 'Quarta anno 1188', 'Quinta sub Coelestino Papa', 'Sexta expeditio, sub Innocentio III Papa, Constantinopolim Latinis subdidit', 'VII. SEPTIMA sub Honorio III', 'VIII. Octava anno 1228 a Frederico II', 'Nona sub Innocentio IV anno 1245', 'Decima anno 1268'. The first edition (Antwerp 1609) ends its index with the orders; no crusade chapter or ordinal was found in its text layer (OCR, not checked on the page)."),
    dict(work_id="se-1636-besold-hierosolymitani", label="Christoph Besold, Historiae urbis et regni Hierosolymitani ... (Strasbourg 1636)",
         author="Christoph Besold", work="Historiae urbis et regni Hierosolymitani, regum item Siculorum et Neapolitanorum", year_label="1636", year_sort="1636",
         place_publisher="Strasbourg: Lazarus Zetzner's heirs", language="Latin", tradition="Germany", genre="History", census_frame="strand_e_sweep", enumerates="yes",
         numbering_shorthand="E1 1, 1101 2, E2 3, E3 4, H6 5, C 6, D 7 (Miraeus's ten cited)", highest_ordinal="7", organized_by="numbered paragraphs",
         scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser), bub_gb__FE225h4GS0C", url=IA + "bub_gb__FE225h4GS0C",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="A jurist's history of the kingdom of Jerusalem (Besold had converted to Catholicism in 1635). Numbered paragraphs on the expeditions: '3. Altera expeditio ad Annum Domini 1101 indicta, pene priori poterat numero aequari'; '4. Tertiam expeditionem indixit Eugenius III ... 1145'; '5. Quarta expeditio generalis suscepta fuit a Friderico I Imperatore, a Philippo Rege Galliarum, ab Henrico [sic] Rege Angliae'; 'Quinta expeditio indicta fuit a Coelestino III ad Annum Domini 1195'; '7. Sexta expeditio decreta fuit ab Innocentio III contra Graecos schismaticos. Septima ab eodem, pro recuperatione terrae sanctae, ex sententia magni Concilii Lateranensis' (Damietta). Then: 'Strictius haec omnia contraxit Aubertus Miraeus, Bruxellensis, in Fastis Belgicis, p. 412 & seqq., qui decem Cruciatas expeditiones recenset', with Miraeus's list copied. The index: 'Decem Cruciatae, ex Auberto Miraeo recensentur'. A declared borrowing: the earliest citation of a crusade count in the record (p. 95, image viewed). Louis IX's 1270 crusade is 'secundam eius expeditionem', a person-relative ordinal."),
]
ATTRS += [
    dict(work_id=MF, frame_id="", register="church_manual", audience="clergy;general", confession="catholic", division_match="n/a", narrates_post3="7", prior_known="no",
         notes="A calendar of saints and memorials (Fasti); the list is one entry. Miraeus was dean of Antwerp cathedral and chaplain to the Archduchess Isabella"),
    dict(work_id="se-1638-miraeus-origines", frame_id="", register="erudite", audience="scholars", confession="catholic", division_match="n/a", narrates_post3="7", prior_known="no"),
    dict(work_id="se-1636-besold-hierosolymitani", frame_id="", register="erudite", audience="scholars", confession="catholic", division_match="n/a", prior_known="no",
         notes="Besold converted from Lutheranism to Catholicism in 1635; coded by the confession at publication"),
]
MFP = [(1, "E1", "PRIMA an. 1096 contra Saracenos Urbano II Pontifice suscepta est, Petro Eremita incentore", 443, 412, "yes"),
       (2, "", "SECUNDA expeditionem an. 1101 Insubres, Germani ac Galli susceperunt", 444, 413, "yes"),
       (3, "E2", "TERTIAM an. 1146 Eugenius Papa per S. Bernardum Clarae-Vallis Abbatem publicavit", 444, 413, "yes"),
       (4, "E3", "QUARTA an. 1188 contra Saladinum ... in qua primi fuere Fredericus Caesar, Philippus Galliae Rex", 445, 414, "yes"),
       (5, "H6", "QUINTA sub Coelestino Papa an. 1195 ductu Henrici Imperatoris", 445, 414, "yes"),
       (6, "C", "SEXTA, sub Innocentio III Papa, Constantinopolim Latinis subdidit", 445, 414, "yes"),
       (7, "D", "SEPTIMA sub Honorio III an. 1217 ductore Andrea Hungarorum Rege", 446, 415, "yes"),
       (8, "F", "OCTAVA an. 1228 a Foederico II Imp. instituitur", 446, 415, "yes"),
       (9, "L1", "NONA sub Innocentio IV an. 1245 duce S. Ludovico Galliae Rege ... Damiata tunc expugnata", 446, 415, "yes"),
       (10, "L2", "DECIMA an. 1268 ab eodem Ludovico Rege suscepta ... Medio in cursu Tuneti moritur Ludovicus", 447, 416, "yes")]
for n, exp, ph, leaf, page, img in MFP:
    CL.append((MF, "main", exp, "ordinal", str(n), ph, f"15 July, p. {page}", {"referent_text": "crusade of 1101"} if n == 2 else ({"label": "last"} if n == 10 else {}),
               MFI(leaf, page, img), "Expeditio Cruciata", "pope" if exp in ("", "E2", "H6", "C", "D", "L1") else "ordinal+name"))
MO = "se-1638-miraeus-origines"
for n, exp, ph in [(1, "E1", "Prima ann. 1096 Urbano II Pontifice instituta est"), (2, "", "Secundam expeditionem anno 1101 Insubres, Germani ac Galli susceperunt"),
                   (3, "E2", "Tertiam anno 1146 Eugenius Papa per S. Bernardum ... publicavit"), (4, "E3", "Quarta anno 1188 contra Saladinum"),
                   (5, "H6", "Quinta sub Coelestino Papa, ductu Henrici Imperatoris"), (6, "C", "Sexta expeditio, sub Innocentio III Papa, Constantinopolim Latinis subdidit"),
                   (7, "D", "VII. Septima sub Honorio III Pontifice, anno 1217, ductore Andrea Hungarorum Rege"), (8, "F", "VIII. Octava anno 1228 a Frederico II Imp. instituitur"),
                   (9, "L1", "Nona sub Innocentio IV anno 1245 duce S. Ludovico Galliae Rege"), (10, "L2", "Decima anno 1268 ab eodem Ludovico Rege suscepta")]:
    CL.append((MO, "main", exp, "ordinal", str(n), ph, "lib. II, cap. XVII", {"referent_text": "crusade of 1101"} if n == 2 else ({"label": "last"} if n == 10 else {}),
               N("lib. II, cap. XVII"), "Expeditio", "pope"))
BS = "se-1636-besold-hierosolymitani"
CL += [
    (BS, "main", "", "ordinal", "2", "Altera expeditio ad Annum Domini 1101 indicta, pene priori poterat numero aequari", "§ 3", {"referent_text": "crusade of 1101"}, N("§ 3"), "expeditio", "date"),
    (BS, "main", "E2", "ordinal", "3", "Tertiam expeditionem indixit Eugenius III Anno ... 1145, atque eam Conradum Imperatorem & Ludovicum Galliarum Regem evocavit", "§ 4", {}, N("§ 4"), "expeditio", "pope"),
    (BS, "main", "E3", "ordinal", "4", "Quarta expeditio generalis suscepta fuit a Friderico I Imperatore, a Philippo Rege Galliarum, ab Henrico Rege Angliae", "§ 5", {}, N("§ 5"), "expeditio", "ordinal+name"),
    (BS, "main", "H6", "ordinal", "5", "Quinta expeditio indicta fuit a Coelestino III ad Annum Domini 1195", "§ 5", {}, N("§ 5"), "expeditio", "pope"),
    (BS, "main", "C", "ordinal", "6", "Sexta expeditio decreta fuit ab Innocentio III contra Graecos schismaticos", "§ 7", {}, N("§ 7"), "expeditio", "pope"),
    (BS, "main", "D", "ordinal", "7", "Septima ab eodem, pro recuperatione terrae sanctae, ex sententia magni Concilii Lateranensis", "§ 7", {}, N("§ 7"), "expeditio", "pope"),
    (BS, "reported", "", "total", "10", "Strictius haec omnia contraxit Aubertus Miraeus, Bruxellensis, in Fastis Belgicis, p. 412 & seqq., qui decem Cruciatas expeditiones recenset", "§ 8, p. 95 (leaf 114)", {}, [("narrative", "p. 95, leaf 114", "yes", "https://iiif.archive.org/iiif/bub_gb__FE225h4GS0C$114/full/,1000/0/default.jpg")], "Cruciatas expeditiones", ""),
]

# ================================================================ Session 2 (evening of 5 Dec): thread A and the canon
DI = lambda id_, leaf, w=1000: f"https://iiif.archive.org/iiif/{id_}${leaf}/full/,{w}/0/default.jpg"
D22, D29 = "se-1722-daniel-histoire-france", "se-1729-daniel-histoire-france"
WORKS += [
    dict(work_id=D22, label="Gabriel Daniel, Histoire de France, nouvelle édition, t. II-III (Paris 1722)",
         author="Gabriel Daniel", work="Histoire de France, depuis l'établissement de la monarchie françoise dans les Gaules", edition="nouvelle édition, revue, corrigée & augmentée par l'Auteur",
         year_label="1722 (first edition 1713 not read)", year_sort="1722", place_publisher="Paris: Denys Mariette, Jean-Baptiste Delespine, Jean-Baptiste Coignard fils",
         volume="2-3", pages="t. III p. 373 (leaf 402); t. II index", language="French", tradition="France", genre="History", census_frame="e_canon",
         enumerates="yes", numbering_shorthand="total 5 'grandes Croisades' (French share): E1 1, E2 2, E3 3, L1 4, L2 5 'la dernière'", highest_ordinal="5",
         scheme_family="other", signature_match="no", differing_slots="L1,L2",
         how_verified="archive.org djvu text (browser), 10894803bsb (t. II) and 10894804bsb (t. III); t. III p. 373 viewed", url="https://archive.org/details/10894804bsb",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="On Philip III's return with Louis IX's body (1271): 'Ainsi des cinq grandes Croisades, où la France eut toujours plus de part que les autres Nations, il n'y en eut aucune qui ne fust très-funeste à ce Royaume ... La premiere fut la moins malheureuse; la seconde sous Loüis le Jeune, le fut beaucoup; la troisiéme fit peu d'honneur à Philippe Auguste; la quatriéme mit le Roy de France dans les fers, & la cinquiéme dans le tombeau: aussi fut-elle la derniere.' A French five, counting the crusades France led: 1202-04, Damietta and Frederick II are told without numbers. The t. II index has 'Premiere Croisade, 504', 'Seconde Croisade, 575'. Hénault's six (1746) is this five with 1202-04 inserted fourth. The Jesuit Daniel was Hénault's main narrative source for the period; the borrowing is not shown."),
    dict(work_id=D29, label="Gabriel Daniel, Histoire de France, nouvelle édition, t. III-IV (Paris 1729)",
         author="Gabriel Daniel", work="Histoire de France, depuis l'établissement de la monarchie françoise dans les Gaules", edition="nouvelle édition, revue, corrigée & augmentée par l'Auteur, enrichie de cartes",
         year_label="1729", year_sort="1729", place_publisher="Paris: Denys Mariette, Jacques Rollin, Jean-Baptiste Delespine, Jean-Baptiste Coignard fils",
         volume="3-4", pages="t. III Table (leaf 638); t. IV pp. 279-280", language="French", tradition="France", genre="History", census_frame="e_canon",
         enumerates="yes", numbering_shorthand="text: E1 1, E2 2, E3 3, L1 4, L2 5; t. III index: E1 1, E2 2, E3 3, Albigensian crusade 4", highest_ordinal="5",
         scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser), histoiredefrance03dani and histoiredefrance04dani; the t. III index page viewed",
         url="https://archive.org/details/histoiredefrance03dani", verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="The text keeps the five of 1722 (t. IV). The new index of t. III (987-1232) numbers a different series: 'Croisades, ce qui y donna lieu, 153 & suiv. Premiere Croisade, 155. Seconde Croisade, 230 & suiv. Troisiéme pour la Terre-Sainte sous Philippe-Auguste, 418. Quatriéme contre les Albigeois, 510' (image). The indexer counted the French crusades of the volume, the crusade against the Albigensians among them; the 'pour la Terre-Sainte' qualifier on the third shows the series was not meant as a Levant count."),
    dict(work_id="se-1676-mezeray-abrege", label="François Eudes de Mézeray, Abbregé chronologique ou extraict de l'histoire de France, t. II-III (Paris 1676)",
         author="François Eudes de Mézeray", work="Abbregé chronologique ou extraict de l'histoire de France", year_label="1676 (first edition 1667-68 not read)", year_sort="1676",
         place_publisher="Paris: Louis Billaine", volume="2-3", language="French", tradition="France", genre="History", census_frame="e_canon", enumerates="partial",
         numbering_shorthand="E1 1, 1101 2 (narrative)", highest_ordinal="2", scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser), abbregchronolo02mz and abbregchronolo03mz; the Histoire de France (1646, 1651) scanned for ordinals: none", url="https://archive.org/details/abbregchronolo02mz",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="Under Philip I: 'Il se fit donc une seconde croisade composée de plus de trois cent mille hommes François, Allemands & Italiens', the expedition of 1101, and of Eudes Herpin: 'ne fut pas de ce premier voyage ... il ne se croisa qu'au second qui se fit l'an 1101' (t. II pp. 503-506). The index: 'seconde Croisade, 505'. Louis VII's crusade is not numbered. In 1177 Louis VII and Henry II 'proposerent de faire une seconde Croisade' (t. III p. 105), Louis's own second: a person-relative ordinal, not coded. Mézeray's *Histoire de France* (1643-51) has no crusade ordinal in its text layer. The 1101 second is the slot of Miraeus (1622) and Fuller (1639); the image could not be matched to the page (the item's leaves and printed pages do not align), so the claims are OCR only."),
    dict(work_id="se-1752-voltaire-croisades", label="Voltaire, Histoire des croisades, with Le Micromégas (1752)",
         author="Voltaire", work="Le Micromégas de Mr. de Voltaire, avec une Histoire des croisades & un nouveau plan de l'histoire de l'esprit humain", year_label="1752", year_sort="1752",
         place_publisher="London [i.e. Paris?] (imprint not checked)", language="French", tradition="France", genre="History", census_frame="e_canon", enumerates="no",
         numbering_shorthand="no global ordinals: 'la premiere Croisade', 'la derniere Croisade' (1270)", scheme_family="", signature_match="no",
         how_verified="archive.org djvu text (browser), ECCO copy bim_eighteenth-century_le-micromgas-de-mr-de-_voltaire_1752", url="https://archive.org/details/bim_eighteenth-century_le-micromgas-de-mr-de-_voltaire_1752",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="The essay first printed in the Mercure (1750-51). It numbers nothing past the first: 'depuis la premiere Croisade', 'quand Saint Louis entreprit la derniere Croisade', and Joinville 'ne voulut pas accompagner Louis à sa seconde Croisade' (person-relative). The Third is 'la Croisade de Philippe Auguste, & de Richard'. Expeditions are named by leader or place. The 1756 and 1769-70 *Essai sur les mœurs* crusade chapters not yet read."),
]
ATTRS += [
    dict(work_id=D22, frame_id="EC07", register="high_narrative", audience="court;general", confession="catholic", division_match="n/a", narrates_post3="5", prior_known="no",
         notes="Register and audience coded from the title page (dedication to the king) and the format before reading"),
    dict(work_id=D29, frame_id="EC07", register="high_narrative", audience="court;general", confession="catholic", division_match="n/a", narrates_post3="5", prior_known="no"),
    dict(work_id="se-1676-mezeray-abrege", frame_id="EC06", register="chronology_table", audience="general", confession="catholic", division_match="n/a", prior_known="no",
         notes="The Abrégé is a chronological abridgment with year margins; the frame target was the Histoire de France, which numbers nothing"),
    dict(work_id="se-1752-voltaire-croisades", frame_id="EC11", register="philosophical", audience="general", confession="none_stated", division_match="n/a", narrates_post3="5", prior_known="no"),
]
DP = lambda leaf, pg: [("narrative", f"t. III p. {pg}, leaf {leaf}", "yes", DI("10894804bsb", leaf))]
CL += [
    (D22, "main", "", "total", "5", "Ainsi des cinq grandes Croisades, où la France eut toujours plus de part que les autres Nations", "t. III p. 373", {"notes": "a count of the crusades France led, not a stated total of all crusades"}, DP(402, 373), "Croisades", ""),
    (D22, "main", "E1", "ordinal", "1", "La premiere fut la moins malheureuse", "t. III p. 373; t. II index 'Premiere Croisade, 504'", {}, DP(402, 373) + [("index", "t. II Table", "no", "")], "Croisade", "ordinal"),
    (D22, "main", "E2", "ordinal", "2", "la seconde sous Loüis le Jeune, le fut beaucoup", "t. III p. 373; t. II index 'Seconde Croisade, 575'; t. II sommaire 'Seconde Croisade pour le secours de la Terre-Sainte'", {}, DP(402, 373) + [("index", "t. II Table", "no", ""), ("summary", "t. II, Louis VII sommaire", "no", "")], "Croisade", "ordinal+name"),
    (D22, "main", "E3", "ordinal", "3", "la troisiéme fit peu d'honneur à Philippe Auguste", "t. III p. 373", {}, DP(402, 373), "Croisade", "ordinal+name"),
    (D22, "main", "L1", "ordinal", "4", "la quatriéme mit le Roy de France dans les fers", "t. III p. 373", {}, DP(402, 373), "Croisade", "description"),
    (D22, "main", "L2", "ordinal", "5", "& la cinquiéme dans le tombeau: aussi fut-elle la derniere", "t. III p. 373", {"label": "last"}, DP(402, 373), "Croisade", "description"),
    (D22, "main", "C", "unnumbered", "", "aprés la prise de Constantinople", "t. III (Philippe II)", {}, N("t. III"), "", "place"),
    (D22, "main", "D", "unnumbered", "", "durant le Siege de Damiette ... les Croisez aprés la prise de Damiette", "t. III (Louis VIII / 1218-19)", {}, N("t. III"), "", "place"),
    (D22, "main", "F", "unnumbered", "", "Aprés la conclusion de ce Traité, Frideric alla à Jerusalem suivi de son Armée", "t. III (1229)", {}, N("t. III"), "", "leader_name"),
    (D29, "main", "E1", "ordinal", "1", "Premiere Croisade, 155", "t. III Table; t. IV pp. 279-280", {}, [("index", "t. III Table, leaf 638", "yes", DI("histoiredefrance03dani", 638, 1100)), ("narrative", "t. IV pp. 279-280", "no", "")], "Croisade", "ordinal"),
    (D29, "main", "E2", "ordinal", "2", "Seconde Croisade, 230 & suiv.", "t. III Table; t. IV pp. 279-280", {}, [("index", "t. III Table, leaf 638", "yes", DI("histoiredefrance03dani", 638, 1100)), ("narrative", "t. IV pp. 279-280", "no", "")], "Croisade", "ordinal"),
    (D29, "main", "E3", "ordinal", "3", "Troisiéme pour la Terre-Sainte sous Philippe-Auguste, 418", "t. III Table; t. IV pp. 279-280", {}, [("index", "t. III Table, leaf 638", "yes", DI("histoiredefrance03dani", 638, 1100)), ("narrative", "t. IV pp. 279-280", "no", "")], "Croisade", "ordinal+name"),
    (D29, "alt", "", "ordinal", "4", "Quatriéme contre les Albigeois, 510", "t. III Table", {"referent_text": "crusade against the Albigensians (1209-29)"}, [("index", "t. III Table, leaf 638", "yes", DI("histoiredefrance03dani", 638, 1100))], "Croisade", "description"),
    (D29, "main", "L1", "ordinal", "4", "la quatriéme mit le Roi de France dans les fers", "t. IV pp. 279-280", {}, N("t. IV pp. 279-280"), "Croisade", "description"),
    (D29, "main", "L2", "ordinal", "5", "& la cinquiéme dans le tombeau: aussi fut-elle la derniere", "t. IV pp. 279-280", {"label": "last"}, N("t. IV pp. 279-280"), "Croisade", "description"),
    (D29, "main", "", "total", "5", "Ainsi des cinq grandes Croisades, où la France eut toujours plus de part que les autres Nations", "t. IV pp. 279-280", {}, N("t. IV pp. 279-280"), "Croisades", ""),
    ("se-1676-mezeray-abrege", "main", "E1", "ordinal", "1", "jusqu'au temps de la premiere Croisade", "t. II (Philippe I)", {}, N("t. II"), "Croisade", "ordinal"),
    ("se-1676-mezeray-abrege", "main", "", "ordinal", "2", "Il se fit donc une seconde croisade composée de plus de trois cent mille hommes François, Allemands & Italiens", "t. II pp. 505-506; index 'seconde Croisade, 505'", {"referent_text": "crusade of 1101"}, N("t. II pp. 505-506") + [("index", "t. II Table", "no", "")], "croisade", "ordinal"),
    ("se-1752-voltaire-croisades", "main", "E1", "ordinal", "1", "depuis la premiere Croisade", "Histoire des croisades", {}, N("Histoire des croisades"), "Croisade", "ordinal"),
    ("se-1752-voltaire-croisades", "main", "C", "unnumbered", "", "dans cette prise de Constantinople", "Histoire des croisades", {}, N("Histoire des croisades"), "", "place"),
    ("se-1752-voltaire-croisades", "main", "L1", "unnumbered", "", "Il prepara pendant quatre années cette expedition; enfin laissant à sa mere le gouvernement du Royaume, il part avec sa femme", "Histoire des croisades", {}, N("Histoire des croisades"), "", "leader_name"),
    ("se-1752-voltaire-croisades", "main", "L2", "unnumbered", "", "quand Saint Louis entreprit la derniere Croisade", "Histoire des croisades", {"label": "last"}, N("Histoire des croisades"), "Croisade", "leader_name"),
]
WORK_UPDATES.update({
    "sr-1755-velly-histoire-france": dict(
        notes_add="[2026-12-05, Strand E] Not confirmed. At Louis IX's vow of 1244 the margin of t. IV reads 'Il demande la Croix, & guérit' (1760 Desaint & Saillant, histoiredefranc21rondgoog; 1761 nouvelle édition, histoiredefranc04vell, image of p. 337 viewed), with no 'Cinquième Croisade'. No global crusade ordinal in t. II-VI of the 1758-61 copies apart from 'la première croisade' for Louis IX's own first and 'la dernière croisade'. The Google Books snippet's edition and page are unidentified; claim c00061 stands unconfirmed until it is found."),
})

# Thread A continued: Millot; sweep extension (es/nl/pt): Schoonebeek, Smids, Butler
MI73, MI71 = "se-1773-millot-elemens-france", "se-1771-millot-elements-france-en"
SCH = "se-1697-schoonebeek-krygsorders"
WORKS += [
    dict(work_id=MI73, label="Claude-François-Xavier Millot, Élémens de l'histoire de France, nouvelle édition, t. I (Paris 1773)",
         author="Claude-François-Xavier Millot", work="Élémens de l'histoire de France, depuis Clovis jusqu'à Louis XV", edition="nouvelle édition, considérablement augmentée",
         year_label="1773 (first edition 1767-69 not read)", year_sort="1773", place_publisher="Paris: P. E. G. Durand neveu", volume="1", pages="sommaires; p. 184 (1204)",
         language="French", tradition="France", genre="School", census_frame="e_school", enumerates="yes",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4 'inutile', L1 5; Tunis 'projet de croisade'", highest_ordinal="5", scheme_family="other", signature_match="no", differing_slots="L1",
         how_verified="archive.org djvu text (browser), lmensdelhistoir00xavigoog; no image yet", url="https://archive.org/details/lmensdelhistoir00xavigoog",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="The chapter summaries at the head of t. I: 'seconde croisade, prêchée par S. Bernard', 'troisieme croisade', 'quatrieme croisade inutile', 'cinquieme croisade. S. Louis en Egypte'; Tunis is 'projet de croisade'. In the text, under 1204: 'Pendant cette guerre, une quatrieme croisade dépeupla encore la France. Foulques curé de Neuilli en fut le moteur' (margin 'Quatrieme croisade inutile'), directly after a quotation from 'le célebre Fleury ... (VI. Disc. sur l'Hist. Eccl.)'. Hénault's French slots (C 4, L1 5), with Fleury's discourse quoted on the same page: the first explicit link in the record between Fleury's fourth and a later count. Millot's English translator (1771) already has 'a fourth crusade'."),
    dict(work_id=MI71, label="Millot, Elements of the History of France, translated, vol. I (London 1771)",
         author="Claude-François-Xavier Millot", work="Elements of the History of France, translated from the Abbé Millot", edition="English translation, 3 vols",
         year_label="1771 (translation of a French edition of 1767-70)", year_sort="1771", place_publisher="London: J. Dodsley and T. Cadell", volume="1",
         language="English", tradition="Britain", genre="School", census_frame="strand_e_thread", enumerates="partial", numbering_shorthand="E1 1, E2 2, C 4",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), ECCO copy", url="https://archive.org/details/bim_eighteenth-century_elements-of-the-history-_millot-abb-claude-fra_1771_1",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="Translation: evidence for the English text only. 'No monarch engaged in this first crusade'; 'The fruits of the first crusade disappearing daily, a second was demanded'; after the quotation from Fleury's discourse, 'During this war, a fourth crusade again depopulated France, of which Foulques the priest of Neuilli was the mover'. Printed the same year as Koch's *Tableau*."),
    dict(work_id=SCH, label="Adriaan Schoonebeek, Historie van alle ridderlyke en krygs-orders (Amsterdam 1697)",
         author="Adriaan Schoonebeek", work="Historie van alle ridderlyke en krygs-orders", year_label="1697", year_sort="1697", place_publisher="Amsterdam: Adriaan Schoonebeek",
         pages="chapter on the order 'van de Kruisvaart', pp. 166-170", language="Dutch", tradition="Netherlands", genre="History", census_frame="strand_e_sweep", enumerates="yes",
         numbering_shorthand="E2 3, E3 4, C 5, Las Navas 6, D 7, B 8, L1 9, L2 11 (no tenth)", highest_ordinal="11", scheme_family="other", signature_match="no",
         differing_slots="E2,E3,C,D,B,L1,L2", how_verified="archive.org djvu text (browser), ned-kbn-all-00001422-001 (KB Den Haag copy, Early European Books)",
         url="https://archive.org/details/ned-kbn-all-00001422-001", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="A history of the military orders, with the crusades told inside one order's chapter. After the First Crusade, Paschal II obtains 'een nieuwe Kruisvaart' (1101, unnumbered); the council 'te Chartres in Vrankryk in 't jaar 1146, daar de derde kruisvaart beslooten' (Louis VII's crusade third, so 1101 is the second, as in Miraeus); 'tot een vierde tocht, die in 't jaar 1188'; Henry VI's fleet told without a number; 'Innocent III schreef de vyfde Kruisvaart uit, hier op togen Boudewyn, Grave van Vlaanderen'; the archbishop of Toledo asks the pope 'om een zesde Kruisvaart te bevorderen' (Las Navas, 1212); Lateran IV, 'daar de zevende Kruisvaart beslooten'; 'den Paus verkondigde de agtste Kruisvaart' with Thibaut of Navarre in 1239; after the loss of Jerusalem 'een negende Kruisvaart', which Lyon gives to Louis IX (1248); 'in 't jaar [1270] de elfde Kruisvaart' for Tunis. No tenth is named. The highest ordinal in the record before the nineteenth century, and the only count to number the Spanish crusade of 1212 inside the series. The French version (*Histoire des ordres militaires*, Amsterdam 1721) has the same 'cinquième Croisade' for 1202 (sweep_hits)."),
    dict(work_id="se-1711-smids-schatkamer", label="Ludolph Smids, Schatkamer der Nederlandsse oudheden (Amsterdam 1711)",
         author="Ludolph Smids", work="Schatkamer der Nederlandsse oudheden", year_label="1711", year_sort="1711", place_publisher="Amsterdam: Pieter de Coup",
         language="Dutch", tradition="Netherlands", genre="Chronology", census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="E2 2, E3 3 (Barbarossa), E3 4 (1190)",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), ludsmidsmdschatk00smid_0", url="https://archive.org/details/ludsmidsmdschatk00smid_0",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="A dictionary of Dutch antiquities with a chronological register: '1147, geschiede de tweede Kruisvaart, naar het Heilig Land'; '1187, ging de derde Kruisvaart aan, onder Barbarossa'; '1190, was de vierde Kruisvaart, naar het Heiligh Land'. Barbarossa's and the kings' expeditions counted apart, as in Fuller and Echard's 'some Writers'; the 1234 expedition against the Stedingers is 'de soo genoemde Kruisvaart'."),
    dict(work_id="se-1791-butler-vidas", label="Alban Butler, Vidas de los Padres, Mártires y otros principales santos (Valladolid 1791; Spanish translation)",
         author="Alban Butler", work="Vidas de los Padres, Mártires y otros principales santos", edition="Spanish translation", year_label="1791", year_sort="1791",
         place_publisher="Valladolid: viuda e hijos de Santander", language="Spanish", tradition="Spain", genre="Church history", census_frame="strand_e_sweep", enumerates="partial", numbering_shorthand="D 6",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), bub_gb_QpJkqo6dgOcC", url="https://archive.org/details/bub_gb_QpJkqo6dgOcC",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Translation: evidence for the Spanish text only. In the life of St Francis (1219): 'El Exercito Christiano que havia emprendido la sexta Cruzada estaba entonces delante de Damiata en Egipto'. Damietta sixth, the Moréri slot. Butler's English (1756-59) not read."),
]
ATTRS += [
    dict(work_id=MI73, frame_id="ES05", register="school", audience="college;general", confession="catholic", division_match="n/a", narrates_post3="4", prior_known="no",
         notes="Preface: 'Livres élémentaires ... pour l'éducation de la jeunesse'"),
    dict(work_id=MI71, frame_id="", register="school", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id=SCH, frame_id="", register="erudite", audience="general", confession="protestant", division_match="n/a", narrates_post3="7", prior_known="no",
         notes="Published in Amsterdam by a Dutch engraver; confession coded from place and publisher, to verify"),
    dict(work_id="se-1711-smids-schatkamer", frame_id="", register="reference", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1791-butler-vidas", frame_id="", register="church_manual", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
]
CL += [
    (MI73, "main", "E2", "ordinal", "2", "seconde croisade, prêchée par S. Bernard", "t. I sommaire (Louis VII)", {}, [("summary", "t. I sommaire", "no", "")], "croisade", "ordinal+name"),
    (MI73, "main", "E3", "ordinal", "3", "troisieme croisade; succès de la croisade", "t. I sommaire (Philippe II)", {}, [("summary", "t. I sommaire", "no", "")], "croisade", "ordinal"),
    (MI73, "main", "C", "ordinal", "4", "Pendant cette guerre, une quatrieme croisade dépeupla encore la France. Foulques curé de Neuilli en fut le moteur", "t. I p. 184 (1204); sommaire 'quatrieme croisade inutile'",
     {}, [("narrative", "t. I p. 184", "no", ""), ("margin", "t. I p. 184: 'Quatrieme croisade inutile'", "no", ""), ("summary", "t. I sommaire", "no", "")], "croisade", "description"),
    (MI73, "main", "L1", "ordinal", "5", "cinquieme croisade. S. Louis en Egypte", "t. I sommaire (Louis IX)", {}, [("summary", "t. I sommaire", "no", "")], "croisade", "ordinal+name"),
    (MI73, "main", "E1", "ordinal", "1", "Aucun roi n'étoit entré dans cette premiere croisade", "t. I (Philippe I)", {}, N("t. I"), "croisade", "ordinal"),
    (MI73, "main", "L2", "unnumbered", "", "projet de croisade. Joinville condamne ce projet", "t. I sommaire (Louis IX)", {}, [("summary", "t. I sommaire", "no", "")], "croisade", "description"),
    (MI71, "main", "E1", "ordinal", "1", "No monarch engaged in this first crusade", "vol. I", {}, N("vol. I"), "crusade", "ordinal"),
    (MI71, "main", "E2", "ordinal", "2", "The fruits of the first crusade disappearing daily, a second was demanded", "vol. I", {}, N("vol. I"), "crusade", "ordinal"),
    (MI71, "main", "C", "ordinal", "4", "During this war, a fourth crusade again depopulated France, of which Foulques the priest of Neuilli was the mover", "vol. I", {}, N("vol. I"), "crusade", "description"),
    (SCH, "main", "E2", "ordinal", "3", "een algemeene kerkvergadering te Chartres in Vrankryk in 't jaar 1146 daar de derde kruisvaart beslooten", "p. 166", {}, N("p. 166"), "kruisvaart", "date"),
    (SCH, "main", "E3", "ordinal", "4", "vermaande de kristenen weer zeer nadrukkelyk tot een vierde tocht, die in 't jaar 1188", "p. 167", {}, N("p. 167"), "tocht", "date"),
    (SCH, "main", "H6", "unnumbered", "", "Aan Frederik volgde zyn zoon Henrik VI, die onder Coenraad, Bisschop van Hildesheim, een machtige vloot na Syrien zond", "p. 167", {}, N("p. 167"), "", "leader_name"),
    (SCH, "main", "C", "ordinal", "5", "Ondertusschen schreef Innocent III de vyfde Kruisvaart uit, hier op togen Boudewyn, Grave van Vlaanderen", "p. 167", {}, N("p. 167"), "Kruisvaart", "pope"),
    (SCH, "main", "", "ordinal", "6", "Roderik Ximenes, Aartsbisschop van Toledo, na den Paus te zenden om een zesde Kruisvaart te bevorderen", "p. 168", {"referent_text": "crusade of Las Navas de Tolosa (1212)"}, N("p. 168"), "Kruisvaart", "description"),
    (SCH, "main", "D", "ordinal", "7", "een algemeene kerkvergadering te Lateraan beriep; daar de zevende Kruisvaart beslooten", "p. 168", {}, N("p. 168"), "Kruisvaart", "description"),
    (SCH, "main", "B", "ordinal", "8", "den Paus verkondigde de agtste Kruisvaart ... Thibaut, Koning van Navarre wiert ... tot leitsman van dezen tocht gekoren", "p. 168", {}, N("p. 168"), "Kruisvaart", "ordinal+name"),
    (SCH, "main", "L1", "ordinal", "9", "waar door den Paus zyn brieven en gezanten tot een negende Kruisvaart afzond ... Koning Louis de Heilige toe Leidsman verkoren", "p. 169", {}, N("p. 169"), "Kruisvaart", "pope"),
    (SCH, "main", "L2", "ordinal", "11", "Dit gaf gelegentheid om in 't jaar [1270] de elfde Kruisvaart te ondernemen S. Louis Koning van Vrankryk", "p. 170", {"notes": "no tenth is named; the year is lost in the OCR"}, N("p. 170"), "Kruisvaart", "ordinal+name"),
    ("se-1711-smids-schatkamer", "main", "E2", "ordinal", "2", "1147, geschiede de tweede Kruisvaart, naar het Heilig Land", "chronological register", {}, [("table", "chronological register", "no", "")], "Kruisvaart", "date"),
    ("se-1711-smids-schatkamer", "main", "E3", "ordinal", "3", "1187, ging de derde Kruisvaart aan, onder Barbarossa", "chronological register", {}, [("table", "chronological register", "no", "")], "Kruisvaart", "ordinal+name"),
    ("se-1711-smids-schatkamer", "main", "", "ordinal", "4", "1190, was de vierde Kruisvaart, naar het Heiligh Land", "chronological register", {"referent_text": "Richard I and Philip II's expedition, 1190-92"}, [("table", "chronological register", "no", "")], "Kruisvaart", "date"),
    ("se-1791-butler-vidas", "main", "D", "ordinal", "6", "El Exercito Christiano que havia emprendido la sexta Cruzada estaba entonces delante de Damiata en Egipto", "life of St Francis", {}, N("life of St Francis"), "Cruzada", "place"),
]
CITES = [
    dict(citing_work_id=MI73, cited_work_id="se-1716-fleury-discours-croisades", cited_agent_id="", relation="cites", relation_note="quotes Fleury's sixth discourse on the papacy as judge of princes, on the page where 1202-04 is called the fourth crusade", evidence="t. I p. 184: 'dit le célebre Fleury ... (VI. Disc. sur l'Hist. Eccl.)'", confidence="documented"),
    dict(citing_work_id=MI71, cited_work_id="se-1716-fleury-discours-croisades", cited_agent_id="", relation="cites", relation_note="the same quotation in translation", evidence="vol. I: 'says the celebrated Fleury ... Disc. on the Ecclesiastical History'", confidence="documented"),
    dict(citing_work_id="se-1636-besold-hierosolymitani", cited_work_id="se-1622-miraeus-fasti", cited_agent_id="", relation="follows", relation_note="copies Miraeus's ten and says so", evidence="§ 8, p. 95: 'Strictius haec omnia contraxit Aubertus Miraeus ... in Fastis Belgicis, p. 412 & seqq., qui decem Cruciatas expeditiones recenset'", confidence="documented"),
]

# Thread B (German Moréri), thread C (the Hübner five), thread A (Macquer); the French Grand théâtre
BU, HE, DE, MQ, MQ74, GTF = ("se-1709-buddeus-lexicon", "se-1733-heinsius-kurtze-fragen", "se-1747-desing-auxilia", "se-1751-macquer-abrege-eccl",
                             "se-1774-macquer-kirchengeschichte-de", "se-1703-grand-theatre-historique")
WORKS += [
    dict(work_id=BU, label="Johann Franz Buddeus, Allgemeines historisches Lexicon (Leipzig 1709)", author="Johann Franz Buddeus (ed.)",
         work="Allgemeines historisches Lexicon", year_label="1709", year_sort="1709", place_publisher="Leipzig (imprint not read)", headword="CREUTZFAHRT (vol. I, 'CRE')",
         language="German", tradition="Germany", genre="Reference", census_frame="strand_e_thread", enumerates="yes", numbering_shorthand="E1 1, E2 2, D 6, L2 8 (Moréri slots)",
         scheme_family="moreri_eight", signature_match="partial", how_verified="archive.org djvu text (browser), 11022154bsb; the 1715-30 editions show the same phrases in the fts snippets",
         url="https://archive.org/details/11022154bsb", verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="The German lexicon built on Moréri, with the article under the German noun: 'mit welchem siege diese erste creutzfahrt sich endigte'; 'Die andere Creutzfahrt geschahe an. 1144 ... Conradus III und Ludovicus VII'; 'Die sechste Creutzfahrt wurde an. 1215 von dem Pabst Innocentio III auf dem lateranischen [Concilio]'; Louis IX 'war auch das haupt der achten Creutzfahrt an. 1270'. The later editions (1722, 1724, 1726, 1728-30) have 'Die fünffte Creutzfahrt ließ an. 1198 der Pabst Innocentius' in the fts snippets. Moréri's eight in German by 1709, with *Creutzfahrt* as the count noun; the Basel *Lexicon* (1743) has 'die vierte Creutzfahrt an. 1195'."),
    dict(work_id=HE, label="[Johann Georg Heinsius,] Kurtze Fragen aus der Kirchen-Historie des Neuen Testaments nach der Methode Herrn Hübners (1733)",
         author="Johann Georg Heinsius (catalog attribution)", work="Kurtze Fragen aus der Kirchen-Historia des Neuen Testaments", year_label="1733", year_sort="1733", place_publisher="(imprint not read)",
         language="German", tradition="Germany", genre="School", census_frame="strand_e_thread", enumerates="yes", numbering_shorthand="E2 2, E3 3, H6 4, C 5?, D 6, L1 7?, L2 8 (Moréri slots)", highest_ordinal="8",
         scheme_family="moreri_eight", signature_match="partial", how_verified="archive.org djvu text (browser), 11278226bsb", url="https://archive.org/details/11278226bsb",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="A church-history catechism in Hübner's question form. XII. Seculum: 'Was vor Creutz-Züge sind in diesem Seculo vorgenommen worden? Drey, nemlich der andere, dritte, vierte. Der andere Creutz-Zug 1144 ... Der dritte Creutz-Zug 1188 durch Fridericum Barbarossam ... Der vierte Creutz-Zug [1195] ward von dem Kayser Henrico VI zugeschicket'. XIII. Seculum: 'Man mercket noch die vier ...: 1. Den fünften, 2. Den sechsten, 3. Den siebenden, 4. Den achten', with questions 'Wie ist der fünfte Creutz-Zug vorgenommen worden?' to 'Wie ist der achte Creutz-Zug vorgenommen worden? ... von Ludewig Anno 1269'. The sixth begins with Andrew of Hungary (1217). Moréri's eight in a Lutheran school book with *Creutz-Zug* as the count noun: the German ordinal with *Kreuzzug* is older than the Strand E sweep found (its query spellings did not include the hyphen). The middle slots are OCR-damaged and not all coded."),
    dict(work_id=DE, label="Anselm Desing, Auxilia historica, oder Behülff zu denen historischen ... Wissenschafften (1747)",
         author="Anselm Desing", work="Auxilia historica, oder historischer Unterricht", edition="edition with the universal history to 1746", year_label="1747 (first edition 1731 not read)", year_sort="1747",
         place_publisher="(Stadtamhof?): Gastl (OCR)", pages="Num. 182-183 ('Die Creutz-Züge')", language="German", tradition="Germany", genre="Reference", census_frame="strand_e_thread", enumerates="yes",
         numbering_shorthand="E2 2, E3 3, F 4, L1 5 (Hübner's five)", highest_ordinal="5", scheme_family="other", signature_match="no", differing_slots="F,L1",
         how_verified="archive.org djvu text (browser), 11282144bsb and 11343437bsb (two copies)", url="https://archive.org/details/11282144bsb",
         verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="A Benedictine's handbook of the historical sciences, Num. 182 'Die Creutz-Züge', numbered paragraphs: '5. Der andere Creutz-Zug geschahe an. 1147'; '6. Der dritte Creutz-Zug ... Kayser Fridericus Barbarossa ware das Haupt ... Hernach zogen hin Philippus II ... und Richardus I'; '7. [Der] vierte Creutz-Zug geschahe an. 1229 vom Kayser Friderico II'; '[Der] fünffte Creutz-Zug geschahe an. [1248, unter dem] heiligen König [Ludwig] IX'; Tunis is 'den [andern] Zug' of Louis, person-relative. Hübner's five (Kurtze Fragen, 1702: F 4, L1 5) in a Catholic Bavarian handbook, and the slots of the universal table in Stein's atlas (1842). Thread C's line runs Hübner 1702 → Desing 1747 → Stein 1842; the borrowing is not shown."),
    dict(work_id=MQ, label="Philippe Macquer, Abrégé chronologique de l'histoire ecclésiastique, t. II (Paris 1751)", author="Philippe Macquer (anonymous)",
         work="Abrégé chronologique de l'histoire ecclésiastique", year_label="1751", year_sort="1751", place_publisher="Paris: Jean-Thomas Hérissant", volume="2", pages="t. II, 1202",
         language="French", tradition="France", genre="Chronology", census_frame="strand_e_thread", enumerates="partial", numbering_shorthand="E1 1, C 4",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), abregchronologi00macqgoog (t. II) and abregchronologi01macqgoog (t. I, no ordinals in the text layer)",
         url="https://archive.org/details/abregchronologi00macqgoog", verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="The ecclesiastical companion to Hénault's *Abrégé*, in the same year-by-year form. Under 1202: 'Quatrième Croisade. La flotte des Croisés François & Vénitiens [part] de Venise le 8 Octobre'. The 1202-04 expedition fourth, five years after Hénault's second edition. The German translation (1774) keeps 'Der vierte Kreutzzug in das gelobte Land' (1202), indexes a 'sechsten Kreutzzug', and calls Tunis 'Der letzte Kreutzzug'."),
    dict(work_id=MQ74, label="Macquer, Chronologische Einleitung in die Kirchengeschichte, aus dem Französischen, t. III (1774)", author="Philippe Macquer",
         work="Chronologische Einleitung in die Kirchengeschichte, aus dem Französischen", edition="German translation", year_label="1774", year_sort="1774", place_publisher="(imprint not read)", volume="3",
         language="German", tradition="Germany", genre="Chronology", census_frame="strand_e_thread", enumerates="partial", numbering_shorthand="C 4; a sixth in the index; Tunis 'der letzte'",
         scheme_family="", signature_match="no", how_verified="archive.org djvu text (browser), 10715965bsb", url="https://archive.org/details/10715965bsb",
         verification_level="full_text", title_page_checked="no", research_pass=SRC,
         notes="Translation: evidence for the German text only. '1202. Der vierte Kreutzzug in das gelobte Land'; 'Die Klagen, welche die Griechen nach dem vierten Kreutzzug wider die Lateiner führten' (from Fleury's discourse); 'Der letzte Kreutzzug war jener, wo der heil. Ludwig starb'; index '[Zehnten] ... zum sechsten Kreutzzug in das heilige Land 320' (referent not read). The translator also inserts Bavarian bishops who took the cross. *Kreutzzug* with an ordinal, from the French."),
    dict(work_id=GTF, label="[Nicolas Gueudeville,] Le grand théâtre historique, ou nouvelle histoire universelle, t. III (Leiden 1703)", author="Nicolas Gueudeville (translator; German original not identified)",
         work="Le grand théâtre historique, ou nouvelle histoire universelle, tant sacrée que profane", edition="French translation from the German", year_label="1703", year_sort="1703",
         place_publisher="Leiden: Pieter van der Aa", volume="3 (bound in v. 1-3)", pages="Partie III, Période IV, 'Histoire des Turcs, et des Croisades', pp. 313-338", language="French", tradition="Netherlands",
         genre="Universal history (translation)", census_frame="strand_e_thread", enumerates="yes", numbering_shorthand="E2 2, E3 3 (Barbarossa), E3 4 (kings), H6 5, C 6, D 7; Tunis 'la dernière'",
         highest_ordinal="7", scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser), gri_33125008523843",
         url="https://archive.org/details/gri_33125008523843", verification_level="full_text", title_page_checked="yes_ocr", research_pass=SRC,
         notes="The French intermediary of the *Gran teatro storico* (1722). Text and margins: 'Eugene troisieme fit prêcher une Croisade, (ce fut la seconde,)'; margin 'Troisiéme Croisade' at Gregory VIII and Barbarossa; 'Voila quel fut le succés de cette quatriéme Croisade' at the end of Richard's part; margin 'Cinquiéme Croisade' at Celestine III and Henry VI; margin 'Sixiéme Croisade' at 1199; margin 'Le Concile de Latran résout la septiéme Croisade'; 'Ce fut-là la derniere Croisade dont l'histoire fasse mention' (Tunis). The Italian's 'Crociata Capitale' is the Italian translator's word: the French margins say only 'Croisade'. Where the Italian text has 'questa terza Crociata Capitale' for Richard's part, the French has 'cette quatriéme Croisade', so the Italian translator changed the text and kept the margin. The German original is still to be identified (thread C)."),
]
ATTRS += [
    dict(work_id=BU, frame_id="", register="reference", audience="general", confession="protestant", division_match="n/a", narrates_post3="8", prior_known="no"),
    dict(work_id=HE, frame_id="", register="school", audience="children;college", confession="protestant", division_match="n/a", narrates_post3="8", prior_known="no"),
    dict(work_id=DE, frame_id="", register="reference", audience="college", confession="catholic", division_match="n/a", narrates_post3="2", prior_known="no"),
    dict(work_id=MQ, frame_id="", register="chronology_table", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id=MQ74, frame_id="", register="chronology_table", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id=GTF, frame_id="", register="high_narrative", audience="court;general", confession="unknown", division_match="none", narrates_post3="7", prior_known="no",
         notes="Dedicated to the crown prince of Prussia; Leiden imprint"),
]
CL += [
    (BU, "main", "E1", "ordinal", "1", "mit welchem siege diese erste creutzfahrt sich endigte", "s.v. CREUTZFAHRT", {}, N("s.v."), "creutzfahrt", "ordinal"),
    (BU, "main", "E2", "ordinal", "2", "Die andere Creutzfahrt geschahe an. 1144 ... Käyser Conradus III und Ludovicus VII", "s.v. CREUTZFAHRT", {}, N("s.v."), "Creutzfahrt", "date"),
    (BU, "main", "D", "ordinal", "6", "Die sechste Creutzfahrt wurde an. 1215 von dem Pabst Innocentio III auf dem lateranischen [Concilio]", "s.v. CREUTZFAHRT, p. 767", {}, N("p. 767"), "Creutzfahrt", "date"),
    (BU, "main", "L2", "ordinal", "8", "Eben dieser Printz war auch das haupt der achten Creutzfahrt an. 1270", "s.v. CREUTZFAHRT", {"label": "last"}, N("s.v."), "Creutzfahrt", "ordinal+name"),
    (HE, "main", "E2", "ordinal", "2", "Der andere Creutz-Zug 1144, durch den Kayser Conradum III und den König in Franckreich Ludovicum VII", "XII. Seculum", {}, N("XII. Seculum"), "Creutz-Zug", "date"),
    (HE, "main", "E3", "ordinal", "3", "Der dritte Creutz-Zug 1188 durch Fridericum Barbarossam", "XII. Seculum", {}, N("XII. Seculum"), "Creutz-Zug", "ordinal+name"),
    (HE, "main", "H6", "ordinal", "4", "Der vierte Creutz-Zug [1195] ward von dem Kayser Henrico VI zugeschicket, doch gieng er selbst nicht mit", "XII. Seculum, p. 458", {}, N("p. 458"), "Creutz-Zug", "ordinal+name"),
    (HE, "main", "D", "ordinal", "6", "Wie ist der sechste Creutz-Zug vorgenommen worden? ... von dem Ungarischen Könige Andrea", "XIII. Seculum, q. XXII", {}, N("q. XXII"), "Creutz-Zug", "ordinal+name"),
    (HE, "main", "L2", "ordinal", "8", "Wie ist der achte Creutz-Zug vorgenommen worden? Er wurde eben wieder von ... Ludewig Anno 1269 angeführet", "XIII. Seculum", {"label": "last"}, N("XIII. Seculum"), "Creutz-Zug", "ordinal+name"),
    (HE, "main", "", "total", "8", "Man mercket noch die vier ...: 1. Den fünften, 2. Den sechsten, 3. Den siebenden, 4. Den achten", "XIII. Seculum", {"notes": "three in the twelfth century after the first, four in the thirteenth: an implied eight"}, N("XIII. Seculum"), "Creutz-Züge", ""),
    (DE, "main", "E2", "ordinal", "2", "5. Der andere Creutz-Zug geschahe an. 1147", "Num. 182", {}, N("Num. 182"), "Creutz-Zug", "date"),
    (DE, "main", "E3", "ordinal", "3", "6. Der dritte Creutz-Zug geschahe an. [1190]. Kayser Fridericus Barbarossa ware das Haupt", "Num. 182", {}, N("Num. 182"), "Creutz-Zug", "ordinal+name"),
    (DE, "main", "F", "ordinal", "4", "7. [Der] vierte Creutz-Zug geschahe an. 1229 vom Kayser Friderico II", "Num. 182", {}, N("Num. 182"), "Creutz-Zug", "ordinal+name"),
    (DE, "main", "L1", "ordinal", "5", "[Der] fünffte Creutz-Zug geschahe an. [1248 unter dem] heiligen König [Ludwig] IX", "Num. 182", {"notes": "OCR damaged"}, N("Num. 182"), "Creutz-Zug", "ordinal+name"),
    (MQ, "main", "C", "ordinal", "4", "Quatrième Croisade. La flotte des Croisés François & Vénitiens [part] de Venise le 8 Octobre", "t. II, 1202", {}, N("t. II, 1202"), "Croisade", "ordinal"),
    (MQ, "main", "E1", "ordinal", "1", "que le pape Urbain II exécuta la première croisade", "t. II", {}, N("t. II"), "croisade", "ordinal"),
    (MQ74, "main", "C", "ordinal", "4", "1202. Der vierte Kreutzzug in das gelobte Land", "t. III, 1202", {}, N("t. III, 1202"), "Kreutzzug", "ordinal"),
    (MQ74, "main", "L2", "unnumbered", "", "Der letzte Kreutzzug war jener, wo der heil. Ludwig starb", "t. III", {"label": "last"}, N("t. III"), "Kreutzzug", "leader_name"),
    (GTF, "main", "E2", "ordinal", "2", "Eugene troisieme fit prêcher une Croisade, (ce fut la seconde,)", "p. 313", {}, N("p. 313"), "Croisade", "pope"),
    (GTF, "main", "E3", "ordinal", "3", "Troisiéme Croisade", "margin at Gregory VIII and Barbarossa", {}, [("margin", "c. p. 315", "no", "")], "Croisade", "ordinal"),
    (GTF, "main", "", "ordinal", "4", "Voila quel fut le succés de cette quatriéme Croisade", "c. p. 316, end of Richard's part", {"referent_text": "Richard I and Philip II's expedition, 1190-92"}, N("c. p. 316"), "Croisade", "description"),
    (GTF, "main", "H6", "ordinal", "5", "Cinquiéme Croisade", "margin at Celestine III and Henry VI", {}, [("margin", "c. p. 317", "no", "")], "Croisade", "ordinal"),
    (GTF, "main", "C", "ordinal", "6", "Sixiéme Croisade", "margin at 1199", {}, [("margin", "c. p. 317", "no", "")], "Croisade", "ordinal"),
    (GTF, "main", "D", "ordinal", "7", "Le Concile de Latran résout la septiéme Croisade", "margin at Lateran IV", {}, [("margin", "c. p. 331", "no", "")], "Croisade", "ordinal"),
    (GTF, "main", "L2", "unnumbered", "", "Ce fut-là la derniere Croisade dont l'histoire fasse mention", "c. p. 338", {"label": "last"}, N("c. p. 338"), "Croisade", "description"),
]
CITES += [
    dict(citing_work_id="se-1722-gran-teatro-storico", cited_work_id=GTF, cited_agent_id="", relation="follows", relation_note="translates (no translation relation in the vocabulary): Italian translation of the French, which is itself translated from a German original",
         evidence="title page: 'Scritta prima in lingua Tedesca, tradotta poi nella Franzese, ed ora nell'Italiana favella'; the margins match", confidence="documented"),
]

# Gibbon's reading list (e_canon tier 1), first pass
LB, GD = "se-1776-lebeau-bas-empire", "se-1788-gibbon-dublin-index"
NEG = dict(scheme_family="", signature_match="no", verification_level="full_text", research_pass=SRC, census_frame="e_canon")
WORKS += [
    dict(work_id=LB, label="Charles Le Beau, Histoire du Bas-Empire, t. XIX-XXI (Paris 1776-81)", author="Charles Le Beau", work="Histoire du Bas-Empire, en commençant à Constantin le Grand",
         year_label="1776 (t. XIX-XX); 1781 (t. XXI)", year_sort="1776", place_publisher="Paris: Saillant & Nyon, veuve Desaint", volume="19-21", pages="t. XX p. 273; t. XX sommaire of Livre XCIII; t. XXI p. 310",
         language="French", tradition="France", genre="History", enumerates="partial", numbering_shorthand="E2 2, H6 4 ('que l'on compte ordinairement pour la quatrième'), C 5",
         how_verified="archive.org djvu text (browser), histoiredubasemp191lebe, histoiredubasemp201lebe, histoiredubasemp211lebe (Getty copies)", url="https://archive.org/details/histoiredubasemp201lebe",
         title_page_checked="yes_ocr", **{**NEG, "scheme_family": "", "signature_match": "partial"},
         notes="The Byzantine history from Constantine, in sommaires and text. t. XIX sommaire: 'Seconde Croisade', 'Fin de la seconde Croisade'. t. XX sommaire of Livre XCIII: 'Quatrième Croisade' (art. VI, under Alexios III) and 'Cinquième Croisade. Foulques Curé de Neuilly prêche la Croisade' (art. XXXVIII). Text, p. 273: 'Le Pape Célestin III avoit formé une nouvelle Croisade, que l'on compte ordinairement pour la quatrième', with Maimbourg and William of Tyre's continuator in the margin. t. XXI (1781): Gautier de Brienne 'dont nous avons parlé au commencement de la cinquième croisade' (1202). Moréri's slots, stated as custom ('ordinairement'), in a high-register history; the numbers sit in the sommaires as well as the text. Reason r45."),
    dict(work_id=GD, label="Edward Gibbon, Decline and Fall, vol. XII, general index (Dublin: Luke White, 1788)", author="Edward Gibbon", work="The History of the Decline and Fall of the Roman Empire",
         edition="Dublin octavo edition, 12 vols", year_label="1788", year_sort="1788", place_publisher="Dublin: Luke White", volume="12", pages="General Index, s.v. Crusades",
         language="English", tradition="Ireland", genre="History", enumerates="yes", numbering_shorthand="E2 2, E3 3, C+D 'Fourth and fifth', 6, 7 (index)", highest_ordinal="7",
         how_verified="archive.org djvu text (browser), ECCO copy bim_eighteenth-century_the-history-of-the-decli_gibbon-edward_1788_6", url="https://archive.org/details/bim_eighteenth-century_the-history-of-the-decli_gibbon-edward_1788_6",
         title_page_checked="yes_ocr", **{**NEG, "scheme_family": "gibbon_seven"},
         notes="The index of the Dublin octavo, s.v. Crusades: 'The second crusade, 98 ... The third crusade, 127. Siege of Acre, 129. Fourth and fifth crusades, 138. Sixth crusade, 144. Seventh crusade, 148. Recapitulation of the fourth crusade, 180'; and s.v. Baldwin 'engages in the fourth crusade', s.v. Boniface 'is chosen general of the fourth crusade', s.v. Bernard 'promoting the second crusade'. The index locus for Gibbon's seven (chapter LIX in vol. XI). Whether the London quarto's index (1788) has the same entries was not checked."),
    dict(work_id="se-1726-vertot-hospitaliers", label="René-Aubert de Vertot, Histoire des chevaliers hospitaliers de S. Jean de Jérusalem, t. I-II (Paris 1726)", author="René-Aubert de Vertot",
         work="Histoire des chevaliers hospitaliers de S. Jean de Jérusalem", year_label="1726", year_sort="1726", place_publisher="Paris (imprint not read)", volume="1-2", language="French", tradition="France", genre="History",
         enumerates="partial", numbering_shorthand="E1 1, E2 2; later crusades unnumbered ('trois Croisades particulières', 'les dernières Croisades')",
         how_verified="archive.org djvu text (browser), histoiredescheva01vert, histoiredescheva02vert", url="https://archive.org/details/histoiredescheva01vert", title_page_checked="no", **NEG,
         notes="No crusade numbered past the second: 'la premiere Croisade étoit sortie de France, & il venoit en solliciter une seconde'; 'trois Croisades particulières, qui précedoient les grandes armées'; 'les dernières Croisades'. The English translation (1728, 1757) is in the frame, unread."),
    dict(work_id="se-1756-deguignes-huns", label="Joseph de Guignes, Histoire générale des Huns, t. II-IV (Paris 1756-58)", author="Joseph de Guignes",
         work="Histoire générale des Huns, des Turcs, des Mogols et des autres Tartares occidentaux", year_label="1756", year_sort="1756", place_publisher="Paris: Desaint & Saillant", volume="2-4",
         language="French", tradition="France", genre="History", enumerates="no", numbering_shorthand="no ordinal past 'la premiere Croisade'",
         how_verified="archive.org djvu text (browser), histoiregnralede02guig, 03guig, 04guig", url="https://archive.org/details/histoiregnralede02guig", title_page_checked="no", **NEG,
         notes="Tells the crusades from the Turkish side; names them by leader and date. Only 'la premiere Croisade'."),
    dict(work_id="se-1762-hume-england", label="David Hume, The History of England, vols. I-II (London 1762)", author="David Hume", work="The History of England, from the Invasion of Julius Caesar to the Accession of Henry VII",
         year_label="1762 (the medieval volumes first appeared 1761)", year_sort="1762", place_publisher="London: A. Millar", volume="1-2", language="English", tradition="Britain", genre="History",
         enumerates="partial", numbering_shorthand="E1 1, E2 2; no number for Richard's crusade or later",
         how_verified="archive.org djvu text (browser), ECCO 1762 vols. 1-2", url="https://archive.org/details/bim_eighteenth-century_the-history-of-england-_hume-david_1762_1", title_page_checked="no", **NEG,
         notes="'the immense inundation of Christians in the first croisade'; 'A second croisade, under the Emperor Conrade, and Lewis VII. King of France'. Richard's crusade and Edward's are told without numbers."),
    dict(work_id="se-1769-robertson-view", label="William Robertson, A View of the Progress of Society in Europe, in Charles V, vol. I (London 1769)", author="William Robertson",
         work="The History of the Reign of the Emperor Charles V, vol. I: A View of the Progress of Society in Europe", year_label="1769", year_sort="1769", place_publisher="London: W. Strahan, T. Cadell", volume="1",
         language="English", tradition="Britain", genre="History", enumerates="no", numbering_shorthand="'the first Crusade', 'the last Crusade'",
         how_verified="archive.org djvu text (browser), ECCO 1769 vol. 1", url="https://archive.org/details/bim_eighteenth-century_the-history-of-the-reign_robertson-william_1769_1", title_page_checked="no", **NEG,
         notes="The crusades treated as one movement: 'none of whom had engaged in the first Crusade'; 'before the conclusion of the last Crusade'. No series."),
    dict(work_id="se-1780-mailly-esprit", label="Jean-Baptiste Mailly, L'esprit des croisades, t. I-III (Paris 1780)", author="Jean-Baptiste Mailly", work="L'esprit des croisades, ou histoire politique et militaire des guerres entreprises par les chrétiens contre les mahométans",
         year_label="1780", year_sort="1780", place_publisher="Paris (imprint not read)", volume="1-3", language="French", tradition="France", genre="History", enumerates="no", numbering_shorthand="only 'la premiere Croisade' (t. I-III); t. IV not reached",
         how_verified="archive.org djvu text (browser), bub_gb_Eb0WAAAAQAAJ, lespritdescrois01mailgoog, lespritdescrois00mailgoog", url="https://archive.org/details/lespritdescrois00mailgoog", title_page_checked="no", **NEG,
         notes="Four volumes of which three are on archive.org; they reach the First Crusade and its background and number nothing beyond it. The German translation (1782) is listed in the sweep as 'Geschichte der Kreuzzüge'."),
]
ATTRS += [
    dict(work_id=LB, frame_id="EC24", register="high_narrative", audience="scholars;general", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id=GD, frame_id="EC27", register="high_narrative", audience="general", confession="protestant", division_match="n/a", prior_known="yes", notes="Gibbon's seven already in the record from the text"),
    dict(work_id="se-1726-vertot-hospitaliers", frame_id="EC09", register="high_narrative", audience="general", confession="catholic", division_match="n/a", narrates_post3="8", prior_known="no"),
    dict(work_id="se-1756-deguignes-huns", frame_id="EC13", register="erudite", audience="scholars", confession="catholic", division_match="n/a", prior_known="no"),
    dict(work_id="se-1762-hume-england", frame_id="EC15", register="philosophical", audience="general", confession="none_stated", division_match="n/a", narrates_post3="2", prior_known="no"),
    dict(work_id="se-1769-robertson-view", frame_id="EC16", register="philosophical", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id="se-1780-mailly-esprit", frame_id="EC17", register="high_narrative", audience="general", confession="catholic", division_match="n/a", narrates_post3="0", prior_known="no"),
]
GI_ = lambda: [("index", "vol. XII, General Index s.v. Crusades", "no", "")]
CL += [
    (LB, "main", "E2", "ordinal", "2", "Seconde Croisade ... Fin de la seconde Croisade", "t. XIX sommaire, Livre XC", {}, [("summary", "t. XIX sommaire", "no", "")], "Croisade", "ordinal"),
    (LB, "main", "H6", "ordinal", "4", "Le Pape Célestin III avoit formé une nouvelle Croisade, que l'on compte ordinairement pour la quatrième", "t. XX p. 273; sommaire 'Quatrième Croisade', art. VI",
     {}, [("narrative", "t. XX p. 273", "no", ""), ("summary", "t. XX sommaire, Livre XCIII", "no", "")], "Croisade", "pope"),
    (LB, "main", "C", "ordinal", "5", "Cinquième Croisade. Foulques Curé de Neuilly prêche la Croisade", "t. XX sommaire, Livre XCIII art. XXXVIII; t. XXI p. 310",
     {}, [("summary", "t. XX sommaire", "no", ""), ("narrative", "t. XXI p. 310: 'au commencement de la cinquième croisade'", "no", "")], "Croisade", "ordinal"),
    (GD, "main", "E2", "ordinal", "2", "The second crusade, 98", "General Index", {}, GI_(), "crusade", "ordinal"),
    (GD, "main", "E3", "ordinal", "3", "The third crusade, 127", "General Index", {}, GI_(), "crusade", "ordinal"),
    (GD, "main", "C", "ordinal", "4", "Fourth and fifth crusades, 138 ... Recapitulation of the fourth crusade, 180", "General Index", {"shared_with": "D", "notes": "one index entry for the fourth and fifth; the recapitulation entry fixes the fourth on 1202-04"}, GI_(), "crusade", "ordinal"),
    (GD, "main", "D", "ordinal", "5", "Fourth and fifth crusades, 138", "General Index", {"shared_with": "C"}, GI_(), "crusade", "ordinal"),
    (GD, "main", "L1", "ordinal", "6", "Sixth crusade, 144", "General Index", {}, GI_(), "crusade", "ordinal"),
    (GD, "main", "L2", "ordinal", "7", "Seventh crusade, 148", "General Index", {}, GI_(), "crusade", "ordinal"),
    ("se-1726-vertot-hospitaliers", "main", "E1", "ordinal", "1", "la premiere Croisade étoit sortie de France", "t. I", {}, N("t. I"), "Croisade", "ordinal"),
    ("se-1726-vertot-hospitaliers", "main", "E2", "ordinal", "2", "& il venoit en solliciter une seconde", "t. I", {}, N("t. I"), "", "ordinal"),
    ("se-1756-deguignes-huns", "main", "E1", "ordinal", "1", "par le reste de la premiere Croisade", "t. II", {}, N("t. II"), "Croisade", "ordinal"),
    ("se-1762-hume-england", "main", "E1", "ordinal", "1", "the immense inundation of Christians in the first croisade", "vol. I", {}, N("vol. I"), "croisade", "ordinal"),
    ("se-1762-hume-england", "main", "E2", "ordinal", "2", "A second croisade, under the Emperor Conrade, and Lewis VII. King of France", "vol. I", {}, N("vol. I"), "croisade", "ordinal+name"),
    ("se-1769-robertson-view", "main", "E1", "ordinal", "1", "none of whom had engaged in the first Crusade", "vol. I", {}, N("vol. I"), "Crusade", "ordinal"),
    ("se-1780-mailly-esprit", "main", "E1", "ordinal", "1", "fameux dans l'Histoire de la premiere Croisade", "t. I", {}, N("t. I"), "Croisade", "ordinal"),
]
REASONS = [
    dict(reason_id="r45", year="1776", work="Histoire du Bas-Empire, t. XX", author="Charles Le Beau", language="fr", entry_id=LB, kind="statement_of_custom", target="fourth", expeditions_affected="H6",
         phrase="une nouvelle Croisade, que l'on compte ordinairement pour la quatrième", verification="full_text", source="archive.org histoiredubasemp201lebe, t. XX p. 273", notes="Maimbourg in the margin; Moréri's fourth stated as custom in 1776"),
    dict(reason_id="r46", year="1706", work="The Roman History ... vol. IV", author="[Laurence Echard series]", language="en", entry_id="se-1706-echard-roman-history-4", kind="alternative_reckoning", target="third+fourth", expeditions_affected="E3",
         phrase="the Expedition of these Two Monarchs is reckon'd by some Writers to make the Fourth Croisade", verification="full_text", source="archive.org ECCO copy, vol. IV", notes="the earliest report of a disagreement between counts found"),
    dict(reason_id="r47", year="1722", work="Histoire de France, t. III", author="Gabriel Daniel", language="fr", entry_id="se-1722-daniel-histoire-france", kind="inclusion_note", target="count", expeditions_affected="E1;E2;E3;L1;L2",
         phrase="des cinq grandes Croisades, où la France eut toujours plus de part que les autres Nations", verification="full_text", source="archive.org 10894804bsb, t. III p. 373 (image)", notes="the scope of the count is stated: the crusades France led"),
    dict(reason_id="r48", year="1636", work="Historiae urbis et regni Hierosolymitani", author="Christoph Besold", language="la", entry_id="se-1636-besold-hierosolymitani", kind="attribution", target="count", expeditions_affected="",
         phrase="Strictius haec omnia contraxit Aubertus Miraeus ... qui decem Cruciatas expeditiones recenset", verification="full_text", source="archive.org bub_gb__FE225h4GS0C, p. 95 (image)", notes="the earliest attribution of a crusade count to its source"),
]

# Option B gap-fill (5 Dec, morning of 6th local): Hübner 1697/1698, Maclaine's Mosheim 1765, Schröckh 1797, Fleury HE t. XIII-XVI
HU7, HU8 = "se-1697-huebner-kurtze-fragen", "se-1698-huebner-kurtze-fragen"
MAC, SCH, FHE = "se-1765-maclaine-mosheim", "se-1797-schroeckh-kg-25", "se-1707-fleury-he-13-16"
MDZ = lambda b, n: f"https://api.digitale-sammlungen.de/iiif/image/v2/{b}_{n:05d}/full/,1600/0/default.jpg"
I_ = lambda loc, p, url: [(loc, p, "yes", url)]
TH = dict(signature_match="no", research_pass=SRC)
WORKS += [
    dict(work_id=HU7, label="Johann Hübner, Kurtze Fragen aus der Politischen Historia, Theil I (Leipzig: Göze, 1697), first edition", author="Johann Hübner",
         work="Kurtze Fragen aus der Politischen Historia, den Lehrenden und Lernenden zur Erleichterung aufgesetzet, Theil I", edition="first edition", year_label="1697", year_sort="1697",
         place_publisher="Leipzig: Göze", volume="1", pages="597-598 (Das V. Buch, III. Stück vom Käyserthum im Orient, Fragen XV-XVI)", language="German", tradition="Germany", genre="School",
         enumerates="yes", numbering_shorthand="E1 1 (dated 1099), E2 2, E3 3, F 4 ('welchen hernach ... Ludovicus IX. weiter fortsetzte'); 'ihrer viere'", highest_ordinal="4",
         how_verified="MDZ page images (IIIF), bsb10032494, canvases 659-660", url="https://www.digitale-sammlungen.de/en/view/bsb10032494?page=659",
         title_page_checked="no", verification_level="full_text", census_frame="strand_e_thread", scheme_family="", **TH,
         notes="The first edition, read in page images: 'wenn man die Haupt-Expeditiones rechnen will / so sind ihrer viere gewesen'; 'Der erste Zug geschahe Anno 1099' (sic) under Godfrey; 'Der andre Zug ... 1147' (Conrad III, Louis VII); 'Der dritte Zug ... 1189' (Barbarossa, Philip II, Richard I); 'Der vierdte Zug geschahe Anno 1230 zur Zeit Kaysers Friderici II. welchen hernach der König in Franckreich Ludovicus IX. weiter fortsetzte'. Louis IX's crusade is a continuation of the fourth, not a fifth. The Gleditsch edition of 1698 (se-1698-huebner-kurtze-fragen) splits it off and counts five."),
    dict(work_id=HU8, label="Johann Hübner, Kurtze Fragen aus der Politischen Historia, Theil I (Leipzig: Gleditsch, 1698)", author="Johann Hübner",
         work="Kurtze Fragen aus der Politischen Historia, biß auff den Friedens-Schluß zu Ryswyck continuiret, Theil I", edition="Gleditsch edition", year_label="1698", year_sort="1698",
         place_publisher="Leipzig: Gleditsch", volume="1", pages="600-601", language="German", tradition="Germany", genre="School",
         enumerates="yes", numbering_shorthand="E3 3, F 4, L1 5; 'ihrer Fünffe'", highest_ordinal="5",
         how_verified="MDZ page image (IIIF), bsb10032498, canvas 715; search API for canvas 714", url="https://www.digitale-sammlungen.de/en/view/bsb10032498?page=715",
         title_page_checked="no", verification_level="full_text", census_frame="strand_e_thread", scheme_family="", **TH,
         notes="One year after the first edition the count is five: 'so sind ihrer Fünffe gewesen' (canvas 714, search API text); p. 601 (image): 'Der vierdte Zug geschahe Anno 1230 zur Zeit Kaysers Friderici II. in welchem Jerusalem zwar wieder erobert / aber auch bald wieder verlohren ward. Der fünffte Zug geschahe Anno 1248 ... Die Haupt-Person war Ludovicus IX.' The 1702 copy already in the record (se-1702-huebner-kurtze-fragen) has the same text."),
    dict(work_id=MAC, label="Mosheim, An Ecclesiastical History, trans. Archibald Maclaine (London 1765), vols. I-II", author="Johann Lorenz von Mosheim; trans. Archibald Maclaine",
         work="An Ecclesiastical History, Antient and Modern ... translated from the original Latin ... with notes, and chronological tables", edition="first edition of Maclaine's translation, 2 vols 4to",
         year_label="1765", year_sort="1765", place_publisher="London (imprint not read)", volume="1-2", pages="vol. I text, cent. XI-XIII; vol. II p. 604 (Chronological Tables, Cent. XIII)",
         language="English", tradition="Britain", genre="Church history", enumerates="partial",
         numbering_shorthand="text: E2 2, E3 3 ('third expedition'), 'the last'; tables: C 4, D 5, L1 5 (two fifths)", highest_ordinal="5",
         how_verified="archive.org djvu text (browser) of ECCO copies, vols. 1-2; vol. II leaf 613 image viewed", url="https://archive.org/details/bim_eighteenth-century_an-ecclesiastical-histor_mosheim-johann-lorenz_1765_2",
         title_page_checked="yes_ocr", verification_level="full_text", census_frame="e_canon", scheme_family="", **TH,
         notes="Translation: evidence for this edition only, not for Mosheim's Latin. Text (vol. I): 'this second crusade', 'A third crusade undertaken' (margin), 'The third expedition was undertaken, A. D. 1189', then 'The last expedition of this kind'. The Chronological Tables at the end of vol. II, Cent. XIII, column 'Remarkable Events' (p. 604, image): 'A Fourth Crusade is undertaken by the French and Venetians'; 'A Fifth Crusade, which is carried on by the confederate arms of Italy and Germany. Damietta taken'; 'The Fifth Crusade undertaken by Lewis IX, who retakes Damietta'. Two fifths, and no number for Frederick II. Whether the tables are Maclaine's or Mosheim's was not checked; the title page advertises them as part of this edition. The earliest English witness in the record for C 4 and D 5 (Gibbon's slots) before Gibbon."),
    dict(work_id=SCH, label="J. M. Schröckh, Christliche Kirchengeschichte, Theil XXV (Leipzig 1797)", author="Johann Matthias Schröckh",
         work="Christliche Kirchengeschichte, Fünf und zwanzigster Theil", year_label="1797", year_sort="1797", place_publisher="Leipzig: Schwickert", volume="25",
         pages="running heads pp. 61-129", language="German", tradition="Germany", genre="Church history", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3 (running heads); Theile XXVI-XXIX unnumbered", highest_ordinal="3",
         how_verified="archive.org djvu text (browser), 10027536bsb (Theil 25); 10027537bsb-10027540bsb (Theile 26-29) scanned", url="https://archive.org/details/10027536bsb",
         title_page_checked="yes_ocr", verification_level="full_text", census_frame="e_canon", scheme_family="", **TH,
         notes="Running heads: 'Erster Kreuzzug im Jahr 1096', 'Zweyter Kreuzzug im Jahr 1147', 'Dritter Kreuzzug im Jahr 1189'. The index gives Louis IX 'ein zweyter Kreuzzug' (his second; person-relative, not coded). Theile XXVI-XXIX, which cover Innocent III to the later thirteenth century, have no crusade ordinals: 'einem neuen Kreuzzuge', 'des ersten Kreuzzugs' only. A Protestant academic church history that stops numbering at three, like the high-register histories."),
    dict(work_id=FHE, label="Claude Fleury, Histoire ecclésiastique, t. XIII-XVI (Paris 1707-1715)", author="Claude Fleury",
         work="Histoire ecclésiastique, t. XIII (1053-1099), XIV (1099-1153), XV (1153-1197), XVI (1198-1230)", year_label="1707-1715", year_sort="1707",
         place_publisher="Paris (imprint not read)", volume="13-16", language="French", tradition="France", genre="Church history", enumerates="no",
         numbering_shorthand="only 'la première croisade' and 'le premier voyage'",
         how_verified="archive.org djvu text (browser), bub_gb_bD0aM9iitukC, bub_gb_8XoRejssGDkC, bub_gb_GmLs57Rum2oC, bub_gb_9TSXecuIIMcC", url="https://archive.org/details/bub_gb_8XoRejssGDkC",
         title_page_checked="yes_ocr", verification_level="full_text", census_frame="e_canon", scheme_family="", **TH,
         notes="The narrative volumes of the first edition number nothing past the first: 'à la première croisade' (t. XIV), 'Pendant les premières croisades', 'auteur de la première croisade' (t. XV); the crusaders' journeys are 'voyages'. Fleury's fourth (1716) is in the discourse that prefaces t. XVIII-XX, not in the history (se-1716-fleury-discours-croisades)."),
]
ATTRS += [
    dict(work_id=HU7, frame_id="", register="school", audience="pupils", confession="protestant", division_match="n/a", prior_known="no", notes="thread C"),
    dict(work_id=HU8, frame_id="", register="school", audience="pupils", confession="protestant", division_match="n/a", prior_known="no", notes="thread C"),
    dict(work_id=MAC, frame_id="EC20", register="erudite", audience="general", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id=SCH, frame_id="EC22", register="erudite", audience="scholars", confession="protestant", division_match="n/a", prior_known="no"),
    dict(work_id=FHE, frame_id="EC03", register="erudite", audience="general", confession="catholic", division_match="n/a", prior_known="no"),
]
CL += [
    (HU7, "main", "E1", "ordinal", "1", "Der erste Zug geschahe Anno 1099 zur Zeit Kaysers Henrici IV. als Godofredus von Bouillon die Armee commandirte", "p. 597", {"notes": "dated 1099 in print"}, I_("narrative", "p. 597", MDZ("bsb10032494", 659)), "Zug", "ordinal"),
    (HU7, "main", "E2", "ordinal", "2", "Der andre Zug geschach Anno 1147. zur Zeit Kaysers Conradi III.", "p. 598", {}, I_("narrative", "p. 598", MDZ("bsb10032494", 660)), "Zug", "ordinal"),
    (HU7, "main", "E3", "ordinal", "3", "Der dritte Zug geschach Anno 1189. zur Zeit Kaysers Friderici Barbarossae", "p. 598", {}, I_("narrative", "p. 598", MDZ("bsb10032494", 660)), "Zug", "ordinal"),
    (HU7, "main", "F", "ordinal", "4", "Der vierdte Zug geschahe Anno 1230. zur Zeit Kaysers Friderici II. welchen hernach der König in Franckreich Ludovicus IX. weiter fortsetzte", "p. 598",
     {"shared_with": "L1", "notes": "Louis IX's crusade a continuation of the fourth"}, I_("narrative", "p. 598", MDZ("bsb10032494", 660)), "Zug", "ordinal"),
    (HU7, "main", "L1", "ordinal", "4", "welchen hernach der König in Franckreich Ludovicus IX. weiter fortsetzte", "p. 598", {"shared_with": "F"}, I_("narrative", "p. 598", MDZ("bsb10032494", 660)), "Zug", "ordinal"),
    (HU7, "main", "", "total", "4", "wenn man die Haupt-Expeditiones rechnen will / so sind ihrer viere gewesen", "p. 597", {}, I_("narrative", "p. 597", MDZ("bsb10032494", 659)), "Expeditiones", "ordinal"),
    (HU8, "main", "E3", "ordinal", "3", "Der dritte Zug geschach Anno 1189.", "p. 601", {}, I_("narrative", "p. 601", MDZ("bsb10032498", 715)), "Zug", "ordinal"),
    (HU8, "main", "F", "ordinal", "4", "Der vierdte Zug geschahe Anno 1230. zur Zeit Kaysers Friderici II.", "p. 601", {}, I_("narrative", "p. 601", MDZ("bsb10032498", 715)), "Zug", "ordinal"),
    (HU8, "main", "L1", "ordinal", "5", "Der fünffte Zug geschahe Anno 1248 ... Die Haupt-Person war Ludovicus IX.", "p. 601", {}, I_("narrative", "p. 601", MDZ("bsb10032498", 715)), "Zug", "ordinal"),
    (HU8, "main", "", "total", "5", "wenn man die Haupt-Expeditiones rechnen will / so sind ihrer Fünffe gewesen", "p. 600 (canvas 714, search API text)", {}, N("p. 600"), "Expeditiones", "ordinal"),
    (MAC, "main", "E2", "ordinal", "2", "Such was the unhappy issue of this second crusade", "vol. I, cent. XII", {}, N("vol. I"), "crusade", "ordinal"),
    (MAC, "main", "E3", "ordinal", "3", "The third expedition was undertaken, A. D. 1189", "vol. I, cent. XII; margin 'A third crusade undertaken'", {}, [("narrative", "vol. I", "no", ""), ("margin", "vol. I", "no", "")], "expedition", "ordinal"),
    (MAC, "main", "C", "ordinal", "4", "A Fourth Crusade is undertaken by the French and Venetians", "vol. II p. 604, Chronological Tables, Cent. XIII", {}, I_("table", "vol. II p. 604 (leaf 613)", "https://iiif.archive.org/iiif/bim_eighteenth-century_an-ecclesiastical-histor_mosheim-johann-lorenz_1765_2$613/full/max/0/default.jpg"), "Crusade", "ordinal"),
    (MAC, "main", "D", "ordinal", "5", "A Fifth Crusade, which is carried on by the confederate arms of Italy and Germany. Damietta taken", "vol. II p. 604", {}, I_("table", "vol. II p. 604 (leaf 613)", "https://iiif.archive.org/iiif/bim_eighteenth-century_an-ecclesiastical-histor_mosheim-johann-lorenz_1765_2$613/full/max/0/default.jpg"), "Crusade", "ordinal"),
    (MAC, "main", "L1", "ordinal", "5", "The Fifth Crusade undertaken by Lewis IX, who retakes Damietta", "vol. II p. 604", {"notes": "a second 'fifth' in the same column; Frederick II unnumbered"}, I_("table", "vol. II p. 604 (leaf 613)", "https://iiif.archive.org/iiif/bim_eighteenth-century_an-ecclesiastical-histor_mosheim-johann-lorenz_1765_2$613/full/max/0/default.jpg"), "Crusade", "ordinal"),
    (SCH, "main", "E1", "ordinal", "1", "Erster Kreuzzug im Jahr 1096", "running heads pp. 61-67", {}, [("running_head", "pp. 61-67", "no", "")], "Kreuzzug", "ordinal+date"),
    (SCH, "main", "E2", "ordinal", "2", "Zweyter Kreuzzug im Jahr 1147", "running head p. 109", {}, [("running_head", "p. 109", "no", "")], "Kreuzzug", "ordinal+date"),
    (SCH, "main", "E3", "ordinal", "3", "Dritter Kreuzzug im Jahr 1189", "running heads pp. 127-129", {}, [("running_head", "pp. 127-129", "no", "")], "Kreuzzug", "ordinal+date"),
    (FHE, "main", "E1", "ordinal", "1", "pour éviter l'inconvénient de ceux qui suivirent témérairement Pierre l'ermite à la première croisade", "t. XIV", {}, N("t. XIV"), "croisade", "ordinal"),
    ("se-1709-buddeus-lexicon", "main", "H6", "ordinal", "4", "Die vierdte Creutzfahrt wurde an. 1195 angefangen vom Käyser Henrico VI nach Saladini tode", "s.v. CREUTZFAHRT, p. 767",
     {}, I_("narrative", "p. 767", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11022154_00793/pct:50,55,50,45/full/0/default.jpg"), "Creutzfahrt", "ordinal"),
    ("se-1709-buddeus-lexicon", "main", "C", "ordinal", "5", "Die fünffte Creutzfahrt ließ an. 1198 der Pabst Innocentius III [predigen] ... an. 1202 ihre erste verrichtung, da sie den Venetianern Zara eroberten", "s.v. CREUTZFAHRT, p. 767",
     {}, I_("narrative", "p. 767", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11022154_00793/pct:50,55,50,45/full/0/default.jpg"), "Creutzfahrt", "ordinal"),
]
# image checks and corrected locators for rows coded earlier in Session 2 (claim_id, locus, page, url)
LOCI_FIX = [
    ("c01461", "narrative", "t. II p. 2 (1202), leaf 14", "https://iiif.archive.org/iiif/abregchronologi00macqgoog$14/full/max/0/default.jpg"),
    ("c01426", "summary", "t. I sommaire p. xj, leaf 36", "https://iiif.archive.org/iiif/lmensdelhistoir00xavigoog$36/full/900,/0/default.jpg"),
    ("c01449", "narrative", "p. 767", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11022154_00793/pct:50,55,50,45/full/0/default.jpg"),
    ("c01457", "narrative", "p. 508, Num. 152", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11282144_00510/full/,1600/0/default.jpg"),
    ("c01458", "narrative", "p. 508, Num. 152", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11282144_00510/full/,1600/0/default.jpg"),
    ("c01459", "narrative", "p. 508, Num. 152", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11282144_00510/full/,1600/0/default.jpg"),
    ("c01460", "narrative", "p. 509, Num. 152", "https://api.digitale-sammlungen.de/iiif/image/v2/bsb11282144_00511/full/,1600/0/default.jpg"),
    ("c01438", "narrative", "p. 166, leaf 216", "https://iiif.archive.org/iiif/ned-kbn-all-00001422-001$216/full/1400,/0/default.jpg"),
    ("c01439", "narrative", "p. 166, leaf 216", "https://iiif.archive.org/iiif/ned-kbn-all-00001422-001$216/full/1400,/0/default.jpg"),
    ("c01440", "narrative", "p. 168, leaf 218", "https://iiif.archive.org/iiif/ned-kbn-all-00001422-001$218/full/1400,/0/default.jpg"),
    ("c01467", "margin", "t. III p. 321, margin 'Quatriéme Croisade' at Richard and Philip, leaf 882", "https://iiif.archive.org/iiif/gri_33125008523843$882/pct:0,58,40,14/full/0/default.jpg"),
]
CLAIM_FIX = {"c01438": dict(locator="p. 166"), "c01439": dict(locator="p. 166"), "c01440": dict(locator="p. 168"),
             "c01457": dict(locator="p. 508, Num. 152"), "c01458": dict(locator="p. 508, Num. 152", notes="dated 1160 in print"), "c01459": dict(locator="p. 508, Num. 152"), "c01460": dict(locator="p. 509, Num. 152")}

# Lenfant's three contents-only claims get their referents now
PATCH = {
    "c00024": dict(expedition_id="C", referent_text="", shared_with="D", phrase="Cette Croisade fut continuée sous Honoré III ... puis sous Grégoire IX ... C'est la Sixième", locator="Livre IV, § XVII, pp. 65-66",
                   notes="Innocent III's crusade from Zara and Constantinople through Lateran IV and its continuation under Honorius III and Gregory IX, one sixth"),
    "c00025": dict(expedition_id="L1", referent_text="", phrase="La Septième fut ordonnée par Innocent IV dans le Concile de Lyon tenu en 1245. Louis IX ... y alla", locator="Livre IV, § XVIII, p. 66"),
    "c00026": dict(expedition_id="L2", referent_text="", phrase="La huitième Croisade se fit par ordre de Clement IV en 1268 ... Louis IX fit encore le voyage ... Il y mourut en 1270", locator="Livre IV, § XIX, p. 66", label="last"),
}
LEN = "sr-1724-lenfant-concile-pise"
LENI = "https://iiif.archive.org/iiif/histoireduconci00lenfgoog${}/full/,1000/0/default.jpg"
def LP(p):
    leaf = 530 if p.endswith("66") else (529 if "65" in p else None)
    img = ("yes", LENI.format(leaf)) if leaf else ("no", "")
    return [("narrative", "t. II, " + p, *img), ("summary", "t. II, Livre IV sommaire", "no", ""), ("margin", "t. II, " + p, *img)]
CL += [
    (LEN, "main", "E1", "ordinal", "1", "Cette premiere expedition fut fort heureuse. Jerusalem fut prise par la valeur de Godefroi de Bouillon", "Livre IV, §§ XII-XIV, pp. 63-64", {}, LP("pp. 63-64"), "Croisade", "description"),
    (LEN, "main", "", "ordinal", "2", "La seconde, qui se fit en 1101 sous ce Pape, fut fatale aux Chrétiens", "Livre IV, § XV, p. 64", {"referent_text": "crusade of 1101"}, LP("p. 64"), "Croisade", "pope"),
    (LEN, "main", "E2", "ordinal", "3", "La troisième en 1145 sous Eugène III fut aussi fort malheureuse. L'Empereur [Conrad] & Louïs VII Roi de France", "Livre IV, § XVI, p. 64", {}, LP("p. 64"), "Croisade", "pope"),
    (LEN, "main", "E3", "ordinal", "4", "La quatrième fut entreprise sur la fin du XII. Siècle sous le Pape Lucius III contre Saladin", "Livre IV, § XVII, pp. 64-65", {}, LP("pp. 64-65"), "Croisade", "pope"),
    (LEN, "main", "H6", "ordinal", "5", "On rapporte à l'an 1195 une cinquième Croisade ordonnée par Celestin III. Les Chrétiens y reprirent Antioche", "Livre IV, § XVI[I], p. 65", {}, LP("p. 65"), "Croisade", "pope"),
    (LEN, "main", "C", "ordinal", "6", "", "", {}, LP("pp. 65-66"), "Croisade", "pope"),
    (LEN, "main", "L1", "ordinal", "7", "", "", {}, LP("p. 66"), "Croisade", "pope"),
    (LEN, "main", "L2", "ordinal", "8", "", "", {}, LP("p. 66"), "Croisade", "pope"),
    (LEN, "main", "D", "ordinal", "6", "Cette Croisade fut continuée sous Honoré III Successeur d'Innocent ... C'est la Sixième", "Livre IV, § XVII, pp. 65-66", {"shared_with": "C"}, LP("pp. 65-66"), "Croisade", "pope"),
]

CL += CL_B + CL_H
ATTRS += ATTRS_B

# ================================================================ apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
for w in works:
    u = WORK_UPDATES.get(w["work_id"])
    if u and "[2026-12-05, Strand E]" not in w["notes"]:
        u = dict(u)
        add = u.pop("notes_add")
        w.update(u)
        w["notes"] = (w["notes"] + " | " if w["notes"] else "") + add
write(DATA / "works.csv", wcols, works)
W = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c): c for c in claims}
for c in claims:
    if c["claim_id"] in PATCH and c["work_id"] == LEN and c["expedition_id"] == "":
        c.update(PATCH[c["claim_id"]], evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
existing = {key(c): c for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
ids = []
for wid, count, exp, ctype, ordinal, phrase, loc, extras, loci, unit, mode in CL:
    k = (wid, count, exp, ctype, ordinal, extras.get("referent_text", ""))
    vl = W[wid]["verification_level"]
    if k in existing:
        c = existing[k]
        if phrase:
            c.update(phrase=phrase, locator=loc, evidence_scope="claim", checked_on=TODAY, coder=CODER, verification_level=vl)
        for f, v in extras.items():
            if f == "notes" and c["notes"] and v not in c["notes"]:
                c["notes"] = c["notes"] + " | " + v
            elif f != "notes" or not c["notes"]:
                c[f] = v
    else:
        c = {col: "" for col in ccols}
        c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype, ordinal=ordinal,
                 phrase=phrase, locator=loc, evidence_scope="claim", verification_level=vl, checked_on=TODAY, coder=CODER)
        c.update(extras)
        claims.append(c)
        existing[k] = c
        nxt += 1
    ids.append((c["claim_id"], loci, unit, mode))
write(DATA / "claims.csv", ccols, claims)
hi = {}
for c in claims:
    if c["count"] == "main" and c["claim_type"] in ("ordinal", "total") and c["ordinal"].isdigit():
        hi[c["work_id"]] = max(hi.get(c["work_id"], 0), int(c["ordinal"]))
for w in works:
    if w["research_pass"] == SRC and not w["highest_ordinal"] and w["work_id"] in hi:
        w["highest_ordinal"] = str(hi[w["work_id"]])
write(DATA / "works.csv", wcols, works)

lcols, loci_rows = read(SE / "claim_loci.csv")
lk = {(r["claim_id"], r["locus"]) for r in loci_rows}
acols, attr_rows = read(SE / "claim_attrs.csv")
ak = {r["claim_id"] for r in attr_rows}
for cid, loci, unit, mode in ids:
    for locus, page, img, url in loci:
        if (cid, locus) not in lk:
            loci_rows.append(dict(claim_id=cid, locus=locus, page=page, image_checked=img, image_url=url))
            lk.add((cid, locus))
    if cid not in ak:
        attr_rows.append(dict(claim_id=cid, unit_term=unit, naming_mode=mode))
        ak.add(cid)
write(SE / "claim_loci.csv", lcols, loci_rows)
write(SE / "claim_attrs.csv", acols, attr_rows)

dcols, drows = read(SE / "divisions.csv")
dk = {(r["work_id"], r["seq"]) for r in drows}
for wid, seq, label, start, unit in DIV:
    if (wid, str(seq)) not in dk:
        drows.append(dict(work_id=wid, seq=str(seq), division_label=label, division_start=start, numbered_unit=unit))
write(SE / "divisions.csv", dcols, drows)

tcols, trows = read(SE / "work_attrs.csv")
tk = {r["work_id"] for r in trows}
for a in ATTRS:
    if a["work_id"] not in tk:
        trows.append({c: a.get(c, "") for c in tcols})
for r in trows:
    if r["work_id"] == "sa-1689-moreri" and not r["division_match"]:
        r.update(division_match="all", narrates_post3="8", frame_id="ER01")
for r in trows:  # Maimbourg's existing rows inherit the division result
    if r["work_id"] in ("1675-louis-maimbourg", "sr-1686-maimbourg-croisades-2") and not r["division_match"]:
        r["division_match"] = "some"
write(SE / "work_attrs.csv", tcols, trows)

gcols, agents = read(DATA / "agents.csv")
gh = {a["agent_id"] for a in agents}
for aid, name in AGENTS:
    if aid not in gh:
        agents.append({"agent_id": aid, "name": name, "kind": "person", "wikidata": "", "notes": "added in Strand E, 5 Dec 2026; no Wikidata match attempted"})
agents.sort(key=lambda a: a["agent_id"])
write(DATA / "agents.csv", gcols, agents)

wacols, was = read(DATA / "work_agents.csv")
wah = {(r["work_id"], r["agent_id"]) for r in was}
seq = {}
for wid, aid, role in WORK_AGENTS:
    seq[wid] = seq.get(wid, 0) + 1
    if (wid, aid) not in wah:
        was.append(dict(work_id=wid, agent_id=aid, role=role, attribution="stated", seq=str(seq[wid])))
write(DATA / "work_agents.csv", wacols, was)

print("works", len(works), "claims", len(claims), "loci", len(loci_rows), "attrs", len(attr_rows), "divisions", len(drows), "work_attrs", len(trows))


# citations (idempotent): rows keyed by citing and cited work
try:
    CITES
except NameError:
    CITES = []
if CITES:
    import csv as _csv
    _p = "data/citations.csv"
    _rows = list(_csv.DictReader(open(_p, encoding="utf-8")))
    _cols = list(_rows[0].keys())
    _have = {(r["citing_work_id"], r["cited_work_id"], r["cited_agent_id"]) for r in _rows}
    for c in CITES:
        if (c["citing_work_id"], c["cited_work_id"], c["cited_agent_id"]) not in _have:
            _rows.append({k: c.get(k, "") for k in _cols})
    with open(_p, "w", newline="", encoding="utf-8") as f:
        w = _csv.DictWriter(f, fieldnames=_cols, lineterminator="\n"); w.writeheader(); w.writerows(_rows)
    print("citations", len(_rows))


# reasons (idempotent by reason_id)
try:
    REASONS
except NameError:
    REASONS = []
if REASONS:
    import csv as _csv
    _p = "data/reasons/reasons.csv"
    _rows = list(_csv.DictReader(open(_p, encoding="utf-8")))
    _cols = list(_rows[0].keys())
    _have = {r["reason_id"] for r in _rows}
    for r in REASONS:
        if r["reason_id"] not in _have:
            _rows.append({k: r.get(k, "") for k in _cols})
    with open(_p, "w", newline="", encoding="utf-8") as f:
        w = _csv.DictWriter(f, fieldnames=_cols, lineterminator="\n"); w.writeheader(); w.writerows(_rows)
    print("reasons", len(_rows))


# image-check upserts for earlier rows (idempotent)
try:
    LOCI_FIX
except NameError:
    LOCI_FIX = []
if LOCI_FIX:
    lcols, loci_rows = read(SE / "claim_loci.csv")
    for cid, locus, page, url in LOCI_FIX:
        hit = [r for r in loci_rows if r["claim_id"] == cid and r["locus"] == locus]
        if hit:
            hit[0].update(page=page, image_checked="yes", image_url=url)
        else:
            loci_rows.append(dict(claim_id=cid, locus=locus, page=page, image_checked="yes", image_url=url))
    write(SE / "claim_loci.csv", lcols, loci_rows)
    ccols, claims = read(DATA / "claims.csv")
    for c in claims:
        if c["claim_id"] in CLAIM_FIX:
            f = dict(CLAIM_FIX[c["claim_id"]])
            n = f.pop("notes", None)
            c.update(f)
            if n and n not in c["notes"]:
                c["notes"] = (c["notes"] + " | " if c["notes"] else "") + n
    write(DATA / "claims.csv", ccols, claims)
    print("loci fixes", len(LOCI_FIX))
