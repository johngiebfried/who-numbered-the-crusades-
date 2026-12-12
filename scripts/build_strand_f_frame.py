"""Build data/strand_f/frame.csv (Strand F, Session 0, 8 December 2026).

Seeds (protocol section 4), start nodes (section 6 and Amendment 1.2, plus candidates found by the keyed sweep),
the medieval check (section 7) and the screened catalog hits (data/strand_f/catalog_raw/*.tsv) go into one frame.
Tiers (protocol section 4): tier 1 = every seed, start node and medieval text, plus every catalog hit whose title
promises a list of crusades or a holy-war chapter; tier 2 = a seeded sample of 10 per frame from the remaining
catalog hits, random.Random(20261206).sample over the sorted frame ids; tier 3 = the rest, listed and unread.

Catalog hits were screened twice before they reached the frame: in the browser by title words (scripts/browser/
strand_f.js, SCREEN) and here by EXCLUDE below, which drops genres that cannot carry a list of past crusades
(indulgence and Cruzada-bull administration, lotteries, pilgrim guides, Bellum Judaicum, devotional uses of
"cruciatus"). Raw hit counts per query are in data/search_log.csv. Rerunnable; overwrites frame.csv. MIT License.
"""
import csv
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SF = ROOT / "data" / "strand_f"
COLS = ["frame_id", "frame", "author", "work", "editions_targeted", "language", "register_provisional", "where_available",
        "existing_work_ids", "pair", "status", "notes", "tier", "read_plan", "session", "ranks", "catalog_ref"]
PREFIX = {"f_papal": "FP", "f_turk": "FT", "f_sources": "FS", "f_orders": "FO", "f_calendar": "FK", "f_chronicle": "FC",
          "f_medieval": "FM", "start_node": "FN"}
REG = {"f_papal": "papal_history", "f_turk": "propaganda", "f_sources": "source_edition", "f_orders": "erudite",
       "f_calendar": "calendar", "f_chronicle": "chronology_table", "f_medieval": "erudite"}
SESSION = {"f_papal": "1", "f_turk": "2", "f_sources": "2", "f_orders": "3", "f_calendar": "3", "f_chronicle": "3",
           "f_medieval": "4", "start_node": "1"}

# ---------------------------------------------------------------- seeds (protocol section 4; 'added' = not in the protocol's examples)
# (frame, author, work, editions, language, register, existing_work_ids, ranks, notes)
SEEDS = [
    ("f_papal", "Bartolomeo Platina", "Vitae pontificum (Liber de vita Christi ac omnium pontificum)", "Venice 1479 (first); Nuremberg 1481; Treviso 1485; continued editions Cologne 1529/1530, 1540, 1551 (Panvinio's continuation from 1562)", "Latin", "papal_history", "", "unknown", "Seed. Read the first and the last continued edition before 1675 (Amendment 1.4). Lemaire de Belges (1511; English 1539) cites 'Platyne' at the second 'passage vnyuersall'"),
    ("f_papal", "Onofrio Panvinio", "Continuation of Platina; Epitome pontificum Romanorum; Romani pontifices et cardinales", "Venice 1557 (Epitome); Venice 1562 (Platina with continuation); Cologne 1568, 1574", "Latin", "papal_history", "", "unknown", "Seed"),
    ("f_papal", "Alfonso Chacón (Ciaconius)", "Vitae et gesta summorum pontificum", "Rome 1601 (first); Rome 1630", "Latin", "papal_history", "", "unknown", "Seed"),
    ("f_papal", "Cesare Baronio", "Annales ecclesiastici, t. XI-XII (to 1198)", "Rome 1605, 1607; Antwerp reprints", "Latin", "papal_history", "", "unknown", "Seed; read 1095-1198"),
    ("f_papal", "Abraham Bzovius", "Annales ecclesiastici post Baronium, t. XIII-", "Rome/Cologne 1616-", "Latin", "papal_history", "", "unknown", "Seed; read 1198-1272"),
    ("f_papal", "Gilbert Génébrard", "Chronographia", "Paris 1567 (2 books); Paris 1580; Paris 1585 (4 books); Lyon 1599", "Latin", "papal_history", "", "unknown", "Seed"),
    ("f_papal", "Odorico Rinaldi (Raynaldus)", "Annales ecclesiastici ab anno 1198", "Rome 1646-1677", "Latin", "papal_history", "", "unknown", "Seed (added): Baronius's continuator for the thirteenth century inside the window"),
    ("f_papal", "Henri de Sponde (Spondanus)", "Annales ecclesiastici Baronii in epitomen redacti; Annalium ... continuatio", "Paris 1612 (epitome); Paris 1639 (continuation from 1197)", "Latin", "papal_history", "", "unknown", "Seed (added)"),
    ("f_papal", "Johannes Stella", "Vitae ducentorum et triginta summorum pontificum", "Venice 1505; Basel 1507", "Latin", "papal_history", "", "unknown", "Seed (added)"),
    ("f_papal", "Gonzalo de Illescas", "Historia pontifical y católica", "Salamanca/Burgos 1565-1574; Segunda parte 1622", "Spanish", "papal_history", "", "unknown", "Seed (added from USTC 5046414, 5014383)"),
    ("f_turk", "Pius II (Enea Silvio Piccolomini)", "Orations (Mantua 1459 'Cum bellum hodie'; Frankfurt and Wiener Neustadt 1454-55) and bull 'Ezechielis prophetae' (1463)", "Bull: Mainz 1463 (ISTC ip00655750, German ip00655800); orations: Opera, Basel 1551", "Latin", "propaganda", "", "unknown", "Seed"),
    ("f_turk", "Bessarion", "Orationes contra Turcos (Epistolae et orationes)", "Paris 1471; 1543 (USTC 814297)", "Latin", "propaganda", "", "unknown", "Seed"),
    ("f_turk", "Benedetto Accolti", "De bello a Christianis contra barbaros gesto pro Christi sepulchro et Iudaea recuperandis", "Venice 1532; Basel 1544; Florence 1623", "Latin", "propaganda", "", "unknown", "Seed; a First Crusade history written as exhortation"),
    ("f_turk", "Lateran V (Leo X)", "Crusade bulls and orations of the Fifth Lateran Council (1512-17)", "Rome 1512-1517", "Latin", "propaganda", "", "unknown", "Seed (class); editions to be identified"),
    ("f_turk", "Martin Luther; Sebastian Franck; others (VD16)", "Türkenschriften 1520-1600", "Luther, Vom Kriege wider die Türcken (Wittenberg 1529); Franck, Chronica und beschreibung der Türckey (Augsburg 1530)", "German", "propaganda", "", "unknown", "Seed (class); the screened USTC and VD hits are the rest of the class"),
    ("f_turk", "Nikolaus Reusner (ed.)", "Selectissimarum orationum et consultationum de bello Turcico variorum et diversorum auctorum volumina", "Leipzig 1595-1596", "Latin", "propaganda", "", "unknown", "Seed (added; USTC 693168)"),
    ("f_turk", "Richard Knolles", "The Generall Historie of the Turkes", "London 1603; 1610; 1621; 1631; 1638", "English", "high_narrative", "", "unknown", "Seed (added). EEBO-TCP sweep: 'vndertaketh a second expedition toward the Holy land with his sons' (relative?)"),
    ("f_turk", "Celio Agostino Curione", "Sarracenicae historiae libri tres", "Basel 1567/1568; English (Newton) 1575", "Latin", "erudite", "", "unknown", "Seed (added; USTC 617662). EEBO-TCP sweep, English 1575: 'there was a thyrde Voyage and expedition made thyther'"),
    ("f_turk", "Francesco Sansovino", "Historia universale dell'origine et imperio de' Turchi", "Venice 1560; 1564; 1573; 1582; 1600", "Italian", "erudite", "", "unknown", "Seed (added)"),
    ("f_turk", "Paolo Giovio", "Commentario de le cose de' Turchi", "Rome 1532; Venice 1541", "Italian", "erudite", "", "unknown", "Seed (added)"),
    ("f_sources", "Robert the Monk", "Historia Hierosolymitana", "Cologne c. 1472 (ISTC ir00207000); German Augsburg 1482; Basel 1533 (Bellum Christianorum principum)", "Latin", "source_edition", "", "unknown", "Seed; a medieval text in print (chain rule 3 if cited)"),
    ("f_sources", "William of Tyre (ed. Poyssel; Herold's continuation)", "Belli sacri historia; German Pantaleon; French Du Préau", "Basel 1549 (Latin); Basel 1564 and 1574 (Pantaleon, German); Paris 1573 (Du Préau, Histoire de la guerre saincte)", "Latin", "source_edition", "se-1549-herold-bello-sacro", "unknown", "Seed. Herold 1549 read in Strand E: no number outside the medieval text. Du Préau 1573 not found in Strand E"),
    ("f_sources", "Justus Reuber (ed.)", "Veterum scriptorum qui Caesarum et Imperatorum Germanicorum res ... gestas literis mandarunt", "Frankfurt 1584", "Latin", "source_edition", "", "unknown", "Seed"),
    ("f_sources", "Reiner Reineck (ed.)", "Chronicon Hierosolymitanum, id est, de bello sacro historia", "Helmstedt 1584", "Latin", "source_edition", "se-1584-reineck-chronicon", "unknown", "Seed; prior negative (Strand E)"),
    ("f_sources", "Jacques Bongars (ed.)", "Gesta Dei per Francos", "Hanau 1611", "Latin", "source_edition", "se-1611-bongars-gesta", "unknown", "Seed; prior negative (Strand E) outside the medieval texts; vol. II holds Sanudo's Secreta (f_medieval)"),
    ("f_sources", "Paolo Emilio", "De rebus gestis Francorum", "Paris 1516-1539; French translations", "Latin", "high_narrative", "", "unknown", "Seed"),
    ("f_sources", "Jacob Gretser SJ", "De Cruce Christi", "Ingolstadt 1598, 1600, 1605 (3 vols)", "Latin", "erudite", "", "unknown", "Seed. Miraeus sends readers to it ('Gretserum ... consulat'); chain rule 2 applies"),
    ("f_sources", "Jacques de Vitry", "Historia orientalis (ed. Moschus)", "Douai 1597", "Latin", "source_edition", "", "unknown", "Seed (added; USTC 111095)"),
    ("f_sources", "Pierre d'Outreman SJ", "La vie du vénérable Pierre l'Hermite ... avec un brief recueil des croisades", "Valenciennes 1632 (?); Paris 1645 (USTC 6041498); 1631 edition in USTC 1117042", "French", "erudite", "", "unknown", "Seed (added): the title promises a 'brief recueil des croisades' before Maimbourg"),
    ("f_orders", "Giacomo Bosio", "Dell'istoria della sacra religione et illma militia di S. Giovanni Gierosolimitano", "Rome 1594-1602 (3 parts); Rome 1621-1630; French (Baudoin, Naberat) Paris 1629, 1643, 1659", "Italian", "erudite", "", "unknown", "Seed"),
    ("f_orders", "Knights of St John", "Statute editions (Stabilimenta Rhodiorum militum; Statuta Hospitalis Hierusalem)", "Ulm 1496; Rome 1556; Rome 1588", "Latin", "reference", "", "unknown", "Seed"),
    ("f_orders", "Pierre Dupuy; others", "Templar histories (Traitez concernant l'histoire de France: la condamnation des Templiers)", "Paris 1654", "French", "erudite", "", "unknown", "Seed (class)"),
    ("f_orders", "Caspar Schütz; others", "Teutonic Order histories (Historia rerum Prussicarum)", "Zerbst 1592; Leipzig 1599", "German", "high_narrative", "", "unknown", "Seed (class)"),
    ("f_orders", "Andrés Mendo SJ", "De ordinibus militaribus disquisitiones canonicae", "Salamanca 1657; Lyon 1668", "Latin", "erudite", "", "unknown", "Seed"),
    ("f_orders", "André Favyn", "Le théâtre d'honneur et de chevalerie", "Paris 1620 (first); English (The Theater of Honour and Knight-hood) London 1623", "French", "erudite", "", "unknown", "Seed. EEBO-TCP sweep, English 1623: 'The Second Voyage to the Holy-Land was made by our King Lewes the younger', 'the Third Voyage', 'Of the Fourth Voyage to the Holy-Land Thibault Count Palatine of Brie and of Champaigne' (1198). Also a start-node candidate (FN11)"),
    ("f_orders", "Aubertus Miraeus", "Origines equestrium sive militarium ordinum libri duo", "Antwerp 1609 (first); Cologne 1638 (2nd, se-1638-miraeus-origines)", "Latin", "erudite", "se-1638-miraeus-origines", "no", "Seed. The 1609 first edition is to be put on the page (Session 1): its text layer has no crusade chapter"),
    ("f_orders", "Heinrich Pantaleon", "Militaris ordinis Johannitarum, Rhodiorum aut Melitensium equitum ... historia", "Basel 1581", "Latin", "erudite", "", "unknown", "Seed (added; USTC 676120)"),
    ("f_orders", "Francesco Sansovino", "Origine de' cavalieri", "Venice 1566; 1570; 1583", "Italian", "erudite", "", "unknown", "Seed (added)"),
    ("f_calendar", "Johannes Molanus (ed.)", "Usuard, Martyrologium, with additions", "Louvain 1568; Antwerp 1583", "Latin", "calendar", "", "unknown", "Seed"),
    ("f_calendar", "Cesare Baronio", "Martyrologium Romanum, with notes", "Rome 1586; Antwerp 1589", "Latin", "calendar", "", "unknown", "Seed"),
    ("f_calendar", "Johannes Molanus", "Natales sanctorum Belgii", "Louvain 1595; Douai 1616", "Latin", "calendar", "", "unknown", "Seed (Belgian fasti class)"),
    ("f_calendar", "Filippo Ferrari", "Catalogus sanctorum Italiae; Catalogus generalis sanctorum", "Milan 1613; Venice 1625", "Latin", "calendar", "", "unknown", "Seed"),
    ("f_calendar", "Andreas du Saussay", "Martyrologium Gallicanum", "Paris 1637", "Latin", "calendar", "", "unknown", "Seed (French fasti class)"),
    ("f_calendar", "Paul Eber", "Calendarium historicum", "Wittenberg 1550; German 1556; later editions", "Latin", "calendar", "", "unknown", "Seed (added): the Protestant historical calendar; 15 July is the Jerusalem memorial"),
    ("f_calendar", "Michael Beuther", "Ephemeris historica", "Paris 1551; Basel 1556", "Latin", "calendar", "", "unknown", "Seed (added)"),
    ("f_chronicle", "Hartmann Schedel", "Liber chronicarum / Buch der Chroniken", "Nuremberg 1493 (Latin, ISTC is00307000; German is00309000)", "Latin", "chronology_table", "", "unknown", "Seed"),
    ("f_chronicle", "Johannes Nauclerus", "Memorabilium omnis aetatis et omnium gentium chronici commentarii", "Tübingen 1516; Cologne 1544", "Latin", "chronology_table", "", "unknown", "Seed"),
    ("f_chronicle", "Johann Carion; Philipp Melanchthon; Caspar Peucer", "Chronica / Chronicon Carionis", "Wittenberg 1532 (German); Wittenberg 1558-1565 (Latin, Melanchthon and Peucer)", "German", "chronology_table", "1550-carion-bullinger", "unknown", "Seed. PRIOR SECONDARY CLAIM already in works.csv: 'Twelve crusades, the Third counted as three' (Carion and Bullinger, after Constable 2001, 17 n. 83); never checked on a printed page. The strongest pre-Miraeus lead in the record; read first in f_chronicle"),
    ("f_chronicle", "Johann Funck", "Chronologia", "Nuremberg 1545; Wittenberg 1570", "Latin", "chronology_table", "", "unknown", "Seed"),
    ("f_chronicle", "Johannes Sleidan", "De quatuor summis imperiis", "Strasbourg 1556; many editions (Sulpicius Severus continuation 1626)", "Latin", "school", "", "unknown", "Seed"),
    ("f_chronicle", "Nicole Gilles", "Les annales et croniques de France", "Paris 1492 (?); Paris 1525; continued editions to 1621", "French", "high_narrative", "", "unknown", "Seed"),
    ("f_chronicle", "Bernard de Girard du Haillan", "Histoire générale des rois de France", "Paris 1576; 1615", "French", "high_narrative", "", "unknown", "Seed"),
    ("f_chronicle", "Raphael Holinshed", "Chronicles of England, Scotland and Ireland", "London 1577; 1587", "English", "high_narrative", "", "yes", "Seed. EEBO-TCP: 'that generall passage made into the holy lande vnder Godfrey of Bullion' (rank word, no ordinal)"),
    ("f_chronicle", "John Stow", "Chronicles of England; Annales", "London 1580; 1592; 1631", "English", "chronology_table", "", "unknown", "Seed"),
    ("f_chronicle", "Étienne Pasquier", "Les recherches de la France", "Paris 1560 (book I); 1596; 1607; 1611; 1621 (complete)", "French", "erudite", "1590-etienne-pasquier", "unknown", "Seed (added). PRIOR SECONDARY CLAIM already in works.csv: Pasquier counts six (Tyerman, Debate, 47-50, via Wikipedia); unverified"),
    ("f_chronicle", "François Eudes de Mézeray", "Histoire de France depuis Faramond", "Paris 1643-1651", "French", "high_narrative", "", "unknown", "Seed (added): the Abrégé (1676) calls 1101 'une seconde croisade'"),
    ("f_chronicle", "Denis Pétau (Petavius)", "Rationarium temporum", "Paris 1633; many editions", "Latin", "chronology_table", "", "unknown", "Seed (added)"),
    ("f_chronicle", "Seth Calvisius", "Opus chronologicum", "Leipzig 1605; Frankfurt 1620", "Latin", "chronology_table", "", "unknown", "Seed (added)"),
    ("f_chronicle", "Sebastian Franck", "Chronica, Zeytbuch und Geschychtbibel", "Strasbourg 1531; Ulm 1536", "German", "chronology_table", "", "unknown", "Seed (added)"),
    ("f_chronicle", "Scipion Dupleix", "Histoire générale de France", "Paris 1621-1628", "French", "high_narrative", "", "unknown", "Seed (added)"),
]

# ---------------------------------------------------------------- start nodes (protocol 6, Amendment 1.2) and candidates from the keyed sweep
START = [
    ("Aubertus Miraeus", "Fasti Belgici et Burgundici", "Brussels 1622", "Latin", "calendar", "se-1622-miraeus-fasti", "no", "prior_known", "Start node. Ten numbered Cruciatae expeditiones under 15 July, keyed to popes"),
    ("Christoph Besold", "Historiae urbis et regni Hierosolymitani", "Strasbourg 1636", "Latin", "erudite", "se-1636-besold-hierosolymitani", "yes", "prior_known", "Start node. 'Quarta expeditio generalis'; cites Miraeus"),
    ("Thomas Fuller", "The Historie of the Holy Warre", "Cambridge 1639", "English", "high_narrative", "1639-thomas-fuller", "no", "prior_known", "Start node. Thirteen numbered voyages in the Chronologicall Table"),
    ("Louis Maimbourg SJ", "Histoire des croisades pour la délivrance de la Terre Sainte", "Paris 1675-76", "French", "high_narrative", "1675-louis-maimbourg;se-1676-maimbourg-croisades", "unknown", "prior_known", "Start node. Numbers first to fourth"),
    ("Louis Moréri", "Supplément au Grand dictionnaire historique", "Paris 1689", "French", "reference", "sa-1689-moreri", "no", "prior_known", "Start node. Eight numbered sections"),
    ("Jacques Lenfant", "Histoire du Concile de Pise", "Amsterdam 1724", "French", "erudite", "sr-1724-lenfant-concile-pise", "no", "prior_known", "Start node for his early sources only"),
    ("Johann Hübner", "Kurtze Fragen aus der Politischen Historia, Theil I", "Leipzig 1697 (first)", "German", "school", "se-1697-huebner-kurtze-fragen;se-1698-huebner-kurtze-fragen", "yes", "prior_known", "Start node (Amendment 1.2). Four 'Haupt-Expeditiones' in 1697, five in 1698"),
    ("Adriaan Schoonebeek", "Historie van alle ridderlyke en krygs-orders", "Amsterdam 1697", "Dutch", "erudite", "se-1697-schoonebeek-krygsorders", "unknown", "prior_known", "Start node (Amendment 1.2). 1101 before Louis VII's 'derde kruisvaart'; counts to an eleventh"),
    ("Jean Lemaire de Belges", "Traicté de la différence des schismes et des conciles de l'Église", "Lyon 1511 (first); Paris 1512; English 'The abbreuyacyon of all generall councellys' London 1539", "French", "erudite", "", "yes", "to_read", "Start-node candidate from the keyed sweep (EEBO-TCP A05310, English 1539): 'the seconde Iourney vpon the infydellys', 'the seconde passage vnyuersall the crystendome made to the holy Lande of Ierusalem ... as Platyne sayth', 'the thyrde generall viage in to the holy lande'. Three numbered general passages with a rank word. The French original is to be read on the page before it counts (the English is a translation)"),
    ("Jean Crespin (continued by Simon Goulart)", "L'estat de l'Église avec le discours des temps", "Geneva 1556 (first); later continued editions; English 'The estate of the Church' London 1602", "French", "church_manual", "", "yes", "to_read", "Start-node candidate from the keyed sweep (EEBO-TCP A19602, English 1602): 'this was the second vniuersall voyage as Iohn le Maire saith but the third expedition to goe into Ierusalem The first vnder Vrbain and the second vnder Paschal Anno. 1101'; 'In this time was the fourth expedition made beyond the Sea' (Philip Augustus). Keyed to popes, with Miraeus's slots for 1101 and the Third Crusade. Names Lemaire. Protestant"),
    ("André Favyn", "Le théâtre d'honneur et de chevalerie", "Paris 1620; English London 1623", "French", "erudite", "", "unknown", "to_read", "Start-node candidate from the keyed sweep (EEBO-TCP A00580, English 1623): second, third and fourth 'Voyage to the Holy-Land' of the French, the fourth in 1198 under Thibaut of Champagne (1202-04). Also seed FO (f_orders)"),
    ("Louis de Mayerne Turquet", "Histoire générale d'Espagne", "Lyon 1587; Paris 1608; English (Grimeston) 'The generall historie of Spaine' London 1612", "French", "high_narrative", "", "unknown", "to_read", "Candidate from the keyed sweep (EEBO-TCP A07363, English 1612): the Lateran IV crusade 'which was the fifth expedition made by publike decree and Councell by the which Andrew king of Hungarie was named Generall'. One ordinal in the English; the series it implies is to be found in the French. Protestant"),
]

# ---------------------------------------------------------------- the medieval check (protocol section 7): closed, read in a modern or first printed edition
MEDIEVAL = [
    ("Martinus Polonus (Martin of Opava)", "Chronicon pontificum et imperatorum, with the fourteenth-century continuations", "MGH SS 22 (1872), ed. Weiland; first printed Turin 1477", "c. 1277 (continuations to c. 1320)", "Before the window's start, kept because the papal frame of F2 descends from it; organized by pontificate"),
    ("Fidenzio of Padua", "Liber recuperationis Terre Sancte", "Golubovich, Biblioteca bio-bibliografica II (1913), 9-60; Evangelisti ed. (1998)", "c. 1290-91", ""),
    ("Ramon Llull", "Liber de fine; Petitio Raymundi pro conversione infidelium", "ROL IX (Madre, 1981); Petitio: Kamar ed. (1961)", "1305; 1295", ""),
    ("Pierre Dubois", "De recuperatione Terre Sancte", "Langlois ed. (Paris 1891); Diotti ed. (1977)", "1306", "passagium generale vocabulary"),
    ("Hayton of Korykos", "La flor des estoires de la terre d'Orient (Latin Flos historiarum)", "RHC Documents arméniens II (1906); Latin printed Haguenau 1529; English Pynson c. 1520", "1307", "The 'generall passage' of the English print (EEBO-TCP A03126) is Hayton's"),
    ("Guillaume Adam", "De modo Sarracenos extirpandi", "RHC Documents arméniens II (1906); Constable ed. (2012)", "1317", ""),
    ("Marino Sanudo Torsello", "Liber secretorum fidelium crucis (book III: history of the crusades)", "Bongars, Gesta Dei per Francos II (Hanau 1611); Lock trans. (2011) for orientation only", "1321", "passagium generale and particulare; book III recounts the expeditions in order"),
    ("Francesco Pipino", "Chronicon", "Muratori, RIS IX (1726)", "c. 1314-1320", ""),
    ("Tolomeo of Lucca", "Historia ecclesiastica nova", "Muratori, RIS XI (1727); MGH SS 39 (2009, Schmeidler and Clavuot)", "1317", "Organized by pontificate"),
    ("Bernard Gui", "Flores chronicorum", "RHGF XXI (1855), extracts", "c. 1316-1331", "Organized by pontificate"),
    ("Giovanni Villani", "Nuova cronica", "Porta ed. (Parma 1990-91); first printed Venice 1537", "to 1348", "Florentine 'passaggio' vocabulary"),
    ("Burchard (Brocardus)", "Directorium ad passagium faciendum", "RHC Documents arméniens II (1906)", "1332", ""),
    ("Anonymous (Paulinus of Venice circle)", "De passagiis in Terram Sanctam (excerpta chronologica)", "G. M. Thomas ed. (Venice 1879)", "early 14th c.", "A chronicle of the passagia, the likeliest medieval list"),
    ("Andrea Dandolo", "Chronica per extensum descripta", "RIS² XII.1 (Pastorello, 1938-58)", "c. 1350", ""),
    ("Philippe de Mézières", "Le songe du vieil pelerin; Epistre lamentable et consolatoire", "Coopland ed. (1969); Kervyn de Lettenhove, Froissart XVI (1872)", "1389; 1397", ""),
    ("Jean Germain", "Discours du voyage d'oultremer au roi Charles VII", "Schefer ed., Revue de l'Orient latin 3 (1895)", "1451-52", "At the window's end; recites precedents for Philip the Good"),
]

EXCLUDE = re.compile(r"bolla della santa crociata|bulla della santa crociata|esplicatione della bolla|montes? della recuperation|estrattione|bello judaico|bello judaïco|meerfahrt des hl\. brandan|editto per la recuperatione|electa thargumico|rerum iudaicarum|excidium hierosolymitanum|hore beate|virtutum vitiorumque|privilegia sacrae religionis|confessionaulx|translation de la bulle", re.I)


def tsv(name):
    p = SF / "catalog_raw" / name
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    rows, n = [], {k: 0 for k in PREFIX}

    def nid(frame):
        n[frame] += 1
        return f"{PREFIX[frame]}{n[frame]:02d}"

    for fr, au, wk, ed, lg, reg, ex, rk, note in SEEDS:
        rows.append(dict(frame_id=nid(fr), frame=fr, author=au, work=wk, editions_targeted=ed, language=lg, register_provisional=reg,
                         where_available="", existing_work_ids=ex, status="read" if "prior negative" in note else "to_read",
                         notes=note, tier="1", read_plan="full", session=SESSION[fr], ranks=rk, catalog_ref=""))
    for au, wk, ed, lg, reg, ex, rk, st, note in START:
        rows.append(dict(frame_id=nid("start_node"), frame="start_node", author=au, work=wk, editions_targeted=ed, language=lg,
                         register_provisional=reg, existing_work_ids=ex, status=st, notes=note, tier="1", read_plan="full",
                         session="1", ranks=rk))
    for au, wk, ed, date, note in MEDIEVAL:
        rows.append(dict(frame_id=nid("f_medieval"), frame="f_medieval", author=au, work=wk, editions_targeted=ed, language="Latin" if "Villani" not in au and "Mézières" not in au and "Germain" not in au and "Hayton" not in au else "French/Italian",
                         register_provisional="erudite", status="to_read", notes=f"Dated {date}. {note}".strip(), tier="1", read_plan="check",
                         session="4", ranks="unknown"))
    # catalog hits: ISTC then USTC then VD17 then BnF; skip those already a seed (catalog_ref recorded on the seed instead)
    seeds_by_ref = {"ir00207000": "Robert the Monk", "748556": "Robert the Monk", "ip00655750": "Pius II", "ip00655800": "Pius II",
                    "is00307000": "Hartmann Schedel", "is00309000": "Hartmann Schedel", "ip00768000": "Bartolomeo Platina",
                    "622463": "Reiner Reineck (ed.)", "617662": "Celio Agostino Curione", "693168": "Nikolaus Reusner (ed.)",
                    "814297": "Bessarion", "6041498": "Pierre d'Outreman SJ", "1117042": "Pierre d'Outreman SJ", "111095": "Jacques de Vitry",
                    "676120": "Heinrich Pantaleon", "5046414": "Gonzalo de Illescas", "5014383": "Gonzalo de Illescas",
                    "663339": "William of Tyre (ed. Poyssel; Herold's continuation)", "615746": "Robert the Monk",
                    "6092085": "Louis Maimbourg SJ", "1817998": "Louis Maimbourg SJ", "39:133346V": "Christoph Besold"}
    seed_row = {r["author"]: r for r in rows}
    cat = []
    for src, name in [("ISTC", "istc_screened.tsv"), ("USTC", "ustc_screened.tsv"), ("VD17", "vd17_screened.tsv"), ("BnF", "bnf_screened.tsv")]:
        for h in tsv(name):
            ref = f"{src} {h['id']}"
            if h["id"] in seeds_by_ref:
                s = seed_row.get(seeds_by_ref[h["id"]])
                if s is not None:
                    s["catalog_ref"] = ";".join(x for x in [s.get("catalog_ref", ""), ref] if x)
                continue
            if EXCLUDE.search(h["title"]):
                continue
            cat.append((h, ref))
    for h, ref in cat:
        fr = h["frame"]
        year = h.get("year") or h.get("imprint", "")
        rows.append(dict(frame_id=nid(fr), frame=fr, author=h.get("author", ""), work=h["title"], editions_targeted=year,
                         language="", register_provisional=REG.get(fr, ""), status="to_read", notes="catalog hit",
                         tier="1" if h.get("tier1") == "1" else "", read_plan="full" if h.get("tier1") == "1" else "",
                         session=SESSION[fr], ranks="unknown", catalog_ref=ref))
    # tier 2: seeded sample of 10 per frame from catalog hits that are not tier 1 (protocol 4; decision 11.4)
    rng = random.Random(20261206)
    for fr in ["f_papal", "f_turk", "f_sources", "f_orders", "f_calendar", "f_chronicle"]:
        pool = sorted(r["frame_id"] for r in rows if r["frame"] == fr and not r["tier"])
        pick = set(rng.sample(pool, min(10, len(pool))))
        for r in rows:
            if r["frame_id"] in pick:
                r.update(tier="2", read_plan="sample")
            elif r["frame"] == fr and not r["tier"]:
                r.update(tier="3", read_plan="listed_unread")
    with open(SF / "frame.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})
    from collections import Counter
    c = Counter((r["frame"], r["tier"]) for r in rows)
    for fr in list(PREFIX):
        print(f"{fr:12} " + "  ".join(f"t{t}={c.get((fr, t), 0)}" for t in "123"))
    print("total", len(rows))


if __name__ == "__main__":
    main()
