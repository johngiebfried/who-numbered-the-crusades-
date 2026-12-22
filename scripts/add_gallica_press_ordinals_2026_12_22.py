"""Gallica press and periodicals, earliest ordinal hits (22 December 2026, expansive tier item 7).
Gallica site search (Presse et revues, sorted by date ascending) for "quatrième" is not run; "cinquième", "sixième",
"septième" and "huitième croisade" are. Adds the earliest hits read on page images: the Académie des inscriptions
1754 (C 5), the Annuaire du Bureau des longitudes an XII (L2 6), the Dijon society 1805 (L1 5, inferred), Landon's
Salon de 1817 (L2 6), and two reviews of Michaud's Histoire des croisades t. 4-7 (La France chrétienne, 28 Nov 1822;
Le Mois littéraire et historique, Nov 1823). Claims c09851-c09899 (fixed range).
Findings: notes/findings/2026-12-22-gallica-press-ordinals.md. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-22", "Claude"
FIRST_ID, LAST_ID = 9851, 9899
G = "Gallica IIIF page image viewed in Claude in Chrome, 22 Dec 2026 (hit found by Gallica site search, Presse et revues, date ascending)"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


AI = "sc-1754-aibl-notice-bibles-satiriques"
BL = "sc-1804-annuaire-bureau-longitudes"
DJ = "sc-1805-dijon-societe-libre-seance"
LA = "sc-1817-landon-annales-salon"
FC = "sc-1822-france-chretienne-michaud-review"
ML = "sc-1823-mois-litteraire-michaud-review"
COMMON = dict(language="French", tradition="France", census_frame="strand_c_gallica", research_pass="strand_c",
              verification_level="full_text", title_page_checked="no", signature_match="no", enumerates="partial", how_verified=G)
W = [
    dict(work_id=AI, label="Histoire de l'Académie royale des inscriptions et belles-lettres, t. XXI (1754), 'Notice de deux ouvrages satyriques manuscrits, qui portent le nom de Bible'",
         author="Académie des inscriptions et belles-lettres (Histoire section, unsigned)", work="Histoire de l'Académie royale des inscriptions et belles-lettres, avec les Mémoires de littérature",
         edition="t. XXI", year_label="1754", year_sort="1754", place_publisher="Paris: Imprimerie royale", volume="t. XXI", pages="pp. 191-196 (p. 195)",
         genre="Scholarship", numbering_shorthand="C 5 (the conquest of Constantinople 'dans le temps de la cinquième Croisade')", highest_ordinal="5",
         organized_by="running text", scheme_family="none", quote="Cet évènement singulier se passa dans le temps de la cinquième Croisade",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k5720972t/f205", title_page_note="Volume and date from the Gallica record (1754, T21)",
         notes="On the Bible Guiot and the Bible of Hugues de Berzé; Hugues's verses on the four emperors he saw die at Constantinople are dated to 'le temps de la cinquième Croisade'. C 5 is the Moréri slot (H6 counted fourth). Learned-academy usage seventeen years before Koch; no other ordinal in the notice."),
    dict(work_id=BL, label="Annuaire pour l'an XII, présenté au Gouvernement par le Bureau des longitudes (Paris 1804), table of epochs",
         author="Bureau des longitudes", work="Annuaire pour l'an ... présenté au Gouvernement par le Bureau des longitudes",
         edition="an XII (also an XIII 1805 and 1806, same entry per Gallica search)", year_label="1804 (an XII)", year_sort="1804", place_publisher="Paris",
         pages="p. 64 (list of epochs)", genre="Chronology", numbering_shorthand="L2 6 ('1269. Sixième croisade.'); 1096 'la croisade' unnumbered",
         highest_ordinal="6", organized_by="dated list of epochs", scheme_family="other", quote="1269. Sixième croisade.",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k6541161v/f68", title_page_note="Year from the Gallica record (1804, an XII)",
         notes="The government almanac's list of historical epochs has the First Crusade as 'la croisade' (p. 63) and Tunis as '1269. Sixième croisade.' (p. 64): Hénault's six, in an official annual, 1804-06."),
    dict(work_id=DJ, label="Notice de la séance publique tenue par la Société libre d'agriculture, sciences et arts de Dijon (1805), report on a coin of John of Brienne",
         author="Société libre d'agriculture, sciences et arts de Dijon (report of Baudot aîné's communication)", work="Notice de la séance publique tenue ... par la Société libre d'agriculture, sciences et arts de Dijon",
         year_label="1805", year_sort="1805", place_publisher="Dijon", pages="pp. 16-17", genre="Scholarship",
         numbering_shorthand="L1 5 (inferred: Duke of Burgundy's 'longue expédition de la cinquième croisade'; Hénault six)", highest_ordinal="5",
         organized_by="running text", scheme_family="other", quote="pendant la longue expédition de la cinquième croisade",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k432489g/f112", title_page_note="Year from the Gallica record (1805)",
         notes="A besant struck at Constantinople under Baldwin II and John of Brienne (from 1228/31) may have been brought back by someone in the Duke of Burgundy's suite 'pendant la longue expédition de la cinquième croisade'. The referent is inferred: the coin postdates 1228, the duke (Hugh IV) went in 1239 and 1248, and the 'long expedition' fits Louis IX's of 1248-54, which is the fifth in Hénault's six. Read as L1 5; the Barons' crusade (1239) is the alternative."),
    dict(work_id=LA, label="C. P. Landon, Annales du Musée et de l'École moderne des beaux-arts, Salon de 1817, pl. 12 (Rouget, La mort de Saint Louis)",
         author="Charles-Paul Landon", work="Annales du Musée et de l'École moderne des beaux-arts. Salon de 1817",
         year_label="1817", year_sort="1817", place_publisher="Paris", pages="p. 24", genre="Other",
         numbering_shorthand="L2 6 ('partit pour la sixième croisade, en 1270')", highest_ordinal="6", organized_by="running text", scheme_family="other",
         quote="lorqu'il partit pour la sixième croisade, en 1270",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k6558278x/f48", title_page_note="Year from the Gallica record (1817)",
         notes="Salon commentary on Georges Rouget's La mort de Saint Louis; the narrative borrows Chateaubriand's Itinéraire. Hénault's six (Tunis sixth), 1817. The printed text has 'lorqu'il' (sic)."),
    dict(work_id=FC, label="La France chrétienne, journal religieux, politique et littéraire, 28 Nov 1822 (A2, no. 17): review of Michaud, Histoire des croisades t. 4-7, fourth article",
         author="La France chrétienne (unsigned review)", work="La France chrétienne : journal religieux, politique et littéraire",
         edition="année 2, no. 17", year_label="1822 (28 Nov)", year_sort="1822", place_publisher="Paris", pages="p. 257 ff.", genre="Other",
         numbering_shorthand="L1 7, L2 8 ('la septième et la huitième croisade'), after Michaud", highest_ordinal="8", organized_by="running text",
         scheme_family="moreri_eight", quote="qu'il nous soit permis de nous arrêter un moment sur la septième et la huitième croisade, nouvellement publiées",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k1717980f/f1", title_page_note="Date from the Gallica record (1822-11-28, A2, N17)",
         notes="'Histoire des Croisades, par M. Michaud ... tom. 4, 5, 6, et 7. Quatrième article.' The reviewer turns to Saint Louis: 'la septième et la huitième croisade, nouvellement publiées' (Michaud vol. 4, 1822). Later in the article Louis's first expedition ends as 'cette première croisade' (person-relative). The earliest 'huitième croisade' in Gallica's press, and it is Michaud's count, before Desmichels's 1823 Tableau."),
    dict(work_id=ML, label="Le Mois littéraire et historique, ou Esprit des journaux, Nov 1823: Histoire des croisades, par M. Michaud (review-summary)",
         author="Le Mois littéraire et historique (unsigned)", work="Le Mois littéraire et historique, ou Esprit des journaux",
         year_label="1823 (Nov)", year_sort="1823", place_publisher="Paris", pages="pp. c. 272-292 (D p. 285, L1 p. 288, L2 p. 290)", genre="Other",
         numbering_shorthand="D 6 (Jean de Brienne, Egypt), L1 7, L2 8 (Michaud's count)", highest_ordinal="8", organized_by="running text",
         scheme_family="moreri_eight", quote="Si, dans la huitième croisade, qui ravit au monde ce grand et excellent monarque",
         url="https://gallica.bnf.fr/ark:/12148/bpt6k6353166b/f32", title_page_note="Date from the Gallica record (1823-11-01)",
         notes="A long summary of Michaud's Histoire des croisades (heading on the issue's p. ~272, Gallica PAG_18). 'Ce fut en Égypte que se porta l'armée chrétienne à l'époque de la sixième croisade' (Jean de Brienne, p. 285); 'La septième croisade va nous offrir un spectacle aussi imposant que douloureux' (p. 288, OCR and page thumbnail); 'Si, dans la huitième croisade, qui ravit au monde ce grand et excellent monarque' (p. 290). Michaud's slots (D+F+B 6, L1 7, L2 8), passed on by the press."),
]
CL = [
    (AI, "C", "5", "Cet évènement singulier se passa dans le temps de la cinquième Croisade", "p. 195 (view f205)", {}),
    (BL, "L2", "6", "1269. Sixième croisade.", "p. 64 (view f68)", {}),
    (DJ, "L1", "5", "pendant la longue expédition de la cinquième croisade", "p. 17 (view f112)",
     {"notes": "referent inferred (Duke of Burgundy, after 1228; 1248-54 'longue expédition'); B is the alternative"}),
    (LA, "L2", "6", "lorqu'il partit pour la sixième croisade, en 1270", "p. 24 (view f48)", {}),
    (FC, "L1", "7", "la septième et la huitième croisade, nouvellement publiées", "p. 257 (view f1)", {}),
    (FC, "L2", "8", "la septième et la huitième croisade, nouvellement publiées", "p. 257 (view f1)", {}),
    (ML, "D", "6", "Ce fut en Égypte que se porta l'armée chrétienne à l'époque de la sixième croisade", "p. 285 (view f27)", {}),
    (ML, "L1", "7", "La septième croisade va nous offrir un spectacle aussi imposant que douloureux", "p. 288 (view f30)", {}),
    (ML, "L2", "8", "Si, dans la huitième croisade, qui ravit au monde ce grand et excellent monarque", "p. 290 (view f32)", {}),
]
GS = "Gallica site search (Claude in Chrome), Presse et revues, date ascending"
LOG = [
    (GS, '"huitième croisade"', "", "292 (press)", "first 2 by date", f"{FC}, {ML}; no press hit before 28 Nov 1822"),
    (GS, '"septième croisade"', "", "471 (press)", "first 3 by date", f"{ML}; the next hits are in series begun 1817 and 1846, issue dates not read"),
    (GS, '"sixième croisade"', "", "262 (press)", "first 3 by date", f"{BL} (also an XIII, 1806), {LA}"),
    (GS, '"cinquième croisade"', "", "281 (press)", "first 3 by date", f"{AI}, {DJ}; the next hit is in an 1847 volume"),
]

wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in W:
    if w["work_id"] not in have:
        row = {c: "" for c in wcols}
        row.update(COMMON)
        row.update(w)
        row["checked_on"] = TODAY
        works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}
ccols, claims = read(DATA / "claims.csv")
existing = {(c["work_id"], c["referent_id"], c["ordinal"]) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_ID
for wid, ref, ordinal, phrase, loc, extra in CL:
    if (wid, ref, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    assert nxt <= LAST_ID, "claim id range exhausted"
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, claim_type="ordinal", ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
write(DATA / "claims.csv", ccols, claims)
lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
