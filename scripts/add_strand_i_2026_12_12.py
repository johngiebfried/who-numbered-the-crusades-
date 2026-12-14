"""Strand I (Italian diffusion, 1800-1914), session 1, 12 December 2026.
Findings: notes/findings/2026-12-12-strand-i-session-1.md. Protocol: notes/strand-i-protocol.md.

Reads: archive.org full-text search (fts) and in-book search (fulltext/inside.php), and djvu text, run from the browser console
of the Claude desktop app's built-in browser (helpers as in scripts/browser/strand_f.js). Page images were viewed for Cantù 1842
(vol. XI, pp. 121, 123) and the Versailles list in Cantù 1850 (t. III, pp. 1254-1255); everything else is OCR. John's computer
went offline part way through the sweep; the last two reads (Pomba 1848, Rucca 1844) went through a web-fetch tool that returns
a model's summary of the page. "leaf n" is the archive.org leaf number from the in-book search, not the printed page.
Claim ids start at c03001, reasons at r201, R-codes at the next free number. Rerunnable: rows already present are skipped.
Then run make_datapackage.py, derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-12", "Claude", "[2026-12-12 I]"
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


TXT = "archive.org djvu text and in-book search, read in the built-in browser (12 Dec 2026); imprint and date from archive.org metadata"
IMG = TXT + "; page images viewed for the passages cited"
FTS = "archive.org full-text search hit snippet only (12 Dec 2026); book not opened"
WF = ("archive.org in-book search (fulltext/inside.php) read through a summarizing web-fetch tool (12 Dec 2026); "
      "imprint and date from archive.org metadata; page images not viewed")
TPN = "Imprint and date from archive.org metadata (Google/BNCR or Toronto scan) only"


def W(wid, **k):
    base = dict(work_id=wid, language="Italian", tradition="Italy", research_pass="strand_i", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base


# ---------------------------------------------------------------- new referents (author-defined bundles and one event)
# key -> (kind, label, start, end, theatre, target, defined_in, notes, comprises)
NEWREF = {
    "innocent1213": ("event", "Innocent III's projected crusade of 1213-1216 (Quia maior, Lateran IV)", "1213", "1216", "levant", "muslims", "",
                     "Projected; Cantù 1842 tells the Children's Crusade (1212) and Innocent's preparations as the second half of his 'Quarta e quinta Crociata' chapter", []),
    "vers5": ("author_defined", "fifth crusade = D + F + B (Versailles list)", "1217", "1241", "", "", "si-1850-cantu-vii-t3-versailles", "", ["D", "F", "B"]),
    "teatro5": ("author_defined", "fifth crusade = D + F", "1217", "1229", "", "", "si-1845-teatro-universale", "", ["D", "F"]),
    "teatro6": ("author_defined", "sixth crusade = L1 + L2", "1248", "1270", "", "", "si-1845-teatro-universale", "", ["L1", "L2"]),
}

# ---------------------------------------------------------------- works
WORKS = [
    W("si-1850-cantu-vii-t3-versailles", label="Cantù, Storia universale, 7th Turin ed., t. III (Pomba, 1850): the Versailles list of crusaders",
      author="Cesare Cantù", work="Storia universale. Racconto, t. III (Epoche VIII-XI), Schiarimenti al libro XI", edition="VII edizione torinese, riveduta dall'autore",
      year_label="1850", year_sort="1850", place_publisher="Torino: Cugini Pomba e C.", volume="III", pages="1254-1256", genre="Universal history",
      census_frame="i_scholar", enumerates="partial", numbering_shorthand="second count in the same work: C 4 (with Andrew II), D+F+B 5, L1 6 (list headings)",
      highest_ordinal="6", organized_by="list headings (names and arms of crusaders in the Versailles Salles des Croisades)", scheme_family="other", signature_match="no",
      differing_slots="fifth;sixth;seventh;eighth", how_verified=IMG, url=IA("bub_gb__kF6J21lHv8C"), verification_level="full_text",
      notes="Cantù reprints the list of crusaders whose names and arms Louis-Philippe placed in the Salles des Croisades at Versailles (p. 1254: 'Il re Luigi Filippo ... serbò una sala ai nomi e agli stemmi de' Crociati'). The list has its own count: 'Quarta Crociata' (Venice, Villehardouin, 'Andrea, re d'Ungheria', Baldwin of Flanders), 'Quinta Crociata' (John of Brienne, Frederick II, Templar and Hospitaller masters to Guillaume de Sonnac, d. 1250), 'Sesta Crociata' (San Luigi). The narrative volume of the same edition (t. IV, 1851) has the modern eight, so Italian readers of the 7th edition met two counts. The list is repeated in the 9th edition (1863, t. III). Page images viewed (leaves 1257-1259). Whether the list continues with a seventh was not checked."),
    W("si-1863-cantu-ix-t3", label="Cantù, Storia universale, 9th Turin ed., t. III (Unione tipografico-editrice, 1863)", author="Cesare Cantù",
      work="Storia universale, t. III (Epoca X, XI, XII)", edition="Nona edizione torinese, riveduta dall'autore", year_label="1863", year_sort="1863",
      place_publisher="Torino: Unione tipografico-editrice", volume="III", pages="645-660, 798-811", genre="Universal history", census_frame="i_scholar", enumerates="yes",
      numbering_shorthand="C 4, D 5, F 6 ('Quinta e sesta Crociata. 1218-29'), L1 7, L2 8 ('Settima e ottava Crociata. 1248-70'); Children's Crusade unnumbered",
      highest_ordinal="8", organized_by="chapter headings and running heads", scheme_family="modern_eight", signature_match="modern", how_verified=TXT,
      url=IA("bub_gb_pQbgHBRt3EQC") + " ; second copy " + IA("bub_gb_NE4dphpUpE8C"), verification_level="full_text",
      notes="Same chapter plan as the 7th edition (1851): cap. III 'Quarta Crociata. 1202-4', cap. IV 'Quinta e sesta Crociata. 1218-29' (Honorius III, Andrew II, Damietta, then Frederick II), cap. XVII 'Settima e ottava Crociata. 1248-70'. The Versailles list (Sesta Crociata = San Luigi) is reprinted in the same volume (c. 62% of the text), not coded as a second count here."),
    W("si-1887-cantu-x", label="Cantù, Storia universale, 10th ed. (Turin, 1884-90), vols. 5-6", author="Cesare Cantù", work="Storia universale", edition="10th edition (UTET)",
      year_label="1887-1890", year_sort="1887", place_publisher="Torino: Unione tipografico-editrice", genre="Universal history", census_frame="i_scholar", enumerates="partial",
      numbering_shorthand="D 5, F 6 ('CAPITOLO IV. Quinta e sesta Crociata. 1218-29')", highest_ordinal="6", organized_by="chapter headings", scheme_family="", how_verified=FTS,
      url=IA("storiauniversal07cantgoog") + " ; " + IA("storiauniversal06cantgoog"), verification_level="snippet",
      notes="The 10th edition keeps the 1851 chapter heading (fts hits in the 1887 and 1890 volumes). Other headings not checked."),
    W("si-1854-cantu-storia-italiani-t3", label="Cantù, Storia degli Italiani, t. III (Pomba, 1854)", author="Cesare Cantù", work="Storia degli Italiani, t. III",
      year_label="1854", year_sort="1854", place_publisher="Torino: Cugini Pomba e Comp.", volume="III", pages="c. 518, 579, 634", genre="History", census_frame="i_scholar",
      enumerates="partial", numbering_shorthand="C 4 (cap. LXXXVII 'Innocenzo III. Quarta crociata'), D 5 (running head 'Giovanni di Brienne. Quinta crociata'), L1 7, L2 8 (cap. XCIII 'Settima e ottava crociata')",
      highest_ordinal="8", organized_by="chapter headings and running heads", scheme_family="modern_eight", signature_match="modern", how_verified=TXT, url=IA("bub_gb_cV30JRFVJ8YC"),
      verification_level="full_text", notes="Cantù's national history uses the modern slots of his 1851 universal history. F 6 not found in the OCR. Later editions (1857, 1874) on archive.org not read."),
    W("si-1845-teatro-universale", label="Teatro universale, raccolta enciclopedica e scenografica, vol. 12 (Turin: Balbino, 1845), 'Brevissima istoria delle crociate'",
      author="[anonymous; weekly in the manner of the Penny Magazine]", work="Teatro universale: raccolta enciclopedica e scenografica", year_label="1845 (vol. 12; running heads dated 1845, e.g. p. 67)", year_sort="1845", volume="12",
      place_publisher="Torino: Gaetano Balbino", pages="leaves 31-77 (several numbers)", genre="Reference", census_frame="i_ref", enumerates="yes",
      numbering_shorthand="C 4, D+F 5 ('per secondar l'uso'), L1+L2 6, E 7 'settima ed ultima'", highest_ordinal="7", organized_by="numbered sections in a serialized article", scheme_family="frederick_fifth_seven_variant",
      signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=TXT, url=IA("teatrouniversale12unse"), verification_level="full_text",
      notes="Serial 'Brevissima istoria delle crociate': Prima, Seconda, Terza, 'Quarta Crociata' (Isaac Angelos, Constantinople), 'Quinta Crociata. - Andrea, re di Ungheria' and a closing note: 'Per secondar l'uso, abbiam messo nella quinta Crociata la spedizione contro l'Egitto ... e il passaggio dell'imperatore Federico II, imprese che tuttavia non ebbero colleganza tra loro'; 'Sesta Crociata' for Louis IX (1248), and Louis 'muore dinanzi a Tunisi, nella sesta Crociata'. A footnote reports other counts: the French 'non ammettono che sei grandi Crociate' with everything 1202-1248 in the fourth and Louis IX's two as fifth and sixth; 'Alcuni dividono le Crociate in otto'. It also says the division is 'del tutto moderna, e non presso tutti gli autori la stessa'. 'Settima Crociata. - All'Inghilterra appartiene la settima ed ultima crociata' (Edward, 1270-72; leaf 69). DATE CORRECTED 13 Dec 2026: archive.org's item date is the series start (1834); the volume is v. 12 (1845) and running heads read 1845 (page image). The D+F fifth and L1+L2 sixth match the Penny Cyclopaedia of 1837 (sa-1837-penny), eight years earlier. The text shares its sentences with Pomba's Nuova enciclopedia popolare (1844 printing onward) and Boccardo's Nuova enciclopedia italiana (1878); its German forms ('Gualtieri Habenichts', 'Emiko di Leiningen') suggest a translated German or Anglo-German encyclopedia article. Source not named."),
    W("si-1848-pomba-nuova-enciclopedia-4", label="Nuova enciclopedia popolare, t. 4 (Turin: Pomba, 1848), art. Crociate", author="Giuseppe Pomba (publisher-editor)",
      work="Nuova enciclopedia popolare, ovvero Dizionario generale di scienze, lettere, arti, storia, geografia ... compilata sulle migliori opere ... inglesi, tedesche e francesi",
      year_label="1848 (archive.org date; vol. 4)", year_sort="1848", place_publisher="Torino: Pomba", volume="4", pages="644-647", headword="Crociate", genre="Reference", census_frame="i_ref",
      enumerates="yes", numbering_shorthand="C 4, F 5, L1 6, E 7 'settima ed ultima' (sections I-VII)", highest_ordinal="7", organized_by="numbered sections I-VII",
      scheme_family="frederick_fifth_seven_variant", signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=WF, url=IA("bub_gb_q9OrIMuvTKEC"), verification_level="full_text",
      notes="Sections 'I. Prima Crociata' ... 'Quarta Crociata' (Isaac Angelos), 'V. Quinta Crociata. Federico II degli Hohenstaufen', 'VI. Sesta Crociata. - Luigi IX', 'VII. Settima Crociata. Questa settima od [ed] ultima crociata fu intrapresa dall'Inghilterra. Mentre Luigi era ancora a Tunisi, Edoardo ...' (in-book search, 13 Dec 2026): the seventh is Edward's crusade, not Tunis (recoded from L2 to E). Whether Andrew II and Damietta are told inside the fifth was not seen. The section 'Condizione dell'Oriente dopo la quinta crociata - I Turchi del Khowaresm' repeats Teatro universale's wording (vol. 12, 1845, after Pomba's 1844 printing), so the two share one text; direction not established (Pomba's title page claims English, German and French sources). An 1844 printing (TO00599836_TO0324_35496_000004) shows the same 'VII. Settima Crociata ... settima ed ultima' (fts snippet). The prior row 1858-pomba-nuova-enciclopedia-popolare ('Seven') is the later edition."),
    W("si-1854-odescalchi-prospetto", label="Odescalchi, Prospetto di storia universale con tavole cronologiche (Milan: Tipografia Arcivescovile, 1854)", author="Antonio Odescalchi",
      work="Prospetto di storia universale con tavole cronologiche e carte geografiche", year_label="1854", year_sort="1854", place_publisher="Milano: Tipografia Arcivescovile ditta Boniardi-Pogliani di E. Besozzi",
      pages="leaves 133-138", genre="School", census_frame="i_school", enumerates="yes", numbering_shorthand="C 4 ('4 Quarta Crociata', 1204), F 5 ('28 Quinta crociata', 1228), L1 6, L2 7 'settima ed ultima'",
      highest_ordinal="7", organized_by="chronological table and narrative", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=TXT,
      url=IA("prospettodistori1854odes"), verification_level="full_text",
      notes="Frederick-fifth seven in a Milan school book from the archbishop's press. Table for the 13th century: '4 Quarta Crociata', '28 Quinta crociata', '48 Sesta crociata' (years 1204, 1228, 1248 within the century); narrative: Louis IX 'intraprende la sesta Crociata, ed è fatto prigioniero', then 'tenta una nuova Crociata, che è la settima ed ultima, e muore di peste a Tunisi'. No source named."),
    W("si-1844-rucca-catechismo", label="Rucca, Catechismo di storia universale ad uso de' giovanetti (Naples: Fibreno, 1844)", author="Giacomo Rucca", work="Catechismo di storia universale ad uso de' giovanetti",
      year_label="1844", year_sort="1844", place_publisher="Napoli: Stamperia e cartiere del Fibreno", genre="School", census_frame="i_school", enumerates="partial",
      numbering_shorthand="F 5 ('An. 1228 Quinta Crociata'), L1 6 ('An. 1248 Sesta Crociata'), L2 7 ('An. 1270 Settima Crociata')", highest_ordinal="7", organized_by="chronological list",
      scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=FTS + " (in-book search returned a server error)", url=IA("bub_gb_aCAzSiyKXS8C"), verification_level="snippet",
      notes="Neapolitan catechism with Frederick fifth, Louis IX sixth and seventh. C not seen (snippet). Placed in frederick_fifth_seven on F 5 + L1 6 + L2 7."),
    W("si-1845-levi-alvares-elementi-it", label="Lévi Alvarès, Elementi di storia generale, vol. 2, trans. Della Latta (Florence: Ricordi e Jouhaud, 1845)", author="David Lévi Alvarès; Eustachio Della Latta, Sch. P. ('libera traduzione italiana con note ed aggiunte')",
      work="Elementi di storia moderna generale compilati con un nuovo metodo. Storia del Medio Evo e moderna", year_label="1845", year_sort="1845", place_publisher="Firenze: Ricordi e Jouhaud", volume="2",
      pages="leaves 130-145", genre="School", census_frame="i_transl;i_school", enumerates="yes", numbering_shorthand="C 4, D 5, F 6, L1 7, L2 8 'ottava ed ultima' (section headings with dates)",
      highest_ordinal="8", organized_by="section headings ('PROMOTORI', 'CAPI')", scheme_family="modern_eight", signature_match="modern", how_verified=TXT, url=IA("bub_gb_5Q8anruAld0C"), verification_level="full_text",
      notes="Headings: 'QUARTA CROCIATA (1202-1204)', 'QUINTA CROCIATA (1217-1221)' ('erasi risoluta, per opera d'Innocenzo III, nel concilio generale di Laterano'), 'SESTA CROCIATA (1228-1229)', 'SETTIMA CROCIATA (1248-1254)', 'OTTAVA ED ULTIMA CROCIATA (1270)'. The French Nouveaux élémens of 1835 (1835-david-levi-alvares) has a seven (D 5, L1 6) and refuses to count Frederick's voyage; the Italian has the full eight. Either the translator used a later French edition or recast the count; not checked. A translation that brings the modern eight."),
    W("si-1851-corso-storia-geografia-2", label="Corso di storia e geografia, vol. II (1851)", author="[not recorded in the archive.org record]", work="Corso di storia e geografia, vol. II",
      year_label="1851", year_sort="1851", genre="School", census_frame="i_school", enumerates="partial",
      numbering_shorthand="H6+C as 'quarta e quinta' (1193-1203), F in the sixth, L1 7, L2 8 'ottava ed ultima'", highest_ordinal="8", organized_by="numbered sections",
      scheme_family="moreri_eight", signature_match="no", differing_slots="fourth;fifth;sixth", how_verified=TXT, url=IA("bub_gb_IBEJMMqc3jkC"), verification_level="full_text",
      notes="'§ 3. La quarta e quinta Crociata, e l'Impero di Costantinopoli (1193 a 1203)': the date range puts Henry VI's expedition fourth and 1202-04 fifth [Q:slot-by-context]. Frederick II's expedition is 'questa parte della sesta crociata'. '§ 2. Settima e ottava Crociata; fine di quelle spedizioni (1242 a 1293)', ending 'Chiudevasi in tal modo l'ottava ed ultima Crociata' (1270). Moréri-type slots in an Italian school course of 1851. Place and author not in the record."),
    W("si-1845-salzano-storia-ecclesiastica", label="Salzano, Corso di storia ecclesiastica, vol. on the 12th-13th centuries (Naples: Giordano, 1845)", author="Tommaso Michele Salzano, O.P.",
      work="Corso di storia ecclesiastica dalla venuta di Gesù Cristo sino a' giorni nostri comparata colla storia politica de' tempi", year_label="1845 (other printings 1846, 1855)", year_sort="1845",
      place_publisher="Napoli: Giordano", genre="Church history", census_frame="i_church", enumerates="partial",
      numbering_shorthand="C 4 (1204), D 5 ('fu questa la quinta Crociata ... andò a vuoto'), B 7 ('nell'anno 1239 ... un'altra Crociata, che fu la settima'), L1 8 ('Ottava Crociata - Prigionia di S. Luigi')",
      highest_ordinal="8", organized_by="numbered section headings", scheme_family="nine_B7", signature_match="no", differing_slots="seventh;eighth", how_verified=TXT,
      url=IA("bub_gb_9T5ZbgNvZvMC") + " ; 1846 printing " + IA("bub_gb_for6Tfy0as0C") + " ; 1855 printing " + IA("corsodestoriaecc0003mons"), verification_level="full_text",
      notes="Dominican church history: the Barons' Crusade of 1239 (Theobald of Champagne) is the seventh, so Louis IX's first is the eighth and his second is told as 'una seconda Crociata' of the king. Sixth (presumably Frederick) not found in OCR. Same headings in the 1846 and 1855 printings ('XXII. Ottava Crociata - Prigionia di S. Luigi'). Placed in nine_B7 on C 4, D 5, B 7, L1 8."),
    W("si-1859-rohrbacher-it-indice", label="Rohrbacher, Storia universale della Chiesa cattolica, Italian trans., index volume (Turin: Biblioteca ecclesiastica, 1859)", author="René-François Rohrbacher (first Italian translation of the 3rd French ed.)",
      work="Storia universale della Chiesa cattolica, indice", year_label="1859", year_sort="1859", place_publisher="Torino: Biblioteca Ecclesiastica Editrice", volume="index",
      genre="Church history", census_frame="i_transl;i_church", enumerates="partial", numbering_shorthand="D 5 (Courçon 'predica la quinta crociata'), L1 6, L2 7 ('settima crociata, seconda di san Luigi (1270)')",
      highest_ordinal="7", organized_by="index entries", scheme_family="gibbon_seven", signature_match="no", differing_slots="sixth;seventh;eighth", how_verified=TXT, url=IA("storiauniversalerohr"), verification_level="contents",
      notes="Index entries: Robert de Courçon 'Vi predica la quinta crociata, ix, 295' (the preaching of 1213-15, the expedition that became Damietta); 'Settima crociata. Storia della settima crociata, seconda di san Luigi'; Louis IX's first '(1248-1250)'. Consistent with the prior row 1862-rene-francois-rohrbacher (L1 6, L2 7). Translated count, Catholic house."),
    W("si-1853-henrion-sommi-pontefici", label="Henrion, Storia dei sommi pontefici, Italian trans. (1853)", author="Mathieu-Richard-Auguste Henrion (Italian translation)", work="Storia dei sommi pontefici da S. Pietro fino a Gregorio XVI",
      year_label="1853", year_sort="1853", place_publisher="a spese della Società editrice", genre="Church history", census_frame="i_transl;i_church", enumerates="partial",
      numbering_shorthand="C 5 ('QUINTA CROCIATA Capo XXII. 1200-1205'), L1 7 ('SETTIMA CROCIATA Capo XXX. 1240-1248'), L2 8 ('OTTAVA CROCIATA Capo XXXV. 1260-1270')",
      highest_ordinal="8", organized_by="chapter headings citing Michaud", scheme_family="moreri_eight", signature_match="no", differing_slots="fourth;fifth;sixth", how_verified=FTS + "; contents seen in hit", url=IA("bub_gb_V1Rok70Ty7wC"), verification_level="snippet",
      notes="Michaud's slots (C fifth) carried into Italian through a French Catholic papal history; the chapters cite '(Michaud)'."),
    W("si-1840-moroni-dizionario-cro", label="Moroni, Dizionario di erudizione storico-ecclesiastica, art. Crociate (Venice: Emiliana, 1840-43)", author="Gaetano Moroni",
      work="Dizionario di erudizione storico-ecclesiastica da S. Pietro sino ai nostri giorni", year_label="1840 (several issues to 1843)", year_sort="1840", place_publisher="Venezia: Tipografia Emiliana",
      headword="Crociate", genre="Reference", census_frame="i_ref;i_church", enumerates="partial",
      numbering_shorthand="L1 7 ('Settima Crociata 1245-1254'), L2 8 ('Ottava Crociata 1265-1291' [sic]); total 8 ('otto crociate')", highest_ordinal="8", organized_by="dated section headings",
      scheme_family="", how_verified=FTS, url=IA("dizionariodieru12morogoog") + " ; " + IA("dizionariodierud19morouoft"), verification_level="snippet",
      notes="The great Roman Catholic reference work: headings 'Settima Crociata 1245-1254' and 'Ottava Crociata 1265-1291', and a later volume says the Holy Land 'pei quali avevano avuto luogo otto crociate'. The fifth and sixth not seen; a separate fts hit names Montferrat 'capo della quinta crociata, contribuendo alla conquista di Costantinopoli' (Michaud's C fifth) in the same dictionary. Not given a family on two slots."),
    W("si-1823-gibbon-it-indice", label="Gibbon, Storia della decadenza e rovina dell'Impero romano, Italian trans., vols. 11 and index (1823-24)", author="Edward Gibbon (Italian translation)",
      work="Storia della decadenza e rovina dell'Impero romano", year_label="1823-1824", year_sort="1823", genre="History (translation)", census_frame="i_transl", enumerates="partial",
      numbering_shorthand="D 5 ('Nella quinta Crociata, dugentomila Franchi sbarcarono alla foce' [of the Nile]), L1 6, L2 7 ('Muore sotto le mura di Tunisi nella settima Crociata'); 'le sette Crociate'",
      highest_ordinal="7", organized_by="text and translator's index", scheme_family="gibbon_seven", signature_match="no", differing_slots="sixth;seventh;eighth", how_verified=FTS,
      url=IA("bub_gb_rV00tHeHP6UC") + " ; index " + IA("bub_gb_xAwwLOUHOkUC"), verification_level="snippet",
      notes="Gibbon's seven in Italian in 1823 ('i sette grandi armamenti, ossia le sette Crociate'); the index has 'Quarta Crociata, t. XI, p. 442. Quinta Crociata, p. 443. S. Luigi, e sesta Crociata, p. 448 ... Settima Crociata, p. 454'. Reprinted 1835. Earlier than the prior Italian Gibbon row (1872-edward-gibbon)."),
    W("si-1831-koch-quadro-it", label="Koch, Quadro delle rivoluzioni dell'Europa, Italian trans. (G. Truffi, 1831)", author="Christophe-Guillaume Koch (Italian translation)",
      work="Quadro delle rivoluzioni dell'Europa", year_label="1831", year_sort="1831", place_publisher="G. Truffi", genre="History (translation)", census_frame="i_transl", enumerates="partial",
      numbering_shorthand="D 5 ('La quinta Crociata, che avvenne nell'anno 1217')", highest_ordinal="5", how_verified=FTS, url=IA("bub_gb_l1nWY1lrAg8C") + " ; " + IA("bub_gb_6DQm4F-B5TcC"), verification_level="snippet",
      notes="Koch's D 5 in Italian (two copies). Rest of the count not read; compare the German translation of 1807 (sh-1807-koch-gemaehlde-de) and Prezziner 1821 (sc-1821-prezziner-storia-chiesa)."),
    W("si-1817-sismondi-repubbliche-it", label="Sismondi, Storia delle repubbliche italiane, Italian trans., with translator's note (1817)", author="J.-C.-L. Simonde de Sismondi (Italian translation)",
      work="Storia delle repubbliche italiane dei secoli di mezzo", year_label="1817 (reprinted 1831)", year_sort="1817", genre="History (translation)", census_frame="i_transl", enumerates="partial",
      numbering_shorthand="D 5 (translator's note: 'alcuni storici chiamano la presente la quinta crociata')", highest_ordinal="5", how_verified=FTS, url=IA("storiadellerepub02sism") + " ; " + IA("storiadellerepu09unkngoog"),
      verification_level="snippet", notes="A translator's note (N. d. T.) to the 1217-21 expedition 'condotta dai re di Cipro, di Gerusalemme e' [d'Ungheria]: 'alcuni storici chiamano la presente la quinta crociata'. D as fifth reported as some historians' usage in Italy in 1817, before Desmichels. Same note in the 1831 printing (bub_gb_8dw0MN6dno4C)."),
    W("si-1822-orelli-cronichette", label="Orelli, Cronichette d'Italia (1822)", author="Giovanni Gaspare (Johann Caspar) Orelli", work="Cronichette d'Italia. Vi s'aggiunge la vita di Dante Alighieri",
      year_label="1822", year_sort="1822", genre="Chronology", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="C 5 ('1204 Quinta crociata. Presa di Costantinopoli')",
      highest_ordinal="5", how_verified=FTS, url=IA("cronichettedita00orelgoog") + " ; " + IA("bub_gb_3npTJ9BBNY0C"), verification_level="snippet",
      notes="The old Moréri slot for 1202-04 in an Italian chronicle-table the year Desmichels's book was registered: 'illustre in seguito fu la quinta crociata (1204), nella quale i Veneti ...'."),
    W("si-1807-hardion-storia-universale", label="Hardion (continued), Storia universale sacra e profana, Italian trans. (1807)", author="Jacques Hardion and continuators (Italian translation)",
      work="Storia universale sacra, e profana", year_label="1807", year_sort="1807", genre="Universal history (translation)", census_frame="i_transl", enumerates="partial",
      numbering_shorthand="L2 6 (Louis IX 'parte per la sesta Crociata - Giunto a Tunesi muore di peste')", highest_ordinal="6", how_verified=FTS,
      url=IA("bub_gb_eW5nBgTomEgC") + " ; " + IA("bub_gb_c0AdfSFAq60C"), verification_level="snippet",
      notes="A French six (Tunis the sixth) in Italian in 1807; the rest not read."),
    W("si-1824-bertolotti-storia-crociate", label="Bertolotti, Storia delle crociate tratta da vari autori (Milan?, 1824)", author="Davide Bertolotti", work="Storia delle crociate tratta da vari autori",
      year_label="1824", year_sort="1824", genre="Popular history", census_frame="strand_i_sweep", enumerates="partial",
      numbering_shorthand="C 5 (Innocent III 'predica la quinta Crociata - I Crocesignati si rendono a Venezia'), D 6 ('sesta Crociata bandita dal Concilio generale di Laterano'), L1 7 ('Nel Concilio di Lione si bandisce la settima Crociata - Luigi IX ... prende la croce')",
      highest_ordinal="7", organized_by="chapter arguments", scheme_family="moreri_eight", signature_match="no", differing_slots="fourth;fifth;sixth", how_verified=FTS,
      url=IA("bub_gb_zY4Nvxm-gZ4C") + " ; " + IA("bub_gb_1OF4Xznmb-UC"), verification_level="snippet",
      notes="Compiled 'da vari autori', in Michaud's slots (C fifth, Lateran/Damietta sixth, Louis IX's first seventh), seven years before the Italian Michaud (1831-32)."),
    W("si-1826-rossi-crociato-in-egitto", label="Rossi, Il crociato in Egitto (libretto for Meyerbeer; 1826 printing)", author="Gaetano Rossi", work="Il crociato in Egitto; dramma per musica",
      year_label="1826 (premiere Venice 1824; 1835 printing too)", year_sort="1826", genre="Other", census_frame="strand_i_sweep", enumerates="partial",
      numbering_shorthand="D 6 ('una spedizione accaduta nella sesta Crociata, sulle coste d'Egitto, sotto Damiata')", highest_ordinal="6", how_verified=FTS,
      url=IA("ilcrociatoinegit00meye_4") + " ; 1835 " + IA("ilcrociatoinegit00meye_11"), verification_level="snippet",
      notes="Opera argument: Damietta is the sixth crusade (Michaud-type slot). The count on the Italian stage in the 1820s."),
    W("si-1836-annali-del-mondo", label="Annali del mondo, ossia Fasti universali (1836)", author="[translation; author not recorded]", work="Annali del mondo, ossia Fasti universali di tutti i tempi e di tutti i popoli",
      year_label="1836", year_sort="1836", genre="Chronology", census_frame="strand_i_sweep", enumerates="partial",
      numbering_shorthand="L1 5 ('Quinta crociata. Luigi IX parte di Marsiglia e d'Aigues-Mortes'); a 'settima crociata' projected by Charles IV ('Carlo il Bello')", highest_ordinal="7", how_verified=FTS,
      url=IA("bub_gb_WSy-mIu8kUMC") + " ; " + IA("bub_gb_M9tep7CyM8kC"), verification_level="snippet",
      notes="A short count with Louis IX's first crusade fifth and a projected 'seventh' in the 1320s. Referent of the seventh: Charles IV's crusade project (not a standard expedition); coded as referent_text."),
    W("si-1827-relazioni-europa-asia", label="Storia delle relazioni vicendevoli dell'Europa e dell'Asia (1827)", author="[not recorded; adaptation of a French work]", work="Storia delle relazioni vicendevoli dell'Europa e dell'Asia dalla decadenza di Roma",
      year_label="1827", year_sort="1827", genre="History", census_frame="strand_i_sweep", enumerates="partial",
      numbering_shorthand="C 6 ('Marchese di Monferrato Capitano della sesta Crociata'; 'Folco di Neuilly predica la sesta Crociata'), D 7 ('Concilio Lateranense; vien risoluta la settima Crociata. Giovanni Conte di Brenna')",
      highest_ordinal="7", organized_by="chapter arguments and index", scheme_family="other", signature_match="no", differing_slots="fourth;fifth;sixth;seventh;eighth", how_verified=FTS,
      url=IA("storiadellerelaz02bald") + " ; " + IA("bub_gb_9Kr3D89Lh4QC") + " ; " + IA("storiadellerela01bonigoog"), verification_level="snippet",
      notes="A long count that puts 1202-04 sixth and the Lateran crusade seventh (one slot later than Moréri's). Three copies."),
    W("si-1860-metodo-compitare", label="Metodo per bene compitare e leggere la lingua italiana (1860), chronological table", author="[not recorded]", work="Metodo per bene compitare e leggere la lingua italiana con massime morali",
      year_label="1860", year_sort="1860", genre="School", census_frame="i_school", enumerates="partial",
      numbering_shorthand="C 4 ('Quarta Crociata contro Costantinopoli'), D 5 ('1217 Quinta Crociata'), F 6 ('1229 Sesta Crociata'), L1 7 ('1248 Settima Crociata sotto il re S. Luigi'), L2 'Ultima crociata' (1270)",
      highest_ordinal="7", organized_by="chronological table", scheme_family="near_modern", signature_match="near_modern", differing_slots="eighth", how_verified=FTS, url=IA("bub_gb_VAg_ty8E2fUC"), verification_level="snippet",
      notes="A primer's table with the modern slots 4-7 and Tunis as 'Ultima crociata' (not numbered). The modern scheme in an elementary reading book by 1860."),
    W("si-1852-de-sanctis-dizionario-geografia", label="De Sanctis, Dizionario de' termini relativi alla geografia (Naples: Nobile, 1852), chronological table", author="Gabriello De Sanctis",
      work="Dizionario de' termini relativi alla geografia", year_label="1852", year_sort="1852", place_publisher="Napoli: G. Nobile", genre="Reference", census_frame="i_ref", enumerates="partial",
      numbering_shorthand="D 5 ('1220 Quinta Crociata'), F 6 ('1228 Sesta Crociata'), L1 7 ('1250 Settima Crociata'), L2 8 ('1270 Ottava ed ultima Crociata')", highest_ordinal="8", organized_by="chronological table",
      scheme_family="modern_eight", signature_match="modern", how_verified=FTS, url=IA("bub_gb_ReQkY3ct2cwC"), verification_level="snippet",
      notes="Same table lines as the Corso di geografia universale of 1842-43 ('50 Settima Crociata', '70 Ottava ed ultima Crociata'; si-1843-corso-geografia-universale). C not seen."),
    W("si-1843-corso-geografia-universale", label="Corso di geografia universale (1842-43), chronological table", author="[not recorded; Marmocchi's Corso is likely]", work="Corso di geografia universale",
      year_label="1843 (1842 printing too)", year_sort="1843", genre="Reference", census_frame="i_ref", enumerates="partial",
      numbering_shorthand="L1 7 ('50 Settima Crociata', 1250), L2 8 ('70 Ottava ed ultima Crociata. Morte di san Luigi')", highest_ordinal="8", organized_by="chronological table",
      scheme_family="", how_verified=FTS, url=IA("bub_gb_FTfyEnAyMCkC") + " ; 1842 " + IA("bub_gb_BuuQpjF9Dz8C"), verification_level="snippet",
      notes="Author attribution to F. C. Marmocchi not checked. Not given a family on two slots."),
    W("si-1857-storia-di-gerusalemme", label="Storia di Gerusalemme, corredata di un compendio (1857)", author="[not recorded]", work="Storia di Gerusalemme: corredata di un compendio delle principali vicende",
      year_label="1857", year_sort="1857", genre="Popular history", census_frame="strand_i_sweep", enumerates="partial",
      numbering_shorthand="H6 5 ('1193. Parte la quinta Crociata guidata dall'Arcivescovo di Magonza'); 'settima' preached in 1216", highest_ordinal="7", organized_by="chronological summary",
      scheme_family="other", signature_match="no", differing_slots="fifth;seventh", how_verified=FTS, url=IA("storiadigerusal00cassgoog"), verification_level="snippet",
      notes="Henry VI's crusade (led by the archbishop of Mainz) is the fifth and the crusade preached in 1216 the seventh: a long count of the Moréri-Michaud type with extra expeditions."),
    W("si-1858-saggio-scolastico", label="Saggio scolastico 1858 (school examination programme)", author="[school not recorded]", work="Saggio scolastico 1858",
      year_label="1858", year_sort="1858", genre="Syllabus", census_frame="i_school", enumerates="partial",
      numbering_shorthand="'Esito della quinta Crociata - Sesta, e settima Crociata'; L2 8 ('Ottava Crociata, e morte di San Luigi')", highest_ordinal="8", organized_by="examination programme",
      scheme_family="", how_verified=FTS + " and in-book search", url=IA("saggioscolastico185800"), verification_level="snippet",
      notes="A public examination programme (saggio) with eight crusades; only Tunis is identifiable as eighth."),
]

# ---------------------------------------------------------------- claims (work, count, referent, type, ordinal, phrase, locator, extra)
T = "archive.org text, "
CL = [
    ("si-1850-cantu-vii-t3-versailles", "main", "C", "ordinal", "4", "Quarta Crociata. La repubblica di Venezia. Goffredo di Villehardouin ... Andrea, re d'Ungheria ... Baldovino conte di Fiandra", T + "p. 1254 (leaf 1257), page image viewed", {"notes": "The list heading puts Andrew II of Hungary under the fourth"}),
    ("si-1850-cantu-vii-t3-versailles", "main", "vers5", "ordinal", "5", "Quinta Crociata. Giovanni di Brienne, re di Gerusalemme ... Federico II, imperatore di Germania ... Guglielmo di Sonnac, granmaestro de' Templari", T + "p. 1255 (leaf 1258), page image viewed", {}),
    ("si-1850-cantu-vii-t3-versailles", "main", "L1", "ordinal", "6", "Sesta Crociata. San Luigi, re di Francia. Roberto di Francia, conte d'Artois", T + "p. 1255 (leaf 1258), page image viewed", {}),
    ("si-1863-cantu-ix-t3", "main", "C", "ordinal", "4", "CAPITOLO III. Quarta Crociata. 1202-4. - Imperatori Franchi a Costantinopoli", T + "p. 645 and index", {}),
    ("si-1863-cantu-ix-t3", "main", "D", "ordinal", "5", "CAPITOLO IV. Quinta e sesta Crociata. 1218-29. Onorio III de' Savelli", T + "p. 655", {}),
    ("si-1863-cantu-ix-t3", "main", "F", "ordinal", "6", "CAPITOLO IV. Quinta e sesta Crociata. 1218-29", T + "p. 655 and index", {}),
    ("si-1863-cantu-ix-t3", "main", "L1", "ordinal", "7", "CAPITOLO XVII. Settima e ottava Crociata. 1248-70; running head SETTIMA CROCIATA", T + "pp. 798-803", {}),
    ("si-1863-cantu-ix-t3", "main", "L2", "ordinal", "8", "running head OTTAVA CROCIATA", T + "p. 805", {}),
    ("si-1887-cantu-x", "main", "D", "ordinal", "5", "CAPITOLO IV. Quinta e sesta Crociata. 1218-29. Onorio III dei Savelli", "fts snippet, 1887 volume", {}),
    ("si-1887-cantu-x", "main", "F", "ordinal", "6", "Quinta e sesta Crociata. 1218 Malek Kamel Federico II", "fts snippet, 1890 volume", {}),
    ("si-1854-cantu-storia-italiani-t3", "main", "C", "ordinal", "4", "CAPITOLO LXXXVII. Innocenzo III. Quarta crociata. L'impero latino in Oriente", T + "p. 518", {}),
    ("si-1854-cantu-storia-italiani-t3", "main", "D", "ordinal", "5", "running head GIOVANNI DI BRIENNE. QUINTA CROCIATA", T + "p. 579", {}),
    ("si-1854-cantu-storia-italiani-t3", "main", "L1", "ordinal", "7", "CAP. XCIII. - SETTIMA E OTTAVA CROCIATA", T + "p. 634", {}),
    ("si-1854-cantu-storia-italiani-t3", "main", "L2", "ordinal", "8", "CAP. XCIII. - SETTIMA E OTTAVA CROCIATA", T + "p. 634", {}),
    ("si-1845-teatro-universale", "main", "C", "ordinal", "4", "Quarta Crociata. - Isacco Angelo, imperatore di Grecia, fu sbalzato dal trono", T + "leaf 60", {}),
    ("si-1845-teatro-universale", "main", "teatro5", "ordinal", "5", "Per secondar l'uso, abbiam messo nella quinta Crociata la spedizione contro l'Egitto ... e il passaggio dell'imperatore Federico II", T + "leaves 61 ('Quinta Crociata. - Andrea, re di Ungheria'), 77", {}),
    ("si-1845-teatro-universale", "main", "teatro6", "ordinal", "6", "Sesta Crociata. - Luigi IX, re di Francia ... crociatosi nel 1246; San Luigi ... muore dinanzi a Tunisi, nella sesta Crociata", T + "leaves 67, 11", {}),
    ("si-1845-teatro-universale", "main", "E", "ordinal", "7", "Settima Crociata. - All'Inghilterra appartiene la settima ed ultima crociata. Mentre Luigi di Francia era tuttora a Tunisi, Edoardo", T + "leaf 69", {"label": "last"}),
    ("si-1848-pomba-nuova-enciclopedia-4", "main", "C", "ordinal", "4", "Quarta Crociata. - Isacco Angelo, imperatore greco", "in-book search, p. 646", {}),
    ("si-1848-pomba-nuova-enciclopedia-4", "main", "F", "ordinal", "5", "V. Quinta Crociata. Federico II degli Hohenstaufen, il più grande", "in-book search, p. 646", {}),
    ("si-1848-pomba-nuova-enciclopedia-4", "main", "L1", "ordinal", "6", "VI. Sesta Crociata. - Luigi IX re di Francia, chiamato S. Luigi", "in-book search, p. 646", {}),
    ("si-1848-pomba-nuova-enciclopedia-4", "main", "E", "ordinal", "7", "VII. Settima Crociata. Questa settima od ultima crociata fu intrapresa dall'Inghilterra. Mentre Luigi era ancora a Tunisi, Edoardo", "in-book search, p. 646", {"label": "last"}),
    ("si-1854-odescalchi-prospetto", "main", "C", "ordinal", "4", "4 Quarta Crociata (table, 13th century)", T + "leaf 138", {}),
    ("si-1854-odescalchi-prospetto", "main", "F", "ordinal", "5", "28 Quinta crociata (table, 13th century)", T + "leaf 138", {}),
    ("si-1854-odescalchi-prospetto", "main", "L1", "ordinal", "6", "Il Santo Re Luigi IX di Francia intraprende la sesta Crociata, ed è fatto prigioniero dai Saraceni", T + "leaf 133", {}),
    ("si-1854-odescalchi-prospetto", "main", "L2", "ordinal", "7", "Luigi IX di Francia tenta una nuova Crociata, che è la settima ed ultima, e muore di peste a Tunisi", T + "leaf 134", {"label": "last"}),
    ("si-1844-rucca-catechismo", "main", "F", "ordinal", "5", "An. 1228 Quinta Crociata", "fts snippet", {}),
    ("si-1844-rucca-catechismo", "main", "L1", "ordinal", "6", "An. 1248 Sesta Crociata", "fts snippet", {}),
    ("si-1844-rucca-catechismo", "main", "L2", "ordinal", "7", "An. 1270 Settima Crociata", "fts snippet", {}),
    ("si-1845-levi-alvares-elementi-it", "main", "C", "ordinal", "4", "QUARTA CROCIATA (1202-1204)", T + "leaf 139", {}),
    ("si-1845-levi-alvares-elementi-it", "main", "D", "ordinal", "5", "QUINTA CROCIATA (1217-1221). PROMOTORI. - Innocenzo III", T + "leaf 142", {}),
    ("si-1845-levi-alvares-elementi-it", "main", "F", "ordinal", "6", "SESTA CROCIATA (1228-1229)", T + "leaf 143", {}),
    ("si-1845-levi-alvares-elementi-it", "main", "L1", "ordinal", "7", "SETTIMA CROCIATA (1248-1254). PROMOTORI", T + "leaf 144", {}),
    ("si-1845-levi-alvares-elementi-it", "main", "L2", "ordinal", "8", "OTTAVA ED ULTIMA CROCIATA (1270). PONTIFICATO di Clemente", T + "leaf 145", {"label": "last"}),
    ("si-1851-corso-storia-geografia-2", "main", "H6", "ordinal", "4", "§ 3. La quarta e quinta Crociata, e l'Impero di Costantinopoli (1193 a 1203)", T + "leaf 207", {"notes": "[Q:slot-by-context] fourth placed by the date range 1193-"}),
    ("si-1851-corso-storia-geografia-2", "main", "C", "ordinal", "5", "§ 3. La quarta e quinta Crociata, e l'Impero di Costantinopoli (1193 a 1203)", T + "leaf 207", {"notes": "[Q:slot-by-context]"}),
    ("si-1851-corso-storia-geografia-2", "main", "F", "ordinal", "6", "Ma ciò che riguarda questa parte della sesta crociata fu da noi altrove descritto (Frederick II)", T + "leaf 217", {"notes": "F is 'part of' the sixth"}),
    ("si-1851-corso-storia-geografia-2", "main", "L1", "ordinal", "7", "§ 2. Settima e ottava Crociata; fine di quelle spedizioni (1242 a 1293)", T + "leaf 229", {}),
    ("si-1851-corso-storia-geografia-2", "main", "L2", "ordinal", "8", "Chiudevasi in tal modo l'ottava ed ultima Crociata", T + "leaf 233", {"label": "last"}),
    ("si-1845-salzano-storia-ecclesiastica", "main", "C", "ordinal", "4", "Queste cose avvennero nel 1204, che segnò l'epoca della quarta Crociata", T + "leaf 444", {}),
    ("si-1845-salzano-storia-ecclesiastica", "main", "D", "ordinal", "5", "Il Pontefice amaramente ne pianse; fu questa la quinta Crociata, la quale ... andò a vuoto", T + "leaf 446", {}),
    ("si-1845-salzano-storia-ecclesiastica", "main", "B", "ordinal", "7", "Egli nell'anno 1239 metteva in campo un'altra Crociata, che fu la settima, cui dava per capi Teobaldo Conte della Campania", T + "leaf 452", {}),
    ("si-1845-salzano-storia-ecclesiastica", "main", "L1", "ordinal", "8", "XXII. Ottava Crociata - Prigionia di S. Luigi", T + "leaves 432, 454", {}),
    ("si-1859-rohrbacher-it-indice", "main", "D", "ordinal", "5", "Coureon (Roberto di). Legato del papa in Francia ... Vi predica la quinta crociata, ix, 295", T + "index leaf 114", {"notes": "Courçon preached in 1213-15; referent taken as the Damietta crusade"}),
    ("si-1859-rohrbacher-it-indice", "main", "L1", "ordinal", "6", "prima di s. Luigi (1248-1250) ... Alla settima crociata, seconda di s. Luigi (1270)", "fts snippet of the index", {"notes": "L1 6 inferred from 'settima ... seconda di s. Luigi'; agrees with 1862-rene-francois-rohrbacher"}),
    ("si-1859-rohrbacher-it-indice", "main", "L2", "ordinal", "7", "Settima crociata. Storia della settima crociata, seconda di san Luigi", "fts snippet of the index", {}),
    ("si-1853-henrion-sommi-pontefici", "main", "C", "ordinal", "5", "QUINTA CROCIATA CAPO XXII. - 1200-1205", "fts snippet", {}),
    ("si-1853-henrion-sommi-pontefici", "main", "L1", "ordinal", "7", "SETTIMA CROCIATA Capo XXX. - 1240-1248", "fts snippet", {}),
    ("si-1853-henrion-sommi-pontefici", "main", "L2", "ordinal", "8", "OTTAVA CROCIATA Capo XXXV. - 1260-1270", "fts snippet", {}),
    ("si-1840-moroni-dizionario-cro", "main", "L1", "ordinal", "7", "Settima Crociata 1245-1254. Mentre i cristiani di Palestina", "fts snippet", {}),
    ("si-1840-moroni-dizionario-cro", "main", "L2", "ordinal", "8", "Ottava Crociata 1265-1291. Mentre che il santo re faticava", "fts snippet", {}),
    ("si-1840-moroni-dizionario-cro", "main", "", "total", "8", "di Palestina, pei quali avevano avuto luogo otto crociate", "fts snippet (later volume)", {}),
    ("si-1823-gibbon-it-indice", "main", "D", "ordinal", "5", "Nella quinta Crociata, dugentomila Franchi sbarcarono alla foce", "fts snippet, vol. 11", {}),
    ("si-1823-gibbon-it-indice", "main", "L1", "ordinal", "6", "Luigi IX, re di Francia. Intraprende la sesta Crociata, t. XI, p. 448", "fts snippet, index", {}),
    ("si-1823-gibbon-it-indice", "main", "L2", "ordinal", "7", "Muore sotto le mura di Tunisi nella settima Crociata, t. XI, p. 454", "fts snippet, index", {}),
    ("si-1823-gibbon-it-indice", "main", "", "total", "7", "i sette grandi armamenti, ossia le sette Crociate", "fts snippet, vol. 11", {}),
    ("si-1831-koch-quadro-it", "main", "D", "ordinal", "5", "La quinta Crociata, che avvenne nell'anno 1217, fu capitanata", "fts snippet", {}),
    ("si-1817-sismondi-repubbliche-it", "main", "D", "ordinal", "5", "alcuni storici chiamano la presente la quinta crociata. N. d. T.", "fts snippet (translator's note)", {}),
    ("si-1822-orelli-cronichette", "main", "C", "ordinal", "5", "1204 Quinta crociata. Presa di Costantinopoli. Arrigo Dandolo", "fts snippet", {}),
    ("si-1807-hardion-storia-universale", "main", "L2", "ordinal", "6", "parte per la sesta Crociata - Giunto a Tunesi muore di peste", "fts snippet", {}),
    ("si-1824-bertolotti-storia-crociate", "main", "C", "ordinal", "5", "per ordine d'Innocenzo III, predica la quinta Crociata. - I Crocesignati si rendono a Venezia", "fts snippet", {}),
    ("si-1824-bertolotti-storia-crociate", "main", "D", "ordinal", "6", "sesta Crociata bandita dal Concilio generale di Laterano", "fts snippet", {}),
    ("si-1824-bertolotti-storia-crociate", "main", "L1", "ordinal", "7", "Nel Concilio di Lione si bandisce la settima Crociata. - Luigi IX re di Francia prende la croce", "fts snippet", {}),
    ("si-1826-rossi-crociato-in-egitto", "main", "D", "ordinal", "6", "In una spedizione accaduta nella sesta Crociata, sulle coste d'Egitto sotto Damiata", "fts snippet (Argomento)", {}),
    ("si-1836-annali-del-mondo", "main", "L1", "ordinal", "5", "Quinta crociata. Luigi IX parte di Marsiglia e d'Aigues-Mortes", "fts snippet", {}),
    ("si-1836-annali-del-mondo", "main", "", "ordinal", "7", "Idea d'una settima crociata, posta in campo da Carlo il Bello", "fts snippet", {"referent_text": "Charles IV of France's crusade project (1320s)"}),
    ("si-1827-relazioni-europa-asia", "main", "C", "ordinal", "6", "Marchese di Monferrato Capitano della sesta Crociata; Folco di Neuilly predica la sesta Crociata", "fts snippet (index and argument)", {}),
    ("si-1827-relazioni-europa-asia", "main", "D", "ordinal", "7", "Concilio Lateranense; vien risoluta la settima Crociata. LXIX. Giovanni Conte di Brenna", "fts snippet (argument)", {}),
    ("si-1860-metodo-compitare", "main", "C", "ordinal", "4", "Quarta Crociata contro Costantinopoli", "fts snippet (table)", {}),
    ("si-1860-metodo-compitare", "main", "D", "ordinal", "5", "1217 Quinta Crociata. 1219 Presa di Damiata", "fts snippet (table)", {}),
    ("si-1860-metodo-compitare", "main", "F", "ordinal", "6", "1229 Sesta Crociata", "fts snippet (table)", {}),
    ("si-1860-metodo-compitare", "main", "L1", "ordinal", "7", "1248 Settima Crociata sotto il re S. Luigi", "fts snippet (table)", {}),
    ("si-1860-metodo-compitare", "main", "L2", "unnumbered", "", "1270 Ultima crociata", "fts snippet (table)", {"notes": "'Ultima', not numbered"}),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "D", "ordinal", "5", "1220 Quinta Crociata", "fts snippet (table)", {}),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "F", "ordinal", "6", "1228 Sesta Crociata", "fts snippet (table)", {}),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "L1", "ordinal", "7", "1250 Settima Crociata. 1255 Viaggio di Rubriquis", "fts snippet (table)", {}),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "L2", "ordinal", "8", "1270 Ottava ed ultima Crociata. Morte di S. Luigi", "fts snippet (table)", {"label": "last"}),
    ("si-1843-corso-geografia-universale", "main", "L1", "ordinal", "7", "50 Settima Crociata. 55 Viaggio di Rubriquis", "fts snippet (table)", {}),
    ("si-1843-corso-geografia-universale", "main", "L2", "ordinal", "8", "70 Ottava ed ultima Crociata. Morte di san Luigi re di Francia", "fts snippet (table)", {"label": "last"}),
    ("si-1857-storia-di-gerusalemme", "main", "H6", "ordinal", "5", "1193. Parte la quinta Crociata guidata dall'Arcivescovo di Magonza", "fts snippet", {}),
    ("si-1857-storia-di-gerusalemme", "main", "", "ordinal", "7", "1216. Si predicò la settima Crociata, ma non ebbe grandi vantaggi", "fts snippet", {"referent_text": "the crusade preached in 1216 (Damietta or Innocent III's call)"}),
    ("si-1858-saggio-scolastico", "main", "L2", "ordinal", "8", "Ottava Crociata, e morte di San Luigi", "fts snippet", {}),
]

# corrections to prior rows (work_id -> dict of field updates) and claim rewrites
REASONS = [
    ("si-1845-teatro-universale", "statement_of_custom", "fifth", "D;F", "Per secondar l'uso, abbiam messo nella quinta Crociata la spedizione contro l'Egitto ... e il passaggio dell'imperatore Federico II", "full_text",
     "Bundles D and F as one fifth 'to follow usage', while saying the two had nothing to do with each other."),
    ("si-1845-teatro-universale", "alternative_reckoning", "count", "", "Generalmente i Francesi non ammettono che sei grandi Crociate ... Alcuni dividono le Crociate in otto spedizioni principali", "full_text",
     "Reports a French six (1202-1248 in the fourth, Louis IX fifth and sixth) and an eight; also calls the numbering 'del tutto moderna, e non presso tutti gli autori la stessa'."),
    ("si-1848-pomba-nuova-enciclopedia-4", "statement_of_custom", "seventh", "E", "Questa settima od ultima crociata fu intrapresa dall'Inghilterra", "full_text", "Edward's crusade as the seventh and last."),
    ("si-1817-sismondi-repubbliche-it", "alternative_reckoning", "fifth", "D", "alcuni storici chiamano la presente la quinta crociata", "snippet", "Translator's note reporting some historians' D-fifth, 1817."),
]

STEMMA = [
    ("si-1845-levi-alvares-elementi-it", "1835-david-levi-alvares", "", "", "documented", "Italian translation of Lévi Alvarès's Élémens (title and author on the Italian title); the count differs from the 1835 French row (seven, Frederick refused), so the French edition translated is probably later; not identified."),
    ("si-1845-teatro-universale", "", "", "Pomba, Nuova enciclopedia popolare, art. Crociate (1844 printing and later)", "inferred", "Shared section 'Condizione dell'Oriente dopo la quinta crociata - I Turchi del Khowaresm/Karismi' and the same numbered plan; the fifth is narrowed to Frederick II in Pomba. Not compared line by line."),
    ("1858-pomba-nuova-enciclopedia-popolare", "si-1848-pomba-nuova-enciclopedia-4", "", "", "inferred", "Later edition of the same encyclopedia; prior row's 'Seven' agrees."),
    ("si-1863-cantu-ix-t3", "1851-cesare-cantu", "", "", "inferred", "Next Turin edition, same chapter headings."),
    ("si-1887-cantu-x", "si-1863-cantu-ix-t3", "", "", "inferred", "Next edition, same chapter heading."),
    ("si-1853-henrion-sommi-pontefici", "", "", "Henrion, Histoire générale des papes (French original)", "documented", "Italian translation; chapters cite Michaud."),
    ("si-1823-gibbon-it-indice", "", "", "Gibbon, Decline and Fall, vol. 6 (1788)", "documented", "Italian translation."),
    ("si-1831-koch-quadro-it", "", "", "Koch, Tableau des révolutions de l'Europe", "documented", "Italian translation."),
    ("si-1859-rohrbacher-it-indice", "", "", "Rohrbacher, Histoire universelle de l'Église catholique, 3rd French ed.", "documented", "Italian translation of the 3rd French edition (title)."),
]

# frame and work attributes
FR = [
    ("IK01", "i_scholar", "Cesare Cantù", "Storia universale (Turin: Pomba / UTET)", "1st ed. 1838-46 (vol. XI = Epoca XII, 1842); 3rd ed. 1843-44; 7th ed. 1848-53; 8th ed. 1856-59; 9th ed. 1862-65; 10th ed. 1884-90", "Italian", "lecture_compendium", "archive.org (BNCR/Google scans; Toronto 1862)",
     "1842-cesare-cantu;1851-cesare-cantu;si-1850-cantu-vii-t3-versailles;si-1863-cantu-ix-t3;si-1887-cantu-x", "partial", "1842 (1st), 1851 (7th), 1863 (9th) read; 1887-90 (10th) snippet. The 3rd ed. Epoca XII parte 1 (1843-44) and the 8th ed. crusade volume (1856-57) not located; the switch falls between 1844 and 1851", "1", "full"),
    ("IK02", "i_scholar", "Cesare Cantù", "Storia degli Italiani", "1854-56; 1857; 1874", "Italian", "high_narrative", "archive.org", "si-1854-cantu-storia-italiani-t3", "partial", "1854 t. III read; 1857 and 1874 not", "1", "full"),
    ("IR01", "i_ref", "Pomba", "Nuova enciclopedia popolare", "1841-51; 1844 printing; 1848; 1856-64", "Italian", "reference", "archive.org (BNCR, Turin scans)", "si-1848-pomba-nuova-enciclopedia-4;1858-pomba-nuova-enciclopedia-popolare", "partial", "1848 vol. 4 read (web fetch); 1844 snippet", "1", "full"),
    ("IR02", "i_ref", "Teatro universale", "Teatro universale (Turin weekly)", "1834-", "Italian", "reference", "archive.org", "si-1845-teatro-universale", "read", "", "2", "sample"),
    ("IR03", "i_ref", "Gaetano Moroni", "Dizionario di erudizione storico-ecclesiastica", "1840-61", "Italian", "reference", "archive.org", "si-1840-moroni-dizionario-cro", "partial", "Snippets only; the Crociate article volume not opened", "1", "full"),
    ("IR04", "i_ref", "De Sanctis; Corso di geografia universale", "geography dictionaries with chronological tables", "1842-52", "Italian", "reference", "archive.org", "si-1852-de-sanctis-dizionario-geografia;si-1843-corso-geografia-universale", "partial", "Snippets", "2", "sample"),
    ("IR05", "i_ref", "Enciclopedia italiana; Nuova enciclopedia italiana (Boccardo); Enciclopedia popolare later editions", "", "1875-1914", "Italian", "reference", "archive.org", "", "not_reached", "Not searched: the 1870-1914 sweep windows were lost when the browser went offline", "1", "check"),
    ("IS01", "i_school", "School manuals", "Odescalchi, Rucca, Corso di storia e geografia, Metodo per compitare, Saggio scolastico", "1844-60", "Italian", "school", "archive.org", "si-1854-odescalchi-prospetto;si-1844-rucca-catechismo;si-1851-corso-storia-geografia-2;si-1860-metodo-compitare;si-1858-saggio-scolastico;1871-storia-d-italia-ad-uso-delle-scuole;1894-giovanni-bragagnolo", "partial", "Found by sweep, not a frame census", "2", "sample"),
    ("IS02", "i_school", "School manuals after Unification", "Ricotti, Bertolini, Bragagnolo, Rinaudo, Manfroni, programmes of 1867, 1884, 1888, 1904", "1861-1914", "Italian", "school", "archive.org; SBN", "1894-giovanni-bragagnolo", "not_reached", "Not reached this session", "1", "check"),
    ("IC01", "i_church", "Salzano; Rohrbacher (trans.); Henrion (trans.)", "Catholic church histories", "1845-59", "Italian", "church_manual", "archive.org", "si-1845-salzano-storia-ecclesiastica;si-1859-rohrbacher-it-indice;si-1853-henrion-sommi-pontefici;1862-rene-francois-rohrbacher", "partial", "", "1", "full"),
    ("IT01", "i_transl", "Translations into Italian", "Gibbon 1823, Koch 1831, Michaud 1831-32, Sismondi 1817, Hardion 1807, Lévi Alvarès 1845, Bredow 1845, Ploetz 1886", "1807-1886", "Italian", "high_narrative", "archive.org",
     "si-1823-gibbon-it-indice;si-1831-koch-quadro-it;si-1817-sismondi-repubbliche-it;si-1807-hardion-storia-universale;si-1845-levi-alvares-elementi-it;1872-edward-gibbon;1886-carl-ploetz", "partial", "Michaud 1831-32 (Milan) seen in hits only (Michaud's own slots: 'SESTA CROCIATA', 'SETTIMA CROCIATA LIBRO XIII', 'OTTAVA CROCIATA LIBRO XV'), not coded; Bredow 1845 not read; Desmichels and Bouillet translations not found", "1", "full"),
]
WA = [
    ("si-1850-cantu-vii-t3-versailles", "IK01", "lecture_compendium", "general", "catholic", "Pomba", "Cantù", "Cantù is a Catholic liberal; coded catholic as in the prior Cantù rows' context"),
    ("si-1863-cantu-ix-t3", "IK01", "lecture_compendium", "general", "catholic", "Unione tipografico-editrice", "Cantù", ""),
    ("si-1887-cantu-x", "IK01", "lecture_compendium", "general", "catholic", "Unione tipografico-editrice", "Cantù", "Snippet"),
    ("si-1854-cantu-storia-italiani-t3", "IK02", "high_narrative", "general", "catholic", "Pomba", "Cantù", ""),
    ("si-1845-teatro-universale", "IR02", "popular", "general", "unknown", "Balbino", "", "Weekly"),
    ("si-1848-pomba-nuova-enciclopedia-4", "IR01", "reference", "general", "none_stated", "Pomba", "Nuova enciclopedia popolare", ""),
    ("si-1840-moroni-dizionario-cro", "IR03", "reference", "general", "catholic", "Tipografia Emiliana", "", "Papal court reference work"),
    ("si-1852-de-sanctis-dizionario-geografia", "IR04", "reference", "school", "unknown", "Nobile", "", "Snippet"),
    ("si-1843-corso-geografia-universale", "IR04", "reference", "general", "unknown", "", "", "Snippet"),
    ("si-1854-odescalchi-prospetto", "IS01", "school", "school", "catholic", "Tipografia Arcivescovile (Milan)", "", "Archbishop's press"),
    ("si-1844-rucca-catechismo", "IS01", "school", "school", "unknown", "Fibreno", "", "Snippet"),
    ("si-1851-corso-storia-geografia-2", "IS01", "school", "school", "unknown", "", "", ""),
    ("si-1860-metodo-compitare", "IS01", "school", "school", "unknown", "", "", "Snippet"),
    ("si-1858-saggio-scolastico", "IS01", "school", "school", "unknown", "", "", "Snippet"),
    ("si-1845-salzano-storia-ecclesiastica", "IC01", "church_manual", "school", "catholic", "Giordano", "", "Dominican author"),
    ("si-1859-rohrbacher-it-indice", "IC01", "church_manual", "general", "catholic", "Biblioteca Ecclesiastica Editrice", "Rohrbacher", "Translation"),
    ("si-1853-henrion-sommi-pontefici", "IC01", "church_manual", "general", "catholic", "Società editrice", "", "Translation; snippet"),
    ("si-1823-gibbon-it-indice", "IT01", "high_narrative", "general", "unknown", "", "", "Translation; snippet"),
    ("si-1831-koch-quadro-it", "IT01", "high_narrative", "general", "unknown", "G. Truffi", "", "Translation; snippet"),
    ("si-1817-sismondi-repubbliche-it", "IT01", "high_narrative", "general", "unknown", "", "", "Translation; snippet"),
    ("si-1807-hardion-storia-universale", "IT01", "high_narrative", "general", "unknown", "", "", "Translation; snippet"),
    ("si-1845-levi-alvares-elementi-it", "IT01", "school", "school", "none_stated", "Ricordi e Jouhaud", "", "Translation"),
    ("si-1822-orelli-cronichette", "", "chronology_table", "general", "protestant", "", "", "Orelli was a Zurich Protestant philologist; snippet"),
    ("si-1824-bertolotti-storia-crociate", "", "popular", "general", "unknown", "", "", "Snippet"),
    ("si-1826-rossi-crociato-in-egitto", "", "popular", "general", "unknown", "", "", "Opera libretto; snippet"),
    ("si-1836-annali-del-mondo", "", "chronology_table", "general", "unknown", "", "", "Snippet"),
    ("si-1827-relazioni-europa-asia", "", "high_narrative", "general", "unknown", "", "", "Snippet"),
    ("si-1857-storia-di-gerusalemme", "", "popular", "general", "unknown", "", "", "Snippet"),
]

FC = "archive.org full-text search (fts), browser console"
LOG = [
    (FC, '"quinta e sesta crociata"', "year 1800-1914", "7", "7", "si-1863-cantu-ix-t3; si-1887-cantu-x; si-1845-teatro-universale; 1851-cesare-cantu"),
    (FC, '"quinta crociata"', "year 1800-1860", "220", "100 (first page)", "see findings, Strand I"),
    (FC, '"ottava crociata"', "year 1800-1860", "25", "25", "si-1853-henrion-sommi-pontefici; si-1845-salzano-storia-ecclesiastica; si-1858-saggio-scolastico"),
    (FC, '"sesta crociata"', "year 1800-1839", "37", "37", "si-1807-hardion-storia-universale; si-1826-rossi-crociato-in-egitto; si-1827-relazioni-europa-asia; si-1823-gibbon-it-indice"),
    (FC, '"settima crociata"', "year 1800-1839", "21", "21", "si-1824-bertolotti-storia-crociate"),
    (FC, '"ottava ed ultima crociata"', "year 1800-1839", "3", "3", "Le Beau Italian trans. 1827, Fasti della Chiesa 1833, Bibbia di Vence 1835 (not coded)"),
    (FC, '"sette crociate"', "year 1800-1839", "2", "2", "si-1823-gibbon-it-indice"),
    (FC, '"settima crociata"', "year 1840-1869", "40", "40", "si-1843-corso-geografia-universale; si-1852-de-sanctis-dizionario-geografia; si-1840-moroni-dizionario-cro; si-1848-pomba-nuova-enciclopedia-4"),
    (FC, '"sesta crociata"', "year 1840-1869", "84", "0", "result held in the browser and lost when the device went offline"),
    (FC, '"quinta crociata"', "year 1840-1869", "177", "0", "result held in the browser and lost when the device went offline"),
    (FC, '"otto crociate"', "year 1840-1869", "8", "8", "si-1840-moroni-dizionario-cro"),
    (FC, '"ottava ed ultima crociata"', "year 1840-1869", "4", "4", "si-1843-corso-geografia-universale; si-1845-levi-alvares-elementi-it; si-1852-de-sanctis-dizionario-geografia"),
    (FC, 'ordinal phrases ("sesta", "settima", "ottava", "quinta crociata", "otto/sette crociate")', "year 1870-1914", "", "0", "not run: the user's computer went offline; fts not reachable through the web-fetch tool (server error)"),
    ("archive.org advanced search", "creator Cantù AND title storia universale", "", "135 items", "26", "edition list for IK01"),
    ("archive.org in-book search (fulltext/inside.php)", "crociata in 16 items", "", "", "16", "the full_text rows of this script"),
]

# ---------------------------------------------------------------- apply
rcols, refs = read(DATA / "referents.csv")
lcols, links = read(DATA / "referent_links.csv")
RID = {}
for key, (kind, label, s, e, th, tg, dfn, note, comp) in NEWREF.items():
    hit = [r for r in refs if r["label"] == label and r["defined_in"] == dfn]
    if hit:
        RID[key] = hit[0]["referent_id"]
        continue
    n = max(int(r["referent_id"][1:]) for r in refs if r["referent_id"].startswith("R")) + 1
    rid = f"R{n:04d}"
    refs.append(dict(referent_id=rid, kind=kind, label=label, start=s, end=e, theatre=th, target=tg, defined_in=dfn, notes=note))
    for x in comp:
        links.append(dict(referent_id=rid, relation="comprises", other_id=x, notes=""))
    RID[key] = rid
write(DATA / "referents.csv", rcols, refs)
write(DATA / "referent_links.csv", lcols, links)
COMP = {RID[k]: v[8] for k, v in NEWREF.items()}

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
    if w["work_id"] == "1842-cesare-cantu":
        w.update(label="Cantù, Storia universale, 1st ed., vol. XI (Epoca XII) (Turin: Pomba, 1842)", work="Storia universale. Racconto, vol. XI, Epoca XII (1100-1270)",
                 place_publisher="Torino: Giuseppe Pomba", volume="XI (Epoca XII)", pages="100-122 (cap. III), 123- (cap. IV), 449- (cap. XVII)",
                 numbering_shorthand="C 4 + Innocent III's projected crusade of 1213-16 as 5 ('Quarta e quinta Crociata'), D 6 ('Sesta Crociata': Honorius III, Andrew II, Damietta), F unnumbered (cap. VII 'Federico II'), L1 7, L2 8 ('Settima e ottava Crociata')",
                 enumerates="yes", organized_by="chapter headings and running heads", scheme_family="other", signature_match="no", differing_slots="fifth;sixth",
                 how_verified=IMG, url=IA("bub_gb_f8x6Y1U2gysC") + " ; second copy " + IA("bub_gb_AwDk1aVsXN4C"), verification_level="full_text", research_pass="strand_i", census_frame="i_scholar")
        add_note(w, "notes", "Corrected from the page images (pp. 121, 123). The fifth is not Andrew II: the chapter 'Quarta e quinta Crociata' (pp. 100-122) runs from 1202-04 through the Latin Empire to Innocent III's call of 1213, Lateran IV and the Children's Crusade (p. 121, running head QUARTA E QUINTA CROCIATA), ending with Innocent's death in 1216; cap. IV 'Sesta Crociata' (p. 123) opens with Honorius III and Andrew II and covers Damietta. Frederick II's crusade sits unnumbered in cap. VII. The 3rd ed. (1844, Epoca XII parte 2, bub_gb_IevXjAZ5txMC) still has 'Settima e ottava Crociata'. The earlier coding (D 5 for Andrew, D 6 for Damietta) came from Google Books snippets.")
    if w["work_id"] == "1851-cesare-cantu":
        w.update(label="Cantù, Storia universale, 7th Turin ed., t. IV (Cugini Pomba, 1851)", edition="VII edizione torinese riveduta dall'autore", place_publisher="Torino: Cugini Pomba e C.",
                 volume="IV (Racconto, Tempi medii)", pages="48-62 (cap. III), 60-66 (cap. IV), 205-216 (cap. XVII)",
                 numbering_shorthand="C 4 ('Quarta crociata, 1202-4'), Children's Crusade unnumbered, D 5, F 6 ('Quinta e sesta crociata, 1218-29'; running heads QUINTA, SESTA), L1 7, L2 8 ('Settima e ottava crociata')",
                 enumerates="yes", organized_by="chapter headings and running heads", scheme_family="modern_eight", signature_match="modern",
                 how_verified=TXT, url=IA("bub_gb_97BLNLkwOZcC"), verification_level="full_text", census_frame="i_scholar")
        add_note(w, "notes", "Upgraded from snippet to full text. Between the 3rd ed. (1843-44) and this 7th Turin ed. Cantù dropped Innocent III's projected crusade as a fifth, made the Children's Crusade its own unnumbered section ('CROCIATA DEI FANCIULLI'), and split the next chapter into fifth (Damietta) and sixth (Frederick II). Same volume set's t. III (1850) reprints the Versailles list with another count (si-1850-cantu-vii-t3-versailles).")
    if w["work_id"] == "1858-pomba-nuova-enciclopedia-popolare":
        add_note(w, "notes", "Strand I: the 1848 printing (si-1848-pomba-nuova-enciclopedia-4) has C 4, F 5, L1 6, and Edward's crusade (E) 7 'settima ed ultima'.")
    if w["work_id"] == "1835-david-levi-alvares":
        add_note(w, "notes", "Strand I: the Italian translation (Florence 1845, si-1845-levi-alvares-elementi-it, free translation with additions by the Piarist Eustachio Della Latta) has the full modern eight.")
    if w["work_id"] == "sc-1821-prezziner-storia-chiesa":
        add_note(w, "notes", "Strand I: still the closest Italian approach to the modern eight before Desmichels (C 4, D 5, F 6, L1 7; 1270 'the last', unnumbered). The Italian sweep found no complete eight before 1823.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
for c in claims:  # Cantù 1842: the 'D 5' was a snippet misreading; the fifth is Innocent III's projected crusade
    if c["claim_id"] == "c00371" and c["referent_id"] == "D":
        c.update(referent_id=RID["innocent1213"], phrase="CAPITOLO TERZO Quarta e quinta Crociata (pp. 100-122; p. 121 under the running head: Innocent III's call, Lateran IV, the Children's Crusade)",
                 locator="vol. XI pp. 100, 121 (leaves 102, 123), page images viewed", evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER,
                 notes="[2026-12-12 I] was D 5 (Andrew II) from a snippet; corrected from the page images")
    if c["claim_id"] == "c00372" and c["referent_id"] == "D":
        c.update(phrase="CAPITOLO QUARTO Sesta Crociata. Onorio III, datogli successore ... Principalmente Andrea II d'Ungheria ... prese la croce", locator="vol. XI p. 123 (leaf 125), page image viewed",
                 evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER, notes="[2026-12-12 I] the sixth covers Andrew II and Damietta; checked on the image")
    if c["claim_id"] in ("c00370", "c00373", "c00374") and c["work_id"] == "1842-cesare-cantu":
        ph = {"c00370": ("Quarta e quinta Crociata (cap. III, from 1202)", "vol. XI p. 100 and index"), "c00373": ("CAPITOLO DECIMOSETTIMO Settima e ottava Crociata", "vol. XI cap. XVII and index"),
              "c00374": ("CAPITOLO DECIMOSETTIMO Settima e ottava Crociata", "vol. XI cap. XVII and index")}[c["claim_id"]]
        c.update(phrase=ph[0], locator=ph[1], evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
    if c["work_id"] == "1851-cesare-cantu" and c["claim_id"] in ("c00476", "c00477", "c00478", "c00479", "c00480"):
        ph = {"c00476": ("QUARTA CROCIATA. Quarta crociata, 1202-4. - Imperatori Franchi a Costantinopoli", "t. IV p. 49 (leaf 52)"),
              "c00477": ("CAPITOLO QUARTO Quinta e sesta crociata, 1218-29; running head QUINTA CROCIATA", "t. IV pp. 60-61 (leaves 63-64)"),
              "c00478": ("CAPITOLO QUARTO Quinta e sesta crociata, 1218-29; running head SESTA CROCIATA", "t. IV p. 63 (leaf 66)"),
              "c00479": ("CAPITOLO DECIMOSETTIMO. Settima e ottava crociata, 1248-79 [70]; running head SETTIMA CROCIATA", "t. IV pp. 204-209 (leaves 207-212)"),
              "c00480": ("running head OTTAVA CROCIATA", "t. IV p. 211 (leaf 214)")}[c["claim_id"]]
        c.update(phrase=ph[0], locator=ph[1], evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 3001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    ref = RID.get(ref, ref)
    k = (wid, count, ref, ctype, ordinal, extra.get("referent_text", ""))
    if k in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    if ref in COMP:
        c["shared_with"] = ";".join(COMP[ref])
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add(k)
write(DATA / "claims.csv", ccols, claims)

rc, reasons = read(DATA / "reasons" / "reasons.csv")
rhave = {(r["entry_id"], r["kind"], r["target"]) for r in reasons}
ids = {r["reason_id"] for r in reasons}
rn = 201
for wid, kind, target, exps, phrase, ver, note in REASONS:
    if (wid, kind, target) in rhave:
        continue
    while f"r{rn}" in ids:
        rn += 1
    w = WV[wid]
    reasons.append(dict(reason_id=f"r{rn}", year=w["year_sort"], work=w["work"], author=w["author"], language="it", entry_id=wid, kind=kind, target=target,
                        expeditions_affected=exps, phrase=phrase, verification=ver, source="Strand I", notes=note))
    ids.add(f"r{rn}")
write(DATA / "reasons" / "reasons.csv", rc, reasons)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SI = DATA / "strand_i"
SI.mkdir(exist_ok=True)
fcols = ["frame_id", "frame", "author", "work", "editions_targeted", "language", "register_provisional", "where_available", "existing_work_ids", "status", "notes", "tier", "read_plan"]
write(SI / "frame.csv", fcols, [dict(zip(fcols, r)) for r in FR])
acols = ["work_id", "frame_id", "register", "audience", "confession", "publisher", "series", "notes"]
write(SI / "work_attrs.csv", acols, [dict(zip(acols, r)) for r in WA])

lc, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims", RID)
