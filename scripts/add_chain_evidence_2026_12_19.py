"""The Mosheim -> Maclaine -> Koch -> Choiseul -> Desmichels chain: direct evidence for the links (19 December 2026).
Choiseul's citations of Koch and Ameilhon, Lemoine's 1808 Institut prize Discours, the 1809-10 reviews of Choiseul,
Le Beau/Ameilhon re-checked, Desmichels's later bibliography citing Choiseul. Run after add_pre1771_milieu_2026_12_15.py.
Findings: notes/findings/2026-12-19-chain-mosheim-desmichels.md. Claims use the fixed range c09001-c09199 so that
parallel branches cannot collide. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-19", "Claude"
FIRST_CLAIM = 9001


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


CH = "sc-1809-choiseul-daillecourt-influence"
K90 = "sc-1790-koch-tableau-t2-tablettes"
DM23 = "sb-1823-desmichels-tableau-chronologique"
LB = "se-1776-lebeau-bas-empire"
LM = "sc-1808-lemoine-discours-croisades"
DM40 = "sg-1840-desmichels-precis-7e"
MG = "sc-1817-marchangy-gaule-poetique"
K71 = "sb-1771-koch-tableau"

W = [
    dict(work_id=LM,
         label="Lemoine, Discours ... Quelle a été l'influence des Croisades (Paris 1808), first honourable mention of the Institut prize",
         author="Jacques-Joseph Lemoine",
         work="Discours qui a obtenu la première mention honorable, sur cette question proposée par l'Institut de France: Quelle a été l'influence des Croisades sur la liberté civile des peuples de l'Europe, sur leur civilisation, et sur les progrès des lumières, du commerce et de l'industrie?",
         edition="1st ed.", year_label="1808", year_sort="1808", place_publisher="Paris: Dentu (catalogue records)",
         pages="29-31 (survey of the crusades); c. 100",
         language="French", tradition="France", genre="Scholarship", census_frame="strand_c_sweep", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4, D 5 ('On rattache la cinquième à Jean de Brienne'); F, L1, L2 unnumbered; no total",
         highest_ordinal="5", organized_by="running text (historical survey before the 'Questions')",
         scheme_family="near_modern", signature_match="near_modern",
         quote="et la quatrième, s'annonçant d'abord par un grand effort des princes de la Germanie ... On rattache la cinquième à Jean de Brienne; mais plusieurs autres remplissent à peu près la première moitié du treizième siècle",
         how_verified="Google Books full view (NmwPAAAAQAAJ): page images of pp. 29-30 and the text layer (output=text) of the whole volume, read in the Claude desktop browser, 19 Dec 2026",
         url="https://books.google.at/books?id=NmwPAAAAQAAJ&pg=PA30", verification_level="full_text", title_page_checked="partly",
         title_page_note="Title from the Google Books record and the Journal de Paris (1808) announcement; title page image not viewed",
         research_pass="strand_c",
         notes="The third crowned or mentioned entry in the Institut's 1806-08 crusade contest (Heeren and Choiseul shared the prize; Lemoine had the first honourable mention). Ellenblum's 'Lemoine' (notes/ellenblum-2007-historiography-notes.md). His survey (pp. 28-31) numbers the Second ('donnèrent lieu à la seconde'), passes over the Third as 'Celle qui suivit', then 'la quatrième' (1204, Zara and Constantinople) and 'la cinquième', which he ties to John of Brienne (Damietta), adding that 'plusieurs autres remplissent à peu près la première moitié du treizième siècle' (Frederick II named, not numbered). Louis IX's two expeditions follow unnumbered ('sa première expédition', Tunis), then 'Ainsi finirent les croisades' (1291). Elsewhere: 'la première croisade' (several times) and 'la troisième croisade est la seule où ils [the English] paraissent en première ligne' (c. p. 100). So in 1808, a year before Choiseul printed his eight, a second entry in the same prize contest had C 4 and D 5. The D 5 is Damietta under John of Brienne, not Andrew of Hungary: Choiseul's 5th is Andrew's 1217 expedition, Desmichels's 5th has both ('Chefs: André II, de Hongrie, et Jean de Brienne'). No source cited for the count. Other copies: _pN7IYIl4N4C (Google Books), xVlBAAAAcAAJ (title misreads 'remporté le prix'). Reviewed in the Mélanges de philosophie, d'histoire, de morale et de littérature (1809), which says so when reviewing Heeren (t. VI, p. 145)."),
    dict(work_id=DM40,
         label="Desmichels, Précis de l'histoire et de la géographie du moyen âge, 7th ed. (Paris: Colas and Hachette, c. 1840), with bibliographies",
         author="C.-O. Desmichels",
         work="Précis de l'histoire et de la géographie du moyen âge, depuis la décadence de l'Empire romain jusqu'à la prise de Constantinople par les Turks Ottomans",
         edition="7th ed. ('ornée de la bibliographie générale et particulière du moyen âge', OCR of title page)", year_label="c. 1840",
         year_sort="1840", place_publisher="Paris: Louis Colas; L. Hachette; veuve Maire-Nyon", pages="c. 216-232; p. 232 n. 1",
         language="French", tradition="France", genre="School", census_frame="strand_g_citation", enumerates="partial",
         numbering_shorthand="E1 1, E2 2, E3 3, C 4, F 6, L1 7 (headings, OCR); D and L2 headings not legible in the OCR",
         highest_ordinal="7", organized_by="numbered section headings with dates", scheme_family="modern_eight", signature_match="modern",
         quote="Michaud, tome V, chap. 18; — Heeren, Influence des Croisades; — Choiseul d'Aillecourt, Considérations sur l'influence des Croisades; — Voltaire, Essai sur les Mœurs",
         how_verified="archive.org djvu text (bub_gb_Hvw1AAAAMAAJ) and IIIF page image of p. 232 (leaf 245), Claude desktop browser, 19 Dec 2026",
         url="https://archive.org/details/bub_gb_Hvw1AAAAMAAJ", verification_level="full_text", title_page_checked="yes_ocr",
         title_page_note="OCR of the title page: 'SEPTIÈME ÉDITION ... PARIS. LOUIS COLAS ... L. HACHETTE'; archive.org dates the item 1840; year not read on the image",
         research_pass="strand_g",
         notes="Added for its bibliography, not its count. Later editions of the Précis add a reading list to each chapter. The crusade chapter's list (OCR) runs Wilken, Bongars, Baronius, Martène and Durand, D'Achery, Labbe, the Académie des inscriptions, Michaud's Bibliothèque and Histoire des croisades, Gibbon ch. 58, De Guignes, d'Herbelot. The note to '§ II. Résultats des croisades' (p. 232 n. 1, page image) cites 'Choiseul d'Aillecourt, Considérations sur l'influence des Croisades' between Heeren and Voltaire. So Desmichels knew Choiseul's book by the 7th edition. That is direct evidence of use by c. 1840, not in 1823: the 1823 Tableau and the 1835 Brussels Précis (prcisdelhistoir00desmgoog) cite nothing. Headings read in OCR: 'Première croisade, 1096-1100', 'Seconde croisade, 1147-1149', 'Troisième croisade, 1186-1199' [sic], 'Quatrième croisade, 1202-1204', 'Sixième croisade, 1228-1229', 'Septième croisade, 1248-1254'; the fifth and the 'Huitième et dernière' (1835 text) are not legible here. Same slots as sb-1823 and sb-1834; edition year from the archive.org record only."),
]

CL = [
    (LM, "E1", "ordinal", "1", "Nous ne parlerons pas davantage des événemens qui suivirent cette première croisade", "p. 28 (text layer)", {}),
    (LM, "E2", "ordinal", "2", "que la perte d'Edesse ... donnèrent lieu à la seconde; que Louis-le-Jeune et Conrad en furent les héros malheureux", "p. 29 (page image)", {}),
    (LM, "E3", "ordinal", "3", "la troisième croisade est la seule où ils paraissent en première ligne sous les enseignes de Richard", "c. p. 100 (text layer)", {"notes": "On p. 29 the Third is 'Celle qui suivit'; the ordinal is in the section on England."}),
    (LM, "C", "ordinal", "4", "et la quatrième, s'annonçant d'abord par un grand effort des princes de la Germanie ... s'emparant ensuite de Constantinople", "p. 30 (page image)", {}),
    (LM, "D", "ordinal", "5", "On rattache la cinquième à Jean de Brienne; mais plusieurs autres remplissent à peu près la première moitié du treizième siècle", "p. 30 (page image)", {"notes": "The fifth is tied to John of Brienne (Damietta, 1218-21), not to Andrew II."}),
    (LM, "F", "unnumbered", "", "l'empereur Frédéric II, qui s'élève au-dessus d'eux, aime mieux négocier avec Méledin que de le combattre", "pp. 30-31 (page image p. 30)", {}),
    (LM, "L1", "unnumbered", "", "Saint-Louis ... part pour l'île de Chypre ... prend Damiette", "p. 31 (text layer)", {}),
    (LM, "L2", "unnumbered", "", "vingt ans après sa première expédition, Saint-Louis alla ... débarquer en Afrique ... Ainsi finirent les croisades", "p. 31 (text layer)", {}),
    (DM40, "E1", "ordinal", "1", "Première croisade, 1096-1100", "crusade chapter heading (OCR)", {}),
    (DM40, "E2", "ordinal", "2", "Seconde croisade, 1147-1149", "crusade chapter heading (OCR)", {}),
    (DM40, "E3", "ordinal", "3", "Troisième croisade, 1186-1199", "crusade chapter heading (OCR)", {}),
    (DM40, "C", "ordinal", "4", "Quatrième croisade, 1202-1204", "crusade chapter heading (OCR)", {}),
    (DM40, "F", "ordinal", "6", "Sixième croisade, 1228-1229", "crusade chapter heading (OCR)", {}),
    (DM40, "L1", "ordinal", "7", "Septième croisade, 1248-1254", "crusade chapter heading (OCR)", {}),
]

CITES = [
    dict(citing_work_id=CH, cited_work_id=K90, cited_agent_id="", relation="cites",
         relation_note="cites Koch's Tableau for the Hanse and for gunpowder; not for the list in note 12",
         evidence="Preuves, note 167, p. 292: 'Voyez Koch, Tableau des révolutions du moyen âge, Ve. période'; note 199, p. 302: '(cité par Koch)' and 'Voyez Koch, Tableau des révolutions du moyen âge, Ve. période. On trouve dans cet ouvrage des détails précieux sur l'invention de la poudre à canon' (page images, archive.org delinfluencedesc00choi leaves 308 and 318). The title form 'du moyen âge' is the 1790 edition's; Koch's Ve période is the age of the crusades.",
         confidence="documented"),
    dict(citing_work_id=CH, cited_work_id="", cited_agent_id="ameilhon-hubert-pascal", relation="cites",
         relation_note="cites Ameilhon's continuation of Le Beau for the Catalan Company",
         evidence="Preuves, note 89: 'Voyez Ameilhon, Hist. du Bas-Empire, liv. CIV, CV et suiv.' (archive.org djvu text, delinfluencedes00daigoog)",
         confidence="documented"),
    dict(citing_work_id=DM40, cited_work_id=CH, cited_agent_id="", relation="bibliography",
         relation_note="lists Choiseul's book in the reading list on the results of the crusades",
         evidence="p. 232 n. 1 (page image, archive.org bub_gb_Hvw1AAAAMAAJ leaf 245): 'Michaud, tome V, chap. 18; — Heeren, Influence des Croisades; — Choiseul d'Aillecourt, Considérations sur l'influence des Croisades; — Voltaire, Essai sur les Mœurs.'",
         confidence="documented"),
    dict(citing_work_id=MG, cited_work_id=CH, cited_agent_id="", relation="cites",
         relation_note="cites Choiseul's book at least five times in the crusade notes of the same volume",
         evidence="archive.org fts in lagaulepoetiqueo05marcuoft (t. 5, archive.org date 1813): 'M. de Choiseul d'Aillecourt, de l'Infl. des Crois., in-8o'; 'Choiseul d'Aillecourt, Infl. des Crois., p. 165'; 'M. Choiseul d'Aillecourt, Infl. des Croisades, p. 194' and two more (OCR snippets, 20 Dec 2026)",
         confidence="documented"),
]

STEMMA_ADD = [
    dict(child_work_id=DM23, parent_work_id=CH, parent_agent_id="", parent_text="", basis="inferred",
         evidence="inferred, not shown: (1) same slots C 4, D 5, F 6, L1 7, L2 8 'et dernière', with Andrew II named as leader of the fifth and Frederick II's in 1228; (2) Desmichels's 1820 Tableau sommaire (with Trognon) has the seven without Andrew (C 4, F 5, L1 6, L2 7; Andrew's expedition named, not numbered), and his 1823 Tableau has the eight with Andrew: the two counts Choiseul's note 12 sets side by side ('des auteurs qui ne comptent que sept Croisades, ne faisant pas mention de celle d'André II ... d'autres en comptent huit'); (3) Desmichels cites Choiseul's book by the 7th ed. of the Précis (sg-1840-desmichels-precis-7e, p. 232 n. 1). No citation in 1823. Peignot 1817 shows the list circulated."),
    dict(child_work_id=MG, parent_work_id=CH, parent_agent_id="", parent_text="", basis="inferred",
         evidence="inferred from wording, in a volume that cites Choiseul by page: Marchangy 'On compte huit Croisades; la première eut lieu en 1095, la huitième se termina par la mort de saint Louis' against Choiseul note 12 '1e. Croisade en 1095 ... 8e. et dernière Croisade, qui se termine par la mort de saint Louis' (1095 rather than the usual 1096 in both). Marchangy cites Choiseul's book at least five times in t. 5 (citations.csv)."),
]
STEMMA_CH_K90_ADD = (" | [2026-12-19] Still inferred for the list, but Choiseul used Koch's book: Preuves notes 167 (p. 292) and 199 (p. 302) "
                     "cite 'Koch, Tableau des révolutions du moyen âge, Ve. période' (page images); see citations.csv.")

AGENTS = [
    dict(agent_id="lemoine-jacques-joseph", name="Jacques-Joseph Lemoine", kind="person", wikidata="",
         notes="Former chef de bureau at the Ministry of the Interior (Galerie historique des contemporains, 1819); first honourable mention in the Institut's 1808 crusade prize."),
    dict(agent_id="ameilhon-hubert-pascal", name="Hubert-Pascal Ameilhon", kind="person", wikidata="",
         notes="Continued Le Beau's Histoire du Bas-Empire (t. XXII-XXVII, 1781-1811)."),
]
WORK_AGENTS = [(LM, "lemoine-jacques-joseph"), (DM40, "desmichels-c-o")]

TAG = "[2026-12-19 K]"
NOTES = {
    MG: (f" | {TAG} Source: Choiseul 1809. The same volume (t. 5, archive.org lagaulepoetiqueo05marcuoft, dated 1813, Paris: Eymery/Chaumerot) "
         "cites 'Choiseul d'Aillecourt, Infl. des Crois.' at least five times by page, and the eight note repeats Choiseul's 1095 and "
         "'se termine par la mort de saint Louis'. So a Choiseul-derived total of eight was in a popular Restoration book from 1813, "
         "ten years before Desmichels (stemma inferred, citation documented)."),
    K71: (f" | {TAG} Sources (archive.org djvu text, read 20 Dec 2026): the Avertissement and notes name Orosius, Jordanes, Procopius, "
          "Lazius, Vertot, Baronius, Pagi, Marca, Leibniz, Giannone, Muratori; the crusade notes cite Maimbourg and the Gesta Dei per "
          "Francos. No Mosheim or Maclaine. The count is 'proprement sept' with no source. Koch names Maimbourg, whose fourth is Henry VI, "
          "and departs from him."),
    CH: (f" | {TAG} Choiseul's own sources (archive.org djvu text of three copies; page images of pp. 292 and 302): the Preuves cite "
         "Koch's 'Tableau des révolutions du moyen âge, Ve. période' twice (notes 167 and 199, for the Hanse and for gunpowder) and "
         "Ameilhon's Bas-Empire once (note 89). No Mosheim, Maclaine, Moréri, Hénault or Heeren. So he had Koch's book open; the list in "
         "note 12 is still uncited. His 'seven without Andrew' matches Desmichels-Trognon 1820 and the German Frederick-fifth seven, "
         "neither found before 1809 (Gregory 1790, English: C 4, F 5, L1 6). The 1809-10 reviews (Journal général de la littérature "
         "de France 1810, two articles; Mélanges de philosophie t. VIII, 1810, pp. 145 ff.; Göttingische gelehrte Anzeigen 1810, "
         "c. pp. 729-735; Morgenblatt 1809, p. 429) do not mention the note or the count. In the same contest Lemoine's Discours (1808; "
         f"{LM}) has C 4 and D 5 (John of Brienne)."),
    DM23: (f" | {TAG} Link to Choiseul: inferred in stemma.csv (same slots and leaders; 1820 seven without Andrew vs 1823 eight with "
           f"him, the two counts of Choiseul's note 12). Desmichels cites Choiseul's book only later ({DM40}, p. 232 n. 1)."),
    LB: (f" | {TAG} Page image of t. XX p. 273 viewed 19 Dec 2026 (leaf 281): margin 'Quatrième Croisade', 'Maimbourg hist. des Crois. l. 7'. "
         "Ameilhon's own volumes (t. XXII-XXVII) begin after the crusades; the Saint-Martin reprint (vols 14-22, 1824-36, archive.org "
         "djvu text) has no ordinal beyond 'première' and 'seconde croisade' outside Le Beau's text. Choiseul cites Ameilhon only for "
         "the Catalan Company (note 89). Not a source for Choiseul's slots."),
}

LOG = [
    ("archive.org djvu text", "Choiseul-Daillecourt, De l'influence des croisades (1809), three copies, names: Koch, Mosheim, Maclaine, Moréri, Hénault, Heeren, Ameilhon, Le Beau, Gibbon, Mailly, Velly, Anquetil, Pfeffel and others", "1809", "3 copies", "all",
     f"Koch cited twice (notes 167, 199), Ameilhon once (note 89), Hénault once (not for crusades); no Mosheim, Maclaine, Moréri, Heeren; note 12 cites nothing ({CH})"),
    ("Google Books (data feed and full view)", "Lemoine croisades 1808; \"Lemoine\" \"influence des croisades\"", "1808", "20; 20", "all with 1808 dates",
     f"{LM} (NmwPAAAAQAAJ, full view, whole text read)"),
    ("Google Books (data feed, full view in-book search)", "Choiseul croisades 1809-1810 reviews: 'Choiseul croisades Tilliard', 'Choiseul Heeren croisades prix partagé', 'Choiseul Villers Heeren', and in-book 'Choiseul'", "1809-1814", "about 20 relevant", "8 volumes",
     "reviews in Journal général de la littérature de France 1810 (nos 2-3, two articles, pp. c. 55-59 and 83-86), Mélanges de philosophie t. VIII 1810 (pp. 145 ff.; earlier reviews of Lemoine and of Heeren, t. VI p. 145), Göttingische gelehrte Anzeigen 1810 (c. pp. 729-735), Morgenblatt 1809 (p. 429), Bibliotheek van theologische letterkunde 1810 (listing), Nouvelles politiques 1810 ('Second article', not reached): none mentions note 12 or any count"),
    ("archive.org djvu text", "Le Beau/Ameilhon, Histoire du Bas-Empire: 1757-81 ed. t. XX-XXI; Saint-Martin ed. (1824-36) vols 14-22; Ameilhon in the 1836 vol.", "1776-1836", "12 volumes", "all ordinal + croisade/expédition",
     f"only Le Beau's H6 4 and C 5 ({LB}, already coded) and 'première/seconde croisade'; nothing in Ameilhon's part"),
    ("archive.org djvu text", "Desmichels, Précis de l'histoire du moyen âge (Brussels 1835; 7th ed. c. 1840) and Histoire générale du moyen âge (1831): 'Choiseul', 'Aillecourt', 'Koch', 'Heeren'", "1831-1840", "3 items", "all",
     f"7th ed. p. 232 n. 1 cites Choiseul ({DM40}); 1835 Précis and 1831 Histoire cite nothing"),
]

LOG += [
    ("archive.org djvu text (WebFetch)", "Koch, Tableau des révolutions de l'Europe (Lausanne/Strasbourg 1771), Avertissement and notes: named sources; Mosheim, Maclaine", "1771", "1", "whole djvu text",
     f"no Mosheim or Maclaine; crusade notes cite Maimbourg and the Gesta Dei per Francos ({K71})"),
    ("archive.org full text (fts)", '"influence des croisades" Choiseul Heeren', "all", "181", "50",
     f"Marchangy, Gaule poétique t. 5 (1813) cites Choiseul by page ({MG}); Michelet, Écrits de jeunesse: Journal 1820-1823 (ecritsdejeunesse0000mich, lending copy) lists 'Choiseul d'Aillecourt, Influence des Croisades' and Heeren among his readings (entry date not seen); Annales des voyages 1809 reviews Heeren and notes Choiseul 'vient de publier'; no count in any snippet"),
    ("archive.org full text (fts)", '"huit croisades"', "1805-1822", "6", "all",
     f"Marchangy 1813/1819 ({MG}), Lacroix 1820 reprint, Bibliothèque sacrée 1822 (2 copies), Histoire du prolétariat 1822: all totals only"),
]

# ---- apply ----
acols, agents = read(DATA / "agents.csv")
have = {a["agent_id"] for a in agents}
for a in AGENTS:
    if a["agent_id"] not in have:
        agents.append({c: a.get(c, "") for c in acols})
write(DATA / "agents.csv", acols, agents)

wacols, was = read(DATA / "work_agents.csv")
have = {(r["work_id"], r["agent_id"]) for r in was}
for wid, aid in WORK_AGENTS:
    if (wid, aid) not in have:
        was.append({c: "" for c in wacols} | dict(work_id=wid, agent_id=aid, role="author", attribution="stated", seq="1"))
write(DATA / "work_agents.csv", wacols, was)

wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update({k: v for k, v in w.items() if k in wcols})
        row["checked_on"] = TODAY
        works.append(row)
for w in works:
    if w["work_id"] in NOTES and TAG not in w["notes"]:
        w["notes"] += NOTES[w["work_id"]]
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_CLAIM
for wid, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, ref, ctype, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    nxt += 1
assert nxt <= 9200, "claim range c09001-c09199 exhausted"
write(DATA / "claims.csv", ccols, claims)

ctcols, cites = read(DATA / "citations.csv")
have = {(r["citing_work_id"], r["cited_work_id"], r["cited_agent_id"]) for r in cites}
for r in CITES:
    if (r["citing_work_id"], r["cited_work_id"], r["cited_agent_id"]) not in have:
        cites.append({c: r.get(c, "") for c in ctcols})
write(DATA / "citations.csv", ctcols, cites)

scols, stem = read(DATA / "stemma.csv")
have = {(r["child_work_id"], r["parent_work_id"]) for r in stem}
for r in stem:
    if r["child_work_id"] == CH and r["parent_work_id"] == K90 and "[2026-12-19]" not in r["evidence"]:
        r["evidence"] += STEMMA_CH_K90_ADD
for r in STEMMA_ADD:
    if (r["child_work_id"], r["parent_work_id"]) not in have:
        stem.append({c: r.get(c, "") for c in scols})
write(DATA / "stemma.csv", scols, stem)

# Third pass (20 Dec 2026, browser + MDZ): the last two reviews/reports.
LOG_20 = [
    ("Google Books in-book search (jhH4ymLRyoIC, Nouvelles politiques 1810)", "Choiseul", "1810", "7", "all",
     "Two-part review of Choiseul, 'Premier article' in the issue of Tue 23 Oct 1810 (book pp. PT55-57) and a second article c. 30 Oct 1810 (PT83-85); praises his notes in general, disputes the religious orders; no count, no mention of note 12"),
    ("MDZ full-text search (bsb10487403, Moniteur 1808 Jul-Dec)", "croisades", "1808", "19", "all",
     "Moniteur 1808 p. 726: report of the Institut's seance publique of Fri 1 July 1808 (prize shared by no. 4 Choiseul-Daillecourt and no. 10 Heeren; honourable mentions no. 6 Lemoine and no. 9 Le Prevost d'Iray); names entries and epigraphs only, no counts. pp. 1058-59 (late Sept 1808): Peuchet's review of Lemoine's Discours; no count"),
]

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
    for corpus, q, dfilt, hits, ex, added in LOG_20:
        if (corpus, q) not in have:
            w.writerow(["2026-12-20", corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
