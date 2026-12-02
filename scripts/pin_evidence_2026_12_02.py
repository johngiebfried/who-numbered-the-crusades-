"""Step 6 of 2 December 2026: claim-level evidence for the bracket rows.

Each PIN gives a work, the claim it supports (by count, expedition and ordinal, or claim type), the wording
as printed (OCR spelling kept, obvious OCR errors noted), and a locator. Existing claims get phrase,
locator, evidence_scope = claim, checked_on and coder; claims the texts show but the record lacked are
added (NEW). Rerunnable: a pin already applied is skipped. Then run derive_from_claims.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-02", "Claude"

# (work_id, (count, expedition_id, claim_type, ordinal), phrase, locator, note[, extras for NEW claims])
PINS = [
    # Desmichels, Tableau chronologique de l'histoire du moyen âge (Colas, registered 21 Dec 1822),
    # Google Books ZcweZNLzfukC, text layer, read 2 Dec 2026
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E2", "ordinal", "2"),
     "Seconde croisade. [1147-1149] - Chefs : Conrad III et Louis-le-Jeune", "p. 63 (Google Books PA63, text view)", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E3", "ordinal", "3"),
     "Troisième croisade. [1189-1193]. - Chefs : Frédéric Barberousse, Philippe-Auguste et Richard-Cœur-de-Lion",
     "p. 63 (Google Books PA63, text view)", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "H6", "absent", ""),
     "1193-1200. Mort de Saladin … Malek-Adhel (Saphadin), son frère, s'empare de Damas, 1196, et de l'Égypte, 1200",
     "p. 63 (Google Books PA63, text view)",
     "NEW: the 1193-1200 paragraph does not mention Henry VI's expedition; the next heading is the fourth"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "C", "ordinal", "4"),
     "Cuat ième croisade. [1202-1204]. - Chefs: Baudouin IX, de Flandre; Boniface II, de Montferrat",
     "p. 63 (Google Books PA63, text view)", "OCR 'Cuat ième' for 'Quatrième'"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "D", "ordinal", "5"),
     "Cinquième croisade. [1217-1221]. - Chefs : André II, de Hongrie, et Jean de Brienne",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "F", "ordinal", "6"),
     "Sixième croisade. [1228-1229]. - Chef: Frédéric II", "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "B", "unnumbered", ""),
     "L'arrivée de Thibaut de Champagne n'est d'aucun secours aux chrétiens",
     "pp. 64-66 (Google Books PA66-IA1, text view), paragraph 1230-1245", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "L1", "ordinal", "7"),
     "Septième croisade. [1248-1254]. - Chefs Saint-Louis et les princes français",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "L2", "ordinal", "8"),
     "Huitième et dernière croisade. [1270]. - C'est la seconde de Saint-Louis",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E", "unnumbered", ""),
     "1270-1291. Le prince Édouard d'Angleterre se rend en Syrie et obtient une trêve de Bibars",
     "pp. 64-66 (Google Books PA66-IA1, text view)", "NEW: after the 'dernière', unnumbered"),
    # Koch, Tableau des révolutions de l'Europe (Lausanne and Strasbourg, 1771), archive.org
    # tableaudesrvolu07kochgoog, djvu text, read 2 Dec 2026 (long s as in the OCR)
    ("sb-1771-koch-tableau", ("main", "", "total", "7"),
     "On en compte proprement fept de ces expéditions, entreprifes en Orient", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "C", "ordinal", "4"),
     "La quatrième en 1202, par les François & les Vénitiens, fous la conduite de Boniface Marquis de Montferrat",
     "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "D", "ordinal", "5"),
     "La cinquième en 1217, par André, Roi d'Hongrie", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "F", "ordinal", "6"),
     "La fixieme en 1228, par l'Empereur Frédéric II", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "L1", "ordinal", "7"),
     "La feptieme enfin, en 1248 par Louis IX", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "E3", "ordinal", "3"),
     "La troifieme en 1189, par l'Empereur Frédéric I, dit Barberouffe, Philippe Augufte, Roi de France, & Richard cœur de Lion",
     "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", "NEW"),

    # ---- archive.org djvu texts, read 2 Dec 2026 (OCR spelling kept)
    ("sa-1689-moreri", ("main", "H6", "ordinal", "4"),
     "La quatrième Croifade fut entreprife en 1195. après la mort de Saladin. Le Pape Celeftin III. … envoya un Légat à l'Empereur Henry VI.",
     "archive.org bub_gb_6qg-AAAAcAAJ, djvu text, art. CROISADE", "NEW"),
    ("sa-1689-moreri", ("main", "C", "ordinal", "5"),
     "La cinquième Croifade fut publiée par ordre du Pape Innocent III. en 1198 … reprendre Zara",
     "archive.org bub_gb_6qg-AAAAcAAJ, djvu text, art. CROISADE", "NEW"),
    ("sa-1689-moreri", ("main", "D", "ordinal", "6"),
     "Sixième Croisade. Le Pape Innocent III. (fçachant combien il étoit neceffaire d'envoyer du fécours aux Chrétiens de la Terre Sainte", 
     "archive.org bub_gb_6qg-AAAAcAAJ, djvu text, art. CROISADE", "NEW: Moréri's long sixth begins with Innocent III's call (1213); its later contents not read today"),
    ("sa-1808-rees", ("main", "H6", "ordinal", "4"),
     "A fourth crufade, if it may be fo called, was undertaken by the Teutonic knights", "archive.org cyclopaediaoruni10rees, djvu text, art. CROISADE", ""),
    ("sa-1808-rees", ("main", "L1", "ordinal", "8"),
     "The eighth crufade was undertaken by Louis IX. king of France, in confequence of a vow which he had made in the year 1248",
     "archive.org cyclopaediaoruni10rees, djvu text, art. CROISADE", ""),
    ("sa-1808-rees", ("main", "L2", "ordinal", "9"),
     "The ninth, and laft, crufade was renewed by the fame valiant, but unfortunate monarch", "archive.org cyclopaediaoruni10rees, djvu text, art. CROISADE", ""),
    ("1820-charles-mills", ("main", "H6", "ordinal", "4"),
     "CHAP. III. THE FOURTH AND FIFTH CRUSADES. … Pope Celestine III. promotes a crusade .... It is embraced by Germany",
     "vol. 2, contents, ch. III (archive.org in.ernet.dli.2015.110073, djvu text)", ""),
    ("1820-charles-mills", ("main", "C", "ordinal", "5"),
     "The establishment of the Latins in Constantinople was the important though unlooked for issue of the fifth crusade",
     "vol. 2, ch. III (archive.org in.ernet.dli.2015.110073, djvu text)", ""),
    ("1820-charles-mills", ("main", "D", "ordinal", "6"),
     "CHAP. IV. THE SIXTH CRUSADE. State of the East during the fifth Crusade", "vol. 2, contents, ch. IV (archive.org in.ernet.dli.2015.110073)", ""),
    ("1820-charles-mills", ("main", "F", "ordinal", "6"),
     "CHAP. IV. THE SIXTH CRUSADE … The recovery of the Sepulchre, and other advantageous results of his Crusade",
     "vol. 2, contents, ch. IV (archive.org in.ernet.dli.2015.110073)", ""),
    ("1820-charles-mills", ("main", "B", "ordinal", "7"),
     "CHAP. V. THE SEVENTH AND EIGHTH CRUSADES. Royal controversies in Palestine .... Council of Spoletto … the public letter of Richard, earl of Cornwall",
     "vol. 2, ch. V (archive.org in.ernet.dli.2015.110073)", ""),
    ("1820-charles-mills", ("main", "L1", "ordinal", "8"),
     "CHAP. V. THE SEVENTH AND EIGHTH CRUSADES", "vol. 2, ch. V (archive.org in.ernet.dli.2015.110073)", ""),
    ("1820-charles-mills", ("main", "E", "unnumbered", ""),
     "CHAP. VI. THE LAST CRUSADE, AND THE LOSS OF THE HOLY LAND. State of Palestine after the eighth Crusade",
     "vol. 2, contents, ch. VI (archive.org in.ernet.dli.2015.110073)", ""),
    ("sd-1831-russell-palestine", ("main", "H6", "ordinal", "4"),
     "The fourth Crusade was called into existence by the active zeal of Pope Celestine the Third, and of Henry the Sixth, the German emperor",
     "archive.org palestineorholy00russgoog, djvu text", "NEW"),
    ("sd-1831-russell-palestine", ("main", "C", "ordinal", "5"),
     "Fifth Crusade— Fall of Constantinople", "chapter contents (archive.org palestineorholy00russgoog, djvu text)", "NEW"),
    ("sd-1831-russell-palestine", ("main", "D", "ordinal", "6"),
     "It was in the year 1216 that the sixth Crusade, consisting chiefly of Hungarians and the soldiers of Lower Germany, landed at Acre",
     "archive.org palestineorholy00russgoog, djvu text", "NEW", {"shared_with": "F"}),
    ("sd-1831-russell-palestine", ("main", "F", "ordinal", "6"),
     "Sixth Crusade — Damietta taken — Reverses — Frederick the Second made King of Jerusalem",
     "chapter contents (archive.org palestineorholy00russgoog, djvu text)", "NEW", {"shared_with": "D"}),
    ("sd-1831-russell-palestine", ("main", "B", "ordinal", "7"),
     "Seventh Crusade — Christians admitted into the Holy City — Inroad of Karismians",
     "chapter contents (archive.org palestineorholy00russgoog, djvu text)",
     "NEW: referent inferred from position (between Frederick II's sixth and Louis IX's eighth) and content (Jerusalem restored to the Christians before the Khwarazmian sack, 1244)"),
    ("sd-1831-russell-palestine", ("main", "L1", "ordinal", "8"),
     "Eighth Crusade under Louis IX. — He takes Damietta — His Losses and Return to Europe",
     "chapter contents (archive.org palestineorholy00russgoog, djvu text)", "NEW"),
    ("sd-1831-russell-palestine", ("main", "L2", "ordinal", "9"),
     "Ninth Crusade — Louis IX. and Edward I. — Death of Louis — Successes of Edward",
     "chapter contents (archive.org palestineorholy00russgoog, djvu text)", ""),
    ("sd-1831-russell-palestine", ("main", "E", "ordinal", "9"),
     "Ninth Crusade — Louis IX. and Edward I. — Death of Louis — Successes of Edward",
     "chapter contents (archive.org palestineorholy00russgoog, djvu text)", ""),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "C", "ordinal", "4"),
     "Quatrième croisade, 1202-1204. — Chefs: Baudouin IX, comte de Flandre; Boniface II, marquis de Montferrat; Henri Dandolo",
     "p. 235-236 (archive.org prcisdelhistoir00desmgoog, djvu text)", "OCR '120S-1S04'"),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "D", "ordinal", "5"),
     "Cinquième croisade, 1217-1221. — Chefs : Jean de Brienne, roi de Jérusalem, et André II, roi de Hongrie. — Sous le pontificat d'Honorius III",
     "archive.org prcisdelhistoir00desmgoog, djvu text", ""),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "F", "ordinal", "6"),
     "Sixième croisade, 1228-1229. — Chef: Frédéric II. — Sous le pontificat de Grégoire IX", "archive.org prcisdelhistoir00desmgoog, djvu text", ""),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "L1", "ordinal", "7"),
     "Septième croisade, 1248-1254. — Chefs : saint Louis et les princes français. — Sous le pontificat d'Innocent IV", "archive.org prcisdelhistoir00desmgoog, djvu text", ""),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "L2", "ordinal", "8"),
     "Huitième et dernière croisade, 1270. — Chefs : saint Louis, Charles d'Anjou, le prince Edouard d'Angleterre. — Sous le pontificat de Clément IV",
     "archive.org prcisdelhistoir00desmgoog, djvu text", ""),
    ("sb-1835-desmichels-precis-bruxelles", ("main", "E", "included", ""),
     "Huitième et dernière croisade, 1270. — Chefs : saint Louis, Charles d'Anjou, le prince Edouard d'Angleterre",
     "archive.org prcisdelhistoir00desmgoog, djvu text", "NEW: Edward among the leaders of the eighth", {"shared_with": "L2"}),
    ("sb-de-1834-fiedler-tafeln", ("main", "C", "ordinal", "4"), "Vierter Kreuzzug 1201", "table of popes (archive.org bub_gb_z6ZBAAAAcAAJ, djvu text)", ""),
    ("sb-de-1834-fiedler-tafeln", ("main", "F", "ordinal", "5"), "Fünfter Kreuzzug 1228. Friedrich II. im Bann", "table of popes (archive.org bub_gb_z6ZBAAAAcAAJ, djvu text)", ""),
    ("sb-de-1834-fiedler-tafeln", ("main", "L1", "ordinal", "6"), "Sechster Kreuzzug 1247", "table of popes (archive.org bub_gb_z6ZBAAAAcAAJ, djvu text)", "the table's year"),
    ("sb-1839-koch-schoell-crichton", ("main", "C", "ordinal", "4"), "Innocent III. instigates to a fourth crusade 43", "analytical table, ref. p. 43 (archive.org revolutionsofeur00kochuoft)", ""),
    ("sb-1839-koch-schoell-crichton", ("main", "D", "ordinal", "5"), "1217 Andrew, King of Hungary, in obedience to the decrees of the council of Lateran, leads a fifth crusade 43", "analytical table, ref. p. 43 (archive.org revolutionsofeur00kochuoft)", ""),
    ("sb-1839-koch-schoell-crichton", ("main", "F", "ordinal", "6"), "1228 The Emperor Frederic II. regains Jerusalem in the sixth crusade 43", "analytical table, ref. p. 43 (archive.org revolutionsofeur00kochuoft)", ""),
    ("1842-marie-nicolas-bouillet", ("main", "C", "ordinal", "4"),
     "La quatrième croisade, de 1202 à 1204, prêchée par Foulques de Neuilly sous le pontificat d'Innocent III, fut entreprise par Baudoin IX, comte de Flandre",
     "pp. 440-441, art. CROISADES (archive.org dictionnaire-universel-d-histoire, vol. 1 djvu text)", ""),
    ("1842-marie-nicolas-bouillet", ("main", "D", "ordinal", "5"),
     "La cinquième croisade, entreprise sous le pontificat d'Honorius III (1218), eut pour chefs Jean de Brienne, roi titulaire de Jérusalem, et André II",
     "pp. 440-441, art. CROISADES (archive.org dictionnaire-universel-d-histoire, vol. 1)", ""),
    ("1842-marie-nicolas-bouillet", ("main", "F", "ordinal", "6"),
     "La sixième croisade, de 1228 à 1229, fut accomplie sous le pontificat de Grégoire IX, par l'empereur Frédéric II",
     "pp. 440-441, art. CROISADES (archive.org dictionnaire-universel-d-histoire, vol. 1)", ""),
    ("1842-marie-nicolas-bouillet", ("main", "L2", "ordinal", "8"),
     "Dans la huitième croisade, saint Louis était accompagné de Charles d'Anjou, son frère, et du prince Edouard d'Angleterre : il se dirigea sur Tunis",
     "pp. 440-441, art. CROISADES (archive.org dictionnaire-universel-d-histoire, vol. 1)", ""),
    ("1842-marie-nicolas-bouillet", ("main", "E", "included", ""),
     "Dans la huitième croisade, saint Louis était accompagné … du prince Edouard d'Angleterre",
     "pp. 440-441, art. CROISADES (archive.org dictionnaire-universel-d-histoire, vol. 1)", "NEW: Edward inside the eighth", {"shared_with": "L2"}),
    ("sd-1851-greene-middle-ages", ("main", "C", "ordinal", "4"), "205. Fourth crusade diverted from its object. — Taking of Constantinople", "§ 205 (archive.org historygeography00gree, djvu text)", ""),
    ("sd-1851-greene-middle-ages", ("main", "D", "ordinal", "5"), "207. Efforts of Innocent III. to kindle the zeal of the holy wars. — Fifth crusade", "§ 207 (archive.org historygeography00gree)", ""),
    ("sd-1851-greene-middle-ages", ("main", "F", "ordinal", "6"), "208. Sixth crusade. — Frederic II.", "§ 208 (archive.org historygeography00gree)", ""),
    ("sd-1851-greene-middle-ages", ("main", "L1", "ordinal", "7"), "Seventh crusade undertaken by St. Lewis and directed against Egypt", "chapter summary (archive.org historygeography00gree)", ""),
    ("sd-1851-greene-middle-ages", ("main", "L2", "ordinal", "8"), "Eighth crusade in Africa. — Death of St. Lewis under the walls of Tunis", "chapter summary (archive.org historygeography00gree)", ""),
    ("sd-1858-beale-student-textbook", ("main", "C", "ordinal", "4"), "Fourth crusade (Baldwin of Flanders, and the Venetians). Latin empire of Constantinople founded, 1204", "events list (archive.org studentstextboo01bealgoog, djvu text)", ""),
    ("sd-1858-beale-student-textbook", ("main", "D", "ordinal", "5"), "Fifth crusade (Andrew II., king of Hungary, and Leopold III., duke of Austria), 1217", "events list (archive.org studentstextboo01bealgoog)", ""),
    ("sd-1858-beale-student-textbook", ("main", "F", "ordinal", "6"), "Sixth crusade (Frederick II., and Richard of Cornwall), 1228", "events list (archive.org studentstextboo01bealgoog)", ""),
    ("sd-1858-beale-student-textbook", ("main", "B", "ordinal", "6"), "Sixth crusade (Frederick II., and Richard of Cornwall), 1228", "events list (archive.org studentstextboo01bealgoog)", ""),
    ("sd-1858-beale-student-textbook", ("main", "L1", "ordinal", "7"), "Seventh crusade (Louis IX.)", "events list (archive.org studentstextboo01bealgoog)", ""),
    ("sd-1858-beale-student-textbook", ("main", "L2", "ordinal", "8"), "Eighth crusade (Louis IX., Charles of Anjou, and Edward, prince of Wales), 1270", "events list (archive.org studentstextboo01bealgoog)", ""),
    ("sd-1858-beale-student-textbook", ("main", "E", "included", ""), "Eighth crusade (Louis IX., Charles of Anjou, and Edward, prince of Wales), 1270",
     "events list (archive.org studentstextboo01bealgoog)", "NEW: Edward among the leaders of the eighth", {"shared_with": "L2"}),
    ("sd2-1858-white-eighteen-centuries", ("main", "C", "ordinal", "4"), "Fourth Crusade", "chronological table, 13th century (archive.org eighteenchristia00whit_0, djvu text)", ""),
    ("sd2-1858-white-eighteen-centuries", ("main", "D", "ordinal", "5"), "Fifth Crusade", "chronological table, 13th century (archive.org eighteenchristia00whit_0)", ""),
    ("sd2-1858-white-eighteen-centuries", ("main", "F", "ordinal", "6"), "1228. Sixth Crusade", "chronological table, 13th century (archive.org eighteenchristia00whit_0)", ""),
    ("sd2-1858-white-eighteen-centuries", ("main", "L1", "ordinal", "7"), "1248. Seventh Crusade", "chronological table, 13th century (archive.org eighteenchristia00whit_0)", ""),
    ("1861-victor-duruy", ("main", "C", "ordinal", "4"), "La quatrième croisade fut une entreprise particulière", "ch. XX (archive.org histoiredumoyen00durugoog, djvu text)", ""),
    ("1861-victor-duruy", ("main", "D", "ordinal", "5"), "Ce fut André II, roi de Hongrie, qui fit la cinquième croisade; mais elle fut infructueuse", "ch. XX (archive.org histoiredumoyen00durugoog)", ""),
    ("1861-victor-duruy", ("main", "F", "ordinal", "6"), "La sixième croisade fut plus utile que les précédentes. L'empereur Frédéric II", "ch. XX (archive.org histoiredumoyen00durugoog)", ""),
    ("1861-victor-duruy", ("main", "L1", "ordinal", "7"), "Septième et huitième croisades (1248 et 1270)", "contents and ch. XX summary (archive.org histoiredumoyen00durugoog)", ""),
    ("1861-victor-duruy", ("main", "L2", "ordinal", "8"), "Septième et huitième croisades (1248 et 1270)", "contents and ch. XX summary (archive.org histoiredumoyen00durugoog)", ""),
    ("sa-1869-larousse", ("main", "D", "ordinal", "4"), "on donne plus généralement le nom de quatrième croisade à celle qui fut entreprise par le roi de Hongrie, André", "t. 5, art. CROISADE (archive.org LarousGrdictionnXIX05bnf, djvu text)", "OCR 'André III' for André II"),
    ("sa-1869-larousse", ("main", "F", "ordinal", "5"), "La cinquième croisade (1229) fut accomplie par l'empereur Frédéric II", "t. 5, art. CROISADE (archive.org LarousGrdictionnXIX05bnf)", ""),
    ("sa-1869-larousse", ("main", "L1", "ordinal", "7"), "La septième et la huitième croisade appartiennent au règne de saint Louis", "t. 5, art. CROISADE (archive.org LarousGrdictionnXIX05bnf)", ""),
    ("sa-1869-larousse", ("main", "L2", "ordinal", "8"), "La septième et la huitième croisade appartiennent au règne de saint Louis", "t. 5, art. CROISADE (archive.org LarousGrdictionnXIX05bnf)", ""),
    ("1877-eb9-crusades", ("main", "H6", "ordinal", "4"), "The fourth crusade may be dismissed in a few words. It was an enterprize set on foot by the knights of St John, 1193, seconded by Pope Celestine III.", "vol. 6, art. CRUSADES (archive.org encyclopediabrit06newyrich, djvu text)", ""),
    ("1877-eb9-crusades", ("main", "C", "ordinal", "5"), "The fifth crusade was an undertaking of vastly greater importance. Innocent III.", "vol. 6, art. CRUSADES (archive.org encyclopediabrit06newyrich)", ""),
    ("1877-eb9-crusades", ("main", "D", "ordinal", "6"), "The sixth crusade. … compelled to sue for peace by surrendering Damietta", "vol. 6, art. CRUSADES (archive.org encyclopediabrit06newyrich)", ""),
    ("1877-eb9-crusades", ("main", "F", "ordinal", "6"), "The treaty with Kameel, which closed the sixth crusade, was for ten years", "vol. 6, art. CRUSADES, p. 631 (archive.org encyclopediabrit06newyrich)", ""),
    ("1877-eb9-crusades", ("main", "L1", "ordinal", "8"), "Louis IX., was able to set sail for Egypt on the eighth crusade", "vol. 6, art. CRUSADES (archive.org encyclopediabrit06newyrich)", ""),
    ("1908-louis-brehier", ("main", "E1", "ordinal", "1"), "It has been customary to describe the Crusades as eight in number: the first, 1095-1101", "vol. 4, art. Crusades, 'Division', p. 544 (archive.org 07470918.4.emory.edu, djvu text)", "NEW"),
    ("1908-louis-brehier", ("main", "E2", "ordinal", "2"), "the second, headed by Louis VII, 1145-47", "vol. 4, 'Division', p. 544", "NEW"),
    ("1908-louis-brehier", ("main", "E3", "ordinal", "3"), "the third, conducted by Philip Augustus and Richard Coeur-de-Lion, 1188-92", "vol. 4, 'Division', p. 544", "NEW"),
    ("1908-louis-brehier", ("main", "C", "ordinal", "4"), "the fourth, during which Constantinople was taken, 1204", "vol. 4, 'Division', p. 544", ""),
    ("1908-louis-brehier", ("main", "D", "ordinal", "5"), "the fifth, which included the conquest of Damietta, 1217", "vol. 4, 'Division', p. 544", ""),
    ("1908-louis-brehier", ("main", "F", "ordinal", "6"), "the sixth, in which Frederick II took part (1228-29)", "vol. 4, 'Division', p. 544", ""),
    ("1908-louis-brehier", ("main", "B", "ordinal", "6"), "the sixth, in which Frederick II took part (1228-29); also Thibaud de Champagne and Richard of Cornwall (1239)", "vol. 4, 'Division', p. 544", ""),
    ("1908-louis-brehier", ("main", "L1", "ordinal", "7"), "the seventh, led by St. Louis, 1249-52", "vol. 4, 'Division', p. 544", ""),
    ("1908-louis-brehier", ("main", "L2", "ordinal", "8"), "the eighth, also under St. Louis, 1270. This division is arbitrary", "vol. 4, 'Division', pp. 544-545", ""),
    # ---- Google Books text layer, read 2 Dec 2026
    ("sb-1815-loriquet-hist-eccl-3e", ("main", "H6", "ordinal", "4"), "Cette croisade fut suivie de près par une quatrième, qui ne réussit pas mieux (1197)", "p. 70 (Google Books Tt3YK18ksjAC text view from PA70)", ""),
    ("sb-1815-loriquet-hist-eccl-3e", ("main", "C", "ordinal", "5"), "D. La cinquième croisade fut-elle plus heureuse que les précédentes ?", "pp. 70-71 (Google Books Tt3YK18ksjAC text view from PA70)", "the answer, on the next page, was not in the text block read today"),
    ("sb-1815-loriquet-hist-eccl-3e", ("main", "D", "ordinal", "6"), "La sixième croisade eut, comme presque toutes les autres, d'heureux commencemens suivis des revers les plus fâcheux (1219)", "Google Books Tt3YK18ksjAC text view from PA75", ""),
    ("sb-1815-loriquet-hist-eccl-3e", ("main", "L1", "ordinal", "7"), "On en peut dire autant de la septième, dont saint Louis, roi de France, fut l'apôtre et le guide", "Google Books Tt3YK18ksjAC text view from PA75", ""),
    ("sa-1824-courtin", ("main", "H6", "ordinal", "4"), "La 4e croisade. Au bruit de ces dissensions, le successeur de Grégoire VIII, Célestin III", "p. 423 (Google Books o0FnAAAAcAAJ text view from PA423)", ""),
    ("sa-1824-courtin", ("main", "F", "ordinal", "6"), "ce fut son successeur, Henri [Honorius] III, qui fit exécuter cette 6e croisade. L'empereur Frédéric II, fils de Henri VI", "p. 423 (Google Books o0FnAAAAcAAJ text view from PA423)", "OCR 'Henri III' for Honorius III"),
    ("sa-1824-courtin", ("main", "L2", "ordinal", "8"), "la prise de Ptolémaïs, qui termina d'une manière si sanglante la huitième de ces guerres saintes", "p. 422 (Google Books o0FnAAAAcAAJ text view from PA422)", ""),
    ("sb-1824-manuel-aspirans-bac", ("main", "H6", "unnumbered", ""), "empereur Henri VI. Mort de Saladin (1195)", "p. 67 (Google Books hOkTmPfwRyAC text view from RA1-PA67)", "NEW: named before the fourth, unnumbered"),
    ("sb-1824-manuel-aspirans-bac", ("main", "C", "ordinal", "4"), "Quatrième Croisade (1202-1204). - Innocent III, pape. -- Chefs : le comte de Flandre, Baudouin IX", "p. 67 (Google Books hOkTmPfwRyAC text view from RA1-PA67)", ""),
    ("sb-1824-manuel-aspirans-bac", ("main", "D", "ordinal", "5"), "Cinquième Croisade. (1217-1221). — Chefs: le roi André II de Hongrie; Jean de Brienne, roi de Jérusalem", "p. 67 (Google Books hOkTmPfwRyAC text view from RA1-PA67)", ""),
    ("sb-1824-manuel-aspirans-bac", ("main", "F", "ordinal", "6"), "Sixième Croisade (1228-1229). - Grégoire IX, pape, et par son ordre, chef: l'empereur Frédéric II", "pp. 67-68 (Google Books hOkTmPfwRyAC text view from RA1-PA67)", ""),
    ("sb-1824-manuel-aspirans-bac", ("main", "L1", "ordinal", "7"), "Septième Croisade (1248-1254). — Chefs: le roi Louis IX (saint) et les Français", "p. 68 (Google Books hOkTmPfwRyAC text view from RA1-PA67)", ""),
    ("sb-1829-delavigne-manuel", ("main", "D", "ordinal", "5"), "Les cinquième et sixième croisades ne furent signalées par aucun événement remarquable", "p. 208 (Google Books S_fcziEXGj8C text view from PA208)", ""),
    ("sb-1836-bouchitte-manuel", ("main", "H6", "unnumbered", ""), "4o croisade. A la mort de Saladin, une croisade avait été prêchée sous le pontificat de Célestin III, mais, malgré quelques succès, elle avait été interrompue",
     "second pagination, p. 159 (Google Books -Tej2l1vxU4C text view from RA1-PA159)", "NEW: Henry VI's expedition told under the fourth's heading as a preliminary, without a number"),
    ("sb-1836-bouchitte-manuel", ("main", "C", "ordinal", "4"), "4o croisade.", "second pagination, p. 159 (Google Books -Tej2l1vxU4C text view from RA1-PA159)", "OCR '4o' for '4e'"),
    ("sb-1836-bouchitte-manuel", ("main", "D", "ordinal", "5"), "5o croisade. « Innocent III avait fait décider cette croisade au concile général de Latran, tenu en 1215", "second pagination, p. 159 (Google Books -Tej2l1vxU4C)", "the section quotes Desmichels, Précis, p. 176"),
    ("sb-1836-bouchitte-manuel", ("main", "F", "ordinal", "6"), "6o croisade. Frédéric II, qui s'était croisé quinze ans auparavant, partit pour la Terre-Sainte", "second pagination, p. 159 (Google Books -Tej2l1vxU4C)", ""),
    ("sb-1836-bouchitte-manuel", ("main", "L1", "ordinal", "7"), "7o croisade. Un vœu qu'il renouvela après la guérison d'une grande maladie imposa à saint Louis la septième croisade", "second pagination, p. 159 (Google Books -Tej2l1vxU4C)", ""),
    ("sa-1838-furne", ("main", "F", "ordinal", "6"), "ce fut son success., Grégoire IX, qui fit exécuter cette 6o croisade. L'emper. Frédéric II, fils de Henri VI, devait marcher à la tête de cette expédit.",
     "p. 264 (Google Books G0yUbp4tTkAC text view from PA264)", "NEW: abridging Courtin, whose sixth is Honorius III's"),
    ("sa-1842-lebas", ("main", "C", "ordinal", "4"), "QUATRIÈME CROISADE. 1200. Prédication de la quatrième croisade, dont les chefs sont Baudouin IX, comte de Flandre", "chronological table (Google Books v3hOAAAAcAAJ text view from PA255)", ""),
    ("sa-1842-lebas", ("main", "D", "ordinal", "5"), "CINQUIÈME CROISADE. 1217. Prédication de cette croisade, dont les chefs sont: JEAN DE BRIENNE, roi de Jérusalem, et André II, roi de Hongrie", "chronological table, p. 257 (Google Books v3hOAAAAcAAJ)", ""),
    ("sa-1842-lebas", ("main", "F", "ordinal", "6"), "SIXIÈME CROISADE. 1226. Prédication de cette croisade, dont le chef est Frédéric II", "chronological table (Google Books v3hOAAAAcAAJ)", ""),
    ("sa-1842-lebas", ("main", "B", "ordinal", "6"), "SIXIÈME CROISADE. … 1236. Thibaut, comte de Champagne, le duc de Bourgogne", "chronological table (Google Books v3hOAAAAcAAJ)", ""),
    ("sa-1842-lebas", ("main", "L1", "ordinal", "7"), "SEPTIÈME CROISADE. 1248. Saint Louis et les princes français prennent la croix, et s'embarquent à Aigues-Mortes", "chronological table (Google Books v3hOAAAAcAAJ)", ""),
]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


cols, claims = read(DATA / "claims.csv")
W = {w["work_id"]: w for w in read(DATA / "works.csv")[1]}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
applied = added = skipped = 0
for pin in PINS:
    wid, (count, exp, ctype, ordinal), phrase, loc, note = pin[:5]
    extras = pin[5] if len(pin) > 5 else {}
    assert wid in W, wid
    hit = [c for c in claims if c["work_id"] == wid and c["count"] == count and c["expedition_id"] == exp
           and c["claim_type"] == ctype and c["ordinal"] == ordinal]
    if hit:
        c = hit[0]
        if c["evidence_scope"] == "claim" and c["checked_on"] == TODAY:
            skipped += 1
            continue
        c.update(phrase=phrase, locator=loc, evidence_scope="claim", checked_on=TODAY, coder=CODER,
                 verification_level="full_text" if W[wid]["verification_level"] != "snippet" else "snippet")
        if note and not note.startswith("NEW"):
            c["notes"] = (c["notes"] + "; " if c["notes"] else "") + note
        applied += 1
    else:
        if not note.startswith("NEW"):
            raise SystemExit(f"no claim to pin and not marked NEW: {wid} {count} {exp} {ctype} {ordinal}")
        claims.append(dict(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype,
                           ordinal=ordinal, label="last" if ctype == "ordinal" and "dernière" in phrase else "",
                           shared_with="", referent_text="", phrase=phrase, locator=loc, evidence_scope="claim",
                           verification_level=W[wid]["verification_level"], checked_on=TODAY, coder=CODER,
                           notes=note[len("NEW"):].lstrip(": ") if note.startswith("NEW") else note))
        claims[-1].update(extras)
        nxt += 1
        added += 1
# label 'last' wherever the pinned phrase says so
for c in claims:
    if c["checked_on"] == TODAY and c["coder"] == CODER and c["claim_type"] == "ordinal" and \
            any(k in c["phrase"].lower() for k in ("dernière", "derniere", " last", "letzte")):
        c["label"] = "last"
with open(DATA / "claims.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(claims)
# Works read at full text today that were graded lower
UPGRADE = {"sd-1831-russell-palestine": "contents and text read in the archive.org djvu text (palestineorholy00russgoog), 2 Dec 2026"}
wcols, works = read(DATA / "works.csv")
for w in works:
    if w["work_id"] in UPGRADE and w["verification_level"] != "full_text":
        w["verification_level"] = "full_text"
        w["notes"] += f" | [2026-12-02] full_text: {UPGRADE[w['work_id']]}; the whole count is now in claims.csv"
        w["checked_on"] = TODAY
    if w["work_id"] == "sd-1831-russell-palestine" and w["scheme_family"] != "nine_H6":
        # H6 4, C 5, D+F 6, B 7, L1 8, L2+E 9: the nine_H6 slots (codebook), here 34 years before Perry 1865
        w["scheme_family"], w["signature_match"] = "nine_H6", "no"
        w["numbering_shorthand"] = "H6 4, C 5, D+F 6, B 7, L1 8, L2+E 9"
with open(DATA / "works.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=wcols, lineterminator="\n"); wr.writeheader(); wr.writerows(works)
for c in claims:
    if c["work_id"] in UPGRADE:
        c["verification_level"] = "full_text"
with open(DATA / "claims.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(claims)
# Russell is no longer read only for the ninth
dcols, d2 = read(DATA / "strand_d2" / "attributes.csv")
for a in d2:
    if a["work_id"] in UPGRADE and a["read_scope"] == "ninth_only":
        a["read_scope"] = ""
        a["notes"] = (a["notes"] + "; " if a["notes"] else "") + "[2026-12-02] whole count read; no longer ninth-only"
with open(DATA / "strand_d2" / "attributes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=dcols, lineterminator="\n"); w.writeheader(); w.writerows(d2)
# Agent name attested today
acols, agents = read(DATA / "agents.csv")
for a in agents:
    if a["agent_id"] == "desmichels-c-o" and "Chrysanthe" not in a["notes"]:
        a["notes"] = "Full name Chrysanthe-Ovide Des Michels in the Google Books record of the Tableau chronologique (ZcweZNLzfukC), seen 2 Dec 2026"
with open(DATA / "agents.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=acols, lineterminator="\n"); w.writeheader(); w.writerows(agents)
print(f"{applied} pinned, {added} added, {skipped} already done")
