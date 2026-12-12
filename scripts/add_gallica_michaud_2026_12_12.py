"""12 December 2026: the Gallica sweep (notes/findings/2026-12-12-gallica-sweep.md) and Michaud's editions
(notes/findings/2026-12-04-michaud-editions.md).

Gallica was read in the built-in browser of the Claude desktop app (texteBrut pages after a human check; IIIF page images
with no check). Michaud items were read on archive.org djvu text on 4 December; the leaf locators below were recovered on
12 December with archive.org's in-book search (fulltext/inside.php). Current schema: no referents layer, so qualifiers and
groupings go into the claim notes in the fixed tags of Strand F ([Q:...], [R:...], [W:...]).

Rerunnable: rows already present are skipped, and notes are tagged [2026-12-12] so they are not appended twice.
Then run derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-12", "Claude"
TAG = "[2026-12-12]"
G = lambda ark: f"https://gallica.bnf.fr/ark:/12148/{ark}"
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


GTB = "Gallica texteBrut (built-in browser, human check by John)"
GIM = "Gallica IIIF page images (built-in browser)"
ALB = "Albigensian crusade (from 1209), against the Patarins / Cathars"

# ---------------------------------------------------------------- works
WORKS = [
    # Strand C on Gallica (1700-1822)
    dict(work_id="sc-1788-grillet-elements-chronologie", label="[Jean-Louis] Grillet, Éléments de chronologie et de géographie adaptés à l'histoire des Princes de la Royale Maison de Savoie (1788)",
         author="Grillet (Gallica record has no creator field; Jean-Louis Grillet, attribution not checked)", work="Éléments de chronologie et de géographie adaptés à l'histoire des Princes de la Royale Maison de Savoie",
         year_label="1788", year_sort="1788", language="French", tradition="Italy", genre="Chronology", census_frame="strand_c_gallica", enumerates="partial",
         numbering_shorthand="C 5, L1 7, L2 8", highest_ordinal="8", scheme_family="moreri_eight", signature_match="no", how_verified=GTB, url=G("bpt6k6580244g"),
         verification_level="full_text", title_page_checked="no", title_page_note="Title and date from the Gallica IIIF manifest", research_pass="strand_c",
         notes="Moréri eight (C 5 for 1202, L1 7, L2 8). Savoy imprint (Turin, not checked). The phrases were not transcribed in the sweep note; locators not recorded."),
    dict(work_id="sc-1807-koch-tableau-t1", label="Christophe-Guillaume Koch, Tableau des révolutions de l'Europe, t. 1 (1807)", author="Christophe-Guillaume Koch",
         work="Tableau des révolutions de l'Europe, depuis le bouleversement de l'Empire romain en Occident jusqu'à nos jours", edition="nouvelle édition (Paris, 1807-1813)", year_label="1807", year_sort="1807",
         volume="1", language="French", tradition="France", genre="History", census_frame="strand_c_gallica", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7 'septième et dernière'; Tunis unnumbered",
         highest_ordinal="7", scheme_family="near_modern", signature_match="near_modern", differing_slots="L1 last; L2 unnumbered", how_verified=GTB, url=G("bpt6k9822629g"), verification_level="full_text",
         title_page_checked="no", title_page_note="Title and date (1807-1813 set) from the Gallica IIIF manifest", research_pass="strand_c",
         notes="Koch seven, as in the 1771 first edition (sb-1771-koch-tableau): 'Quatrième grande croisade' for 1202-04, D 5 under Andrew, F 6 1228, 1248 'septième et dernière croisade'; Tunis not numbered."),
    dict(work_id="sc-1814-koch-tableau-t1", label="Christophe-Guillaume Koch, Tableau des révolutions de l'Europe, t. 1 (1814)", author="Christophe-Guillaume Koch",
         work="Tableau des révolutions de l'Europe, depuis le bouleversement de l'Empire romain en Occident jusqu'à nos jours", year_label="1814", year_sort="1814", volume="1", language="French",
         tradition="France", genre="History", census_frame="strand_c_gallica", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7 'septième et dernière grande croisade'", highest_ordinal="7",
         scheme_family="near_modern", signature_match="near_modern", differing_slots="L1 last; L2 unnumbered", how_verified=GTB, url=G("bpt6k1042961p"), verification_level="full_text",
         title_page_checked="no", title_page_note="Date from the Gallica IIIF manifest", research_pass="strand_c",
         notes="The same count as the 1807 edition ('septième et dernière grande croisade'). Only the last phrase was transcribed; C, D, F coded from the sweep note's statement that the text is the same."),
    dict(work_id="sc-1807-sismondi-republiques-t2", label="J.-C.-L. Simonde de Sismondi, Histoire des républiques italiennes du moyen âge, t. 2 (1807)", author="J.-C.-L. Simonde de Sismondi",
         work="Histoire des républiques italiennes du moyen âge", year_label="1807 (set 1807-1809)", year_sort="1807", volume="2", language="French", tradition="France", genre="History",
         census_frame="strand_c_gallica", enumerates="partial", numbering_shorthand="C 4; D 5 reported ('quelques historiens')", highest_ordinal="4", scheme_family="other", signature_match="no",
         how_verified=GTB, url=G("bpt6k49978c"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="C 'quatrième'; Damietta / Andrew II as what 'quelques historiens appellent cinquième croisade'. In 1807 the Koch fifth is one reckoning among several, not Sismondi's own."),
    dict(work_id="sc-1823-sismondi-histoire-francais-t6", label="J.-C.-L. Simonde de Sismondi, Histoire des Français, t. VI (1179-1226)", author="J.-C.-L. Simonde de Sismondi",
         work="Histoire des Français", year_label="1823? (Gallica dates the set 1821-1844; vol. VI not checked)", year_sort="1823", volume="6", language="French", tradition="France", genre="History",
         census_frame="strand_c_gallica", enumerates="partial", numbering_shorthand="C 4, D 5", highest_ordinal="5", scheme_family="other", signature_match="no", how_verified=GTB, url=G("bpt6k6140319p"),
         verification_level="full_text", title_page_checked="no", title_page_note="Volume date not checked; it decides whether this is before or after Desmichels (Dec 1822)", research_pass="strand_c",
         notes="C 'quatrième croisade', D 'cinquième croisade' (1217-21). The volume ends in 1226 and reaches no slot past 5. Partial Koch."),
    dict(work_id="sc-1807-goffaux-epoques", label="Goffaux, Époques principales (1807)", author="[F.-J.] Goffaux (attribution not checked)", work="Époques principales", year_label="1807", year_sort="1807",
         language="French", tradition="France", genre="School", census_frame="strand_c_gallica", enumerates="yes", numbering_shorthand="C 4, L1 5, L2 6", highest_ordinal="6", scheme_family="other",
         signature_match="no", differing_slots="L1,L2", how_verified=GTB, url=G("bpt6k9817174v"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Hénault six (C 4, L1 5, L2 6). Full title not recorded in the sweep note."),
    dict(work_id="sc-1782-condillac-cours-etude-t9", label="Condillac, Cours d'étude pour l'instruction du prince de Parme, t. 9 (1782)", author="Étienne Bonnot de Condillac",
         work="Cours d'étude pour l'instruction du prince de Parme", year_label="1782", year_sort="1782", volume="9", language="French", tradition="France", genre="School", census_frame="strand_c_gallica",
         enumerates="partial", numbering_shorthand="H6 4 (1195), C 5 (1201/02)", highest_ordinal="5", scheme_family="moreri_eight", signature_match="no", how_verified=GTB, url=G("bpt6k97619633"),
         verification_level="full_text", title_page_checked="no", research_pass="strand_c", notes="Moréri type: 'quatrième croisade' for 1195 under Henry VI, the fifth for 1201-02."),
    dict(work_id="sc-1821-segur-histoire-universelle-t9", label="Ségur, Histoire universelle, t. 9 (1821-22)", author="Louis-Philippe de Ségur", work="Histoire universelle", year_label="1821-22",
         year_sort="1821", volume="9", language="French", tradition="France", genre="History", census_frame="strand_c_gallica", enumerates="partial", numbering_shorthand="C 5 (1202)", highest_ordinal="5",
         scheme_family="moreri_eight", signature_match="no", how_verified=GTB, url=G("bpt6k98154852"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Moréri type in the last year before Desmichels: 'dans l'année 1202 on vit se former la cinquième croisade'."),
    dict(work_id="sc-1766-mehegan-tableau-t1", label="Guillaume-Alexandre de Méhégan, Tableau de l'histoire moderne, t. 1 (1766)", author="Guillaume-Alexandre de Méhégan",
         work="Tableau de l'histoire moderne depuis la chute de l'Empire d'Occident", year_label="1766", year_sort="1766", volume="1", language="French", tradition="France", genre="History",
         census_frame="strand_c_gallica", enumerates="partial", numbering_shorthand="5 Albigensian, D 6, L1+L2 7 'septième et dernière'", highest_ordinal="7", organized_by="running heads",
         scheme_family="other", signature_match="no", how_verified=GTB + "; running heads", url=G("bpt6k9815761p"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Running heads 'CINQUIEME CROISADE' for the crusade against the Patarins / Cathars (the Albigensian crusade), 'SIXIEME' for Damietta under the cardinal legate, 'SEPTIEME ET DERNIERE Croisade' for Louis IX, Tunis folded in. Frederick II has no number. Proposed family albigensian_fifth_seven (second witness: Masson 1804); coded 'other' until a third. Page numbers not recorded."),
    dict(work_id="sc-1804-masson-encyclopedie-enfans", label="Masson, Encyclopédie des enfans (1804)", author="Masson (attribution not checked)", work="Encyclopédie des enfans", year_label="1804", year_sort="1804",
         language="French", tradition="France", genre="School", census_frame="strand_c_gallica", enumerates="partial", numbering_shorthand="C 4 implied, 5 Albigensian, D 6, L1+L2 7 'la dernière'",
         highest_ordinal="7", scheme_family="other", signature_match="no", how_verified=GTB, url=G("bd6t5772975r"), verification_level="full_text", title_page_checked="no", research_pass="strand_c",
         notes="Méhégan's scheme in Méhégan's words: fourth implied for 1202-04 (not coded), fifth Albigensian, sixth Andrew / John of Brienne at Damietta, 'la dernière ... la septième' for Louis IX, both expeditions together. Second witness of the Albigensian-fifth seven."),
    # Strand E items
    dict(work_id="se-1744-henault-abrege-1st", label="[Charles-Jean-François Hénault], Nouvel abrégé chronologique de l'histoire de France, 1st ed. (1744)", author="Charles-Jean-François Hénault (anonymous)",
         work="Nouvel abrégé chronologique de l'histoire de France", edition="first edition", year_label="1744", year_sort="1744", place_publisher="Paris: Prault père", pages="pp. 104, 106, 116, 118",
         language="French", tradition="France", genre="Chronology", census_frame="e_chronology", enumerates="yes", numbering_shorthand="E3 3, C 4, L1 5, L2 6 ('sixième & dernière')", highest_ordinal="6",
         organized_by="chronological table", scheme_family="other", signature_match="no", differing_slots="L1,L2", how_verified=GIM + " (no OCR layer)", url=G("bpt6k1040545k"), verification_level="full_text",
         title_page_checked="no", research_pass="strand_e",
         notes="The Hénault six is complete in the first edition: moves its first date from 1746 (se-1746-henault-abrege) to 1744. The first and second were not transcribed from this edition."),
    dict(work_id="se-1768-millot-elemens-france-1st", label="Claude-François-Xavier Millot, Élémens de l'histoire de France, 1st ed., t. I (1768)", author="Claude-François-Xavier Millot",
         work="Élémens de l'histoire de France, depuis Clovis jusqu'à Louis XV", edition="first edition", year_label="1768 (Gallica date; the record's '1767-69' for the first edition to be checked on the title page)",
         year_sort="1768", place_publisher="Paris: Durand neveu", volume="1", language="French", tradition="France", genre="School", census_frame="e_school", enumerates="yes",
         numbering_shorthand="C 4, L1 5; Tunis unnumbered", highest_ordinal="5", scheme_family="other", signature_match="no", differing_slots="L1", how_verified=GTB, url=G("bpt6k9801212z"),
         verification_level="full_text", title_page_checked="no", research_pass="strand_e",
         notes="'une quatrieme croisade' with the margin 'Quatrième croisade. 1202', on the same page as the quotation '(VI Disc. sur l'Hist. Eccl.)' from Fleury; 'Cinquieme croisade' for Louis IX in 1248; Tunis unnumbered ('Ainsi finirent ces croisades'). Millot's C 4 and L1 5, and the Fleury citation beside them, are in the first edition: first date moves from 1771/73 to 1768. Page numbers not recorded (texteBrut)."),
    dict(work_id="se-1720-fleury-he-t18-paris", label="Claude Fleury, Histoire ecclésiastique, t. XVIII (Paris 1720 reissue)", author="Claude Fleury",
         work="Histoire ecclésiastique, tome XVIII, with the discourse on the crusades", edition="Paris reissue (quai des Augustins)", year_label="1720", year_sort="1720", place_publisher="Paris, quai des Augustins",
         volume="18", language="French", tradition="France", genre="Church history", census_frame="e_canon", enumerates="partial", numbering_shorthand="E1 1, E2 2, C 4; Tunis 'dernière', unnumbered",
         highest_ordinal="4", signature_match="no", how_verified=GTB, url=G("bpt6k9736929s"), verification_level="full_text", title_page_checked="no", research_pass="strand_e",
         notes="Same discourse as the Brussels 1716 copy (se-1716-fleury-discours-croisades), which stays the earliest dated witness. Not the first Paris printing of t. XVIII, which is not on Gallica under this search."),
    dict(work_id="se-1704-trevoux", label="Dictionnaire universel françois et latin (Trévoux), 1704", author="[Jesuits of Trévoux, after Furetière and Basnage]",
         work="Dictionnaire universel françois et latin (Trévoux)", edition="first edition", year_label="1704", year_sort="1704", place_publisher="Trévoux", pages="Gallica view f551", headword="CROISADE",
         language="French", tradition="France", genre="Reference", census_frame="e_reference_gaps", enumerates="no", numbering_shorthand="total 8; E1 1", highest_ordinal="1", scheme_family="stated_only",
         signature_match="no", quote="On compte 8. Croisades. La premiere Croisade fut concluë au Concile tenu à Clermont l'an 1095. sous le Pape Urbain II.", how_verified=GIM,
         url=G("bpt6k316297v") + "/f551", verification_level="full_text", title_page_checked="no", research_pass="strand_e",
         notes="Furetière's CROISADE text with the count added, then Peter the Hermit and crusades against heretics. The total of eight is in Trévoux by 1704; the one-sentence-per-slot list that Chambers translated in 1728 is not. So the list was added between 1704 and 1728 (1721 edition not reached)."),
    dict(work_id="se-1685-jurieu-prejuges", label="Pierre Jurieu, Préjugés légitimes contre le papisme, partie 2 (Amsterdam 1685)", author="Pierre Jurieu",
         work="Préjugés légitimes contre le papisme", year_label="1685 (Gallica date)", year_sort="1685", place_publisher="Amsterdam: H. Desbordes", volume="partie 2", language="French",
         tradition="France", genre="Other", census_frame="strand_e_sweep", enumerates="no", numbering_shorthand="total 8 (no list)", highest_ordinal="", scheme_family="stated_only", signature_match="no",
         quote="Dans l'espace de deux cens ans on fit huit Croisades qui dépeuplerent l'Europe de tout ce qu'elle avoit de plus noble & de plus grand.", how_verified=GTB, url=G("bpt6k9609692c"),
         verification_level="full_text", title_page_checked="no", research_pass="strand_e",
         notes="A bare total of eight in a Protestant polemic, with no list and no slots: four years before Moréri's numbered article (1689 Supplément) and nine before Corneille's 'Il y a eu huit Croisades' (1694). The convention of eight was current before Moréri gave it headings. Page not recovered (texteBrut has no page markers). Not the original of se-1687-jurieu-accomplishment: that is the English of L'accomplissement des prophéties (1686), a different book (the sweep note says otherwise; corrected here)."),
    # Strand F
    dict(work_id="sf-1518-mamerot-passages", label="Sébastien Mamerot, Les passages de oultremer (Paris: Michel Le Noir, 1518), table of chapters", author="Sébastien Mamerot",
         work="Les passages de oultremer faitz par les Francoys", edition="Paris: Michel Le Noir, 1518 (partial print of the c. 1474 text)", year_label="1518", year_sort="1518",
         place_publisher="Paris: Michel Le Noir, rue Saint-Jacques, à l'Éléphant", pages="table of chapters, views f11-f19 (chs. i to about lxxxix)", language="French", tradition="France", genre="History",
         census_frame="f_sources", enumerates="no", scheme_family="none", signature_match="no", how_verified=GIM + " (no OCR layer); table only", url=G("bpt6k15114982"),
         verification_level="contents", title_page_checked="no", research_pass="strand_f",
         notes="The table numbers no passage: Godfrey (chs. 2-24), barons 'se croisèrent de rechief' (xxvi), Louis VII and the emperor (xxxv), Gregory's call (xlii), Baldwin of Flanders (xliv), Louis IX (xlv-lix), Tunis 'de rechief' (about lvii), Philip VI (lxvii), Constantinople 1453 (lxxxviii). The Third Crusade has no chapter of its own in the table. Body text and BnF fr. 5594 not checked."),
    # Michaud
    dict(work_id="1822-michaud-histoire-croisades", label="J.-F. Michaud, Histoire des croisades, vols. 4 and 7 (Paris 1822)", author="Joseph-François Michaud", work="Histoire des croisades",
         edition="first complete edition (vols. 4-7, 1822)", year_label="1822", year_sort="1822", place_publisher="Paris: L.-G. Michaud", volume="4; 7 (Bibliographie)",
         pages="vol. 4 leaves 15, 58, 341; vol. 7 leaves 46, 52, 62, 73, 83", language="French", tradition="France", genre="History", census_frame="michaud_editions", enumerates="yes",
         numbering_shorthand="H6 4, C 5, D+F+B 6, L1 7, L2 8", highest_ordinal="8", organized_by="running heads (vol. 4); bibliography headings (vol. 7)", scheme_family="moreri_eight", signature_match="no",
         differing_slots="fourth, fifth, sixth", how_verified="archive.org djvu text (browser, 4 Dec); leaves located by in-book search (12 Dec); page images not viewed",
         url=IA("histoiredescroi08michgoog") + " ; " + IA("histoiredescrois07mich"), verification_level="full_text", title_page_checked="no", research_pass="michaud_editions",
         notes="Michaud's own count: Henry VI fourth, 1202-04 fifth, one Sixth of 'près de trente ans' (Damietta, Frederick II, Thibaut), Louis IX's crusades seventh and eighth. Vol. 4 is archive.org histoiredescroi08michgoog (catalogued '4'); vol. 7 is histoiredescrois07mich. The Latin empire is 'fondé par la sixième croisade' once (vol. 4 leaf 58): a slip, coded as aside. See notes/findings/2026-12-04-michaud-editions.md."),
    dict(work_id="1849-michaud-furne-jouvet", label="J.-F. Michaud, Histoire des croisades, nouvelle édition (Paris: Furne, Jouvet, 1849)", author="Joseph-François Michaud (posthumous editor not identified; Huillard-Bréholles attribution unverified)",
         work="Histoire des croisades", edition="Nouv. éd. faite d'après les derniers travaux et les dernières intentions de l'auteur", year_label="1849 (reprinted 1854, 1856, 1867)", year_sort="1849",
         place_publisher="Paris: Furne, Jouvet", volume="3; 4 (index)", pages="vol. 4 index leaves 477-478; vol. 3 leaves 54, 61", language="French", tradition="France", genre="History",
         census_frame="michaud_editions", enumerates="yes", numbering_shorthand="main (apparatus): H6 4, C 5, CH+D 6, F+B 7, L1+L2+E 8; alt (body): D+F+B 6", highest_ordinal="8",
         organized_by="editor's summaries, book headings and index", scheme_family="other", signature_match="no", differing_slots="fourth, fifth, sixth, seventh, eighth",
         how_verified="archive.org djvu text (browser, 4 Dec); leaves located by in-book search (12 Dec)", url=IA("histoiredescrois04mich") + " ; " + IA("histoiredescrois03mich"),
         verification_level="full_text", title_page_checked="no", research_pass="michaud_editions",
         notes="A third eight, made in 1849: the editor's apparatus keeps eight and Henry VI fourth but refills the slots (Children's Crusade and Damietta sixth, Frederick and the Barons seventh, both Louis IX crusades with Edward eighth). The body still has the Sixth of 'près de trente ans' (alt count). The 1877 Doré edition repeats the index for the Fifth and Sixth."),
    dict(work_id="1831-michaud-ungewitter-de", label="J.-F. Michaud, Geschichte der Kreuzzüge, tr. Ungewitter, vol. 3 (1831)", author="Joseph-François Michaud; tr. F. H. Ungewitter",
         work="Geschichte der Kreuzzüge", edition="German translation (Quedlinburg: Basse, 1831-32)", year_label="1831-32", year_sort="1831", place_publisher="Quedlinburg and Leipzig: G. Basse", volume="3",
         pages="vol. 3 leaf 212", language="German", tradition="Germany", genre="History", census_frame="michaud_editions", enumerates="partial", numbering_shorthand="H6 4, C 5", highest_ordinal="5",
         scheme_family="moreri_eight", signature_match="no", how_verified="archive.org djvu text (browser, 4 Dec; leaf by in-book search 12 Dec)", url=IA("11249135bsb"), verification_level="full_text",
         title_page_checked="no", research_pass="michaud_editions", notes="Translation: not evidence for the French. Only the Fourth and Fifth were seen. [W:translates=1822-michaud-histoire-croisades]"),
]

# ---------------------------------------------------------------- claims
# (work, count, exp, type, ordinal, phrase, locator, extra)
CL = [
    ("sc-1788-grillet-elements-chronologie", "main", "C", "ordinal", "5", "", "Gallica texteBrut; phrase and page not transcribed", {"notes": "1202"}),
    ("sc-1788-grillet-elements-chronologie", "main", "L1", "ordinal", "7", "", "Gallica texteBrut; phrase and page not transcribed", {}),
    ("sc-1788-grillet-elements-chronologie", "main", "L2", "ordinal", "8", "", "Gallica texteBrut; phrase and page not transcribed", {}),
    ("sc-1807-koch-tableau-t1", "main", "C", "ordinal", "4", "Quatrième grande croisade", "Gallica texteBrut, page not recorded", {}),
    ("sc-1807-koch-tableau-t1", "main", "D", "ordinal", "5", "", "Gallica texteBrut, page not recorded", {"notes": "1217, under Andrew II"}),
    ("sc-1807-koch-tableau-t1", "main", "F", "ordinal", "6", "", "Gallica texteBrut, page not recorded", {"notes": "1228"}),
    ("sc-1807-koch-tableau-t1", "main", "L1", "ordinal", "7", "septième et dernière croisade", "Gallica texteBrut, page not recorded", {"label": "last"}),
    ("sc-1807-koch-tableau-t1", "main", "L2", "unnumbered", "", "", "Gallica texteBrut, page not recorded", {"notes": "Tunis not numbered"}),
    ("sc-1814-koch-tableau-t1", "main", "C", "ordinal", "4", "", "as the 1807 text", {"notes": "coded from the sweep note: 'the same' as 1807"}),
    ("sc-1814-koch-tableau-t1", "main", "D", "ordinal", "5", "", "as the 1807 text", {"notes": "coded from the sweep note: 'the same' as 1807"}),
    ("sc-1814-koch-tableau-t1", "main", "F", "ordinal", "6", "", "as the 1807 text", {"notes": "coded from the sweep note: 'the same' as 1807"}),
    ("sc-1814-koch-tableau-t1", "main", "L1", "ordinal", "7", "septième et dernière grande croisade", "Gallica texteBrut, page not recorded", {"label": "last"}),
    ("sc-1807-sismondi-republiques-t2", "main", "C", "ordinal", "4", "quatrième", "Gallica texteBrut, page not recorded", {}),
    ("sc-1807-sismondi-republiques-t2", "reported", "D", "ordinal", "5", "quelques historiens appellent cinquième croisade", "Gallica texteBrut, page not recorded", {"notes": "attributed to others; Sismondi's own count gives D no number here"}),
    ("sc-1823-sismondi-histoire-francais-t6", "main", "C", "ordinal", "4", "quatrième croisade", "Gallica texteBrut, page not recorded", {}),
    ("sc-1823-sismondi-histoire-francais-t6", "main", "D", "ordinal", "5", "cinquième croisade", "Gallica texteBrut, page not recorded", {"notes": "1217-21"}),
    ("sc-1807-goffaux-epoques", "main", "C", "ordinal", "4", "", "Gallica texteBrut, page not recorded", {}),
    ("sc-1807-goffaux-epoques", "main", "L1", "ordinal", "5", "", "Gallica texteBrut, page not recorded", {}),
    ("sc-1807-goffaux-epoques", "main", "L2", "ordinal", "6", "", "Gallica texteBrut, page not recorded", {}),
    ("sc-1782-condillac-cours-etude-t9", "main", "H6", "ordinal", "4", "quatrième croisade", "Gallica texteBrut, page not recorded", {"notes": "1195, under Henry VI"}),
    ("sc-1782-condillac-cours-etude-t9", "main", "C", "ordinal", "5", "", "Gallica texteBrut, page not recorded", {"notes": "1201/02"}),
    ("sc-1821-segur-histoire-universelle-t9", "main", "C", "ordinal", "5", "dans l'année 1202 on vit se former la cinquième croisade", "Gallica texteBrut, page not recorded", {}),
    ("sc-1766-mehegan-tableau-t1", "main", "", "ordinal", "5", "CINQUIEME CROISADE", "running head, page not recorded", {"referent_text": ALB, "notes": "[R:target=heretics] the crusade against heretics numbered in the eastern series"}),
    ("sc-1766-mehegan-tableau-t1", "main", "D", "ordinal", "6", "SIXIEME CROISADE", "running head, page not recorded", {"notes": "Damietta under the cardinal legate"}),
    ("sc-1766-mehegan-tableau-t1", "main", "L1", "ordinal", "7", "SEPTIEME ET DERNIERE Croisade", "running head, page not recorded", {"label": "last", "shared_with": "L2", "notes": "[R:comprises=L1+L2] Tunis folded into the seventh"}),
    ("sc-1766-mehegan-tableau-t1", "main", "L2", "ordinal", "7", "SEPTIEME ET DERNIERE Croisade", "running head, page not recorded", {"label": "last", "shared_with": "L1", "notes": "[R:comprises=L1+L2]"}),
    ("sc-1804-masson-encyclopedie-enfans", "main", "", "ordinal", "5", "", "Gallica texteBrut, page not recorded", {"referent_text": ALB, "notes": "[R:target=heretics] Méhégan's scheme in his words; the fourth (1202-04) is implied, not coded"}),
    ("sc-1804-masson-encyclopedie-enfans", "main", "D", "ordinal", "6", "", "Gallica texteBrut, page not recorded", {"notes": "Andrew II and John of Brienne at Damietta"}),
    ("sc-1804-masson-encyclopedie-enfans", "main", "L1", "ordinal", "7", "la dernière ... la septième", "Gallica texteBrut, page not recorded", {"label": "last", "shared_with": "L2", "notes": "[R:comprises=L1+L2] both of Louis IX's expeditions together"}),
    ("sc-1804-masson-encyclopedie-enfans", "main", "L2", "ordinal", "7", "la dernière ... la septième", "Gallica texteBrut, page not recorded", {"label": "last", "shared_with": "L1", "notes": "[R:comprises=L1+L2]"}),
    ("se-1744-henault-abrege-1st", "main", "E3", "ordinal", "3", "Philippe & Richard s'embarquent aussi pour la troisiéme Croisade", "p. 104 (1189-90)", {}),
    ("se-1744-henault-abrege-1st", "main", "C", "ordinal", "4", "Quatriéme Croisade; Thibaud Comte de Champagne, [Baudouin] Comte de Flandre ... vont à Constantinople", "p. 106 (1204-05)", {}),
    ("se-1744-henault-abrege-1st", "main", "L1", "ordinal", "5", "Cinquiéme Croisade. S. Louis part pour la Terre sainte", "p. 116 (1248)", {}),
    ("se-1744-henault-abrege-1st", "main", "L2", "ordinal", "6", "Sixiéme & derniere Croisade", "p. 118 (1269-70)", {"label": "last"}),
    ("se-1768-millot-elemens-france-1st", "main", "C", "ordinal", "4", "une quatrieme croisade", "t. I, 1202; margin 'Quatrième croisade. 1202'", {}),
    ("se-1768-millot-elemens-france-1st", "main", "L1", "ordinal", "5", "Cinquieme croisade", "t. I, 1248", {}),
    ("se-1768-millot-elemens-france-1st", "main", "L2", "unnumbered", "", "Ainsi finirent ces croisades", "t. I, 1270", {}),
    ("se-1720-fleury-he-t18-paris", "main", "E1", "ordinal", "1", "la premiere Croisade", "discourse on the crusades", {}),
    ("se-1720-fleury-he-t18-paris", "main", "E2", "ordinal", "2", "la seconde Croisade", "discourse on the crusades", {}),
    ("se-1720-fleury-he-t18-paris", "main", "C", "ordinal", "4", "ce qui arriva cinquante ans après à la quatriéme Croisade ... celle où les François entraînez par les Venitiens allèrent d'abord attaquer Zara", "discourse on the crusades", {}),
    ("se-1720-fleury-he-t18-paris", "main", "L2", "unnumbered", "", "La dernière Croisade qui eut son exécution fut celle où mourut S. Louis", "discourse on the crusades", {"label": "last"}),
    ("se-1704-trevoux", "main", "", "total", "8", "On compte 8. Croisades", "s.v. CROISADE, Gallica view f551", {"notes": "[R:slots=none] total without a list"}),
    ("se-1704-trevoux", "main", "E1", "ordinal", "1", "La premiere Croisade fut concluë au Concile tenu à Clermont l'an 1095. sous le Pape Urbain II.", "s.v. CROISADE, Gallica view f551", {}),
    ("se-1685-jurieu-prejuges", "main", "", "total", "8", "Dans l'espace de deux cens ans on fit huit Croisades", "partie 2; page not recovered (texteBrut)",
     {"notes": "[R:slots=none] bare total in a polemic, no list. The sweep note suggested count 'reported'; coded main because Jurieu states it in his own voice"}),
    # Michaud 1822
    ("1822-michaud-histoire-croisades", "main", "H6", "ordinal", "4", "Quatrième Croisade.", "vol. 7 (Bibliographie), leaf 46; also leaf 351 note 'la quatrième croisade sous Henri VI'", {}),
    ("1822-michaud-histoire-croisades", "main", "C", "ordinal", "5", "Cinquième Croisade.", "vol. 7 (Bibliographie), leaf 52", {}),
    ("1822-michaud-histoire-croisades", "main", "D", "ordinal", "6", "Sixième Croisade. — Expédition du roi de Hongrie. — Prise de Damiette.", "vol. 7 (Bibliographie), leaf 62", {"shared_with": "F;B", "notes": "[R:comprises=D+F+B] 'cette sixième croisade, qui renferme un espace de près de trente ans' (body text of later editions)"}),
    ("1822-michaud-histoire-croisades", "main", "F", "ordinal", "6", "Expédition de Frédéric II, ou suite de la sixième Croisade.", "vol. 7 (Bibliographie), leaf 73", {"shared_with": "D;B", "notes": "[R:comprises=D+F+B]"}),
    ("1822-michaud-histoire-croisades", "main", "B", "ordinal", "6", "Suite de la sixième Croisade. — Expédition de Thibaut, roi de Navarre", "vol. 7 (Bibliographie), leaf 83", {"shared_with": "D;F", "notes": "[R:comprises=D+F+B]"}),
    ("1822-michaud-histoire-croisades", "main", "L1", "ordinal", "7", "SEPTIÈME CROISADE.", "vol. 4, leaf 15 (book heading; running head 'SEPTIÈME CROISADE. LIVRE XIII')", {}),
    ("1822-michaud-histoire-croisades", "main", "L2", "ordinal", "8", "HUITIÈME CROISADE.", "vol. 4, leaf 341 (book heading; running head 'HUITIÈME CROISADE. LIVRE XV')", {}),
    ("1822-michaud-histoire-croisades", "aside", "C", "ordinal", "6", "cet empire latin, fondé par la sixième croisade", "vol. 4, leaf 58", {"notes": "slip: Michaud's own count makes 1202-04 the fifth; Robson keeps it ('the empire founded by the sixth crusade')"}),
    # Michaud 1849
    ("1849-michaud-furne-jouvet", "main", "H6", "ordinal", "4", "Quatrième croisade, prêchée par Célestin III, II, 181", "vol. 4, index, leaf 477", {}),
    ("1849-michaud-furne-jouvet", "main", "C", "ordinal", "5", "Cinquième croisade, provoquée par le pape Innocent III, II, 209", "vol. 4, index, leaf 477", {}),
    ("1849-michaud-furne-jouvet", "main", "CH", "ordinal", "6", "Sixième croisade : réunion de cinquante mille enfants, II, 358", "vol. 4, index, leaf 477", {"shared_with": "D", "notes": "[R:comprises=CH+D]"}),
    ("1849-michaud-furne-jouvet", "main", "D", "ordinal", "6", "Sixième croisade : réunion de cinquante mille enfants ... Damiette", "vol. 4, index, leaf 477", {"shared_with": "CH", "notes": "[R:comprises=CH+D]"}),
    ("1849-michaud-furne-jouvet", "main", "F", "ordinal", "7", "Septième croisade : Frédéric II, III, 1 et suiv.", "vol. 4, index, leaf 478", {"shared_with": "B", "notes": "[R:comprises=F+B]"}),
    ("1849-michaud-furne-jouvet", "main", "B", "ordinal", "7", "Septième croisade : Frédéric II ... Thibaut", "vol. 4, index, leaf 478", {"shared_with": "F", "notes": "[R:comprises=F+B] Barons placed by the 4 Dec reading of the editor's summaries"}),
    ("1849-michaud-furne-jouvet", "main", "L1", "ordinal", "8", "Huitième CROISADE : concile de Lyon, III, 74 ... Louis IX prend la croix", "vol. 4, index, leaf 478; vol. 3 leaf 61, Livre XIV heading 'Première croisade de saint Louis ... Huitième croisade'", {"shared_with": "L2;E", "notes": "[R:comprises=L1+L2+E]"}),
    ("1849-michaud-furne-jouvet", "main", "L2", "ordinal", "8", "Huitième croisade : ... seconde croisade de saint Louis", "vol. 4, index, leaf 478", {"shared_with": "L1;E", "notes": "[R:comprises=L1+L2+E]"}),
    ("1849-michaud-furne-jouvet", "main", "E", "ordinal", "8", "Huitième croisade : ... arrivée du prince Édouard", "vol. 4, index, leaf 478", {"shared_with": "L1;L2", "notes": "[R:comprises=L1+L2+E]"}),
    ("1849-michaud-furne-jouvet", "alt", "D", "ordinal", "6", "cette sixième croisade, qui renferme un espace de près de trente ans", "vol. 3, leaf 54", {"shared_with": "F;B", "notes": "Michaud's body text, contradicted by the editor's apparatus"}),
    ("1849-michaud-furne-jouvet", "alt", "F", "ordinal", "6", "cette sixième croisade, qui renferme un espace de près de trente ans", "vol. 3, leaf 54", {"shared_with": "D;B"}),
    ("1849-michaud-furne-jouvet", "alt", "B", "ordinal", "6", "cette sixième croisade, qui renferme un espace de près de trente ans", "vol. 3, leaf 54", {"shared_with": "D;F"}),
    ("1831-michaud-ungewitter-de", "main", "H6", "ordinal", "4", "Der vierte Kreuzzug, den wir eben berichten wollen", "vol. 3, leaf 212", {}),
    ("1831-michaud-ungewitter-de", "main", "C", "ordinal", "5", "", "not recorded (seen 4 Dec)", {}),
]

# Locators for existing claims that carried only work-level evidence
LOCATE = {
    "1852-michaud-trans-william-robson": {
        "H6": ("The Fourth Crusade, a.d. 1195-1198", "vol. 2 (historycrusades02michgoog), contents/index leaf 506"),
        "D": ("Andrew II., king of Hungary, engages in the sixth crusade, ii. 217, 224", "vol. 2, index leaf 496"),
        "L1": ("The Seventh Crusade, a.d. 1242-1245", "vol. 2, contents/index leaf 507"),
        "L2": ("The Eighth Crusade, a.d. 1255-1270", "vol. 2, contents/index leaf 508"),
    },
    "sb-1886-michaud-poujoulat-abrege": {
        "H6": ("Chap. XVIII. — Quatrième croisade. — Prédication de la croisade en Allemagne", "chapter head leaf 208; table leaf 432"),
        "D": ("Commencement de la sixième croisade. — Expédition d'André II, roi de Hongrie", "ch. XXIV, leaf 250; table leaf 432"),
        "F": ("Chap. XXVII. — Suite de la sixième croisade. — Préparatifs de Frédéric II", "ch. XXVII, leaf 271; table leaf 432"),
        "B": ("Chap. XXVIII. — Fin de la sixième croisade. — Expédition de Thibault", "ch. XXVIII; table leaf 432"),
        "L1": ("CONCILE DE LYON ET DÉPOSITION DE FRÉDÉRIC II — SEPTIÈME CROISADE", "ch. XXIX, leaf 285; table leaf 432"),
    },
}

CITES = [  # citing, cited_work, cited_agent, relation, note, evidence, confidence
    ("sc-1804-masson-encyclopedie-enfans", "sc-1766-mehegan-tableau-t1", "", "copies", "the Albigensian-fifth seven in Méhégan's wording", "Gallica texteBrut of both (12 Dec sweep)", "documented"),
    ("se-1746-henault-abrege", "se-1744-henault-abrege-1st", "", "revises", "second edition of the 1744 Nouvel abrégé; same slots", "title page of 1746 ('seconde édition'); 1744 page images", "documented"),
    ("se-1768-millot-elemens-france-1st", "se-1716-fleury-discours-croisades", "", "cites", "quotes Fleury's sixth discourse on the page where 1202 is called the fourth, as in 1773", "Gallica texteBrut: '(VI Disc. sur l'Hist. Eccl.)'", "documented"),
    ("se-1773-millot-elemens-france", "se-1768-millot-elemens-france-1st", "", "revises", "nouvelle édition of the 1768 first edition; same slots", "title pages ('nouvelle édition'); texts of both", "documented"),
    ("1849-michaud-furne-jouvet", "1822-michaud-histoire-croisades", "", "revises", "posthumous edition; body text kept, apparatus renumbered", "archive.org texts of both", "documented"),
    ("1831-michaud-ungewitter-de", "1822-michaud-histoire-croisades", "", "follows", "translation", "title page", "documented"),
    ("se-1687-jurieu-accomplishment", "se-1685-jurieu-prejuges", "", "same_author", "different books (Accomplissement des prophéties, 1686, vs Préjugés légitimes, 1685)", "titles", "documented"),
]

STEMMA = [("se-1704-trevoux", "sa-1690-furetiere", "", "", "documented", "Furetière's CROISADE text with 'On compte 8. Croisades' added; both read on Gallica page images (12 Dec)")]

AGENTS = [  # agent_id, name, kind, wikidata
    ("grillet-jean-louis", "Jean-Louis Grillet", "person", ""),
    ("sismondi-jean-charles-leonard-simonde-de", "Jean-Charles-Léonard Simonde de Sismondi", "person", ""),
    ("goffaux-francois-joseph", "François-Joseph Goffaux", "person", ""),
    ("condillac-etienne-bonnot-de", "Étienne Bonnot de Condillac", "person", ""),
    ("segur-louis-philippe-de", "Louis-Philippe de Ségur", "person", ""),
    ("mehegan-guillaume-alexandre-de", "Guillaume-Alexandre de Méhégan", "person", ""),
    ("masson", "Masson (author of the Encyclopédie des enfans)", "person", ""),
    ("mamerot-sebastien", "Sébastien Mamerot", "person", ""),
    ("ungewitter-franz-heinrich", "Franz Heinrich Ungewitter", "person", ""),
    ("henault-charles-jean-francois", "Charles-Jean-François Hénault", "person", ""),
    ("millot-claude-francois-xavier", "Claude-François-Xavier Millot", "person", ""),
    ("jurieu-pierre", "Pierre Jurieu", "person", ""),
]
WA = [  # work, agent, role, attribution
    ("sc-1788-grillet-elements-chronologie", "grillet-jean-louis", "author", "attributed"),
    ("sc-1807-koch-tableau-t1", "koch-christophe-guillaume", "author", "stated"),
    ("sc-1814-koch-tableau-t1", "koch-christophe-guillaume", "author", "stated"),
    ("sc-1807-sismondi-republiques-t2", "sismondi-jean-charles-leonard-simonde-de", "author", "stated"),
    ("sc-1823-sismondi-histoire-francais-t6", "sismondi-jean-charles-leonard-simonde-de", "author", "stated"),
    ("sc-1807-goffaux-epoques", "goffaux-francois-joseph", "author", "attributed"),
    ("sc-1782-condillac-cours-etude-t9", "condillac-etienne-bonnot-de", "author", "stated"),
    ("sc-1821-segur-histoire-universelle-t9", "segur-louis-philippe-de", "author", "stated"),
    ("sc-1766-mehegan-tableau-t1", "mehegan-guillaume-alexandre-de", "author", "stated"),
    ("sc-1804-masson-encyclopedie-enfans", "masson", "author", "attributed"),
    ("se-1744-henault-abrege-1st", "henault-charles-jean-francois", "author", "attributed"),
    ("se-1768-millot-elemens-france-1st", "millot-claude-francois-xavier", "author", "stated"),
    ("se-1720-fleury-he-t18-paris", "fleury-claude", "author", "stated"),
    ("se-1685-jurieu-prejuges", "jurieu-pierre", "author", "stated"),
    ("sf-1518-mamerot-passages", "mamerot-sebastien", "author", "stated"),
    ("1822-michaud-histoire-croisades", "michaud-joseph-francois", "author", "stated"),
    ("1849-michaud-furne-jouvet", "michaud-joseph-francois", "author", "stated"),
    ("1831-michaud-ungewitter-de", "michaud-joseph-francois", "author", "stated"),
    ("1831-michaud-ungewitter-de", "ungewitter-franz-heinrich", "translator", "attributed"),
]

LOG = [  # corpus, query, date_filter, hits, hits_examined, works_added
    ("Gallica (built-in browser, advanced search form)", "\"huitième croisade\" (exact phrase, full text)", "1700-1822", "6", "6", "none earlier than Desmichels; all Moréri eights or copies"),
    ("Gallica (built-in browser, advanced search form)", "\"cinquième croisade\" AND \"huitième croisade\"", "1700-1822", "3", "3", ""),
    ("Gallica (built-in browser, advanced search form)", "\"cinquième croisade\" AND huitième", "1700-1822", "42", "42 (snippets)", "Grillet 1788; Koch 1807, 1814; Sismondi 1807, VI; Goffaux 1807; Condillac 1782; Ségur 1821-22 (texteBrut). Fifth=1202: Moréri 1718, 1759, Corneille arts 1732, Dict. de marine 1744, Beauvais 1767, d'Éon 1774, Maître d'histoire 1776. Fifth=1248: Études convenables 1749, Hénault 1749, Chabrol 1784, Émerigon 1783, Enc. méthodique Histoire t. 2, Principes de l'administration 1787, Malisset 1803, Noël and Planche 1803, Mélanges 1808, Chantreau 1808, d'Aché 1809, Henry 1810 (snippet only, not entered)"),
    ("Gallica (built-in browser, advanced search form)", "\"huit croisades\" OR \"huitième et dernière croisade\"", "1700-1822", "6", "3", "Leveson 1764, Dict. des ordres religieux 1769, Étrennes du Parnasse 1770-90 not opened; Décembre-Alonnier misdated"),
    ("Gallica (built-in browser)", "author Desmichels, Trognon", "1815-1830", "8", "8", "only the 1820 Tableau sommaire programme (already in the record)"),
    ("Gallica (built-in browser)", "title \"questions sur l'histoire\" OR \"tableau sommaire\"", "1815-1830", "1", "1", "G-31078, Oct 1822 Tableau sommaire and 1823 Tableau chronologique not digitized"),
    ("Gallica (built-in browser)", "Mamerot, Les passages de oultremer (bpt6k15114982), table views f11-f19", "", "1", "1", "sf-1518-mamerot-passages (negative)"),
    ("Gallica (built-in browser)", "title \"scismes\" OR \"estat de l'eglise\"", "1500-1570", "", "", "Lemaire Traicté 1533 (bpt6k8717856w) opened, OCR unusable; nothing added"),
    ("Gallica (built-in browser, IIIF images and texteBrut)", "Hénault 1744; Millot 1768; Fleury t. XVIII 1720; Furetière 1690 f397; Trévoux 1704 f551; Jurieu 1685", "", "6", "6", "se-1744-henault-abrege-1st; se-1768-millot-elemens-france-1st; se-1720-fleury-he-t18-paris; se-1704-trevoux; se-1685-jurieu-prejuges"),
    ("archive.org advancedsearch and djvu text (browser, 4 Dec)", "creator Michaud, title croisades / crusades / Kreuzzüge; ordinals first to tenth + croisade/crusade/Kreuzzug", "", "78 items", "78", "1822-michaud-histoire-croisades; 1849-michaud-furne-jouvet; 1831-michaud-ungewitter-de (entered 12 Dec)"),
    ("archive.org in-book search (fulltext/inside.php, browser)", "Michaud 1822 vols. 4, 7; 1849 vols. 3, 4; Robson 1852 vol. 2; Mame 1886; Ungewitter 1831 vol. 3: ordinal + croisade/crusade/Kreuzzug", "", "", "", "leaf locators for the Michaud rows"),
]

# ---------------------------------------------------------------- write
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols} | {"checked_on": TODAY})
for w in works:
    if w["work_id"] == "sa-1690-furetiere":
        add_note(w, "notes", "Page image f397 viewed on Gallica: 'On compte 8 Croisades' is absent; the OCR reading is confirmed.")
        if "page image" not in w["how_verified"]:
            w["how_verified"] += "; Gallica page image f397 (12 Dec)"
    if w["work_id"] == "se-1746-henault-abrege":
        add_note(w, "notes", "The 1744 first edition is now read (se-1744-henault-abrege-1st): same six.")
    if w["work_id"] == "se-1773-millot-elemens-france":
        add_note(w, "notes", "The 1768 first edition is now read (se-1768-millot-elemens-france-1st): C 4 and L1 5 and the Fleury quotation are already there.")
    if w["work_id"] == "se-1716-fleury-discours-croisades":
        add_note(w, "notes", "Gallica's t. XVIII (bpt6k9736929s) is a Paris reissue of 1720 (se-1720-fleury-he-t18-paris); 1716 stays the earliest dated witness.")
    if w["work_id"] == "se-1687-jurieu-accomplishment":
        add_note(w, "notes", "Jurieu's Préjugés légitimes (1685, se-1685-jurieu-prejuges) has a bare total of eight; it is a different book, not the original of this translation.")
    if w["work_id"] == "1811-joseph-francois-michaud":
        add_note(w, "notes", "Recheck: the 1822 text (1822-michaud-histoire-croisades) puts Frederick II inside the Sixth ('Expédition de Frédéric II, ou suite de la sixième Croisade'). The F 7 here comes from the paper's table and is not supported by any Michaud text read; the early volumes number nothing after the Third except the maize sentence.")
    if w["work_id"] == "1852-michaud-trans-william-robson":
        add_note(w, "notes", "Leaf locators added (vol. 2 contents and index, leaves 496-508). The index heading reads 'The Sixth Crusade, a.d. 1200-1215' (OCR; not checked on the image).")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
for wid, count, exp, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, exp, ctype, ordinal, extra.get("referent_text", ""))
    if k in existing:
        continue
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    existing.add(k)
    nxt += 1
for c in claims:
    loc = LOCATE.get(c["work_id"], {}).get(c["expedition_id"])
    if loc and c["count"] == "main" and c["claim_type"] == "ordinal" and c["evidence_scope"] == "work":
        c.update(phrase=loc[0], locator=loc[1], evidence_scope="claim", checked_on=TODAY, coder=CODER)
        c["notes"] = (c["notes"] + " | " if c["notes"] else "") + f"{TAG} locator from archive.org in-book search"
    if c["claim_id"] == "c00140":
        add_note(c, "notes", "Not supported: the 1822 text has Frederick II inside the Sixth (see 1822-michaud-histoire-croisades).")
write(DATA / "claims.csv", ccols, claims)

cc, cites = read(DATA / "citations.csv")
ck = {(r["citing_work_id"], r["cited_work_id"], r["cited_agent_id"], r["relation"]) for r in cites}
for a, b, ag, rel, note, ev, conf in CITES:
    if (a, b, ag, rel) not in ck:
        cites.append(dict(citing_work_id=a, cited_work_id=b, cited_agent_id=ag, relation=rel, relation_note=note, evidence=ev, confidence=conf))
write(DATA / "citations.csv", cc, cites)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

ac, ag = read(DATA / "agents.csv")
ak = {r["agent_id"] for r in ag}
for aid, name, kind, wd in AGENTS:
    if aid not in ak:
        ag.append(dict(agent_id=aid, name=name, kind=kind, wikidata=wd, notes=""))
        ak.add(aid)
write(DATA / "agents.csv", ac, ag)
wac, wa = read(DATA / "work_agents.csv")
wak = {(r["work_id"], r["agent_id"], r["role"]) for r in wa}
for wid, aid, role, att in WA:
    if aid not in ak:
        raise SystemExit(f"unknown agent {aid}")
    if (wid, aid, role) not in wak:
        wa.append(dict(work_id=wid, agent_id=aid, role=role, attribution=att, seq="1" if role == "author" else "2"))
write(DATA / "work_agents.csv", wac, wa)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])

for path, fid, wid, status, note in [
    (DATA / "strand_f" / "frame.csv", "FS33", "sf-1518-mamerot-passages", "partial", "Gallica 1518 print (bpt6k15114982): table of chapters read on page images, no ordinals. Body text and fr. 5594 not checked"),
    (DATA / "strand_e" / "frame.csv", "ER02", "se-1704-trevoux", "partial", "1704 read on the page image (total 8, no list); 1721 and 1732 not reached"),
    (DATA / "strand_e" / "frame.csv", "ES05", "se-1768-millot-elemens-france-1st", "read", "1768 first edition read on Gallica"),
    (DATA / "strand_e" / "frame.csv", "ET08", "se-1744-henault-abrege-1st", "read", "1744 first edition read on Gallica page images"),
    (DATA / "strand_e" / "frame.csv", "EC04", "se-1720-fleury-he-t18-paris", "", "Gallica's t. XVIII is a 1720 Paris reissue; first Paris printing still not dated"),
]:
    fc, fr = read(path)
    for r in fr:
        if r["frame_id"] == fid:
            ids = [i for i in r["existing_work_ids"].split(";") if i]
            if wid not in ids:
                r["existing_work_ids"] = ";".join(ids + [wid])
            if status:
                r["status"] = status
            add_note(r, "notes", note)
    write(path, fc, fr)
