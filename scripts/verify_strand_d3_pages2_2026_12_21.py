"""Strand D3 page checks, part 2, 21 December 2026.
Findings: notes/findings/2026-12-19-strand-d3-english-1800-1850.md, section 8.

The twelve Strand D3 rows that still rested on OCR alone were read on archive.org page images (IIIF, from the container),
title pages included where the scan has one. All coded slots hold. Changes:
- Vater-Cunningham 1831: '1249. Seventh crusade.' added (L1 7, missed in OCR); the 1190 'Fourth crusade' is its own line,
  not run together with 'Crusades to Livonia'.
- Tytler-Turner 1846: Tytler's own text calls Louis IX's 1248 expedition 'the last crusade (the seventh)' (p. 322); added as
  L1 7 in the main count (the 'last' is in the note, since p. 334 calls Tunis 'the eighth and last').
- Hunt 1826: the section heading 'IX CROISADES or CRUSADES' under 'Les Neufs' (p. 237) added as total 9; the book is
  'arranged numerically', which explains the nine.
- Scott 1831: the scanned copy is the Philadelphia printing (Carey & Lea, vol. II), not Edinburgh; label and imprint fixed.
- Willard 1844: imprint is Philadelphia: A. S. Barnes & Co., not New York.
- White 1844: same page as the eighth crusade cites 'Des Michaels' (results of the crusades); inferred stemma edge added.
- Locators moved to printed pages; title pages recorded from the image.

Run after verify_strand_d3_pages_2026_12_20.py. Rerunnable (notes carry the [2026-12-21 D3P2] tag; new claims are skipped
if present). Then run make_datapackage.py, derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-21", "Claude", "[2026-12-21 D3P2]"
FIRST_CLAIM, LAST_CLAIM = 8001, 8499
IIIF = "archive.org page images (IIIF) viewed 21 Dec 2026"

CL, HU, BA, VC, SC, BR = ("sd3-1826-clarke-vestigia", "sd3-1826-hunt-little-world", "sd3-1828-british-almanac-companion",
                          "sd3-1831-vater-cunningham-tables", "sd3-1831-scott-tales-france", "sd3-1835-bradford-atlas")
WH, WI, TT, JO, PA, LE = ("sd3-1844-white-elements", "sd3-1844-willard-system-chron-table", "sd3-1846-tytler-turner-elements",
                          "sd3-1846-johnson-memoria", "sd3-1847-parker-glossary-table", "sd3-1829-london-encyclopaedia")
DESM = "sb-1827-desmichels-precis"

WORKS = {
    CL: dict(pages="330-338 (vol. 1)", title_page_checked="yes",
             title_page_note="Title page image (leaf 10): 'Vestigia Anglicana ... by Stephen Reynolds Clarke ... Vol. I. London: printed for T. & G. Underwood, 32, Fleet Street. 1826.'",
             how_add=f"{IIIF}: title page, vol. 1 pp. 330, 338 (leaf = page + 17)",
             note="Page check: 'The third crusade, in which King Richard acted so conspicuous a part' p. 330 (with 'the second crusade' on the same page); 'In what was called the sixth crusade, Jerusalem was restored ... in a truce made with the emperor Frederic the Second (1228)' p. 338. As coded."),
    HU: dict(place_publisher="London: Longman, Rees, Orme, Brown, and Green", pages="237-240",
             label="C. M. Hunt, The Little World of Knowledge, arranged numerically (London: Longman, 1826)",
             title_page_checked="yes",
             title_page_note="Title page image (leaf 8): 'The Little World of Knowledge, arranged numerically; designed for exercising the memory ... By Charlotte Matilda Hunt. London: Longman, Rees, Orme, Brown, and Green, 1826.' Dedication signed St. James's Palace, June 29, 1826",
             how_add=f"{IIIF}: title page, pp. 237-240 (leaf = page + 23)",
             numbering_from="H6 4 (Teutonic", numbering_to="total 9 ('IX CROISADES', heading); H6 4 (Teutonic",
             note="Page check: the crusades are the entry 'IX CROISADES or CRUSADES' (p. 237) in the chapter 'Les Neufs': the book groups its facts by number ('Les Huits', 'Les Neufs'), so the nine is the book's frame, and the list runs second (1147, p. 239), third (1189, p. 239), fourth to 'ninth and last' (p. 240) as coded. Total 9 claim added."),
    BA: dict(pages="57 (Chronological Tables)", title_page_checked="partly",
             title_page_note="The scanned issue has no title page: it opens on the title verso ('London: printed by William Clowes, Stamford-Street') and the 'Preliminary Observations', dated February 27, 1828; year and publisher from the serial",
             how_add=f"{IIIF}: p. 57 (leaf 62) and preliminary leaves",
             note="Page check: all crusade entries are on p. 57 of the Chronological Tables: 1096 First, 1147 Second, 1189 Third, 1202 Fourth, 1217 Fifth (Andrew), 1228 Sixth (Frederic II), 1248 Seventh (St Louis), 1270 'Saint Louis dies before Tunis' (unnumbered), 1291 'End of the Crusades'. As coded."),
    VC: dict(pages="14-16 (tables, 11th-13th centuries)", title_page_checked="yes",
             title_page_note="Title page image (leaf 4): 'Tables of Ecclesiastical History, from the origin of Christianity to the present time. Abstracted from Vater's \"Synchronistischen Tafeln,\" by Francis Cunningham. Boston: Gray and Bowen. MDCCCXXXI.' Harvard Divinity School copy",
             how_add=f"{IIIF}: title page, p. 16 'External History of the Church' column (leaf 22)",
             numbering_from="E1 1, E2 2, E3 3, a 'fourth' at 1190 (column placement unclear), D 5 (1217), F 6 (1228)",
             numbering_to="E1 1, E2 2, E3 3, a 'fourth' at 1190 (own line, no referent), D 5 (1217), F 6 (1228), L1 7 (1249)", highest_ordinal="7",
             note="Page check: p. 16, column 'External History of the Church': '1147. Second crusade.', '1189. Third crusade.', '1190. Fourth crusade.' (its own line; 'Crusades to Livonia' is a separate entry lower down), '1217. Fifth crusade.', '1228. Sixth crusade.', '1249. Seventh crusade.' The OCR missed the seventh; claim added. So Vater-Cunningham is Koch's seven in shape (D 5, F 6, L1 7) with an extra fourth at 1190 (Richard and Philip split from Frederick I?) and the 1202 expedition not numbered. The 1096 First on p. 14 was not re-viewed."),
    SC: dict(label="Walter Scott, Tales of a Grandfather: History of France, vol. II (Philadelphia: Carey & Lea, 1831)",
             place_publisher="Philadelphia: Carey & Lea", volume="2", pages="16-17 (vol. II)", pub_country="US",
             title_page_checked="yes",
             title_page_note="Title page image (leaf 6): 'Tales of a Grandfather; being stories taken from the History of France. Inscribed to Master John Hugh Lockhart. In two volumes. Vol. II. Philadelphia: Carey & Lea. 1831.' Verso: Griggs & Dickinson, printers. The Edinburgh first edition (Cadell, 1831) was not seen",
             how_add=f"{IIIF}: title page, vol. II pp. 16-17 (leaf = page + 3)",
             note="Page check: the scanned copy is the American printing (Philadelphia, Carey & Lea, 1831), not Edinburgh as first entered. 'This expedition, which formed the eighth, and proved the last crusade' p. 16; Tristan born at Damietta 'during the miseries of his father's first crusade' p. 17. As coded. Scott's text is the same in both printings by bibliography; the Edinburgh first edition was not checked."),
    BR: dict(title_page_checked="partly",
             title_page_note="Engraved title seen (leaf 8): 'A Comprehensive Atlas, Geographical, Historical & Commercial, by T. G. Bradford', with the Ticknor (Boston) and Wiley & Long (New York) imprint; the year is not legible at the resolution read; 1835 from the catalogue",
             how_add=f"{IIIF}: engraved title (leaf 8) and the 'Remarkable battles, sieges, &c.' table (leaf 247)",
             note="Page check: the crusade entries are in the 'Remarkable Battles, Sieges, &c.' column of the chronological table (leaf 247): 1096 First Crusade; 1147 Second; 1189 Third (Philip II and Richard); 1202 Fourth, capture of Constantinople; '1217 Fifth Crusade; 1228, Sixth Crusade led by the emperor Frederic II.'; 1248 Seventh under St. Louis; no Tunis. As coded."),
    WH: dict(pages="284-285", title_page_checked="yes",
             title_page_note="Title page image (leaf 11): 'Elements of Universal History, on a new and systematic plan ... by H. White, B.A., Trinity College, Cambridge. With additions and questions, by John S. Hart ... Philadelphia: Lea and Blanchard. 1844.' Copyright 1844; deposit slip dated March 26, 1844",
             how_add=f"{IIIF}: title page, pp. 284-285 (leaf = page + 10)",
             note="Page check: section 'CRUSADES' (p. 284) with headings Fourth Crusade A.D. 1202, Crusade of Children, Fifth Crusade 1217, Sixth Crusade 1228 (p. 284), Seventh Crusade 1248, Eighth Crusade 1270 (p. 285). As coded. The Fourth Crusade claim now cites the p. 284 heading. The section cites 'Michaud's History of the Crusades, vol. iii' and, under 'Results of the Crusades' on p. 285, 'Des Michaels' (Desmichels); inferred edge to the Precis added. Hart's advertisement says the British text is 'given entire': the London/Edinburgh original (not seen) should carry the same eight."),
    WI: dict(place_publisher="Philadelphia: A. S. Barnes & Co.", pages="xvi (chronological table)", title_page_checked="yes",
             title_page_note="Title page image (leaf 5): 'A System of Universal History, in Perspective. By Emma Willard. Philadelphia: Published by A. S. Barnes & Co., 19 North Fourth Street. 1844.' Preface dated September 1844",
             how_add=f"{IIIF}: title page, chronological table pp. xv-xvi (leaves 19-20)",
             note="Page check: the imprint is Philadelphia, not New York. Chronological table p. xvi: 1147 The Second Crusade, 1188 Third Crusade, 1202 Fourth Crusade, 1217 Fifth Crusade (Andrew II, fruitless), 1228 Sixth Crusade (Frederic II), 1248 Seventh Crusade (Louis IX), 1270 'Eighth and last Crusade, by St. Louis and Edward I.' As coded."),
    TT: dict(pages="321-334 (text); 630 (table)", title_page_checked="yes",
             title_page_note="Title page image (leaf 5): 'Elements of General History, ancient and modern ... by Alexander Fraser Tytler, Lord Woodhouselee ... A new edition, with considerable additions to the author's text, numerous notes, and a continuation ... Edited by the Rev. Brandon Turner, M.A. London: printed for Adam Scott, Charterhouse Square. 1846.' Editor's advertisement dated July 1845: additions in brackets",
             how_add=f"{IIIF}: title page, pp. 321-322, 334, 630 (leaf = page + 12)",
             numbering_from="text: C 4, D 5, F 6 (editor's brackets), L2 8 'eighth and last'",
             numbering_to="text: C 4 (Tytler), D 5, F 6 (editor's brackets), L1 7 'the last crusade (the seventh)' (Tytler), L2 8 'eighth and last' (England section)",
             note="Page check: p. 321 Tytler's 'A fourth crusade ... 1202', then Turner's bracketed '[The fifth crusade 1217 ... Andrew II ... The emperor Frederick II. undertook the sixth crusade in 1228 ...]'; p. 322 Tytler's own text: 'the last crusade (the seventh) under Louis IX. (the Saint)', with Tunis told as 'a crusade against the Moors in Africa', unnumbered. P. 334 (England): Edward 'embarked in the eighth and last crusade with Louis IX., in 1270'. So Tytler himself counts Louis IX's first crusade seventh and last (a Koch-like seven if the fifth and sixth are read in), and the edition carries both a seven-and-last and an eight-and-last. L1 7 claim added; the 'last' is recorded here, not as a label, because p. 334 gives 'last' to Tunis. Table p. 630 as coded."),
    JO: dict(pages="29 (Historical Events)", title_page_checked="yes",
             title_page_note="Title page image (leaf 11): 'Memoria Cyclopedia, or, The Art of Memory, applied to technicalities and numbers in the sciences ... by Lorenzo D. Johnson. Taunton: Published by Samuel O. Dunbar. 1846.' Copyright 1846, Massachusetts",
             how_add=f"{IIIF}: title page, 'Historical Events' p. 29 (leaf 39)",
             note="Page check: p. 29, Sixteenth Grand Division of Time ('Crusaders'), items 95 'The second crusade' (1147) and 100 'The third crusade undertaken' (1189); Seventh Series items 4 'The fourth crusade undertaken' (1202), 8 'The fifth crusade' (1217), 10 'The sixth crusade, by Frederick II.' (1228), 12 'The seventh crusade, by Louis IX.' (1248), 17 'Louis IX. set on foot the eighth crusade, in which he died' (1270). As coded."),
    PA: dict(pages="viii-xii (chronological table)", title_page_checked="yes",
             title_page_note="Title page image (leaf 5): 'A Glossary of Terms used in British Heraldry: with a chronological table, illustrative of its rise and progress. Oxford: John Henry Parker. MDCCCXLVII.' Preface dated November 30, 1846",
             how_add=f"{IIIF}: title page, chronological table pp. viii-ix, xi-xii (leaves 14-18)",
             note="Page check: 1096 first crusade p. viii; 1146 second p. ix; 1202 fourth, 1217 fifth (Andrew II), 1228 sixth (Frederick II) p. xi; 1248 seventh (S. Louis), 1270 'The eighth and last crusade, led on by Louis IX. ... and prince Edward' p. xii. As coded; the third (p. x) was not re-viewed."),
    LE: dict(volume="6", pages="680-681 (art. CRUSADES)", title_page_checked="yes",
             title_page_note="Title page image (leaf 7): 'The London Encyclopaedia, or Universal Dictionary of Science, Art, Literature, and Practical Mechanics ... In twenty-two volumes. Vol. VI. London: printed for Thomas Tegg, 73, Cheapside ... 1829.' Half-title: Vol. VI, Clergy to Customs",
             how_add=f"{IIIF}: title page, vol. VI pp. 680-681 (leaves 728-729)",
             note="Page check: art. CRUSADES, numbered paragraphs I (p. 680) and II-VIII (p. 681): IV 1195 Henry VI, V 1198 Innocent III (the Fourth Crusade), VI 1228 with Damietta taken and Frederick's peace, VII 1249 St Lewis, VIII 1270 'the eighth crusade'. As coded (Moréri eight)."),
}

LOC = {
    "c08001": "vol. 1, p. 330 (page image)", "c08002": "vol. 1, p. 338 (page image)",
    "c08003": "p. 239 (page image)", "c08004": "p. 240 (page image)", "c08005": "p. 240 (page image)", "c08006": "p. 240 (page image)",
    "c08007": "p. 240 (page image)", "c08008": "p. 240 (page image)", "c08009": "p. 240 (page image)",
    **{f"c080{n}": "p. 57, Chronological Tables (page image)" for n in range(17, 25)},
    **{f"c080{n}": "p. 16, External History of the Church column (page image)" for n in range(26, 31)},
    "c08028": "p. 16, External History of the Church column (page image): '1190. Fourth crusade.' on its own line",
    "c08031": "vol. II, p. 17 (page image)", "c08032": "vol. II, p. 16 (page image)",
    **{f"c080{n}": "chronological table, 'Remarkable Battles, Sieges, &c.' (page image, leaf 247)" for n in range(33, 40)},
    "c08080": "p. 284, section 'Crusades' (page image)", "c08081": "p. 284 (page image)", "c08082": "p. 284 (page image)",
    "c08083": "p. 285 (page image)", "c08084": "p. 285 (page image)",
    **{f"c080{n}": "chronological table, p. xvi (page image)" for n in range(85, 91)},
    "c08091": "p. 321 (page image)", "c08092": "p. 321 (page image), editor's brackets", "c08093": "p. 321 (page image), editor's brackets",
    "c08094": "p. 334 (page image)", "c08095": "chronological table, p. 630 (page image)", "c08096": "chronological table, p. 630 (page image)",
    "c08097": "chronological table, p. 630 (page image)",
    **{f"c08{n:03d}": "Historical Events, p. 29 (page image)" for n in range(98, 105)},
    "c08105": "chronological table, p. viii (page image)", "c08106": "chronological table, p. ix (page image)",
    "c08108": "chronological table, p. xi (page image)", "c08109": "chronological table, p. xi (page image)",
    "c08110": "chronological table, p. xi (page image)", "c08111": "chronological table, p. xii (page image)",
    "c08112": "chronological table, p. xii (page image)", "c08113": "chronological table, p. xii (page image)",
    **{f"c08{n:03d}": "vol. VI, p. 681, art. CRUSADES (page image)" for n in range(114, 122)},
}
PHRASE = {
    "c08080": "Fourth Crusade, A.D. 1202.-A new holy war was preached by Fulques of Neuilly, and Baldwin, count of Flanders, was made leader",
    "c08028": "1190. Fourth crusade.",
}

NEW = [
    (VC, "main", "L1", "ordinal", "7", "1249. Seventh crusade.", "p. 16, External History of the Church column (page image)", {}),
    (TT, "main", "L1", "ordinal", "7", "the last crusade (the seventh) under Louis IX. (the Saint) of France", "p. 322 (page image)",
     {"notes": "Tytler's own text calls this crusade 'the last'; not entered as label because p. 334 calls Tunis 'the eighth and last'"}),
    (HU, "main", "", "total", "9", "IX CROISADES or CRUSADES", "p. 237, chapter 'Les Neufs' (page image)",
     {"notes": "section heading in a book 'arranged numerically'"}),
]
STEMMA = [(WH, DESM, "", "", "inferred",
           "White's 'Crusades' section (pp. 284-285, page images) numbers Fourth to Eighth as Desmichels does and, on p. 285, cites 'Des Michaels' for the results of the crusades")]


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


wcols, works = read(DATA / "works.csv")
for w in works:
    u = WORKS.get(w["work_id"])
    if not u:
        continue
    for k in ("label", "place_publisher", "volume", "pages", "pub_country", "highest_ordinal", "title_page_checked", "title_page_note"):
        if k in u:
            w[k] = u[k]
    if IIIF not in w["how_verified"]:
        w["how_verified"] += "; " + u["how_add"]
    if "numbering_from" in u and u["numbering_to"] not in w["numbering_shorthand"] and u["numbering_from"] in w["numbering_shorthand"]:
        w["numbering_shorthand"] = w["numbering_shorthand"].replace(u["numbering_from"], u["numbering_to"])
    add_note(w, "notes", u["note"])
    w["checked_on"] = TODAY
write(DATA / "works.csv", wcols, works)

ccols, claims = read(DATA / "claims.csv")
for c in claims:
    if c["claim_id"] in LOC:
        c["locator"] = LOC[c["claim_id"]]
        c["checked_on"] = TODAY
    if c["claim_id"] in PHRASE:
        c["phrase"] = PHRASE[c["claim_id"]]
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
have = {key(c) for c in claims}
for wid, count, ref, ctype, ordinal, phrase, loc, extra in NEW:
    if (wid, count, ref, ctype, ordinal) in have:
        continue
    n = max(int(c["claim_id"][1:]) for c in claims if FIRST_CLAIM <= int(c["claim_id"][1:]) <= LAST_CLAIM) + 1
    assert n <= LAST_CLAIM
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{n:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
write(DATA / "claims.csv", ccols, claims)

scols, stemma = read(DATA / "stemma.csv")
haves = {(s["child_work_id"], s["parent_work_id"]) for s in stemma}
for child, parent, agent, ptext, basis, ev in STEMMA:
    if (child, parent) not in haves:
        stemma.append(dict(child_work_id=child, parent_work_id=parent, parent_agent_id=agent, parent_text=ptext, basis=basis, evidence=ev))
write(DATA / "stemma.csv", scols, stemma)

lc, log = read(DATA / "search_log.csv")
seen = {(r["corpus"], r["query"]) for r in log}
row = ("archive.org page images (IIIF), container", "D3 page checks part 2: twelve OCR-only rows", "", "12", "12", "all sd3- rows (page check)")
if row[:2] not in seen:
    with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerow([TODAY, *row, CODER])
print("ok", len(works), "works", len(claims), "claims")
