"""Strand G (French diffusion of the modern eight, 1823-1914), session 1, 12 December 2026.
Findings: notes/findings/2026-12-12-strand-g-session-1.md. Protocol: notes/strand-g-protocol.md.

Reads: archive.org djvu text (built-in browser, console helpers; page images not viewed), Gallica search snippets (no texteBrut
ticks used this session). Current schema: claims point at referents (referent_id), bundles are not needed here.
Rerunnable: rows already present are skipped; notes carry the [2026-12-12 G] tag. Then run derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-12", "Claude", "[2026-12-12 G]"
IA = lambda i: f"https://archive.org/details/{i}"
G = lambda ark: f"https://gallica.bnf.fr/ark:/12148/{ark}"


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


IAV = "archive.org djvu text read in the browser (12 Dec 2026); imprint and date from archive.org metadata; page images not viewed"
GSN = "Gallica search-result snippets (built-in browser, 12 Dec 2026); texteBrut not opened"
TPN = "Imprint and date from archive.org metadata only"

# ---------------------------------------------------------------- new works
W = [
    dict(work_id="sg-1840-encyclopedie-catholique-t9", label="Encyclopédie catholique, t. 9 (Paris: Desbarres, 1840), art. croisades",
         author="Encyclopédie catholique (ed. Glaire, Walsh, Chantrel, Alletz et al.)", work="Encyclopédie catholique, répertoire universel et raisonné des sciences, des lettres, des arts et des métiers",
         year_label="1840 (archive.org date for t. 9)", year_sort="1840", place_publisher="Paris: P. Desbarres", volume="9", headword="Croisades", language="French", tradition="France", genre="Reference",
         census_frame="g_ref;g_catholic", enumerates="partial", numbering_shorthand="C 4, D 5, L2 8 'dernière' (sixth and seventh headings not read in OCR)", highest_ordinal="8", organized_by="pontificates (Desmichels's 'Chefs ... Sous le pontificat' formula)",
         scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("encyclopdiecath01allegoog"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="A Catholic reference work whose Croisades article carries Desmichels's list in his wording ('Chefs : ... Sous le pontificat de ...'), two years before Bouillet. Intervals are numbered too ('Septième intervalle, 1254-1272'), a Desmichels device. Volume date 1840 is archive.org's; the Encyclopédie ran 1839-48. [W:copies=sb-1834-desmichels-precis-4e] by wording, not tested line by line."),
    dict(work_id="sg-1847-desmichels-precis-meline", label="Des Michels, Précis de l'histoire du Moyen Age (Meline, Cans, 1847)", author="C.-O. Desmichels (archive.org: Ovide Crysanthe Des Michels)",
         work="Précis de l'histoire du Moyen Age", edition="Brussels reprint (Meline, Cans et Cie), 1847", year_label="1847", year_sort="1847", place_publisher="Meline, Cans et Compagnie", language="French", tradition="France",
         genre="School", census_frame="g_exam", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 'dernière'", highest_ordinal="8", organized_by="chefs and pontificates", scheme_family="modern_eight", signature_match="modern",
         how_verified=IAV, url=IA("bub_gb_gmwZmrfDNc4C"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="Belgian reprint of the Précis (compare the 1835 Brussels row). Same count as 1834 and 1835: the Desmichels eight is stable across editions and reprints. Dates in the OCR are garbled (Cinquième 1211-1321; Septième 1918-1254); coded from the ordinals."),
    dict(work_id="sg-1852-dantier-moyen-age", label="Dantier, Histoire du Moyen Age (Dezobry et Magdeleine, 1852)", author="Alphonse Dantier", work="Histoire du Moyen Age", year_label="1852", year_sort="1852",
         place_publisher="Paris: Dezobry et E. Magdeleine", language="French", tradition="France", genre="School", census_frame="g_school", enumerates="partial", numbering_shorthand="C 4, D 5, F 6, L2 8",
         highest_ordinal="8", organized_by="chefs and pontificates", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("bub_gb_8TdFniNMySgC"), verification_level="full_text", title_page_checked="no", title_page_note=TPN,
         research_pass="strand_g", notes="Dezobry's school history uses Desmichels's heading pattern ('Quatrième croisade (1202-1204). Chefs : ... ; sous le pontificat de ...'). The seventh heading was not found in OCR. Publisher is the same house as the Dezobry-Bachelet dictionary (sa-1863-dezobry). [W:formula=sb-1834-desmichels-precis-4e]"),
    dict(work_id="sg-1854-bouillet-t1", label="Bouillet, Dictionnaire universel d'histoire et de géographie, t. 1 (Hachette, 1854)", author="Marie-Nicolas Bouillet", work="Dictionnaire universel d'histoire et de géographie",
         year_label="1854", year_sort="1854", place_publisher="Paris: Hachette", volume="1", headword="Croisades (in the Jérusalem article text)", language="French", tradition="France", genre="Reference", census_frame="g_ref", enumerates="partial",
         numbering_shorthand="C 4, D 5, F 6, L2 8", highest_ordinal="8", organized_by="pontificates", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("dictionnaireuni01boui"), verification_level="full_text",
         title_page_checked="no", title_page_note=TPN, research_pass="strand_g", notes="Same passage as 1842/1847/1851: 'La quatrième croisade, de 1202 à 1204 ...' to 'Dans la huitième croisade, saint Louis'. L1 is not numbered in words in the text read."),
    dict(work_id="sg-1887-buisson-pedagogie", label="Buisson, Dictionnaire de pédagogie et d'instruction primaire, 1re partie... art. Croisades (Hachette, 1887)", author="Ferdinand Buisson (ed.)",
         work="Dictionnaire de pédagogie et d'instruction primaire", edition="2nd part, vol. 1", year_label="1887", year_sort="1887", place_publisher="Paris: Hachette", volume="pt. 2, vol. 1", headword="Croisades", language="French", tradition="France",
         genre="Reference", census_frame="g_ref;g_school", enumerates="partial", numbering_shorthand="C 4, D 5, F 6, L2 8 'dernière'", highest_ordinal="8", organized_by="numbered headings", scheme_family="modern_eight", signature_match="modern",
         how_verified=IAV + "; also seen as Gallica search snippet", url=IA("dictionnairedep00buisgoog"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="The state's teacher-training dictionary teaches the eight as headings: 'Quatrième croisade (1202-1204)' ... 'Huitième et dernière croisade (1270)'. The seventh heading was not found in OCR (Mansourah/Damietta passage is unnumbered in the text read)."),
    dict(work_id="sg-1890-raffy-repetitions", label="Raffy, Répétitions écrites d'histoire universelle (Thorin, 1890)", author="Casimir Raffy", work="Répétitions écrites d'histoire universelle depuis la création du monde jusqu'à nos jours",
         year_label="1890", year_sort="1890", place_publisher="Paris: E. Thorin", language="French", tradition="France", genre="School", census_frame="g_exam", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8",
         highest_ordinal="8", organized_by="numbered headings", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("rptitionsc00raff"), verification_level="full_text", title_page_checked="no", title_page_note=TPN,
         research_pass="strand_g", notes="A cram book ('répétitions écrites' = written revision for the examinations). Raffy was born 1820; the 1890 date is the archive.org copy's, earlier editions not checked."),
    dict(work_id="sg-1900-malet-histoire-de-france", label="Malet, Histoire de France et notions sommaires d'histoire générale (Hachette, 1900)", author="Albert Malet", work="Histoire de France et notions sommaires d'histoire générale",
         year_label="1900", year_sort="1900", place_publisher="Paris: Hachette", language="French", tradition="France", genre="School", census_frame="g_school", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8",
         highest_ordinal="8", organized_by="running text", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("histoiredefrance00male"), verification_level="full_text", title_page_checked="no", title_page_note=TPN,
         research_pass="strand_g", notes="Hachette school history of the Third Republic with the full eight in running text ('La septième (1248-1254) et la huitième croisade (1270) furent les croisades de saint Louis'). Contrast Duruy 1876 and Lavisse's cours élémentaire 1913, which number little or nothing."),
    dict(work_id="sg-1875-darras-eglise-t43-table", label="Darras, Histoire de l'Église, t. 43 (table générale) (Vivès, 1875)", author="J.-E. Darras (continued by Bareille, Fèvre)", work="Histoire générale de l'Église depuis la création jusqu'à nos jours",
         edition="t. 43, Table", year_label="1875 (table volume; the text volumes on the crusades are earlier and not read)", year_sort="1875", place_publisher="Paris: Vivès", volume="43 (Table)", language="French", tradition="France", genre="Church history",
         census_frame="g_catholic", enumerates="yes", numbering_shorthand="C 4, D 5, 'sixth' (preached 1234), L1 7, L2 8 (index headings)", highest_ordinal="8", organized_by="index headings", scheme_family="other", signature_match="no", how_verified=IAV, url=IA("p2histoiredelgli43darr"),
         verification_level="contents", title_page_checked="no", title_page_note=TPN, research_pass="strand_g", notes="Index entries of the Catholic church history point to the 28th-29th volumes (Quatrième croisade XXVIII; Cinquième 1213 XXVIII; Sixième 'publiée par Grégoire IX' 1234 XXIX; Septième 'entreprise par S. Louis' XXIX; Huitième 'entreprise par Saint Louis'). Whether the sixth is Frederick II (F) or the 1234 call (B) is not decided from the index: text volumes not read."),
    dict(work_id="sg-1864-hure-picard-sous-officier", label="Huré and Picard, Le livre du sous-officier (1864)", author="H. Huré; J. Picard", work="Le livre du sous-officier", year_label="1864", year_sort="1864", language="French", tradition="France", genre="Other",
         census_frame="strand_g_sweep", enumerates="partial", numbering_shorthand="C 4, D 5, F 6, L2 8 'dernière'", highest_ordinal="8", scheme_family="modern_eight", signature_match="modern", how_verified=GSN, url="https://gallica.bnf.fr/ (search 'huitième et dernière croisade' + Desmichels, result 3)",
         verification_level="snippet", title_page_checked="no", research_pass="strand_g", notes="A military reading manual; snippet-level only. The modern eight outside schools and reference works in 1864. Gallica ark not recorded."),
    dict(work_id="sg-1847-lebas-moyen-age-t2", label="Le Bas [with V. Duruy], Histoire du moyen âge, t. 2 (1847)", author="Philippe Le Bas [avec la collaboration de V. Duruy]", work="Histoire du moyen âge, depuis l'invasion de l'empire romain par les barbares jusqu'à la formation du système d'équilibre des États européens",
         year_label="1847", year_sort="1847", volume="2", language="French", tradition="France", genre="School", census_frame="g_school", enumerates="partial", numbering_shorthand="C 4, L1 7, L2 8 (contents headings)", highest_ordinal="8", scheme_family="modern_eight", signature_match="modern",
         how_verified=GSN, url="https://gallica.bnf.fr/ (search 'huitième et dernière croisade' + Desmichels, result 2)", verification_level="contents", title_page_checked="no", research_pass="strand_g",
         notes="Contents snippet: 'DERNIÈRES CROISADES. § I. QUATRIÈME CROISADE ... Septième croisade 37 ... Huitième croisade 41'. Publisher and Gallica ark not recorded; Duruy's collaboration is stated in the catalog title. Texts not opened."),
    dict(work_id="sg-1828-vaublanc-tables", label="Vaublanc, Tables synchroniques de l'histoire de France (Janet et Cotelle, 1828)", author="V.-M. Viénot, comte de Vaublanc", work="Tables synchroniques de l'histoire de France ... pour servir de suite à l'Histoire de France de m. Anquetil",
         year_label="1828", year_sort="1828", place_publisher="Paris: Janet et Cotelle", language="French", tradition="France", genre="Chronology", census_frame="g_scholar", enumerates="partial", numbering_shorthand="E3 3, H6 4, L1 7, L2 8 'dernière'",
         highest_ordinal="8", organized_by="chronological table", scheme_family="moreri_eight", signature_match="no", differing_slots="C", how_verified=IAV, url=IA("tablessynchroni00anqugoog"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="Moréri-type slots in a French table five years after Desmichels: the 'quatrième croisade' falls in the time of Henri de Champagne (1197), 'Septième croisade sous saint Louis' (1245), 'Huitième et dernière croisade sous saint Louis' (OCR date 'X365', read as 1265). Counter-pattern: the older eight survives in tables after 1823."),
    dict(work_id="sg-1817-anquetil-histoire-de-france", label="Anquetil, Histoire de France, Janet et Cotelle issue of 1817 (tables and indexes of t. 2 and t. 5/13)", author="Louis-Pierre Anquetil (continued and indexed by Gallais, Brière, Vaublanc)",
         work="Histoire de France depuis les Gaulois jusqu'à la mort de Louis XVI", edition="Paris: Janet et Cotelle, 1817 reissue; the first edition (1805) not read", year_label="1817 (first ed. 1805)", year_sort="1817",
         place_publisher="Paris: Janet et Cotelle", volume="2 (table chronologique); an index volume (5/13)", pages="t. 2 pp. 498-502 (table chronologique); index entries 'CROISADES'", headword="Croisades (index)", language="French", tradition="France", genre="History",
         census_frame="g_scholar", enumerates="partial", numbering_shorthand="E3 3, C 4, L1 6 (Louis IX's vow, index), L2 8 'dernière'; index also lists a 'cinquième', 'sixième', 'septième' without clear referents", highest_ordinal="8", organized_by="table chronologique and analytic index",
         scheme_family="other", signature_match="no", how_verified=IAV, url=IA("histoiredefranc02anqu") + " ; " + IA("histoiredefranc05anqugoog") + " ; " + IA("histoiredefrance00anqu"), verification_level="contents", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="FLAG (strand G, 12 Dec): ordinals in the tables and indexes only; the narrative text numbers nothing (Louis IX's first crusade is 'sa première croisade', person-relative). Table chronologique t. 2: '1187-89 Troisième croisade', '1204 Quatrième croisade, 116', '1269 Huitième et dernière croisade, 195'. Index: 'fait voeu de prendre la croix pour la sixième croisade, 163' (Louis IX) and a CROISADES entry running 'La troisième, 159 = La cinquième, 167 = Contre les Albigeois, 174 = Sixième croisade, 233 = La septième croisade, 234 = Huitième et dernière croisade, 281'. Indexes by several hands (Gallais, Brière) and internally inconsistent (a 'sixième croisade, 286' after 'huitième, 281'). Not a complete modern eight (D, F unnumbered or unidentified; Louis IX's first crusade is sixth), but the Tunis-eighth and the fourth for 1204 are in French print before Desmichels in a mass-market history. First edition and page images not checked; 1805 edition must be read before any claim about Desmichels's priority is printed. Not caught by Strand C's ordinal-word sweep because the ordinals are index and table headings."),
    dict(work_id="sg-1881-loriquet-gazeau-hist-eccl", label="Loriquet and Gazeau, Histoire ecclésiastique (Mame, Tours, 1881)", author="J.-N. Loriquet; rev. F. Gazeau", work="Histoire ecclésiastique A. M. D. G.", year_label="1881", year_sort="1881",
         place_publisher="Tours: A. Mame", language="French", tradition="France", genre="School", census_frame="g_school;g_catholic", enumerates="yes", numbering_shorthand="C 4 (passing), D 5, F 6, L1 7, L2 8 (headings)", highest_ordinal="8",
         organized_by="question and answer", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("histoireecclsi00lori"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="Jesuit-tradition Catholic school book. Loriquet's own 1815 edition (sb-1815-loriquet-hist-eccl-3e) has the Moréri eight (H6 fourth, C fifth); by the 1881 Mame revision it has the modern eight, with a merged heading 'Cinquième et sixième croisade. Frédéric II' and 'Septième et huitième croisade'. A same-series change of scheme, 1815 to 1881; the revision date between is not known."),
    dict(work_id="sg-1893-lavisse-rambaud-histoire-generale-t2", label="Lavisse and Rambaud (eds.), Histoire générale, t. 2 (Colin, 1893)", author="Ernest Lavisse; Alfred Rambaud (eds.)", work="Histoire générale du IVe siècle à nos jours", volume="2", year_label="1893", year_sort="1893",
         place_publisher="Paris: A. Colin", language="French", tradition="France", genre="History", census_frame="g_school;g_scholar", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8", highest_ordinal="8", organized_by="section headings", scheme_family="modern_eight", signature_match="modern",
         how_verified=IAV, url=IA("histoiregnraledu02lavi"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="The scholarly-pedagogical standard reference of the Third Republic has the modern eight in its crusades chapter, and adds that the seventh 'fut presque la reproduction de la cinquième'. Contrast Lavisse's Histoire de France t. 3 (1900), index only 'huitième croisade, 1270'."),
    dict(work_id="sg-1867-bouillet-t1", label="Bouillet, Dictionnaire universel d'histoire et de géographie, t. 1 (Hachette, 1867), art. Croisades", author="Marie-Nicolas Bouillet", work="Dictionnaire universel d'histoire et de géographie",
         year_label="1867", year_sort="1867", place_publisher="Paris: L. Hachette", volume="1", headword="CROISADES", language="French", tradition="France", genre="Reference", census_frame="g_ref", enumerates="partial",
         numbering_shorthand="total 8; C 4 ('La 4e croisade, de 1202 à 1204')", highest_ordinal="4", organized_by="pontificates", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("dictionnaireuniv01boui"), verification_level="full_text", title_page_checked="no", title_page_note=TPN,
         research_pass="strand_g", notes="The headword article itself, in abbreviated ordinals ('La 2e croisade', 'La 3e', 'La 4e'), with the stated total 'On compte généralement 8 croisades'. Only the first four read; the rest of the article not extracted. Same wording as the 1842 article beyond the abbreviation."),
    dict(work_id="sg-1850-lefranc-moyen-age", label="Lefranc, Histoire du moyen âge (Lecoffre, 1850)", author="Émile Lefranc", work="Histoire du moyen âge depuis la chute de l'empire d'Occident", year_label="1850", year_sort="1850",
         place_publisher="Paris: Jacques Lecoffre", language="French", tradition="France", genre="School", census_frame="g_school;g_catholic", enumerates="yes", numbering_shorthand="C 4 (passing), D 5, F 6, L1 7, L2 8 'dernière'", highest_ordinal="8",
         organized_by="numbered sections", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("bub_gb_2rB52UBtCuwC"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
         notes="Lecoffre is a Catholic publisher. The same Lefranc series had H6 fourth and C fifth in its 3rd edition (1837, contents-level row 'sb-1837-lefranc-moyen-age-3e'): a scheme change inside one Catholic-house series between 1837 and 1850, toward the modern eight. Edition numbers of the 1850 printing not checked."),
    dict(work_id="sg-1859-chevallier-moyen-age", label="Chevallier, Histoire du moyen âge (Imprimerie et librairie classiques, 1859)", author="Henri Chevallier", work="Histoire du moyen âge", year_label="1859", year_sort="1859", place_publisher="Paris: Imprimerie et librairie classiques",
         language="French", tradition="France", genre="School", census_frame="g_school", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8", highest_ordinal="8", organized_by="programme headings", scheme_family="modern_eight", signature_match="modern", how_verified=IAV, url=IA("histoiredumoyen00chevgoog"),
         verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g", notes="Programme-style summary headings: 'La quatrième croisade (1199-1205)', 'Les quatre dernières croisades. I. La cinquième croisade (1217-...)', 'Sixième croisade (1228-1229). Frédéric II et Malek-Kamel', 'Septième croisade (1248-1254)', 'Huitième croisade (1270)'. Publisher's house not identified further."),
    dict(work_id="sg-1895-gregoire-gaillard-moyen-age", label="Grégoire and Gaillard, Histoire du moyen âge (395-1270), classe de troisième (Delagrave, 1895)", author="André Grégoire; Henri Gaillard", work="Histoire du moyen âge (395-1270) pour la classe de troisième", year_label="1895", year_sort="1895",
         place_publisher="Paris: C. Delagrave", language="French", tradition="France", genre="School", census_frame="g_school", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 (L1+L2 'Septième et huitième croisades')", highest_ordinal="8", organized_by="numbered sections", scheme_family="modern_eight", signature_match="modern",
         how_verified=IAV, url=IA("histoiredumoyen00gailgoog"), verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g", notes="Class-of-third manual for the lycée programme of 1890s; sections numbered 'Sixième croisade (1228-1229)' and '12. Septième et huitième croisades (1248-1254 et 1270)'."),
]

# ---------------------------------------------------------------- claims: (work, count, referent, type, ordinal, phrase, locator, extra)
AR = "archive.org full text, "
CL = [
    ("sg-1840-encyclopedie-catholique-t9", "main", "C", "ordinal", "4", "Quatrième croisade, 1202-1204. — Chefs : Baudouin IX, comte de Flandre ; Henri Dandolo, doge de Venise", AR + "art. croisades, c. 87% of vol. 9 text", {}),
    ("sg-1840-encyclopedie-catholique-t9", "main", "D", "ordinal", "5", "Cinquième croisade, 1217-1221. — Chefs : Jean de Brienne, roi de Jérusalem, et André II, roi de Hongrie", AR + "same article", {}),
    ("sg-1840-encyclopedie-catholique-t9", "main", "L2", "ordinal", "8", "Huitième et dernière croisade, 1270. — Chefs : saint Louis, Charles d'Anjou, le prince Édouard d'Angleterre", AR + "same article", {"label": "last"}),
    ("sg-1847-desmichels-precis-meline", "main", "C", "ordinal", "4", "Quatrième croisade, 1202-1204. — Chefs : Baudouin IX, comte de Flandre ; Boniface II, marquis de Montferrat", AR + "c. 52% of text", {}),
    ("sg-1847-desmichels-precis-meline", "main", "D", "ordinal", "5", "Cinquième croisade ... — Chefs : Jean de Brienne, roi de Jérusalem, et André II, roi de Hongrie", AR + "c. 53% of text", {}),
    ("sg-1847-desmichels-precis-meline", "main", "F", "ordinal", "6", "Sixième croisade, 1228-1229. — Chef : Frédéric II. — Sous le pontificat de Grégoire IX", AR + "c. 53% of text", {}),
    ("sg-1847-desmichels-precis-meline", "main", "L1", "ordinal", "7", "Septième croisade ... — Chefs : saint Louis et les princes français. — Sous le pontificat d'Innocent IV", AR + "c. 53% of text", {}),
    ("sg-1847-desmichels-precis-meline", "main", "L2", "ordinal", "8", "Huitième et dernière croisade, 1270. — Chefs : saint Louis, Charles d'Anjou, le prince Édouard d'Angleterre", AR + "p. 157 (running OCR page number), c. 54% of text", {"label": "last"}),
    ("sg-1852-dantier-moyen-age", "main", "C", "ordinal", "4", "Quatrième croisade (1202-1204). Chefs : Baudouin IX, comte de Flandre ; Henri Dandolo, doge de Venise", AR + "c. 63% of text", {}),
    ("sg-1852-dantier-moyen-age", "main", "D", "ordinal", "5", "Cinquième croisade (1217-1221). Chefs : Jean de Brienne et André II, roi de Hongrie", AR + "c. 63% of text", {}),
    ("sg-1852-dantier-moyen-age", "main", "F", "ordinal", "6", "Sixième croisade (1228-1229). Chefs : Frédéric II, empereur d'Allemagne ; sous le pontificat de Grégoire IX", AR + "c. 63% of text", {}),
    ("sg-1852-dantier-moyen-age", "main", "L2", "ordinal", "8", "Huitième croisade (1270). Chefs : Saint Louis, Charles d'Anjou, le prince Édouard d'Angleterre", AR + "p. 378 (running OCR page number)", {}),
    ("sa-1847-bouillet", "main", "C", "ordinal", "4", "La quatrième croisade, de 1202 à 1204, prêchée par Foulques de Neuilly sous le pontificat d'Innocent III", AR + "art. Jérusalem (royaume de), c. 51% of text; headword Croisades p. 440 per earlier snippet", {}),
    ("sa-1847-bouillet", "main", "D", "ordinal", "5", "La cinquième croisade, entreprise sous le pontificat d'Honorius III (1217), eut pour chefs Jean de Brienne ...", AR + "same passage", {}),
    ("sa-1847-bouillet", "main", "F", "ordinal", "6", "La sixième croisade, de 1228 à 1229, fut accomplie sous le pontificat de Grégoire IX, par l'empereur Frédéric II", AR + "same passage", {}),
    ("sa-1847-bouillet", "main", "L2", "ordinal", "8", "Dans la huitième croisade, saint Louis était accompagné de Charles d'Anjou, son frère, et du prince Édouard d'Angleterre", AR + "same passage", {}),
    ("sa-1851-bouillet", "main", "D", "ordinal", "5", "La cinquième croisade, entreprise sous le pontificat d'Honorius III (1217), eut pour chefs Jean de Brienne ...", AR + "same passage, c. 22% of text", {}),
    ("sa-1851-bouillet", "main", "F", "ordinal", "6", "La sixième croisade, de 1228 à 1229, fut accomplie sous le pontificat de Grégoire IX, par l'empereur Frédéric II", AR + "same passage", {}),
    ("sa-1851-bouillet", "main", "L1", "ordinal", "7", "La première (7e) fut dirigée contre l'Égypte [OCR '7*']", AR + "same passage", {"notes": "The seventh is a parenthetical '(7e)' after 'les deux dernières croisades' (OCR: '(7*)'); not checked on the image"}),
    ("sa-1851-bouillet", "main", "L2", "ordinal", "8", "Dans la huitième croisade, saint Louis était accompagné de Charles d'Anjou ...", AR + "same passage", {}),
    ("sg-1854-bouillet-t1", "main", "C", "ordinal", "4", "La quatrième croisade, de 1202 à 1204, prêchée par Foulques de Neuilly sous le pontificat d'Innocent III", AR + "c. 52% of vol. 1 text", {}),
    ("sg-1854-bouillet-t1", "main", "D", "ordinal", "5", "La cinquième croisade, entreprise sous le pontificat d'Honorius III (1217), eut pour chefs Jean ...", AR + "same passage", {}),
    ("sg-1854-bouillet-t1", "main", "F", "ordinal", "6", "La sixième croisade, de 1228 à 1229, fut accomplie sous le pontificat de Grégoire IX ...", AR + "same passage", {}),
    ("sg-1854-bouillet-t1", "main", "L2", "ordinal", "8", "Dans la huitième croisade, saint Louis était accompagné de Charles d'Anjou", AR + "same passage", {}),
    ("sg-1887-buisson-pedagogie", "main", "C", "ordinal", "4", "Quatrième croisade (1202-1204). — Jérusalem était toujours captive.", AR + "art. Croisades, Gallica p. 534, c. 53% of text", {}),
    ("sg-1887-buisson-pedagogie", "main", "D", "ordinal", "5", "Cinquième croisade (1217-1221). — Les chrétiens d'Orient, réduits à quelques places fortes", AR + "same article", {}),
    ("sg-1887-buisson-pedagogie", "main", "F", "ordinal", "6", "Sixième croisade (1228-1229). — L'empereur Frédéric II avait pris la croix depuis quinze ans", AR + "same article", {}),
    ("sg-1887-buisson-pedagogie", "main", "L2", "ordinal", "8", "Huitième et dernière croisade (1270). — Un ancien esclave, Bibars", AR + "same article; Gallica p. 535", {"label": "last"}),
    ("sg-1890-raffy-repetitions", "main", "C", "ordinal", "4", "Quatrième croisade. — La quatrième croisade fut prêchée en 1201 par Foulques, curé de Neuilly", AR + "c. 31% of text", {}),
    ("sg-1890-raffy-repetitions", "main", "D", "ordinal", "5", "Cinquième croisade. — La cinquième croisade fut conduite par André II, roi de Hongrie, Jean de Brienne", AR + "c. 32% of text", {}),
    ("sg-1890-raffy-repetitions", "main", "F", "ordinal", "6", "Sixième croisade. — Frédéric II, empereur d'Allemagne, gendre de Jean de Brienne", AR + "c. 32% of text", {}),
    ("sg-1890-raffy-repetitions", "main", "L1", "ordinal", "7", "Septième croisade. — Voulant accomplir le vœu qu'il avait fait pendant une cruelle maladie", AR + "c. 32% of text", {"notes": "Louis IX, 1248-52"}),
    ("sg-1890-raffy-repetitions", "main", "L2", "ordinal", "8", "Huitième croisade. — Louis IX n'en avait pas moins gardé la croix", AR + "c. 32% of text", {}),
    ("sg-1900-malet-histoire-de-france", "main", "C", "ordinal", "4", "la quatrième croisade, qui aboutit à la prise de Constantinople", AR + "c. 12% of text", {}),
    ("sg-1900-malet-histoire-de-france", "main", "D", "ordinal", "5", "La cinquième croisade (1217-1221), dirigée contre l'Égypte par un seigneur français Jean de Brienne", AR + "c. 12% of text", {}),
    ("sg-1900-malet-histoire-de-france", "main", "F", "ordinal", "6", "La sixième croisade (1228-1229), ou croisade de l'empereur Frédéric II", AR + "c. 12% of text", {}),
    ("sg-1900-malet-histoire-de-france", "main", "L1", "ordinal", "7", "La septième (1248-1254) et la huitième croisade (1270) furent les croisades de saint Louis", AR + "c. 12% of text", {}),
    ("sg-1900-malet-histoire-de-france", "main", "L2", "ordinal", "8", "La septième (1248-1254) et la huitième croisade (1270) furent les croisades de saint Louis", AR + "c. 12% of text", {}),
    ("sg-1875-darras-eglise-t43-table", "main", "C", "ordinal", "4", "Quatrième croisade : préludes, 1198, XXVIII, 121 à 127 ; prêchée par Foulques de Neuilly", "index, 'Croisades' entries", {}),
    ("sg-1875-darras-eglise-t43-table", "main", "D", "ordinal", "5", "Cinquième croisade : publiée 1213 par Innocent III, XXVIII, 312 à 319 ; IVe concile œcuménique", "index, 'Croisades' entries", {}),
    ("sg-1875-darras-eglise-t43-table", "main", "", "ordinal", "6", "Sixième croisade : publiée par Grégoire IX, XXIX, 3 ; difficultés avec les Grecs", "index, 'Croisades' entries", {"referent_text": "sixth crusade, preached by Gregory IX in 1234 (F or B not decided from the index)"}),
    ("sg-1875-darras-eglise-t43-table", "main", "L1", "ordinal", "7", "Septième croisade, entreprise par S. Louis : préparatifs et départ, XXIX, 172 à 184", "index, 'Croisades' entries", {}),
    ("sg-1875-darras-eglise-t43-table", "main", "L2", "ordinal", "8", "Huitième croisade, entreprise par Saint Louis", "index, 'Croisades' entries", {}),
    ("sg-1864-hure-picard-sous-officier", "main", "C", "ordinal", "4", "Quatrième croisade, prèchée par Foulques, curé de Neuilly", "Gallica snippet, result 3", {}),
    ("sg-1864-hure-picard-sous-officier", "main", "D", "ordinal", "5", "Innocent III prêcha une 5e Croisade à Rome, au Concile de Latran", "Gallica snippet, result 3", {}),
    ("sg-1864-hure-picard-sous-officier", "main", "F", "ordinal", "6", "Frédéric II se décida à partir de Brindes pour la 6e Croisade (1227)", "Gallica snippet, result 3", {}),
    ("sg-1864-hure-picard-sous-officier", "main", "L2", "ordinal", "8", "Huitième et dernière croisade", "Gallica snippet, result 3", {"label": "last"}),
    ("sg-1847-lebas-moyen-age-t2", "main", "C", "ordinal", "4", "DERNIÈRES CROISADES. § I. QUATRIÈME CROISADE", "contents/heading, Gallica snippet, result 2", {}),
    ("sg-1847-lebas-moyen-age-t2", "main", "L1", "ordinal", "7", "Septième croisade 37", "contents, Gallica snippet, result 2", {}),
    ("sg-1847-lebas-moyen-age-t2", "main", "L2", "ordinal", "8", "Huitième croisade 41", "contents, Gallica snippet, result 2", {}),
    ("sg-1817-anquetil-histoire-de-france", "main", "E3", "ordinal", "3", "1187-89. Troisième croisade", "t. 2, Table chronologique p. 498 (OCR)", {}),
    ("sg-1817-anquetil-histoire-de-france", "main", "C", "ordinal", "4", "1204. Quatrième croisade, 116", "t. 2, Table chronologique p. 498 (OCR)", {}),
    ("sg-1817-anquetil-histoire-de-france", "main", "L1", "ordinal", "6", "Fait voeu de prendre la croix pour la sixième croisade, 163", "t. 2, index entry for Louis IX (OCR)", {"notes": "Louis IX's 1244 vow; the 1248 crusade is the sixth in this index entry. Not repeated in the Table chronologique, where 1248-50 is unnumbered ('Louis devant Damiette')"}),
    ("sg-1817-anquetil-histoire-de-france", "main", "L2", "ordinal", "8", "1269. Huitième et dernière croisade, 195", "t. 2, Table chronologique p. 502 (OCR)", {"label": "last"}),
    ("sg-1817-anquetil-histoire-de-france", "main", "", "ordinal", "5", "La cinquième, 167", "index volume, CROISADES entry (OCR)", {"referent_text": "fifth crusade in the index volume; referent not identified (index entry only, page not checked)"}),
    ("sg-1817-anquetil-histoire-de-france", "main", "", "ordinal", "7", "La septième croisade, 234", "index volume, CROISADES entry (OCR)", {"referent_text": "seventh crusade in the index volume; referent not identified (index entry only, page not checked)"}),
    ("sg-1881-loriquet-gazeau-hist-eccl", "main", "C", "ordinal", "4", "à l'époque de la quatrième croisade que les Grecs, par haine des Latins, rompirent", AR + "c. 41% of text (passing use)", {}),
    ("sg-1881-loriquet-gazeau-hist-eccl", "main", "D", "ordinal", "5", "IX. — CINQUIÈME ET SIXIÈME CROISADE. FRÉDÉRIC II ... ce fut André II, roi de Hongrie, qui prit le commandement", AR + "c. 51% of text, p. 90", {"notes": "[Q:merged-heading] fifth and sixth under one heading, Andrew II narrated first"}),
    ("sg-1881-loriquet-gazeau-hist-eccl", "main", "F", "ordinal", "6", "IX. — CINQUIÈME ET SIXIÈME CROISADE. FRÉDÉRIC II ... Frédéric II ... partit enfin", AR + "c. 51% of text, p. 90", {"notes": "[Q:merged-heading]"}),
    ("sg-1881-loriquet-gazeau-hist-eccl", "main", "L1", "ordinal", "7", "D. Par qui fut entreprise la septième croisade ? R. Par saint Louis, roi de France", AR + "c. 52% of text", {}),
    ("sg-1881-loriquet-gazeau-hist-eccl", "main", "L2", "ordinal", "8", "X. — SAINT LOUIS. — SEPTIÈME ET HUITIÈME CROISADE. — JUGEMENT SUR LES CROISADES", AR + "c. 52% of text (heading)", {}),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "C", "ordinal", "4", "Les croisades du XIIIe siècle. La quatrième croisade.", AR + "c. 33% of vol. 2 text", {}),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "D", "ordinal", "5", "le roi de Hongrie partit en 1217 (cinquième croisade)", AR + "c. 33% of vol. 2 text", {}),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "F", "ordinal", "6", "l'empereur ne partit que dix ans après (sixième croisade)", AR + "c. 33% of vol. 2 text", {}),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "L1", "ordinal", "7", "La septième croisade (1248) fut presque la reproduction de la cinquième", AR + "c. 34% of vol. 2 text", {}),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "main", "L2", "ordinal", "8", "Les septième et huitième croisades.", AR + "c. 34% of vol. 2 text (heading)", {}),
    ("sg-1867-bouillet-t1", "main", "", "total", "8", "On compte généralement 8 croisades.", AR + "art. CROISADES, c. 47% of vol. 1 text", {}),
    ("sg-1867-bouillet-t1", "main", "C", "ordinal", "4", "La 4e croisade, de 1202 à 1204, prêchée par Foulques de Neuilly sous le pontificat d'Innocent III", AR + "art. CROISADES, c. 47% of vol. 1 text", {}),
    ("sg-1850-lefranc-moyen-age", "main", "C", "ordinal", "4", "l'établissement de l'empire latin dans la quatrième croisade", AR + "c. 47% of text (passing use)", {}),
    ("sg-1850-lefranc-moyen-age", "main", "D", "ordinal", "5", "Cinquième croisade. — Le souverain pontife, pour accomplir ses desseins", AR + "c. 68% of text", {}),
    ("sg-1850-lefranc-moyen-age", "main", "F", "ordinal", "6", "§ 6. — Sixième croisade (1228). Frédéric II avait pris la croix depuis quinze ans", AR + "c. 68% of text", {}),
    ("sg-1850-lefranc-moyen-age", "main", "L1", "ordinal", "7", "§ 7. Septième croisade (1248-1254)", AR + "table of contents, c. 99%", {}),
    ("sg-1850-lefranc-moyen-age", "main", "L2", "ordinal", "8", "§ 8. — Huitième et dernière croisade (1270). — Fin de la domination chrétienne en Syrie", AR + "p. 397", {"label": "last"}),
    ("sg-1859-chevallier-moyen-age", "main", "C", "ordinal", "4", "II. La quatrième croisade (1199-1205). — Prédications de Foulques", AR + "c. 54% of text", {}),
    ("sg-1859-chevallier-moyen-age", "main", "D", "ordinal", "5", "Les quatre dernières croisades. — I. La cinquième croisade (1217-1221). André II, roi de Hongrie", AR + "c. 54% of text", {}),
    ("sg-1859-chevallier-moyen-age", "main", "F", "ordinal", "6", "Sixième croisade (1228-1229). Frédéric II et Malek-Kamel", AR + "c. 54% of text", {}),
    ("sg-1859-chevallier-moyen-age", "main", "L1", "ordinal", "7", "Croisades de saint Louis. — Septième croisade (1248-1254)", AR + "c. 54% of text", {}),
    ("sg-1859-chevallier-moyen-age", "main", "L2", "ordinal", "8", "Intervalle de la septième à la huitième croisade (1254-1270) ... Huitième croisade (1270)", AR + "c. 54% of text", {}),
    ("sg-1895-gregoire-gaillard-moyen-age", "main", "C", "ordinal", "4", "La quatrième croisade (1202-1204), détournée sur Constantinople par les efforts des Vénitiens", AR + "c. 66% of text", {}),
    ("sg-1895-gregoire-gaillard-moyen-age", "main", "D", "ordinal", "5", "incessante prédication suscita la cinquième croisade, qui ne partit qu'après sa mort", AR + "c. 66% of text", {}),
    ("sg-1895-gregoire-gaillard-moyen-age", "main", "F", "ordinal", "6", "11. Sixième croisade (1228-1229)", AR + "c. 68% of text, section 11", {}),
    ("sg-1895-gregoire-gaillard-moyen-age", "main", "L1", "ordinal", "7", "12. Septième et huitième croisades (1248-1254 et 1270)", AR + "c. 68% of text, section 12", {}),
    ("sg-1895-gregoire-gaillard-moyen-age", "main", "L2", "ordinal", "8", "12. Septième et huitième croisades (1248-1254 et 1270)", AR + "c. 68% of text, section 12", {}),
    ("sg-1828-vaublanc-tables", "main", "E3", "ordinal", "3", "l'un des chefs de la troisième croisade (Richard I)", AR + "c. 21% of text", {}),
    ("sg-1828-vaublanc-tables", "main", "H6", "ordinal", "4", "Du tems de Henri arriva la quatrième croisade (Henri de Champagne, d. 1197)", AR + "c. 22% of text", {"notes": "[Q:slot-by-context] the fourth is placed under Henri de Champagne, 1195-97, i.e. Henry VI's expedition"}),
    ("sg-1828-vaublanc-tables", "main", "L1", "ordinal", "7", "1245. Septième croisade sous saint Louis, pour reconquérir Jérusalem", AR + "c. 22% of text", {}),
    ("sg-1828-vaublanc-tables", "main", "L2", "ordinal", "8", "Huitième et dernière croisade sous saint Louis. Il y trouve la mort en 1270", AR + "c. 22% of text", {"label": "last"}),
]

# ---------------------------------------------------------------- stemma / work_attrs / frame / log
STEMMA = [
    ("sg-1840-encyclopedie-catholique-t9", "sb-1834-desmichels-precis-4e", "", "", "inferred", "Same list in the same words ('Huitième et dernière croisade, 1270. — Chefs : ... Charles d'Anjou, le prince Édouard d'Angleterre'; 'Chefs ... Sous le pontificat de ...'). Compared against the 1835 and 1847 Précis text, not line by line against 1834"),
    ("sg-1852-dantier-moyen-age", "sb-1834-desmichels-precis-4e", "", "", "inferred", "Heading formula 'Quatrième croisade (1202-1204). Chefs : ... ; sous le pontificat de ...' repeats Desmichels's layout; the narrative is Dantier's own"),
]
# work_id, frame_id, register, audience, confession, publisher, series, notes
WA = [
    ("sg-1840-encyclopedie-catholique-t9", "GR12", "reference", "general", "catholic", "Desbarres", "", "Catholic encyclopedia; coded from title and imprint"),
    ("sg-1847-desmichels-precis-meline", "GX01", "school", "school", "none_stated", "Meline, Cans", "Desmichels", "Brussels reprint"),
    ("sg-1852-dantier-moyen-age", "GS07", "school", "school", "none_stated", "Dezobry et Magdeleine", "Dezobry", ""),
    ("sg-1854-bouillet-t1", "GR01", "reference", "general", "none_stated", "Hachette", "Bouillet", ""),
    ("sa-1847-bouillet", "GR01", "reference", "general", "none_stated", "Hachette", "Bouillet", ""),
    ("sa-1851-bouillet", "GR01", "reference", "general", "none_stated", "Hachette", "Bouillet", ""),
    ("sg-1887-buisson-pedagogie", "GR13", "reference", "school", "none_stated", "Hachette", "", "State teacher-training dictionary; editor of liberal Protestant background, coded none_stated (secular state project)"),
    ("sg-1890-raffy-repetitions", "GX02", "school", "school", "unknown", "Thorin", "", ""),
    ("sg-1900-malet-histoire-de-france", "GS10", "school", "school", "none_stated", "Hachette", "Malet", ""),
    ("sg-1875-darras-eglise-t43-table", "GC03", "church_manual", "general", "catholic", "Vivès", "", ""),
    ("sg-1864-hure-picard-sous-officier", "", "popular", "military", "unknown", "", "", "Snippet only"),
    ("sg-1847-lebas-moyen-age-t2", "GS03", "school", "school", "unknown", "", "Le Bas", "Snippet only"),
    ("sg-1817-anquetil-histoire-de-france", "GK06", "high_narrative", "general", "unknown", "Janet et Cotelle", "", "Ordinals in tables and indexes only"),
    ("sg-1881-loriquet-gazeau-hist-eccl", "GC04", "church_manual", "school", "catholic", "Mame", "Loriquet", "Jesuit-tradition series"),
    ("sg-1893-lavisse-rambaud-histoire-generale-t2", "GS11", "lecture_compendium", "school;general", "none_stated", "Colin", "Lavisse", ""),
    ("sg-1867-bouillet-t1", "GR01", "reference", "general", "none_stated", "Hachette", "Bouillet", ""),
    ("sg-1850-lefranc-moyen-age", "GC04", "school", "school", "catholic", "Lecoffre", "Lefranc", "Catholic house; same series as sb-1837-lefranc-moyen-age-3e"),
    ("sg-1859-chevallier-moyen-age", "GS12", "school", "school", "unknown", "Imprimerie et librairie classiques", "", ""),
    ("sg-1895-gregoire-gaillard-moyen-age", "GS13", "school", "school", "none_stated", "Delagrave", "", ""),
    ("sg-1828-vaublanc-tables", "GK04", "chronology_table", "general", "unknown", "Janet et Cotelle", "Anquetil continuations", ""),
]
# frame_id, frame, author, work, editions, language, register, where, existing ids, status, notes, tier, plan
FR = [
    ("GX01", "g_exam", "C.-O. Desmichels", "Précis de l'histoire du moyen âge; Tableau chronologique", "1823 Tableau; Précis 1827, 1831, 1834 (4e), 1835, 1840, 1847, later", "French", "school", "Gallica; archive.org", "sb-1823-desmichels-tableau-chronologique;sb-1827-desmichels-precis;sb-1834-desmichels-precis-4e;sb-1835-desmichels-precis-bruxelles;sg-1847-desmichels-precis-meline", "partial", "Seed. 1840 and 1831 volumes on archive.org (bub_gb_Hvw1AAAAMAAJ, bub_gb_9cNCAAAAIAAJ) not yet read", "1", "full"),
    ("GX02", "g_exam", "Raffy", "Répétitions écrites d'histoire universelle", "1890 (earlier editions not checked)", "French", "school", "archive.org", "sg-1890-raffy-repetitions", "partial", "Seed", "1", "full"),
    ("GX03", "g_exam", "Anon.", "Manuel complet des aspirants au baccalauréat (Delalain)", "1824 and successors", "French", "school", "Gallica", "sb-1824-manuel-aspirans-bac", "partial", "Seed; successors to 1850 not read", "1", "full"),
    ("GX04", "g_exam", "Bouchitté et al.", "Manuel des aspirants au baccalauréat", "1836 and later editions", "French", "school", "Gallica", "sb-1836-bouchitte-manuel", "partial", "Seed; later editions not read", "1", "full"),
    ("GR01", "g_ref", "M.-N. Bouillet", "Dictionnaire universel d'histoire et de géographie", "1842, 1843, 1847, 1851, 1854, 1858, 1863, 1867, 1869 ... 1908", "French", "reference", "archive.org (ids found); Gallica", "1842-marie-nicolas-bouillet;sa-1847-bouillet;sa-1851-bouillet;sg-1854-bouillet-t1;pn-fr-1863-bouillet", "partial", "1842, 1847, 1851, 1854, 1863 read; 1858, 1867, 1869, 1878, 1893, 1908 not", "1", "full"),
    ("GR02", "g_ref", "Dezobry; Bachelet", "Dictionnaire général de biographie et d'histoire", "1857, 1863, 1869, 1888, 1895", "French", "reference", "archive.org", "sa-1863-dezobry", "partial", "1863 read; 1869 (b24873512_0001) shows C 4 but a sixth for Damietta: not resolved; 1888 not read", "1", "full"),
    ("GR03", "g_ref", "P. Larousse", "Grand dictionnaire universel du XIXe siècle", "1866-1876", "French", "reference", "archive.org", "sa-1869-larousse", "partial", "Own scheme (D 4, F 5, B 6)", "1", "full"),
    ("GR04", "g_ref", "Larousse; Augé", "Nouveau Larousse illustré; Petit Larousse", "1898-1904; 1905-", "French", "reference", "archive.org", "pn-fr-1906-petit-larousse", "to_read", "Nouveau Larousse illustré t. 6 (1898) has a 'cinquième et sixième croisade' passage at Damietta: art. Croisades not yet located", "1", "full"),
    ("GR12", "g_ref", "Encyclopédie catholique", "Encyclopédie catholique, t. 9 (Croisades)", "1840", "French", "reference", "archive.org", "sg-1840-encyclopedie-catholique-t9", "partial", "Read; sixth and seventh headings not found in OCR", "1", "full"),
    ("GR13", "g_ref", "F. Buisson", "Dictionnaire de pédagogie et d'instruction primaire", "1882-1893", "French", "reference", "archive.org; Gallica", "sg-1887-buisson-pedagogie", "partial", "Read", "1", "full"),
    ("GR14", "g_ref", "Trousset", "Nouveau dictionnaire encyclopédique universel illustré", "1885", "French", "reference", "archive.org (nouveaudictionn02trou)", "", "to_read", "Triage: fourth, sixth, seventh, eighth in words, no fifth heading found; scheme not resolved", "2", "sample"),
    ("GS03", "g_school", "Ph. Le Bas; V. Duruy", "Histoire du moyen âge", "1847", "French", "school", "Gallica", "sg-1847-lebas-moyen-age-t2", "partial", "Contents snippet only", "1", "full"),
    ("GS07", "g_school", "A. Dantier", "Histoire du moyen âge (Dezobry et Magdeleine)", "1852", "French", "school", "archive.org", "sg-1852-dantier-moyen-age", "partial", "Read", "1", "full"),
    ("GS08", "g_school", "V. Duruy", "Histoire du moyen âge; Histoire de France; Petite histoire", "1861-1882", "French", "school", "archive.org", "1861-victor-duruy;ss-fr-1876-duruy-hdf;ss-fr-1882-duruy-petite", "partial", "1861 (via English translation of the 12th ed.) and 1876 read before; French 1861 on archive.org (histoiredumoyen00durugoog) not read", "1", "full"),
    ("GS10", "g_school", "A. Malet", "Histoire de France et notions sommaires d'histoire générale", "1900", "French", "school", "archive.org", "sg-1900-malet-histoire-de-france", "partial", "Read", "1", "full"),
    ("GS11", "g_school", "Lavisse; Rambaud", "Histoire générale (1893); Cours élémentaire", "1893; 1913", "French", "school", "archive.org", "ss-fr-1913-lavisse-elementaire;sg-1893-lavisse-rambaud-histoire-generale-t2", "partial", "Histoire générale t. 2 read (modern eight); t. 3 not; Lavisse's Histoire de France t. 3 (1900) mentions only 'huitième croisade, 1270' in the index", "1", "full"),
    ("GC03", "g_catholic", "J.-E. Darras", "Histoire générale de l'Église", "t. 26-29 (1860s) and t. 43 Table (1875)", "French", "church_manual", "archive.org", "sg-1875-darras-eglise-t43-table", "partial", "Table volume only; text volumes unread", "1", "full"),
    ("GC04", "g_catholic", "Rohrbacher; Poujoulat; Gagnol; Loriquet; Poussielgue; Lecoffre lists", "Catholic histories and school series", "1840-1914", "French", "church_manual", "archive.org; Gallica", "sg-1881-loriquet-gazeau-hist-eccl;sb-1815-loriquet-hist-eccl-3e;sg-1850-lefranc-moyen-age;sb-1837-lefranc-moyen-age-3e", "partial", "Loriquet-Gazeau 1881 read; Gagnol not reached", "1", "full"),
    ("GP01", "g_prog", "Université de France; Ministère", "Programmes d'histoire: 1830s, 1852, 1865, 1880, 1890, 1902", "", "French", "school", "Marchand, Textes officiels t. 1 (not reached)", "", "not_reached", "Not read this session", "1", "check"),
    ("GK04", "g_scholar", "Vaublanc", "Tables synchroniques de l'histoire de France", "1828", "French", "chronology_table", "archive.org", "sg-1828-vaublanc-tables", "partial", "Read", "2", "sample"),
    ("GK06", "g_scholar", "L.-P. Anquetil", "Histoire de France (1805; Janet et Cotelle issue 1817 and later)", "1805 first ed. NOT read; 1817 tables and indexes read; 1822 issue on archive.org (histoiredefrance0003para)", "French", "high_narrative", "archive.org; Gallica", "sg-1817-anquetil-histoire-de-france", "partial", "FLAG: table and index ordinals 3, 4, (5), 6, (7), 8 before Desmichels; read the 1805 edition and page images", "1", "full"),
    ("GS12", "g_school", "H. Chevallier", "Histoire du moyen âge", "1859", "French", "school", "archive.org", "sg-1859-chevallier-moyen-age", "partial", "Read", "2", "sample"),
    ("GS13", "g_school", "Grégoire; Gaillard", "Histoire du moyen âge (395-1270), classe de troisième (Delagrave)", "1895", "French", "school", "archive.org", "sg-1895-gregoire-gaillard-moyen-age", "partial", "Read", "2", "sample"),
    ("GK05", "g_scholar", "J.-F. Michaud", "Histoire des croisades", "1822-1886", "French", "high_narrative", "archive.org", "1822-michaud-histoire-croisades;1849-michaud-furne-jouvet;sb-1886-michaud-poujoulat-abrege", "prior_known", "Michaud's own eight persists in the 1849-1886 editions", "1", "full"),
]
LOG = [
    ("archive.org full text (fts)", '"quatrième croisade"', "1823-1914, nine windows", "3393 items", "0", ""),
    ("archive.org full text (fts)", '"cinquième croisade"', "1823-1914, nine windows", "1141 items", "0", ""),
    ("archive.org full text (fts)", '"sixième croisade"', "1823-1914, nine windows", "784 items", "0", ""),
    ("archive.org full text (fts)", '"septième croisade"', "1823-1914, nine windows", "651 items", "0", ""),
    ("archive.org full text (fts)", '"huitième croisade"', "1823-1914, nine windows", "324 items", "165 candidate books triaged by classifier", "see findings"),
    ("archive.org full text (fts)", '"huitième et dernière croisade"', "1823-1914, nine windows", "77 items", "all read as hit snippets", "see findings"),
    ("archive.org full text (fts)", '"neuvième croisade"', "1823-1914, nine windows", "70 items", "0", ""),
    ("Gallica (built-in browser, site search)", '"huitième et dernière croisade" + Desmichels', "", "7", "3", "sg-1864-hure-picard-sous-officier; sg-1847-lebas-moyen-age-t2; Buisson (via archive.org)"),
    ("Gallica (built-in browser, site search)", '"huitième croisade"', "", "707", "0", "result list only; not worked through"),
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
    if w["work_id"] in ("sa-1847-bouillet", "sa-1851-bouillet"):
        w.update(verification_level="full_text", how_verified=IAV, url=IA("bub_gb_RRGh3yUpx5UC" if "1847" in w["work_id"] else "bub_gb_LkOBbixXrP0C"),
                 numbering_shorthand="C 4, D 5, F 6, L2 8" if "1847" in w["work_id"] else "D 5, F 6, L1 7 (OCR), L2 8", census_frame="strand_a_fr_en;g_ref", enumerates="partial", highest_ordinal="8")
        w["place_publisher"] = "Paris: Hachette"
        add_note(w, "notes", "Upgraded from snippet to full text (archive.org djvu text, Jérusalem article); claims added.")
    if w["work_id"] == "1842-marie-nicolas-bouillet":
        add_note(w, "notes", "Strand G: Hachette was already co-publisher of Desmichels's Précis by 1834 (sb-1834-desmichels-precis-4e); the Bouillet 1842 eight is not the first Hachette printing of it.")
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

SG = DATA / "strand_g"
SG.mkdir(exist_ok=True)
fcols = ["frame_id", "frame", "author", "work", "editions_targeted", "language", "register_provisional", "where_available", "existing_work_ids", "status", "notes", "tier", "read_plan"]
frows = [dict(zip(fcols, r)) for r in FR]
write(SG / "frame.csv", fcols, frows)
acols = ["work_id", "frame_id", "register", "audience", "confession", "publisher", "series", "notes"]
write(SG / "work_attrs.csv", acols, [dict(zip(acols, r)) for r in WA])

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(claims), "claims")
