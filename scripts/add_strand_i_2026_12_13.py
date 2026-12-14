"""Strand I (Italian diffusion), session 2, 13 December 2026: 1870-1914, programmes, page-image checks.
Findings: notes/findings/2026-12-13-strand-i-session-2.md. Protocol: notes/strand-i-protocol.md.

Reads: archive.org full-text search (fts) and in-book search in the built-in browser; page images through archive.org IIIF
(iiif.archive.org/iiif/<id>$<leaf>/...) and MDZ IIIF. "leaf n" is the archive.org leaf. Claim ids from c03201, reasons from r221.
Rerunnable. Then run make_datapackage.py, derive_from_claims.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-13", "Claude", "[2026-12-13 I2]"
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


TXT = "archive.org djvu text and in-book search, read in the built-in browser (13 Dec 2026); imprint and date from archive.org metadata"
IMG = TXT + "; page images viewed for the passages cited"
FTS = "archive.org full-text search hit snippet only (13 Dec 2026); book not opened"
WF = ("archive.org in-book search (fulltext/inside.php) read through a summarizing web-fetch tool (13 Dec 2026); "
      "imprint and date from archive.org metadata; page images not viewed")
TPN = "Imprint and date from archive.org metadata (Google/BNCR or Toronto scan) only"


def W(wid, **k):
    base = dict(work_id=wid, language="Italian", tradition="Italy", research_pass="strand_i", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base



B = "archive.org in-book search (fulltext/inside.php), read in the built-in browser (13 Dec 2026); imprint and date from archive.org metadata; OCR, page image not viewed"
IMG2 = "archive.org page image (IIIF) viewed for the passage cited (13 Dec 2026); imprint and date from archive.org metadata"
FTS2 = "archive.org full-text search hit snippet only (13 Dec 2026); book not opened"

WORKS = [
    W("si-1861-programma-istruzione-tecnica", label="Programmi per l'istruzione tecnica (first year, history), in Codice dell'istruzione secondaria classica e tecnica (Turin: Franco, 1861)",
      author="Ministero della pubblica istruzione (Kingdom of Sardinia / Italy)", work="Codice dell'istruzione secondaria classica e tecnica e della primaria e normale (Casati law of 13 Nov 1859 and its regulations)",
      year_label="1861 (programmes issued under the Casati law, 1860)", year_sort="1861", place_publisher="Torino: Tipografia scolastica di Seb. Franco e figli", pages="302 (leaf 324)",
      genre="Syllabus", census_frame="i_school", enumerates="no", numbering_shorthand="total 7 ('le sette crociate'); no list",
      organized_by="programme topic list", scheme_family="", signature_match="", how_verified=IMG2, url=IA("codicedellistru00itagoog"), verification_level="full_text",
      notes="Official programme, 'ISTRUZIONE TECNICA', first year: 'Epoca delle Crociate, 1096-1270. Esposizione geografica d'Europa al tempo delle crociate; le sette crociate; loro conseguenze; gli Spedalieri ...'. The same text is in the Appendici volume (bub_gb_G7sjaEiyVdUC, leaf 319) and in the Tuscan Raccolta dei rr. decreti 1860-61 (bub_gb_FZwxIhEHhsIC, leaf 1164), so it was extended to Tuscany. The classical-school (ginnasio/liceo) programmes in the same Codice do not count the crusades (in-book search)."),
    W("si-1896-programma-accademia-navale", label="Programmi di esame, ammissione alla R. Accademia navale 1896-97, Gazzetta Ufficiale del Regno d'Italia, 7 Mar 1896, n. 56",
      author="Ministero della marina", work="Notificazione di un esame di concorso per l'ammissione di 45 allievi nella 1a classe della R. Accademia navale, with 'Programmi di esame'",
      year_label="1896", year_sort="1896", place_publisher="Roma: Gazzetta Ufficiale", pages="p. 1130 (leaf 9), Storia generale no. 11",
      genre="Syllabus", census_frame="i_school", enumerates="no", numbering_shorthand="total 8 ('ciascuna delle otto crociate principali'); no list",
      organized_by="programme topic list", scheme_family="", signature_match="", how_verified=IMG2, url=IA("18960307_056"), verification_level="full_text",
      notes="'11. I Comuni italiani - Colonie italiane nel levante sino a tutto il secolo XII - Particolari avvenimenti di ciascuna delle otto crociate principali - Conseguenze di esse ...'. An official state exam programme with eight. Compare the 1860-61 technical-school programme's 'sette crociate' (si-1861-programma-istruzione-tecnica)."),
    W("si-1878-boccardo-nuova-enciclopedia-italiana-6", label="Boccardo (ed.), Nuova enciclopedia italiana, 6th ed., vol. VI (Turin: UTET, 1878), art. Crociate",
      author="Gerolamo Boccardo (editor)", work="Nuova enciclopedia italiana (6th edition of Pomba's Nuova enciclopedia popolare)", year_label="1878", year_sort="1878",
      place_publisher="Torino: Unione tipografico-editrice", volume="VI", pages="949-953 (leaves)", headword="Crociate", genre="Reference", census_frame="i_ref", enumerates="yes",
      numbering_shorthand="C 4, D unnumbered ('l'insignificante crociata di Andrea'), F 5, L1 (+L2) 6, E 7 'settima ed ultima'", highest_ordinal="7", organized_by="section headings",
      scheme_family="frederick_fifth_seven_variant", signature_match="no", differing_slots="fifth;sixth;seventh;eighth", how_verified=B, url=IA("bwb_S0-DSF-390"), verification_level="full_text",
      notes="Pomba's text kept into the UTET sixth edition: 'Quarta crociata. - Isacco Angelo ...'; 'Dopo l'insignificante crociata di Andrea re di Ungheria (1217), Giovanni re di Gerusalemme ... prese Damiata'; 'Quinta crociata. - Federico II degli Hohenstaufen, il più grande degli imperatori tedeschi'; 'Sesta crociata. - Luigi IX ... nel 1249' (the section runs to his death in 1270); 'Settima crociata. - Questa settima ed ultima crociata fu intrapresa dall'Inghilterra. Mentre Luigi era ancora a Tunisi, Edoardo ...'. A separate volume (bwb_S0-DSF-339, 1882) has 'Nel 1218 una quinta crociata' and 'La sesta crociata, diretta nel 1248 ... da Luigi IX' (fts snippets; not coded)."),
    W("si-1888-casagrandi-storia-cronologia", label="Casagrandi-Orsini, Storia e cronologia medioevale e moderna in CC tavole sinottiche (Milan, 1888)", author="Vincenzo Casagrandi-Orsini",
      work="Storia e cronologia medioevale e moderna in CC tavole sinottiche", year_label="1888", year_sort="1888", place_publisher="Milano", pages="leaf 217",
      genre="Chronology", census_frame="i_school", enumerates="yes", numbering_shorthand="D 5 (1216), F 6 (1228), L1 7 (1248), L2 8 (1270)", highest_ordinal="8", organized_by="synoptic tables",
      scheme_family="modern_eight", signature_match="modern", how_verified=B, url=IA("storiaecronologi00casa"), verification_level="full_text",
      notes="Table entries: '1216. Quinta Crociata.' '1228. Sesta Crociata.' '1248. Federico II respinto da Parma. Settima Crociata.' '1270. Ottava Crociata.' Fourth not searched. Same entries in the 1895 printing (storiaecronolog00casagoog, fts). A Hoepli-type school table book."),
    W("si-1890-zalla-storia-medio-evo", label="Zalla, Storia del medio evo (476-1492), corredata di tavole cronologiche (Florence: Bemporad, 1890)", author="Angelo Zalla",
      work="Storia del medio evo (476-1492), corredata di tavole cronologiche", year_label="1890", year_sort="1890", place_publisher="Firenze: R. Bemporad, cessionari della Libreria editrice F. Paggi",
      pages="91 (leaf 95)", genre="School", census_frame="i_school", enumerates="yes", numbering_shorthand="C 4, F 5 ('Federigo II ne intraprese una quinta nel 1228'), L1 6, L2 7 ('La sesta e settima Crociata furono intraprese da Luigi IX'); D not told",
      highest_ordinal="7", organized_by="numbered sections (5. 'Quinta, sesta e settima Crociata')", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=IMG2, url=IA("storiadelmedioev00zalluoft"), verification_level="full_text",
      notes="Page image p. 91: 'Innocenzo III predicò una quarta Crociata'; '5. Quinta, sesta e settima Crociata. - Sviata interamente dallo scopo la quarta Crociata, Federigo II ne intraprese una quinta nel 1228 ...'; 'La sesta e settima Crociata furono intraprese da Luigi IX il Santo, re di Francia (1248-1270)'. A Florentine school manual of 1890 with the Frederick-fifth seven."),
    W("si-1897-ceccaroni-dizionario-ecclesiastico", label="Ceccaroni, Dizionario ecclesiastico illustrato (Milan: Vallardi, 1897), art. Crociate", author="Agostino Ceccaroni",
      work="Dizionario ecclesiastico illustrato", year_label="1897", year_sort="1897", place_publisher="Milano: F. Vallardi", pages="446-450 (leaves 454-458)", headword="Crociate",
      genre="Reference", census_frame="i_church;i_ref", enumerates="yes", numbering_shorthand="summary: 'Contansi otto crociate' H6 4 (1195), C 5 (1198), D 6 (1213-), L1 7, L2 8 'l'ultima di tutte, nel 1268'; body headings differ (alt)",
      highest_ordinal="8", organized_by="summary list, then section headings", scheme_family="moreri_eight", signature_match="no", differing_slots="fourth;fifth;sixth",
      how_verified=IMG2 + " (summary list, pp. 446-447); body headings from OCR in-book search", url=IA("dizionarioeccles00ceccuoft"), verification_level="full_text",
      notes="Page images: 'Contansi otto crociate; la prima ... 1095 ...; la seconda, nel 1144 ...; la terza, nel 1188 ...; la quarta, nel 1195, da pp. Celestino III e dall'imp. Enrico VI; la quinta, nel 1198, per ordine di pp. Innocenzo III, in cui furono impegnati i francesi, i tedeschi ed i veneziani; la sesta, sotto il medesimo pp., cominciò tumultuariamente, nel 1213, e finì colla rotta de' cristiani; la settima, risoluta nel concilio di Lione del 1245, intrapresa da s. Luigi; l'ottava, che fu la seconda di s. Luigi, e l'ultima di tutte, nel 1268.' Moréri's eight in a Catholic dictionary of 1897. The body that follows uses other headings (OCR): 'Quarta Crociata. Nel 1194, Enrico VI ...', 'Sesta Crociata. L'anno 1230 pp. Gregorio segna la pace di S. Germano' (Frederick sixth), 'Settima Crociata', 'Ottava Crociata ... nel 1270'; the Colonna entry calls the Damietta legation 'la quinta crociata'. Coded as count 'alt'. The article is internally inconsistent."),
    W("si-1873-rovighi-arte-militare", label="Rovighi, Storia dell'arte militare (1873)", author="Cesare Rovighi", work="Storia dell'arte militare", year_label="1873", year_sort="1873",
      genre="Scholarship", census_frame="strand_i_sweep", enumerates="yes", numbering_shorthand="C 4 (1202-04), D 5 (Honorius; 1217), F 6 (1228-29, under Gregory IX), L1 7 (under Innocent IV), L2 8 'ottava ed ultima'",
      highest_ordinal="8", organized_by="narrative", scheme_family="modern_eight", signature_match="modern", how_verified=FTS2, url=IA("Arte_militare_Rovighi"), verification_level="snippet",
      notes="fts snippets: 'quarta crociata durò dal 1202 al 1204. La quinta crociata incominciò sotto il pontificato d'Onorio'; 'La sesta crociata fu compita sotto il pontificato di Gregorio'; 'ebbe principio e fine dal 1228 al 1229. La settima crociata fu intrapresa sotto il pontificato d'Innocenzo'; 'L'ottava ed ultima crociata fu intrapresa sotto il pontificato'. No OCR index for in-book search. Military-school author."),
    W("si-1896-almanacco-italiano", label="Almanacco italiano 1896 (Florence: Bemporad), chronology", author="[editorial]", work="Almanacco italiano", year_label="1896", year_sort="1896", place_publisher="Firenze",
      pages="leaf 378", genre="Chronology", census_frame="strand_i_sweep", enumerates="yes", numbering_shorthand="C 4, D 5 (before Genghis Khan), F 6, L2 8 ('Ottava crociata' after Corradino)", highest_ordinal="8",
      organized_by="chronological table", scheme_family="modern_eight", signature_match="modern", how_verified=B, url=IA("almanaccoitalian00floruoft"), verification_level="full_text",
      notes="'Quarta crociata. Presa di Costantinopoli dai Crociati'; '... Buondelmonte in Firenze. Quinta crociata. Invasione di Gengis-kan. Sesta crociata. ...'; '... Corradino. Ottava crociata. Rodolfo di Absburgo'. Popular annual."),
    W("si-1888-thouar-racconti-storici", label="Thouar, Racconti storici (Florence: Paggi, 1888; first collected 1870)", author="Pietro Thouar (story first printed in L'Istitutore, 1853); editor's notes",
      work="Racconti storici", year_label="1888 (1870 first collected; 1853 in L'Istitutore)", year_sort="1888", place_publisher="Firenze: Paggi", genre="Popular history", census_frame="strand_i_sweep",
      enumerates="partial", numbering_shorthand="total 8 ('le principali vicende delle otto Crociate'); L1 7, L2 8 'ottava ed ultima' (editor's notes)", highest_ordinal="8", organized_by="footnotes",
      scheme_family="", signature_match="", how_verified=FTS2, url=IA("raccontistorici00thouuoft"), verification_level="snippet",
      notes="fts snippets: 'accennare le principali vicende delle otto Crociate' (also 1870 ed., raccontistorici00thougoog, and L'Istitutore 1853); notes '(1) L'ottava ed ultima Crociata fu fatta nel 1270' and '... la settima crociata. (Edit.)'. Children's reading, Florence."),
    W("si-1872-joinville-sesta-crociata", label="Joinville, La sesta crociata, ovvero l'istoria della santa vita ... di re Luigi IX (Bologna/Imola: Romagnoli, 1872), Italian trans.", author="Jean de Joinville (Italian translation)",
      work="La sesta crociata, ovvero l'istoria della santa vita e delle grandi cavallerie di re Luigi IX di Francia", year_label="1872", year_sort="1872", place_publisher="Bologna: G. Romagnoli (Imola: Galeati)",
      genre="History (translation)", census_frame="i_transl", enumerates="partial", numbering_shorthand="L1 6 (title)", highest_ordinal="6", organized_by="title", scheme_family="", signature_match="",
      how_verified="archive.org metadata and title snippet (13 Dec 2026)", url=IA("bub_gb_1D857TK2N1EC"), verification_level="snippet",
      notes="Scelta di curiosità letterarie series; the title numbers Louis IX's Egyptian crusade sixth (Gibbon/Teatro-type L1 6). The title is the editor's (the Trecento Italian text was titled so in the edition). Several copies on archive.org."),
    W("si-1861-pepe-corso-istoria-moderna", label="Pepe, Corso di istoria moderna scritto e dettato ... nel suo esilio in Firenze (1861)", author="Gabriele Pepe", work="Corso di istoria moderna",
      year_label="1861", year_sort="1861", place_publisher="Napoli: Gaetano Sautto", genre="Universal history", census_frame="strand_i_sweep", enumerates="no", numbering_shorthand="total 7 ('le sette Crociate')",
      organized_by="", scheme_family="", signature_match="", how_verified=FTS2, url=IA("bub_gb_CnfRVMgWwdUC"), verification_level="snippet",
      notes="fts snippet: 'Gerusalemme ricordano indispensabilmente le sette Crociate che gli Europei vi travagliarono per duecento'. Lectures given in Florentine exile (Pepe d. 1849)."),
    W("si-1906-benigni-storia-sociale-chiesa", label="Benigni, Storia sociale della chiesa, vol. 4 (Milan: Vallardi, 1906)", author="Umberto Benigni", work="Storia sociale della chiesa", volume="4",
      year_label="1906", year_sort="1906", place_publisher="Milano: F. Vallardi", genre="Church history", census_frame="i_church", enumerates="partial", numbering_shorthand="L1 7 (1248-54)", highest_ordinal="7",
      organized_by="chronological notes", scheme_family="", signature_match="", how_verified=FTS2, url=IA("storiasocialedel04beni"), verification_level="snippet",
      notes="fts snippet: 'Settima crociata condotta da Luigi IX re di Francia 1248-54'. Catholic (Benigni, later of the Sodalitium Pianum)."),
    W("si-1903-petrocchi-lingua-storia-letteraria", label="Petrocchi, La lingua e la storia letteraria d'Italia dalle origini fino a Dante (Rome: Loescher, 1903)", author="Policarpo Petrocchi",
      work="La lingua e la storia letteraria d'Italia dalle origini fino a Dante", year_label="1903", year_sort="1903", place_publisher="Roma: Loescher", genre="Scholarship", census_frame="strand_i_sweep",
      enumerates="partial", numbering_shorthand="L1 7 (1248-1254), L2 8 (1270)", highest_ordinal="8", organized_by="narrative", scheme_family="", signature_match="", how_verified=FTS2,
      url=IA("lalinguaelastori00petruoft"), verification_level="snippet",
      notes="fts snippets: 'La settima crociata (1248-1254) compiuta da Luigi IX'; 'Luigi IX obbliga (1270) Carlo a seguirlo nell'ottava crociata contro il signore di Tunisi'."),
    W("si-1900-dancona-bacci-manuale", label="D'Ancona and Bacci, Manuale della letteratura italiana, vol. 1 (Florence: Barbèra, 1900)", author="Alessandro D'Ancona; Orazio Bacci",
      work="Manuale della letteratura italiana", volume="1", year_label="1900 (also 1906)", year_sort="1900", place_publisher="Firenze: G. Barbèra", genre="School", census_frame="strand_i_sweep",
      enumerates="partial", numbering_shorthand="L2 8 'ottava ed ultima' (ending 1272)", highest_ordinal="8", organized_by="note", scheme_family="", signature_match="", how_verified=FTS2,
      url=IA("manualedellalet00unkngoog"), verification_level="snippet",
      notes="fts snippet: 'ebbero il loro pieno compimento; ma l'ottava ed ultima finì senza alcun frutto nel 1272'. 1272 suggests Edward's campaign is folded into the eighth. Standard liceo anthology."),
    W("si-1901-fumagalli-piccolo-dizionario", label="Fumagalli, Piccolo dizionario dei nomi propri italiani di persone (1901)", author="Giuseppe Fumagalli", work="Piccolo dizionario dei nomi propri italiani di persone",
      year_label="1901", year_sort="1901", place_publisher="Genova: A. Donath", genre="Reference", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="L2 8", highest_ordinal="8",
      organized_by="entry", scheme_family="", signature_match="", how_verified=FTS2, url=IA("piccolodizionar00fumagoog"), verification_level="snippet",
      notes="fts snippet: 'Luigi IX re di Francia, morto nella ottava crociata a Tunisi il 1270 (25 agosto)'."),
    W("si-1873-bocci-dizionario-dantesco", label="Bocci, Dizionario storico, geografico, universale della Divina commedia (Turin: Paravia, 1873)", author="Donato Bocci",
      work="Dizionario storico, geografico, universale della Divina commedia di Dante Alighieri", year_label="1873", year_sort="1873", place_publisher="Torino: G. B. Paravia", genre="Reference",
      census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="L2 8", highest_ordinal="8", organized_by="entry", scheme_family="", signature_match="", how_verified=FTS2,
      url=IA("dizionariostori00boccgoog"), verification_level="snippet", notes="fts snippet: 'Prese la croce con S. Luigi nella ottava crociata, e introdusse nel suo regno molte riforme'. School-publisher Dante dictionary."),
    W("si-1867-storia-italia-medio-evo", label="Storia d'Italia nel Medio Evo (1867)", author="[not recorded in the archive.org record]", work="Storia d'Italia nel Medio Evo",
      year_label="1867", year_sort="1867", genre="School", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="D 5 (1217, Honorius III), F 6 ('Federigo II svevo fu il duce della sesta crociata ... 1228')",
      highest_ordinal="6", organized_by="narrative", scheme_family="", signature_match="", how_verified=FTS2, url=IA("bub_gb_ehlX9dSw8WEC"), verification_level="snippet",
      notes="fts snippets (1840-69 window re-run 13 Dec): 'Onorio III, mossero al comando della quinta crociata (1217)'; 'Federigo II svevo fu il duce della sesta crociata che avvenne nell'anno 1228'."),
    W("si-1848-manuale-storico-universale", label="Manuale storico universale (1848)", author="[not recorded]", work="Manuale storico universale", year_label="1848", year_sort="1848",
      genre="Chronology", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="F 6 ('1228 Sesta Crociata dell'Imperatore Federigo II')", highest_ordinal="6", organized_by="chronological table",
      scheme_family="", signature_match="", how_verified=FTS2, url=IA("bub_gb_WAxfnNrbP4MC"), verification_level="snippet", notes="fts snippet: '1228 Sesta Crociata dell'Imperatore Federigo II'."),
    W("si-1841-benigni-discorso", label="Benigni (Mons. Jacopo), Discorso ... with a chronology (1841)", author="Jacopo Benigni", work="Discorso di monsignore Jacopo Benigni", year_label="1841", year_sort="1841",
      genre="Chronology", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="L1 5 ('1249 Quinta crociata intrapresa da Luigi IX')", highest_ordinal="5", organized_by="chronological list",
      scheme_family="", signature_match="", how_verified=FTS2, url=IA("bub_gb_tAKwzuexXZwC"), verification_level="snippet",
      notes="fts snippet: '1249 Quinta crociata intrapresa da Luigi IX re di Francia, e diretta'. The French-six shape (everything 1202-1248 in the fourth; Louis IX fifth and sixth), as reported in Teatro universale's footnote."),
    W("si-1856-compendio-storia-universale", label="Compendio di storia universale (1856)", author="[not recorded]", work="Compendio di storia universale", year_label="1856", year_sort="1856",
      genre="School", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="5th, then 'la sesta e l'ultima' (L1-L2, ending at Tunis); a six", highest_ordinal="6", organized_by="narrative",
      scheme_family="", signature_match="", how_verified=FTS2, url=IA("bub_gb_4ZuiR3_gswgC"), verification_level="snippet",
      notes="fts snippets: 'Vent'anni dopo la quinta crociata cominciò la sesta e l'ultima, presieduta dal ...'; '... morì egli di peste dinanzi a Tunisi. Con la sesta crociata terminarono le imprese de' cristiani'. Twenty years before 1248 = 1228, so the fifth is Frederick's; coded F 5 and L1 6 (Louis IX's two as one sixth, not split)."),
    W("si-1866-rivista-generale-palestina", label="Rivista generale della Palestina antica e moderna (1866)", author="[not recorded]", work="Rivista generale della Palestina antica e moderna", year_label="1866", year_sort="1866",
      genre="Popular history", census_frame="strand_i_sweep", enumerates="partial", numbering_shorthand="D 5 (Honorius III), F 6 (Gregory IX)", highest_ordinal="6", organized_by="chronological summary",
      scheme_family="", signature_match="", how_verified=FTS2, url=IA("rivistagenerale00piergoog"), verification_level="snippet",
      notes="fts snippets: 'Crociata di cinquanta mila fanciulli. Quinta crociata sotto il pontificato d'Onorio III'; 'Francesco d'Assisi in Palestina. Sesta crociata sotto il pontificato di Gregorio IX'."),
]

CL = [
    ("si-1861-programma-istruzione-tecnica", "main", "", "total", "7", "Epoca delle Crociate, 1096-1270 ... le sette crociate; loro conseguenze", "p. 302 (leaf 324), page image", {}),
    ("si-1896-programma-accademia-navale", "main", "", "total", "8", "Particolari avvenimenti di ciascuna delle otto crociate principali", "p. 1130 (leaf 9), Storia generale no. 11, page image", {}),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "main", "C", "ordinal", "4", "Quarta crociata. - Isacco Angelo, imperatore greco, era stato spogliato del trono", "leaf 951", {}),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "main", "D", "unnumbered", "", "Dopo l'insignificante crociata di Andrea re di Ungheria (1217), Giovanni re di Gerusalemme ... prese Damiata", "leaf 951", {}),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "main", "F", "ordinal", "5", "Quinta crociata. - Federico II degli Hohenstaufen, il più grande degli imperatori tedeschi", "leaf 952", {}),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "main", "L1", "ordinal", "6", "Sesta crociata. - Luigi IX, re di Francia, chiamato San Luigi, imprendendo, nel 1249, una nuova crociata", "leaf 952", {}),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "main", "E", "ordinal", "7", "Settima crociata. - Questa settima ed ultima crociata fu intrapresa dall'Inghilterra", "leaf 952", {"label": "last"}),
    ("si-1888-casagrandi-storia-cronologia", "main", "D", "ordinal", "5", "1216. Quinta Crociata.", "leaf 217", {}),
    ("si-1888-casagrandi-storia-cronologia", "main", "F", "ordinal", "6", "1228. Sesta Crociata.", "leaf 217", {}),
    ("si-1888-casagrandi-storia-cronologia", "main", "L1", "ordinal", "7", "1248. Federico II respinto da Parma. Settima Crociata.", "leaf 217", {}),
    ("si-1888-casagrandi-storia-cronologia", "main", "L2", "ordinal", "8", "1270. Ottava Crociata.", "leaf 217", {}),
    ("si-1890-zalla-storia-medio-evo", "main", "C", "ordinal", "4", "Innocenzo III predicò una quarta Crociata", "p. 91 (leaf 95), page image", {}),
    ("si-1890-zalla-storia-medio-evo", "main", "F", "ordinal", "5", "Federigo II ne intraprese una quinta nel 1228", "p. 91 (leaf 95), page image", {}),
    ("si-1890-zalla-storia-medio-evo", "main", "L1", "ordinal", "6", "La sesta e settima Crociata furono intraprese da Luigi IX il Santo", "p. 91 (leaf 95), page image", {}),
    ("si-1890-zalla-storia-medio-evo", "main", "L2", "ordinal", "7", "La sesta e settima Crociata furono intraprese da Luigi IX il Santo, re di Francia (1248-1270)", "p. 91 (leaf 95), page image", {}),
    ("1894-giovanni-bragagnolo", "main", "C", "ordinal", "4", "La quarta crociata s'era arrestata a Costantinopoli", "leaf 513", {"verification_level": "full_text"}),
    ("1894-giovanni-bragagnolo", "main", "D", "ordinal", "5", "VII. Quinta crociata. - ... ma il papa Innocenzo III non aveva punto rinunziato a conquistar Gerusalemme. Alle sue esortazioni tre re presero la croce: Giovanni d'Inghilterra, Andrea d'Ungheria e Federico", "leaf 513", {"verification_level": "full_text"}),
    ("1894-giovanni-bragagnolo", "main", "F", "ordinal", "6", "VIII. Sesta crociata. - Miglior risultato ebbe però la VI crociata. L'Imperatore Federico II", "leaf 514", {"verification_level": "full_text"}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "", "total", "8", "Contansi otto crociate", "p. 446 (leaf 454), page image", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "H6", "ordinal", "4", "la quarta, nel 1195, da pp. Celestino III e dall'imp. Enrico VI", "p. 446 (leaf 454), page image", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "C", "ordinal", "5", "la quinta, nel 1198, per ordine di pp. Innocenzo III, in cui furono impegnati i francesi, i tedeschi ed i veneziani", "p. 446 (leaf 454), page image", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "D", "ordinal", "6", "la sesta, sotto il medesimo pp., cominciò tumultuariamente, nel 1213, e finì colla rotta de' cristiani", "p. 446 (leaf 454), page image", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "L1", "ordinal", "7", "la settima, risoluta nel concilio di Lione del 1245, intrapresa da s. Luigi", "pp. 446-447 (leaves 454-455), page image", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "main", "L2", "ordinal", "8", "l'ottava, che fu la seconda di s. Luigi, e l'ultima di tutte, nel 1268", "p. 447 (leaf 455), page image", {"label": "last"}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "alt", "H6", "ordinal", "4", "Quarta Crociata. Nel 1194, Enrico VI pensa a una nuova crociata", "leaf 456 (OCR heading)", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "alt", "D", "ordinal", "5", "Colonna Giovanni. Card., legato presso i crociati nella quinta crociata (v.)", "leaf 401 (OCR; cross-reference entry)", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "alt", "F", "ordinal", "6", "Sesta Crociata. L'anno 1230 pp. Gregorio segna la pace di S. Germano, assolve l'imperatore", "leaf 457 (OCR heading)", {}),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "alt", "L2", "ordinal", "8", "Ottava Crociata. Ma s. Luigi non perde la speranza di rivedere l'oriente ... nel 1270 parte", "leaf 458 (OCR heading)", {}),
    ("si-1873-rovighi-arte-militare", "main", "C", "ordinal", "4", "quarta crociata durò dal 1202 al 1204", "fts snippet", {}),
    ("si-1873-rovighi-arte-militare", "main", "D", "ordinal", "5", "La quinta crociata incominciò sotto il pontificato d'Onorio", "fts snippet", {}),
    ("si-1873-rovighi-arte-militare", "main", "F", "ordinal", "6", "La sesta crociata fu compita sotto il pontificato di Gregorio", "fts snippet", {}),
    ("si-1873-rovighi-arte-militare", "main", "L1", "ordinal", "7", "La settima crociata fu intrapresa sotto il pontificato d'Innocenzo", "fts snippet", {}),
    ("si-1873-rovighi-arte-militare", "main", "L2", "ordinal", "8", "L'ottava ed ultima crociata fu intrapresa sotto il pontificato", "fts snippet", {"label": "last"}),
    ("si-1896-almanacco-italiano", "main", "C", "ordinal", "4", "Quarta crociata. Presa di Costantinopoli dai Crociati", "leaf 378", {}),
    ("si-1896-almanacco-italiano", "main", "D", "ordinal", "5", "Buondelmonte in Firenze. Quinta crociata. Invasione di Gengis-kan.", "leaf 378", {}),
    ("si-1896-almanacco-italiano", "main", "F", "ordinal", "6", "Invasione di Gengis-kan. Sesta crociata.", "leaf 378", {}),
    ("si-1896-almanacco-italiano", "main", "L2", "ordinal", "8", "Corradino. Ottava crociata. Rodolfo di Absburgo", "leaf 378", {}),
    ("si-1888-thouar-racconti-storici", "main", "", "total", "8", "accennare le principali vicende delle otto Crociate", "fts snippet", {}),
    ("si-1888-thouar-racconti-storici", "main", "L1", "ordinal", "7", "al riconquisto de' luoghi santi, la settima crociata. (Edit.)", "fts snippet", {}),
    ("si-1888-thouar-racconti-storici", "main", "L2", "ordinal", "8", "L'ottava ed ultima Crociata fu fatta nel 1270", "fts snippet", {"label": "last"}),
    ("si-1872-joinville-sesta-crociata", "main", "L1", "ordinal", "6", "La sesta crociata, ovvero l'istoria della santa vita e delle grandi cavallerie di re Luigi IX", "title", {}),
    ("si-1861-pepe-corso-istoria-moderna", "main", "", "total", "7", "le sette Crociate che gli Europei vi travagliarono per duecento", "fts snippet", {}),
    ("si-1906-benigni-storia-sociale-chiesa", "main", "L1", "ordinal", "7", "Settima crociata condotta da Luigi IX re di Francia 1248-54", "fts snippet", {}),
    ("si-1903-petrocchi-lingua-storia-letteraria", "main", "L1", "ordinal", "7", "La settima crociata (1248-1254) compiuta da Luigi IX", "fts snippet", {}),
    ("si-1903-petrocchi-lingua-storia-letteraria", "main", "L2", "ordinal", "8", "seguirlo nell'ottava crociata contro il signore di Tunisi", "fts snippet", {}),
    ("si-1900-dancona-bacci-manuale", "main", "L2", "ordinal", "8", "ma l'ottava ed ultima finì senza alcun frutto nel 1272", "fts snippet", {"label": "last"}),
    ("si-1901-fumagalli-piccolo-dizionario", "main", "L2", "ordinal", "8", "Luigi IX re di Francia, morto nella ottava crociata a Tunisi il 1270", "fts snippet", {}),
    ("si-1873-bocci-dizionario-dantesco", "main", "L2", "ordinal", "8", "Prese la croce con S. Luigi nella ottava crociata", "fts snippet", {}),
    ("si-1867-storia-italia-medio-evo", "main", "D", "ordinal", "5", "Onorio III, mossero al comando della quinta crociata (1217)", "fts snippet", {}),
    ("si-1867-storia-italia-medio-evo", "main", "F", "ordinal", "6", "Federigo II svevo fu il duce della sesta crociata che avvenne nell'anno 1228", "fts snippet", {}),
    ("si-1848-manuale-storico-universale", "main", "F", "ordinal", "6", "1228 Sesta Crociata dell'Imperatore Federigo II", "fts snippet", {}),
    ("si-1841-benigni-discorso", "main", "L1", "ordinal", "5", "1249 Quinta crociata intrapresa da Luigi IX re di Francia", "fts snippet", {}),
    ("si-1856-compendio-storia-universale", "main", "F", "ordinal", "5", "Vent'anni dopo la quinta crociata cominciò la sesta e l'ultima", "fts snippet", {}),
    ("si-1856-compendio-storia-universale", "main", "L1", "ordinal", "6", "cominciò la sesta e l'ultima ... Con la sesta crociata terminarono le imprese de' cristiani", "fts snippet", {"label": "last"}),
    ("si-1866-rivista-generale-palestina", "main", "D", "ordinal", "5", "Quinta crociata sotto il pontificato d'Onorio III", "fts snippet", {}),
    ("si-1866-rivista-generale-palestina", "main", "F", "ordinal", "6", "Sesta crociata sotto il pontificato di Gregorio IX", "fts snippet", {}),
    ("si-1840-moroni-dizionario-cro", "main", "C", "ordinal", "5", "Quinta Crociata 1198-1204. Mentre la desolazione, e il dolore", "fts snippet (vol. 18/19, art. Crociate)", {}),
    ("si-1857-storia-di-gerusalemme", "main", "C", "ordinal", "6", "1198. Si mette in viaggio la sesta Crociata, che non produsse alcun effetto", "fts snippet", {}),
]

REASONS = [
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "alternative_reckoning", "count", "H6;C;D;F", "Contansi otto crociate ... la quarta, nel 1195 ... la quinta, nel 1198 ... la sesta ... nel 1213",
     "full_text", "Summary list is Moréri's eight; the body's headings make Frederick sixth. Two counts in one article."),
]

STEMMA = [
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "si-1848-pomba-nuova-enciclopedia-4", "", "", "inferred", "Same article text (sections Quarta, Quinta = Frederick II, Sesta = Louis IX, Settima = Edward 'settima ed ultima'); Boccardo's Nuova enciclopedia italiana is the UTET sixth edition of Pomba's encyclopedia."),
    ("si-1872-joinville-sesta-crociata", "", "", "Jean de Joinville, Vie de saint Louis (Trecento Italian version)", "documented", "Translation; the ordinal is in the Italian edition's title."),
]

FR_ADD = [
    ("IS03", "i_school", "Official programmes", "Casati-law programmes 1860-61 (istruzione tecnica); state exam programmes (Accademia navale 1896)", "1860-1914", "Italian", "school", "archive.org (Codice; Gazzetta Ufficiale)",
     "si-1861-programma-istruzione-tecnica;si-1896-programma-accademia-navale", "partial", "Two programmes found by the 'sette/otto crociate' sweep; the ginnasio/liceo programmes of 1867, 1884, 1888, 1904 and other Gazzetta exam programmes not read", "1", "full"),
    ("IR06", "i_ref", "Boccardo; Ceccaroni", "Nuova enciclopedia italiana (UTET, 6th ed. of Pomba); Dizionario ecclesiastico illustrato", "1875-1897", "Italian", "reference", "archive.org",
     "si-1878-boccardo-nuova-enciclopedia-italiana-6;si-1897-ceccaroni-dizionario-ecclesiastico", "partial", "Boccardo vol. VI read (OCR); the 1882 supplement volume seen in snippets only", "1", "full"),
    ("IS04", "i_school", "School manuals 1870-1914", "Zalla 1890 (Bemporad), Bragagnolo 1894 (Paravia), Casagrandi 1888, D'Ancona-Bacci 1900", "1870-1914", "Italian", "school", "archive.org",
     "si-1890-zalla-storia-medio-evo;1894-giovanni-bragagnolo;si-1888-casagrandi-storia-cronologia;si-1900-dancona-bacci-manuale", "partial", "Found by sweep; not a census", "1", "sample"),
]

WA_ADD = [
    ("si-1861-programma-istruzione-tecnica", "IS03", "programme", "school", "none_stated", "Ministero della pubblica istruzione", "", "Official programme"),
    ("si-1896-programma-accademia-navale", "IS03", "programme", "exam", "none_stated", "Gazzetta Ufficiale", "", "State exam programme"),
    ("si-1878-boccardo-nuova-enciclopedia-italiana-6", "IR06", "reference", "general", "none_stated", "UTET", "Nuova enciclopedia italiana", ""),
    ("si-1897-ceccaroni-dizionario-ecclesiastico", "IR06", "reference", "clergy", "catholic", "Vallardi", "", ""),
    ("si-1888-casagrandi-storia-cronologia", "IS04", "chronology_table", "school", "none_stated", "", "", ""),
    ("si-1890-zalla-storia-medio-evo", "IS04", "school", "school", "none_stated", "Bemporad", "", ""),
    ("1894-giovanni-bragagnolo", "IS04", "school", "school", "none_stated", "Paravia", "", "Prior row upgraded"),
    ("si-1900-dancona-bacci-manuale", "IS04", "school", "school", "none_stated", "Barbèra", "", "Snippet"),
    ("si-1872-joinville-sesta-crociata", "IT01", "high_narrative", "general", "unknown", "Romagnoli", "Scelta di curiosità letterarie", "Translation; snippet"),
]

FC = "archive.org full-text search (fts), browser console"
LOG = [
    (FC, '"quinta crociata"', "year 1870-1889", "67", "67", "si-1878-boccardo-nuova-enciclopedia-italiana-6; si-1888-casagrandi-storia-cronologia; si-1873-rovighi-arte-militare; si-1896-almanacco-italiano"),
    (FC, '"quinta crociata"', "year 1890-1914", "43", "43", ""),
    (FC, '"sesta crociata"', "year 1870-1889", "52", "52", "si-1872-joinville-sesta-crociata"),
    (FC, '"sesta crociata"', "year 1890-1914", "26", "26", "1894-giovanni-bragagnolo"),
    (FC, '"settima crociata"', "year 1870-1889", "22", "22", ""),
    (FC, '"settima crociata"', "year 1890-1914", "35", "35", "si-1890-zalla-storia-medio-evo; si-1906-benigni-storia-sociale-chiesa; si-1903-petrocchi-lingua-storia-letteraria"),
    (FC, '"ottava crociata"', "year 1870-1889", "8", "8", "si-1873-bocci-dizionario-dantesco"),
    (FC, '"ottava crociata"', "year 1890-1914", "16", "16", "si-1897-ceccaroni-dizionario-ecclesiastico; si-1901-fumagalli-piccolo-dizionario"),
    (FC, '"quarta crociata"', "year 1870-1889", "228", "0", "not read (too common)"),
    (FC, '"quarta crociata"', "year 1890-1914", "291", "0", "not read (too common)"),
    (FC, '"ottava ed ultima"', "year 1870-1889", "23", "23", "si-1888-thouar-racconti-storici"),
    (FC, '"ottava ed ultima"', "year 1890-1914", "32", "32", "si-1900-dancona-bacci-manuale"),
    (FC, '"quinta crociata"', "year 1840-1869", "177", "100", "re-run of the window lost on 12 Dec; first 100 read: si-1867-storia-italia-medio-evo; si-1856-compendio-storia-universale; si-1866-rivista-generale-palestina; si-1841-benigni-discorso; Moroni C 5; Storia di Gerusalemme C 6"),
    (FC, '"sesta crociata"', "year 1840-1869", "84", "84", "re-run of the window lost on 12 Dec: si-1848-manuale-storico-universale"),
    (FC, '"otto crociate"', "year 1823-1869", "13", "13", "already coded rows (Moroni) and non-crusade uses"),
    (FC, '"otto crociate"', "year 1870-1914", "10", "10", "si-1896-programma-accademia-navale; si-1888-thouar-racconti-storici"),
    (FC, '"sette crociate"', "year 1823-1914", "12", "12", "si-1861-programma-istruzione-tecnica; si-1861-pepe-corso-istoria-moderna"),
    (FC, '"le crociate furono otto" / "le crociate furono sette"', "year 1800-1914", "0", "0", ""),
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
    wid = w["work_id"]
    if wid == "1894-giovanni-bragagnolo":
        w.update(label="Bragagnolo, Storia del medio evo (476-1313) (Turin: Paravia, 1894)", work="Storia del medio evo dalla caduta dell'impero romano d'Occidente alla morte di Enrico VII di Lussemburgo (476-1313)",
                 place_publisher="Torino: G. B. Paravia", pages="leaves 513-514; contents leaf 696", enumerates="yes",
                 numbering_shorthand="C 4, D 5 ('VII. Quinta crociata'), F 6 ('VIII. Sesta crociata ... Federico II'), L1 7, L2 8 ('IX. Settima e ottava crociata')", highest_ordinal="8",
                 organized_by="numbered sections", scheme_family="modern_eight", signature_match="modern", how_verified=B, url=IA("storiadelmedioe00braggoog"), verification_level="full_text", research_pass=w["research_pass"] or "strand_i")
        add_note(w, "notes", "Upgraded from snippet: sections VII Quinta crociata (Innocent III; John of England, Andrew II and Frederick took the cross), VIII Sesta crociata ('Miglior risultato ebbe però la VI crociata. L'Imperatore Federico II'), IX Settima e ottava crociata. Paravia school manual.")
    if wid == "si-1845-levi-alvares-elementi-it":
        add_note(w, "notes", "Page images viewed 13 Dec 2026: title page (n5: 'Elementi di storia generale ... Lévi (Alvarès), libera traduzione italiana con note ed aggiunte d'Eustachio Della Latta delle Scuole Pie, Volume secondo ... Firenze, per Ricordi e Jouhaud, 1845'), 'QUARTA CROCIATA (1202-1204)' p. 137 (n139), 'OTTAVA ED ULTIMA CROCIATA (1270)' p. 143 (n145).")
        w["how_verified"] = IMG2 + " (title page, pp. 137, 143); other headings OCR"
    if wid == "sc-1821-prezziner-storia-chiesa":
        add_note(w, "notes", "Page images (MDZ IIIF) viewed 13 Dec 2026: 'la quinta Crociata, che intraprendevasi per l'oriente ... Andrea re d'Ungheria' p. 191 (canvas 195); 'avrebbe aggrandita la settima Crociata' p. 240 (canvas 244). Confirmed.")
    if wid == "1851-cesare-cantu":
        add_note(w, "notes", "Page images viewed 13 Dec 2026: 'CAPITOLO QUARTO Quinta e sesta crociata, 1218-29' p. 60 (n63); 'CAPITOLO DECIMOSETTIMO. Settima e ottava crociata, 1248-70' p. 204 (n207). Confirmed.")
        w["how_verified"] = IMG2 + " (pp. 60, 204); other headings OCR"
    if wid == "si-1845-teatro-universale":
        add_note(w, "notes", "Page images viewed 13 Dec 2026: running head '(... 1845)' p. 67; 'Condizioni dell'Oriente dopo la Quinta Crociata' p. 52 (n61). Same text continues in Boccardo's Nuova enciclopedia italiana (1878; si-1878-boccardo-nuova-enciclopedia-italiana-6).")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
for c in claims:
    if c["work_id"] == "1894-giovanni-bragagnolo" and c["claim_id"] in ("c00897", "c00898"):
        c.update(phrase="IX. Settima e ottava crociata. - Non erano passati nove anni dal trattato di S. Germano", locator="leaf 514; contents leaf 696", evidence_scope="claim",
                 verification_level="full_text", checked_on=TODAY, coder=CODER)
nxt = 3201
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
rn = 221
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
fc, fr = read(SI / "frame.csv")
fh = {r["frame_id"] for r in fr}
for r in FR_ADD:
    if r[0] not in fh:
        fr.append(dict(zip(fc, r)))
for r in fr:
    if r["frame_id"] == "IR05":
        r.update(existing_work_ids="si-1878-boccardo-nuova-enciclopedia-italiana-6", status="partial", notes="Boccardo's Nuova enciclopedia italiana (6th ed. of Pomba, 1875-88) vol. VI read (13 Dec); Enciclopedia italiana and other editions not read")
    if r["frame_id"] == "IS02":
        r.update(existing_work_ids="1894-giovanni-bragagnolo;si-1890-zalla-storia-medio-evo;si-1888-casagrandi-storia-cronologia", status="partial", notes="Session 2 (13 Dec): Zalla, Bragagnolo, Casagrandi read; Ricotti, Bertolini, Rinaudo, Manfroni and the ginnasio/liceo programmes of 1867, 1884, 1888, 1904 not read")
write(SI / "frame.csv", fc, fr)
ac, wa = read(SI / "work_attrs.csv")
ah = {r["work_id"] for r in wa}
for r in WA_ADD:
    if r[0] not in ah:
        wa.append(dict(zip(ac, r)))
write(SI / "work_attrs.csv", ac, wa)

lc, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
