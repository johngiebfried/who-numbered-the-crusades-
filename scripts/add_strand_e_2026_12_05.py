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

# Updates to existing rows
WORK_UPDATES = {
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
]

# ---------------------------------------------------------------- work attributes (rows for works not yet in work_attrs)
ATTRS = [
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
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
ids = []
for wid, count, exp, ctype, ordinal, phrase, loc, extras, loci, unit, mode in CL:
    k = (wid, count, exp, ctype, ordinal, extras.get("referent_text", ""))
    vl = W[wid]["verification_level"]
    if k in existing:
        c = existing[k]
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
