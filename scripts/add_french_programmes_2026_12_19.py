"""Strand G, programmes (g_prog): official French history programmes and examination lists, 1820-1880. 19 December 2026.
Findings: notes/findings/2026-12-19-french-programmes-1820-1880.md. Protocol: notes/strand-g-protocol.md (frame g_prog).

Source: Philippe Marchand (ed.), L'histoire et la géographie dans l'enseignement secondaire. Textes officiels, t. 1, 1795-1914
(INRP, 2000), read in full on Persée (issue inrp_0000-0000_2000_ant_8_1): the text layer of all 773 available pages was searched
for 'croisad' in the built-in browser; every hit was read in context. Page image viewed for the 1838 programme, p. 149.
Marchand transcribes the official texts (Bulletin universitaire, B.A.I.P., R.L.R.); the originals were not re-read.

Id ranges for this pass (kept apart from the parallel threads of 19 Dec 2026): works sgp-, claims c08501-c08999.
Rerunnable: rows already present are skipped; notes carry the [2026-12-19 P] tag. Then run derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-19", "Claude", "[2026-12-19 P]"
FIRST_CLAIM, LAST_CLAIM = 8501, 8999
PER = lambda n: f"https://www.persee.fr/doc/inrp_0000-0000_2000_ant_8_1_{n}"
HOW = "Persée text layer of Marchand, Textes officiels t. 1 (2000), read in the built-in browser, 19 Dec 2026; page images not viewed"
HOW_IMG = "Persée text layer of Marchand, Textes officiels t. 1 (2000), read in the built-in browser, 19 Dec 2026; page image of p. 149 viewed"
TPN = "Official text as transcribed by Marchand (2000); the original printing (Bulletin universitaire / B.A.I.P.) was not seen"
MAR = "Marchand, Textes officiels t. 1 (2000)"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def work(wid, label, author, work_, year, pages, text_no, enumerates, shorthand, highest, family, quote, notes, url, how=HOW, organized="programme topic list"):
    return dict(
        work_id=wid, label=label, author=author, work=work_, year_label=year, year_sort=year[:4],
        place_publisher="Paris: Université / Ministère de l'Instruction publique (official text)",
        pages=f"{MAR}, text {text_no}, pp. {pages}", language="French", tradition="France", genre="Syllabus",
        census_frame="g_prog", enumerates=enumerates, numbering_shorthand=shorthand, highest_ordinal=highest,
        organized_by=organized, scheme_family=family, signature_match="no", quote=quote, how_verified=how, url=url,
        verification_level="full_text", title_page_checked="no", title_page_note=TPN, research_pass="strand_g",
        notes=f"{TAG} {notes}",
    )


W = [
    work("sgp-1838-programme-classes-histoire",
         "Programme pour les classes d'histoire (arrêté of 2 March 1838), classe de troisième: Histoire du Moyen Âge",
         "Conseil royal de l'Instruction publique (minister Salvandy)", "Programme pour les classes d'histoire", "1838",
         "141-154 (Moyen Âge pp. 147-149)", "46", "yes",
         "E1 1, E2 2, E3 3, C 4; 'les quatre dernières croisades' 1215-1291 (D, F, L1, L2 unnumbered; implied total 8)", "4", "other",
         "Histoire de la troisième et de la quatrième croisade. ... 1189-1204. Les quatre dernières croisades. ... 1215-1291.",
         "Ch. IV, section 2. The first detailed official programme (Marchand, intro p. 35). Numbers the first four crusades and bundles "
         "the rest as 'les quatre dernières croisades' dated 1215-1291, so the programme implies eight crusades with the fifth starting "
         "after 1215: the shape of Desmichels's modern eight (D, F, L1, L2 as fifth to eighth), not of Moréri's (Henry VI fourth) or "
         "the 1820 programme's seven (Frederick II fifth). The slots for 5-8 are not stated. [Q:implied_total=8] "
         "Source given by Marchand: B.U., t. 7, n° 134, pp. 121-133. Independent printing: Rendu, Code universitaire (1846; archive.org codeuniversitai00frangoog, bub_gb_7-RCAAAAcAAJ), fts snippet ‘Les quatre dernières croisades. — Fin de la domination chrétienne’ (20 Dec 2026).", PER(2376), how=HOW_IMG),
    work("sgp-1840-bac-lettres-programme",
         "Règlement pour l'examen du baccalauréat ès lettres (14 July 1840), history programme, Moyen Âge question 14",
         "Conseil royal de l'Instruction publique (minister Cousin)", "Règlement pour l'examen du baccalauréat ès lettres", "1840",
         "156-167 (q. 14 p. 160)", "48", "partial", "E1 1, C 4; Louis IX's two crusades named by place", "4", "other",
         "14. -Croisades. -Histoire des croisades. -État de l'Europe à l'époque de la première croisade. ... -Importance de Venise dans la quatrième croisade. -Empire Franc à Constantinople. -Croisades de Saint-Louis en Égypte et à Tunis.",
         "The first official question list with history content fixed by règlement (100 history questions, 22 on the Middle Ages: "
         "Marchand, intro p. 36). The circular of 11 Sept 1840 (text 51) tells the collèges to follow it. Only the first and the "
         "fourth are numbered.", PER(2378)),
    work("sgp-1847-programme-enseignement-special",
         "Programme de l'enseignement spécial établi dans les collèges royaux (22 September 1847), histoire de France",
         "Conseil royal de l'Université (minister Salvandy)", "Programme de l'enseignement spécial", "1847",
         "176-181 (p. 179)", "58", "partial", "E1 1, E3 3, C 4", "4", "other",
         "Philippe-Auguste, l'un des chefs de la troisième croisade. -Quatrième croisade ; empire français de Constantinople.",
         "French-history course of the new 'enseignement spécial'. Saint Louis's crusades not numbered in the extract.", PER(2388)),
    work("sgp-1848-bac-lettres-programme",
         "Programme pour l'examen du baccalauréat ès lettres (15 January 1848), Moyen Âge question 13",
         "Ministre de l'Instruction publique (Salvandy)", "Programme pour l'examen du baccalauréat ès lettres", "1848",
         "181-190 (q. 13 pp. 184-185)", "59", "yes", "E1 1, E2 2, E3 3, C 4; 'croisades de saint Louis' unnumbered", "4", "other",
         "13. -Croisades. ... -Première croisade, royaume de Jérusalem, ordres religieux et militaires. -Seconde, troisième, quatrième croisade ; empire français de Constantinople. -Croisades de saint Louis.",
         "Revision of the 1840 programme (règlement of 2 Jan 1847). Numbers stop at the fourth; D and F are not named.", PER(2389)),
    work("sgp-1849-bac-lettres-reglement",
         "Règlement pour le baccalauréat ès lettres (26 November 1849), history programme, question 10",
         "Ministre de l'Instruction publique et des Cultes", "Règlement pour le baccalauréat ès lettres", "1849",
         "200-205 (q. 10 p. 202)", "64", "yes", "E1 1, E2 2, E3 3, C 4; 'croisades de saint Louis' unnumbered", "4", "other",
         "10. -Croisades. -Première croisade, royaume de Jérusalem, ordres religieux et militaires. -Seconde, troisième, quatrième croisade. -Croisades de saint Louis. -Résultats des croisades.",
         "Same crusade question as 1848, condensed. Stemma: copies sgp-1848-bac-lettres-programme.", PER(2394)),
    work("sgp-1852-programmes-lycees",
         "Programmes annexés au plan d'études des lycées (30 August 1852): classe de cinquième (histoire de France) and classe de seconde",
         "Ministre de l'Instruction publique et des Cultes (Fortoul)", "Programmes annexés au plan d'études des lycées", "1852",
         "209-234 (cinquième p. 216; seconde p. 226)", "68", "yes",
         "cinquième: E1 1, E2 2, E3 3, C 4; seconde: E1 'première', 'les dernières croisades (1147-1270)', 'ses deux croisades' (Louis IX)", "4", "other",
         "11. -La première croisade (1095-1099). ... -Seconde croisade (1147). ... -La troisième croisade. ... -Quatrième croisade fondation d'un empire français à Constantinople.",
         "Fortoul's bifurcation programmes. The fifth-form French history numbers 1-4; the seconde programme splits 'la première croisade' "
         "from 'les dernières croisades (1147-1270)' and gives Louis IX 'ses deux croisades'.", PER(2398)),
    work("sgp-1852-bac-lettres-programme",
         "Programmes annexés au règlement pour l'examen du baccalauréat ès lettres (5 September 1852), question 31",
         "Ministre de l'Instruction publique et des Cultes (Fortoul)", "Programmes annexés au règlement pour le baccalauréat ès lettres", "1852",
         "235-237 (p. 236)", "70", "no", "no ordinals", "", "none",
         "31.-Croisades. -Leurs résultats.", "Short-form programme ('programmes sommaires'): the crusades are one heading.", PER(2400)),
    work("sgp-1852-bac-sciences-programme",
         "Programmes annexés pour l'examen du baccalauréat ès sciences (7 September 1852), histoire de France questions 29-32",
         "Ministre de l'Instruction publique et des Cultes (Fortoul)", "Programmes pour l'examen du baccalauréat ès sciences", "1852",
         "238-244 (p. 239)", "72", "partial", "E1 'la première croisade'; 'les dernières croisades (1147-1270)'; Louis IX 'ses deux croisades'", "1", "none",
         "29. ... La première croisade et le royaume chrétien de Jérusalem (1058-1157). 30. -Les dernières croisades (1147-1270). ... 32. -Saint Louis. ... -Ses deux croisades.",
         "Same split as the 1852 seconde programme. Dates as printed (OCR '1058-1157' for the first crusade).", PER(2402)),
    work("sgp-1857-bac-lettres-reglement",
         "Règlement sur l'examen du baccalauréat ès lettres (3 August 1857), question 10",
         "Ministre de l'Instruction publique et des Cultes (Rouland)", "Règlement sur l'examen du baccalauréat ès lettres", "1857",
         "258-262 (p. 260)", "78", "no", "no ordinals", "", "none",
         "Moyen âge. Croisades. -Leurs résultats.", "Combined question (ancient, medieval, modern, geography); the crusades are one heading.", PER(2408)),
    work("sgp-1857-bac-sciences-reglement",
         "Règlement sur l'examen du baccalauréat ès sciences (7 August 1857), question 7",
         "Ministre de l'Instruction publique et des Cultes (Rouland)", "Règlement sur l'examen du baccalauréat ès sciences", "1857",
         "262-265 (p. 264)", "79", "no", "no ordinals", "", "none",
         "7. -Histoire. -Les Croisades. -Royaume chrétien de Jérusalem. -Expéditions de Saint Louis. -Résultats généraux des Croisades.", "", PER(2409)),
    work("sgp-1857-programmes-lycees",
         "Programmes de l'enseignement de l'histoire et de la géographie dans les lycées (12 August 1857), classe de troisième",
         "Ministre de l'Instruction publique et des Cultes (Rouland)", "Programmes de l'enseignement de l'histoire et de la géographie dans les lycées", "1857",
         "266-276 (troisième pp. 269-270)", "80", "yes",
         "E1 1, E2 2, E3 3, C 4; Louis IX 'sa première croisade', 'dernière croisade de saint Louis' (person-relative)", "4", "other",
         "16. La première croisade. ... 17. ... -La seconde croisade. 18. ... la troisième croisade. 20. ... -Innocent III et la quatrième croisade ; Venise. ... 22. Saint Louis. ... -Sa première croisade. 23. ... -Dernière croisade de saint Louis.",
         "Louis IX's crusades are counted relative to him, not to the series.", PER(2410)),
    work("sgp-1865-programmes-lycees",
         "Programmes pour l'enseignement de l'histoire et de la géographie dans les lycées (25 March 1865), Moyen Âge",
         "Ministre de l'Instruction publique (Duruy)", "Programmes pour l'enseignement de l'histoire et de la géographie dans les lycées", "1865",
         "309-316 (p. 312)", "98", "yes", "E1 1, E2 2, E3 3, C 4; Saint Louis 'ses croisades' unnumbered", "4", "other",
         "Pre¬mière croisade. ... -La seconde croisade. ... la troisième croisade. ... -Innocent III et la quatrième croisade ; Venise. ... -Saint Louis. -Ses guerres, ses croisades, son gouvernement.",
         "Duruy's programme repeats the 1857 sequence nearly word for word (stemma: sgp-1857-programmes-lycees).", PER(2428)),
    work("sgp-1866-programmes-enseignement-special",
         "Programmes pour l'enseignement secondaire spécial (4 April 1866), histoire",
         "Ministre de l'Instruction publique (Duruy)", "Programmes pour l'enseignement secondaire spécial", "1866",
         "319-340 (pp. 319, 321-323)", "103", "partial",
         "E1 'la première croisade'; E3 3, C 4 ('Troisième et quatrième croisades'); Louis IX 'à Damiette et à Tunis', 'ses deux croisades'", "4", "other",
         "8. Troisième et quatrième croisades. -Prise de Constantinople par les Français et par les Vénitiens. (Villehardouin).",
         "Several year-courses; the first-year simple narratives name 'saint Louis à Damiette et à Tunis', a later year 'ses deux croisades'.", PER(2433)),
    work("sgp-1874-plan-etudes-lycees",
         "Nouveau plan d'études pour l'enseignement secondaire des lycées (23 July 1874), histoire",
         "Ministre de l'Instruction publique (Cumont)", "Nouveau plan d'études pour l'enseignement secondaire des lycées", "1874",
         "424-438 (p. 427)", "121", "no", "no ordinals", "", "none",
         "Les croisades. -Le royaume de Jérusalem et l'empire latin de Constantinople.", "", PER(2451)),
    work("sgp-1880-programmes-secondaire-classique",
         "Enseignement secondaire classique. Plan d'études et programmes (2 August 1880), histoire",
         "Ministre de l'Instruction publique (Ferry)", "Enseignement secondaire classique. Plan d'études et programmes", "1880",
         "444-460 (pp. 448, 453)", "126", "no", "no ordinals", "", "none",
         "Les Croisades. Le royaume de Jérusalem. Les Assises. L'Empire latin de Constantinople.",
         "Ferry's programmes drop every crusade ordinal, including the first.", PER(2456)),
]

# 20 Dec 2026 follow-up: a textbook written to the programmes (archive.org full-text search snippets, WebFetch)
GEN = work("sgp-1846-genouille-moyen-age",
           "Jules Genouille, Histoire du moyen âge, rédigée d'après le programme universitaire (Paris: Imprimerie et librairie classiques, 1846)",
           "Jules Genouille", "Histoire du moyen âge, rédigée d'après le programme universitaire", "1846", "", "", "partial",
           "E1 1, C 4, D 5 (Honorius III); heading 'Histoire des quatre dernières croisades'; sixth to eighth not found in OCR", "5", "other",
           "48. Histoire des quatre dernières croisades. — Résultats de ces expéditions. ... la cinquième croisade. L'armée étant rassemblée, Honorius III",
           "Title page: 'rédigée d'après le programme universitaire'; preface: in line 'avec le dernier programme du baccalauréat, qui est devenu le "
           "programme officiel des collèges' (the 1840 programme, made the collège programme by the circular of 11 Sept 1840). Its section 48 heading "
           "repeats the 1838 programme ('les quatre dernières croisades') and its text fills the fifth with the 1217 expedition, so the book supplies "
           "a number the programmes leave out. 'sixième', 'septième', 'huitième croisade' give no full-text hits (OCR or wording); not resolved.",
           "https://archive.org/details/histoiredumoyena00geno",
           how="archive.org full-text search snippets restricted to the item (WebFetch, 20 Dec 2026); imprint from archive.org metadata; text and page images not read")
GEN.update(genre="School", census_frame="g_exam", place_publisher="Paris: Imprimerie et librairie classiques", pages="sections 47-48",
           verification_level="snippet", title_page_note="Title wording from the full-text snippet of the title page; imprint from archive.org metadata",
           organized_by="chapters and numbered sections")
GEN["notes"] = GEN["notes"].replace("[2026-12-19 P]", "[2026-12-20 P]")
W.append(GEN)

# 21 Dec 2026 follow-up: Saint-Cyr and école normale programmes on Gallica (built-in browser; ContentSearch snippets, OAI dates)
GAL = "Gallica ContentSearch snippets for the issue/volume and OAIRecord date, read in the built-in browser, 21 Dec 2026; page images not viewed"
SC = []
for wid, year, ark, paper, pg in [
        ("sgp-1830-saint-cyr-admission-programme", "1830", "bpt6k44257238", "Gazette nationale ou le Moniteur universel, 20 April 1830", "p. 4 (PAG_4)"),
        ("sgp-1832-saint-cyr-admission-programme", "1832", "bpt6k5361563x", "Journal politique et littéraire de Toulouse et de la Haute-Garonne, 3 May 1832", "p. 2 (PAG_2)")]:
    r = work(wid, f"Programme des connaissances exigées pour l'admission à l'École spéciale militaire (Saint-Cyr), printed in the {paper}",
             "Ministère de la Guerre", "Instruction sur les formalités à remplir pour l'admission à l'École spéciale militaire; Programme des connaissances exigées", year,
             "", "", "no", "no crusades: history ends at 476", "", "none",
             "la géographie ancienne plus développée, et l'histoire ancienne jusqu'à la destruction de l'empire d'Occident",
             "Saint-Cyr admission history stops at the fall of the Western Empire, so no crusade is asked; 'croisade' gives no hit in the issue. "
             "The 1852 and 1853 programmes (arrêtés of 23 Jan, listed in the Annuaire de l'Instruction publique, Gallica bd6t54189144j f333/f335) were not read.",
             f"https://gallica.bnf.fr/ark:/12148/{ark}", how=GAL)
    r.update(genre="Other", place_publisher=paper, pages=pg, verification_level="snippet", title_page_note="Newspaper printing of the official text")
    r["notes"] = r["notes"].replace("[2026-12-19 P]", "[2026-12-21 P]")
    SC.append(r)
W.extend(SC)
EN = work("sgp-1881-ecoles-normales-programme",
          "Programmes d'enseignement des écoles normales primaires (arrêté of 3 August 1881), histoire, deuxième année; read in Règlements et programmes d'études des écoles normales (Hachette 1886)",
          "Ministre de l'Instruction publique (Ferry)", "Règlements et programmes d'études des écoles normales d'instituteurs et d'institutrices", "1881",
          "", "", "no", "no ordinals", "", "none",
          "Les croisades. ... les communes et le pouvoir royal en France. — Louis VI. — Philippe-Auguste. — Saint Louis. — Philippe le Bel",
          "First national école normale programme with a history topic list after 1880 (the 1886 Hachette volume and the 1891 Organisation pédagogique, bpt6k70505631 p. 64, print the same list). "
          "'Les croisades' as one topic, no ordinal; 'huitième', 'septième', 'première croisade' give no hit. The 1866 école normale programme was not reached (Gallica search hit a bot check).",
          "https://gallica.bnf.fr/ark:/12148/bpt6k4235959c", how=GAL)
EN.update(place_publisher="Paris: Hachette (1886 printing)", pages="p. 52 (PAG_52)", verification_level="snippet", title_page_note="Hachette compilation of the official text; original Bulletin administratif printing not seen")
EN["notes"] = EN["notes"].replace("[2026-12-19 P]", "[2026-12-21 P]")
W.append(EN)

# 21 Dec 2026, second Gallica pass: Beaugé 1874 prints the military schools' admission programmes (page images viewed)
BEA = "https://gallica.bnf.fr/ark:/12148/bpt6k57898918"
GALIMG = "Gallica ContentSearch snippets and IIIF page images (f46, f117, f118) viewed in the built-in browser, 21 Dec 2026"
for wid, label, pg, enum, short, high, fam, quote, note in [
        ("sgp-1874-saint-cyr-admission-programme",
         "Programme d'admission à l'École spéciale militaire (Saint-Cyr), histoire, as printed in L. Beaugé, Les écoles militaires en France (1874)",
         "ch. VI, pp. 32-34", "no", "no crusades: history starts at the end of the Middle Ages", "", "none",
         "L'Europe et la France à la fin du moyen âge. — Divisions politiques.",
         "In 1874 the Saint-Cyr admission history begins with Louis XI; no crusade is asked. Beaugé's book has 'croisade' only in the écoles d'administration chapter (row sgp-1874-ecoles-administration-programme). Polytechnique (ch. VII) prints no history programme."),
        ("sgp-1874-ecoles-administration-programme",
         "Programme d'admission aux écoles d'administration militaire, 4° Histoire de France ('Extrait des programmes officiels de l'enseignement secondaire spécial'), in L. Beaugé, Les écoles militaires en France (1874)",
         "ch. XII, pp. 106-107", "partial", "E1 1, E3 3, C 4 ('Troisième et quatrième croisades'); Albigensian crusade and Saint Louis unnumbered", "4", "other",
         "La première croisade. — Godefroy de Bouillon, roi de Jérusalem. ... Troisième et quatrième croisades. — Prise de Constantinople par les Français et par les Vénitiens. (Villehardouin). — Croisade contre les Albigeois. — Saint-Louis.",
         "An extract of the 1866 enseignement spécial programme (sgp-1866-...), reused by the War Ministry for military-administration admission: the same ordinals carried into a second official exam."),
        ]:
    r = work(wid, label, "Ministère de la Guerre (printed by L. Beaugé)", "Les écoles militaires en France : manuel à l'usage des aspirants aux écoles militaires", "1874",
             "", "", enum, short, high, fam, quote, note, BEA, how=GALIMG)
    r.update(genre="Syllabus", place_publisher="Paris (Beaugé 1874)", pages=pg, verification_level="full_text",
             title_page_note="Beaugé's compilation of War Ministry texts; original Journal militaire officiel printing not seen")
    r["notes"] = r["notes"].replace("[2026-12-19 P]", "[2026-12-21 P]")
    W.append(r)

M = "main"
# (work, referent, type, ordinal, phrase, locator, extra)
CL = [
    ("sgp-1874-ecoles-administration-programme", "E1", "ordinal", "1", "La première croisade. — Godefroy de Bouillon, roi de Jérusalem", "p. 107", {}),
    ("sgp-1874-ecoles-administration-programme", "E3", "ordinal", "3", "Troisième et quatrième croisades", "p. 107", {}),
    ("sgp-1874-ecoles-administration-programme", "C", "ordinal", "4", "Troisième et quatrième croisades. — Prise de Constantinople par les Français et par les Vénitiens", "p. 107", {}),
    ("sgp-1838-programme-classes-histoire", "E1", "ordinal", "1", "Histoire de la première croisade. -Royaume de Jérusalem ... 1095-1100", "p. 148, ch. IV §2", {}),
    ("sgp-1838-programme-classes-histoire", "E2", "ordinal", "2", "Seconde croisade. 1147-1149", "p. 148, ch. IV §2", {}),
    ("sgp-1838-programme-classes-histoire", "E3", "ordinal", "3", "Histoire de la troisième et de la quatrième croisade. ... 1189-1204", "p. 148, ch. IV §2", {}),
    ("sgp-1838-programme-classes-histoire", "C", "ordinal", "4", "Histoire de la troisième et de la quatrième croisade. -Royaume de Chypre. -Empire latin de Constantinople. 1189-1204", "p. 148, ch. IV §2", {}),
    ("sgp-1838-programme-classes-histoire", "D", "unnumbered", "", "Les quatre dernières croisades ... 1215-1291", "p. 149 (page image), ch. IV §2", {"notes": "one of 'les quatre dernières croisades'; with four numbered before it, fifth by position [Q:bundle=quatre dernières]"}),
    ("sgp-1838-programme-classes-histoire", "F", "unnumbered", "", "Les quatre dernières croisades ... 1215-1291", "p. 149 (page image), ch. IV §2", {"notes": "one of 'les quatre dernières croisades' [Q:bundle=quatre dernières]"}),
    ("sgp-1838-programme-classes-histoire", "L1", "unnumbered", "", "Les quatre dernières croisades ... 1215-1291", "p. 149 (page image), ch. IV §2", {"notes": "one of 'les quatre dernières croisades' [Q:bundle=quatre dernières]"}),
    ("sgp-1838-programme-classes-histoire", "L2", "unnumbered", "", "Les quatre dernières croisades ... 1215-1291", "p. 149 (page image), ch. IV §2", {"notes": "one of 'les quatre dernières croisades' [Q:bundle=quatre dernières]"}),
    ("sgp-1840-bac-lettres-programme", "E1", "ordinal", "1", "État de l'Europe à l'époque de la première croisade", "p. 160, Moyen Âge q. 14", {}),
    ("sgp-1840-bac-lettres-programme", "C", "ordinal", "4", "Importance de Venise dans la quatrième croisade", "p. 160, Moyen Âge q. 14", {}),
    ("sgp-1840-bac-lettres-programme", "L1", "unnumbered", "", "Croisades de Saint-Louis en Égypte et à Tunis", "p. 160, Moyen Âge q. 14", {}),
    ("sgp-1840-bac-lettres-programme", "L2", "unnumbered", "", "Croisades de Saint-Louis en Égypte et à Tunis", "p. 160, Moyen Âge q. 14", {}),
    ("sgp-1847-programme-enseignement-special", "E3", "ordinal", "3", "Philippe-Auguste, l'un des chefs de la troisième croisade", "p. 179", {}),
    ("sgp-1847-programme-enseignement-special", "C", "ordinal", "4", "Quatrième croisade ; empire français de Constantinople", "p. 179", {}),
    ("sgp-1847-programme-enseignement-special", "E1", "ordinal", "1", "Première croisade, fondation du royaume de Jérusalem par Godefroy de Bouillon", "p. 179", {}),
    ("sgp-1848-bac-lettres-programme", "E1", "ordinal", "1", "Première croisade, royaume de Jérusalem, ordres religieux et militaires", "p. 184, Moyen Âge q. 13", {}),
    ("sgp-1848-bac-lettres-programme", "E2", "ordinal", "2", "Seconde, troisième, quatrième croisade", "pp. 184-185, q. 13", {}),
    ("sgp-1848-bac-lettres-programme", "E3", "ordinal", "3", "Seconde, troisième, quatrième croisade", "pp. 184-185, q. 13", {}),
    ("sgp-1848-bac-lettres-programme", "C", "ordinal", "4", "Seconde, troisième, quatrième croisade ; empire français de Constantinople", "pp. 184-185, q. 13", {}),
    ("sgp-1848-bac-lettres-programme", "L1", "unnumbered", "", "Croisades de saint Louis", "p. 185, q. 13", {}),
    ("sgp-1848-bac-lettres-programme", "L2", "unnumbered", "", "Croisades de saint Louis", "p. 185, q. 13", {}),
    ("sgp-1849-bac-lettres-reglement", "E1", "ordinal", "1", "Première croisade, royaume de Jérusalem, ordres religieux et militaires", "p. 202, q. 10", {}),
    ("sgp-1849-bac-lettres-reglement", "E2", "ordinal", "2", "Seconde, troisième, quatrième croisade", "p. 202, q. 10", {}),
    ("sgp-1849-bac-lettres-reglement", "E3", "ordinal", "3", "Seconde, troisième, quatrième croisade", "p. 202, q. 10", {}),
    ("sgp-1849-bac-lettres-reglement", "C", "ordinal", "4", "Seconde, troisième, quatrième croisade", "p. 202, q. 10", {}),
    ("sgp-1849-bac-lettres-reglement", "L1", "unnumbered", "", "Croisades de saint Louis", "p. 202, q. 10", {}),
    ("sgp-1849-bac-lettres-reglement", "L2", "unnumbered", "", "Croisades de saint Louis", "p. 202, q. 10", {}),
    ("sgp-1852-programmes-lycees", "E1", "ordinal", "1", "11. -La première croisade (1095-1099)", "p. 216, classe de cinquième", {}),
    ("sgp-1852-programmes-lycees", "E2", "ordinal", "2", "Seconde croisade (1147)", "p. 216, classe de cinquième", {}),
    ("sgp-1852-programmes-lycees", "E3", "ordinal", "3", "La troisième croisade", "p. 216, classe de cinquième", {}),
    ("sgp-1852-programmes-lycees", "C", "ordinal", "4", "Quatrième croisade fondation d'un empire français à Constantinople", "p. 216, classe de cinquième", {}),
    ("sgp-1852-programmes-lycees", "L1", "unnumbered", "", "Saint Louis ... -Ses deux croisades", "p. 226, classe de seconde", {}),
    ("sgp-1852-programmes-lycees", "L2", "unnumbered", "", "Saint Louis ... -Ses deux croisades", "p. 226, classe de seconde", {}),
    ("sgp-1852-bac-sciences-programme", "E1", "ordinal", "1", "La première croisade et le royaume chrétien de Jérusalem", "p. 239, q. 29", {}),
    ("sgp-1852-bac-sciences-programme", "L1", "unnumbered", "", "Saint Louis. ... -Ses deux croisades", "p. 239, q. 32", {}),
    ("sgp-1852-bac-sciences-programme", "L2", "unnumbered", "", "Saint Louis. ... -Ses deux croisades", "p. 239, q. 32", {}),
    ("sgp-1857-bac-sciences-reglement", "L1", "unnumbered", "", "Les Croisades. -Royaume chrétien de Jérusalem. -Expéditions de Saint Louis.", "p. 264, q. 7", {}),
    ("sgp-1857-bac-sciences-reglement", "L2", "unnumbered", "", "Les Croisades. -Royaume chrétien de Jérusalem. -Expéditions de Saint Louis.", "p. 264, q. 7", {}),
    ("sgp-1857-programmes-lycees", "E1", "ordinal", "1", "16. La première croisade.", "p. 269, classe de troisième", {}),
    ("sgp-1857-programmes-lycees", "E2", "ordinal", "2", "Louis VII. -La seconde croisade.", "p. 269", {}),
    ("sgp-1857-programmes-lycees", "E3", "ordinal", "3", "Philippe-Auguste et de Richard Cœur-de-Lion ; la troisième croisade", "p. 269", {}),
    ("sgp-1857-programmes-lycees", "C", "ordinal", "4", "Innocent III et la quatrième croisade ; Venise", "p. 269", {}),
    ("sgp-1857-programmes-lycees", "L1", "relative", "1", "22. Saint Louis. ... -Sa première croisade.", "p. 269", {"notes": "first of Louis IX's crusades, not of the series"}),
    ("sgp-1857-programmes-lycees", "L2", "unnumbered", "", "23. ... -Dernière croisade de saint Louis.", "p. 270", {"notes": "'dernière' relative to Louis IX"}),
    ("sgp-1865-programmes-lycees", "E1", "ordinal", "1", "Première croisade.", "p. 312", {}),
    ("sgp-1865-programmes-lycees", "E2", "ordinal", "2", "Louis VII. -La seconde croisade.", "p. 312", {}),
    ("sgp-1865-programmes-lycees", "E3", "ordinal", "3", "Philippe-Auguste et Richard Cœur de Lion ; la troisième croisade", "p. 312", {}),
    ("sgp-1865-programmes-lycees", "C", "ordinal", "4", "Innocent III et la quatrième croisade ; Venise", "p. 312", {}),
    ("sgp-1865-programmes-lycees", "L1", "unnumbered", "", "Saint Louis. -Ses guerres, ses croisades, son gouvernement.", "p. 312", {}),
    ("sgp-1865-programmes-lycees", "L2", "unnumbered", "", "Saint Louis. -Ses guerres, ses croisades, son gouvernement.", "p. 312", {}),
    ("sgp-1866-programmes-enseignement-special", "E1", "ordinal", "1", "4. La première croisade. -Oppression des chrétiens d'Orient", "p. 319", {}),
    ("sgp-1866-programmes-enseignement-special", "E3", "ordinal", "3", "8. Troisième et quatrième croisades.", "p. 323", {}),
    ("sgp-1866-programmes-enseignement-special", "C", "ordinal", "4", "8. Troisième et quatrième croisades. -Prise de Constantinople", "p. 323", {}),
    ("sgp-1866-programmes-enseignement-special", "L1", "unnumbered", "", "saint Louis à Damiette et à Tunis", "p. 319", {}),
    ("sgp-1866-programmes-enseignement-special", "L2", "unnumbered", "", "saint Louis à Damiette et à Tunis", "p. 319", {}),
]

CL += [
    ("sgp-1846-genouille-moyen-age", "E1", "ordinal", "1", "jusqu'à la fin de la première croisade", "snippet (archive.org fts)", {}),
    ("sgp-1846-genouille-moyen-age", "C", "ordinal", "4", "CHAPITRE XXVI. De la quatrième croisade et de l'empire des Latins à Constantinople", "ch. XXVI, p. 192 (snippet, archive.org fts)", {}),
    ("sgp-1846-genouille-moyen-age", "D", "ordinal", "5", "l'honneur de commander la cinquième croisade. L'armée étant rassemblée, Honorius III", "snippet (archive.org fts)", {}),
]

STEMMA = [
    ("sgp-1849-bac-lettres-reglement", "sgp-1848-bac-lettres-programme", "documented", "Same question wording ('Première croisade, royaume de Jérusalem, ordres religieux et militaires. -Seconde, troisième, quatrième croisade. -Croisades de saint Louis')"),
    ("sgp-1865-programmes-lycees", "sgp-1857-programmes-lycees", "documented", "Same sequence and wording ('Innocent III et la quatrième croisade ; Venise')"),
    ("sgp-1848-bac-lettres-programme", "sgp-1840-bac-lettres-programme", "documented", "Revision ordered by the règlement of 2 Jan 1847 of the 1840 programme"),
    ("sgp-1832-saint-cyr-admission-programme", "sgp-1830-saint-cyr-admission-programme", "documented", "Same history requirement ('l'histoire ancienne jusqu'à la destruction de l'empire d'Occident'); yearly reissue of the instruction"),
    ("sgp-1874-ecoles-administration-programme", "sgp-1866-programmes-enseignement-special", "documented", "Headed 'Extrait des programmes officiels de l'enseignement secondaire spécial'; same wording ('Troisième et quatrième croisades. — Prise de Constantinople ... (Villehardouin)')"),
    ("sgp-1874-saint-cyr-admission-programme", "sgp-1830-saint-cyr-admission-programme", "inferred", "Successor programme of the same examination; history range moved from antiquity to modern times"),
    ("sgp-1846-genouille-moyen-age", "sgp-1838-programme-classes-histoire", "documented", "Section heading 'Histoire des quatre dernières croisades' repeats the 1838 programme; the book fills the fifth (1217)"),
    ("sg-1859-chevallier-moyen-age", "sgp-1838-programme-classes-histoire", "documented", "Heading 'III. Les quatre dernières croisades. — La cinquième croisade (1217-1221)' (archive.org bub_gb_FYkBAAAAQAAJ, histoiredumoyen00chevgoog; fts snippets 20 Dec 2026)"),
    ("1861-victor-duruy", "sgp-1838-programme-classes-histoire", "documented", "French text heading 'Les quatre dernières croisades en Orient; les Mongols de Tchinghis-Khan' (archive.org histoiredumoyen00durugoog, 1861; same in the 1864, 1890 and 1896 issues; fts snippets 20 Dec 2026)"),
]

WA = [(w["work_id"], "GX05" if w["work_id"] == "sgp-1846-genouille-moyen-age" else "GP01", "programme", "school", "none_stated", "Université / Ministère de l'Instruction publique", "official programmes", "") for w in W]

FRAME_UPDATE = {
    "GP01": dict(work="Programmes d'histoire and baccalauréat programmes, 1820-1880 (all texts printed in Marchand t. 1)",
                 editions_targeted="1820-1880 texts in Marchand t. 1 (and 1882-1902 checked in passing)",
                 where_available="Marchand, Textes officiels t. 1 (INRP 2000), Persée inrp_0000-0000_2000_ant_8_1, full text",
                 existing_work_ids=";".join(w["work_id"] for w in W), status="read",
                 notes="Read 19 Dec 2026 (all 773 pages searched for 'croisad'). Highest explicit ordinal in any official text after 1820: 4. 1838 implies eight ('les quatre dernières croisades'). The 1820 programme (sb-1820-...) and the 1821 question table as printed 1826 (sb-1826-...) are coded in Strand B.",
                 read_plan="full"),
}
FRAME_NEW = [
    ("GP02", "g_prog", "Université royale de France (printed by Brunot-Labbe)", "Questions sur l'histoire ancienne, l'histoire romaine, l'histoire du moyen âge, l'histoire moderne",
     "1822 (BnF G-31078, 44 p.); 1823 (BnF 16-G-434, 48 p.)", "French", "programme", "BnF only (CCFr 19 Dec 2026: no other copy; not digitized)", "sb-1826-hubert-tableau-questions-bac",
     "not_reached", "Probably the first printing of the 1821 baccalauréat question table. Needs BnF reproduction order or the Tolbiac reading room.", "1", "check"),
    ("GP03", "g_prog", "A. Trognon and C.-O. Desmichels", "Tableau sommaire pour servir à l'enseignement de l'histoire moderne, 2e éd. revue, corrigée et augmentée (Paris: L. Colas)",
     "title-page date 1821 per catalogues (registered Bibliographie de la France 26 Oct 1822, no. 4729)", "French", "programme",
     "CCFr Base Patrimoine (19 Dec 2026): Grenoble BM J.5046 (67 p.); La Rochelle médiathèque 19257 C (68 p.); Rochefort médiathèque 1538. Not in BnF, SUDOC or digitized",
     "", "not_reached", "Found 19 Dec 2026. Ask Grenoble or La Rochelle for a scan of the crusade pages (if the modern-history course starts after them, a scan of the contents is enough).", "1", "check"),
    ("GX05", "g_exam", "Textbooks written to the programmes, 1838-1880", "Genouille 1846 and books whose headings repeat 'les quatre dernières croisades' (Chevallier 1859, Duruy 1861-96)",
     "1838-1880", "French", "school", "archive.org full text", "sgp-1846-genouille-moyen-age;sg-1859-chevallier-moyen-age;1861-victor-duruy", "partial",
     "archive.org fts for 'quatre dernières croisades' (20 Dec 2026): 24 hits; the school books are Genouille 1846, Chevallier 1859, Duruy 1861/1864/1890/1896; Rendu's Code universitaire 1846 reprints the programme", "1", "full"),
    ("GP04", "g_prog", "Ministère de la Guerre; Ministère de l'Instruction publique", "Other official history examinations: Saint-Cyr and Polytechnique admission, écoles normales primaires, brevet",
     "1820-1880", "French", "programme", "Gallica (newspaper printings, Hachette compilations); archive.org full text; Barnard, Military Schools (1872, Gutenberg 44443)", "sgp-1830-saint-cyr-admission-programme;sgp-1832-saint-cyr-admission-programme;sgp-1874-saint-cyr-admission-programme;sgp-1874-ecoles-administration-programme;sgp-1881-ecoles-normales-programme", "partial", "Outside Marchand. 20 Dec 2026: Barnard (English summary of French programmes) gives Polytechnique history only as 'Europe from the Roman Empire to the accession of Louis XVI'; archive.org fts for Saint-Cyr and école normale programmes with croisade(s) found only catalogues and reviews. 21 Dec 2026 (Gallica): Saint-Cyr 1830 and 1832 stop history at 476 (no crusades); école normale programme 1881 has ‘Les croisades’ unnumbered. Second pass: Beaugé 1874 prints Saint-Cyr (history from Louis XI, no crusades), Polytechnique (no history) and the écoles d’administration (extract of the 1866 enseignement spécial programme, E1 1 E3 3 C 4). Not reached: Saint-Cyr 1852-53 texts (two further searches, 21 Dec evening, found no printing), école normale 1866, brevet. Closed 21 Dec on John’s choice: Gallica put a bot check on every search", "2", "check"),
]

LOG = [
    ("Persée (built-in browser)", "Marchand, Textes officiels t. 1: text layer of all pages, regex 'croisad'", "1795-1914 texts", "63 passages on 38 pages", "all", "; ".join(w["work_id"] for w in W)),
    ("CCFr (built-in browser, quick search)", "tableau sommaire histoire moderne Trognon", "", "4 (Base Patrimoine)", "4", "none (frame GP03: 2e éd. 1821, three municipal copies)"),
    ("CCFr (built-in browser, quick search)", "Questions sur l'histoire ancienne Brunot-Labbe", "", "3 (BnF-CG 2, Base Patrimoine 1 unrelated)", "3", "none (frame GP02: BnF copies only)"),
    ("archive.org full text (fts, WebFetch)", '"quatre dernières croisades"', "", "24", "24", "sgp-1846-genouille-moyen-age; stemma rows for Chevallier 1859 and Duruy 1861"),
    ("archive.org full text (fts, WebFetch)", '"école spéciale militaire" AND programme AND croisades; Saint-Cyr AND programme AND "quatrième croisade"', "", "50; 9", "all", "none"),
    ("archive.org full text (fts, WebFetch)", '"écoles normales primaires" AND programme AND croisades', "", "50+", "50", "none (catalogues only)"),
    ("Project Gutenberg 44443 (Barnard, Military Schools, 1872)", "crusade(s); history admission programmes", "", "0", "full text", "none"),
    ("Gallica (built-in browser, homepage form)", '"connaissances exigées pour l\'admission à l\'école spéciale militaire"', "", "52", "30 (pp. 1-2)", "sgp-1830-saint-cyr-admission-programme; sgp-1832-saint-cyr-admission-programme"),
    ("Gallica ContentSearch (per document)", "croisade; histoire; Occident in bpt6k44257238, bpt6k5361563x; croisade in Delalain/Hachette Programmes officiels 1854-69", "", "0 crusade hits in Saint-Cyr texts", "9 documents", "none beyond the two Saint-Cyr rows"),
    ("Gallica (built-in browser, homepage form)", '"programme" "écoles normales primaires" "les croisades"', "", "607", "15", "sgp-1881-ecoles-normales-programme"),
    ("Gallica (built-in browser, homepage form)", '"école spéciale militaire" "programme" "croisades"', "", "1098", "15", "sgp-1874-saint-cyr-admission-programme; sgp-1874-ecoles-administration-programme"),
    ("Gallica (built-in browser, homepage form)", '"brevet de capacité" "programme" "les croisades"', "", "688", "15", "none (dictionaries and arithmetic books)"),
    ("WorldCat", 'ti:"tableau sommaire" au:Trognon', "", "not read", "0", "terms-of-use gate not accepted"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
byid = {w["work_id"]: w for w in works}
for w in W:
    if w["work_id"] in have:  # rows owned by this script: refresh their coded fields (slots are rederived)
        byid[w["work_id"]].update(w)
        continue
    row = {c: "" for c in wcols}
    row.update(w)
    row["checked_on"] = TODAY
    works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("phrase", ""))
existing = {key(c) for c in claims}
used = {int(c["claim_id"][1:]) for c in claims}
nxt = FIRST_CLAIM
byk = {key(c): c for c in claims}
def loc_for(wid, loc):  # Marchand only for the Persée texts; other sources cite the work itself
    w = WV[wid]
    return f"{MAR}, {loc}" if "persee.fr" in w["url"] else f"{w['work']} ({w['year_label']}), {loc}"
for wid, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, M, ref, ctype, ordinal, phrase)
    if k in existing:
        if k in byk:
            byk[k]["locator"] = loc_for(wid, loc)
        continue
    while nxt in used:
        nxt += 1
    assert nxt <= LAST_CLAIM, "claim id range exhausted"
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=M, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase,
             locator=loc_for(wid, loc), evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    existing.add(k)
    used.add(nxt)
write(DATA / "claims.csv", ccols, claims)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"]) for r in st}
for ch, pw, basis, ev in STEMMA:
    if (ch, pw) not in sk:
        row = {c: "" for c in sc}
        row.update(child_work_id=ch, parent_work_id=pw, basis=basis, evidence=ev)
        st.append(row)
write(DATA / "stemma.csv", sc, st)

SG = DATA / "strand_g"
fcols, frows = read(SG / "frame.csv")
fid = {r["frame_id"]: r for r in frows}
for k, upd in FRAME_UPDATE.items():
    fid[k].update(upd)
for r in FRAME_NEW:
    if r[0] not in fid:
        frows.append(dict(zip(fcols, r)))
    else:
        fid[r[0]].update(dict(zip(fcols, r)))
write(SG / "frame.csv", fcols, frows)

acols, arows = read(SG / "work_attrs.csv")
ah = {r["work_id"] for r in arows}
for r in WA:
    if r[0] not in ah:
        arows.append(dict(zip(acols, r)))
write(SG / "work_attrs.csv", acols, arows)

lc, log = read(DATA / "search_log.csv")
lh = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in lh:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works,", len(claims), "claims")
