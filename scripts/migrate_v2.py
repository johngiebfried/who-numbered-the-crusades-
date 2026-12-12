"""One-time conversion of the v1 numbering record to data model v2 (docs/design/data-model-v2.md).

Run once, on 2 December 2026, from the repository root: python3 scripts/migrate_v2.py
Kept as the record of how data/claims.csv was made. It reads the v1 files from
data/archive/2026-12-pre-v2/ (copying them there first if they are not yet archived), so it can be
rerun and gives the same result; it never reads the live v2 files.

What it does:
  1. Slot columns of works.csv -> ordinal claims in the `main` count.
  2. stated_count -> `total` claims (integers only; "8 (sections)" was a reading of the headings, not a
     stated total, and is kept as a note on the highest claim). stated_phrase -> the phrase of the claim
     whose ordinal is the highest of the main count; "last"/"dernière"/"letzter" there -> label `last`.
  3. highest_ordinal 1, 2 or 3 in a row without slots -> a claim on E1, E2 or E3.
  4. Strand D2 edward_status `absent`, `named_unnumbered`, `last_unnumbered` -> claims on E; Coulton's
     Edward inside the eighth -> an `included` claim.
  5. Hand-coded claims (HAND below): parallel counts printed in the books (Chepmell 1857, Adams 1883,
     Townsend 1862, Stevenson 1907, Great Events 1904), asides, referents outside the thirteen
     expeditions, the 1831 Americana table, Myers (reread 2 December 2026), and the rows of
     numberings_unparsed.csv.
  6. Drops the four numbering columns from strand_d2/attributes.csv (now derived: data/numbering_profile.csv)
     and adds `read_scope`; drops stated_count and stated_phrase from works.csv.
Anything it cannot convert goes to data/archive/2026-12-pre-v2/unconverted.csv.
Then run scripts/derive_from_claims.py. MIT License.
"""
import csv
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ARCH = DATA / "archive" / "2026-12-pre-v2"
V1 = ["works.csv", "numberings.csv", "numberings_unparsed.csv", "strand_d2/attributes.csv"]
SLOTS = ["H6", "C", "D", "F", "B", "L1", "L2", "E"]
COLS = ["claim_id", "work_id", "count", "expedition_id", "claim_type", "ordinal", "label", "shared_with",
        "referent_text", "phrase", "locator", "evidence_scope", "verification_level", "checked_on", "coder",
        "notes"]
TODAY = "2026-12-02"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


ARCH.mkdir(parents=True, exist_ok=True)
for name in V1:
    dst = ARCH / name.replace("/", "__")
    if not dst.exists():
        shutil.copy2(DATA / name, dst)

wcols, works = read(ARCH / "works.csv")
acols, attrs = read(ARCH / "strand_d2__attributes.csv")
_, unparsed = read(ARCH / "numberings_unparsed.csv")
W = {w["work_id"]: w for w in works}
A = {a["work_id"]: a for a in attrs}
claims, unconverted = [], []


def add(work_id, count="main", exp="", ctype="ordinal", ordinal="", label="", shared="", ref="", phrase="",
        locator="", scope=None, verif=None, checked=None, coder="", notes=""):
    w = W[work_id]
    claims.append(dict(work_id=work_id, count=count, expedition_id=exp, claim_type=ctype, ordinal=str(ordinal),
                       label=label, shared_with=shared, referent_text=ref, phrase=phrase, locator=locator,
                       evidence_scope=scope or ("claim" if phrase else "work"),
                       verification_level=verif or w["verification_level"],
                       checked_on=checked or w["checked_on"], coder=coder, notes=notes))


# Rows whose slot columns are replaced by HAND claims (the v1 cell mixed two counts).
SPLIT = {"sd-1904-great-events": {"H6"}}

# 1. Slots -> main ordinal claims
for w in works:
    pairs = [(s, n.strip()) for s in SLOTS for n in w[s].split(";") if n.strip()]
    pairs = [(s, n) for s, n in pairs if s not in SPLIT.get(w["work_id"], set())]
    for s, n in pairs:
        add(w["work_id"], exp=s, ordinal=n, shared=";".join(t for t, m in pairs if m == n and t != s),
            notes="two ordinals for one expedition in v1 (5;6)" if ";" in w[s] else "")

LAST = re.compile(r"derni[eè]re|\blast\b|letzte", re.I)

# 2. stated_count / stated_phrase
for w in works:
    sc, sp, wid = w["stated_count"].strip(), w["stated_phrase"].strip(), w["work_id"]
    if sc.isdigit():
        add(wid, ctype="total", ordinal=sc, phrase=sp, notes="v1 stated_count")
        continue
    mine = [c for c in claims if c["work_id"] == wid and c["count"] == "main" and c["claim_type"] == "ordinal"]
    top = max((int(c["ordinal"]) for c in mine), default=None)
    if sc:  # "8 (sections)" etc.
        if sc == "8 (heading)" and re.search(r"\bEight Crusades\b", sp):
            add(wid, ctype="total", ordinal=8, phrase=sp, notes="v1 stated_count: 8 (heading)")
            continue
        hit = [c for c in mine if top and int(c["ordinal"]) == top]
        for c in hit:
            c["notes"] = (c["notes"] + "; " if c["notes"] else "") + f"v1 stated_count: {sc}"
        if not hit:
            unconverted.append(dict(work_id=wid, field="stated_count", value=sc, reason="no claim to attach to"))
    if sp:
        hit = [c for c in mine if top and int(c["ordinal"]) == top]
        if hit and w["highest_ordinal"].strip() == str(top):
            for c in hit:
                c["phrase"], c["evidence_scope"] = sp, "claim"
                if LAST.search(sp):
                    c["label"] = "last"
        elif wid not in ("sd2-1857-chepmell-short-course", "sd2-1831-americana-chron-table",
                         "sd2-1844-taylor-manual-us", "sr-1724-lenfant-concile-pise"):  # these get their phrases in HAND
            unconverted.append(dict(work_id=wid, field="stated_phrase", value=sp,
                                    reason=f"highest_ordinal {w['highest_ordinal']!r} vs claims' {top}"))

# 3. highest_ordinal 1-3 with no slots
for w in works:
    if not any(w[s] for s in SLOTS) and w["highest_ordinal"][:1] in ("1", "2", "3") \
            and not w["highest_ordinal"][1:2].isdigit():
        n = int(w["highest_ordinal"][0])
        add(w["work_id"], exp=f"E{n}", ordinal=n, notes=f"from v1 highest_ordinal {w['highest_ordinal']!r}")

# 4. D2 Edward codes that the slots cannot carry
for wid, a in A.items():
    es = a["edward_status"]
    if es == "absent":
        add(wid, exp="E", ctype="absent", notes="v1 strand_d2 edward_status=absent")
    elif es in ("named_unnumbered", "last_unnumbered"):
        add(wid, exp="E", ctype="unnumbered", label="last" if es == "last_unnumbered" else "",
            notes=f"v1 strand_d2 edward_status={es}")
    elif es == "inside_last" and not W[wid]["E"]:
        add(wid, exp="E", ctype="included", shared="L2",
            notes="v1 strand_d2 edward_status=inside_last; Edward told inside the last numbered expedition, "
                  "which the row does not number separately")

# 5. Hand-coded claims. Phrases are quoted from the v1 notes and quotations (earlier readings) unless
#    checked_on is TODAY.
P = dict  # readability
HAND = [
    # Chepmell 1857: Gibbon's seven with the nine in parentheses (contents)
    ("sd2-1857-chepmell-short-course", [
        P(count="alt", exp="H6", ordinal=4, phrase="The Crusade of the Germans (or the Fourth Crusade)", locator="contents, p. 68"),
        P(count="alt", exp="C", ordinal=5, phrase="The Fourth (or Fifth) Crusade", locator="contents, p. 69"),
        P(count="alt", exp="D", ordinal=6, phrase="The Fifth (or Sixth) Crusade", locator="contents, p. 71"),
        P(count="alt", exp="L1", ordinal=8, phrase="Sixth (or Eighth) Crusade", locator="contents"),
        P(count="alt", exp="L2", ordinal=9, label="", phrase="1270. The Seventh (or Ninth) Crusade, St. Lewis dies at Tunis", locator="contents"),
        P(count="main", exp="L2", ordinal=None, phrase="1270. The Seventh (or Ninth) Crusade", attach=True),
        P(exp="E", ctype="unnumbered", phrase="1271. Prince Edward goes to Palestine", locator="contents",
          notes="also v1 strand_d2 edward_status=named_unnumbered"),
    ]),
    # Adams 1883: slots from the tables; the narrative heads and the table's parentheses differ
    ("sd2-1883-adams-wars-of-cross", [
        P(count="alt", exp="H6", ordinal=4, phrase="Pope Celestine III. proclaimed the Fourth Crusade", locator="narrative head",
          notes="alt = the narrative's count"),
        P(count="alt", exp="C", ordinal=5, phrase="The Fifth Crusade", locator="narrative head over 1202-04",
          notes="alt = the narrative's count"),
        P(count="alt2", exp="D", ordinal=6, phrase="The Fifth (or Sixth) Crusade 1216-1220", locator="chronological table",
          notes="alt2 = the alternative in the table's parentheses; see r41"),
    ]),
    # Townsend 1862: the CRUSADES entry (main) and other entries (alt)
    ("sd2-1862-townsend-manual-dates", [
        P(count="alt", exp="C", ordinal=4, phrase="taken by the Latins, during the fourth crusade", locator="entry CONSTANTINOPLE (1203)"),
        P(count="alt", exp="L1", ordinal=7, phrase="on the 7th crusade", locator="entry AIGUES-MORTES (1248)"),
        P(count="alt", exp="L2", ordinal=8, label="last", phrase="on the 8th and last crusade", locator="entry AIGUES-MORTES (1270)"),
    ]),
    # Stevenson 1907: index gives the seventh at two places
    ("1907-w-b-stevenson", [
        P(count="alt", exp="L1", ordinal=7, phrase='"Seventh crusade" 3, 335 ff. (or 343 ff.)', locator="index",
          notes="the index's alternative page makes Louis IX's first crusade the seventh"),
    ]),
    # Great Events 1904: the introduction's count (main, from slots) and a headnote (alt)
    ("sd-1904-great-events", [
        P(count="alt", exp="H6", ordinal=4,
          phrase="The Fourth Crusade (1196-1197), which is sometimes considered merely as a movement supplementary to the Third",
          locator="headnote", notes="v1 slot H6 4 moved here: the introduction gives Andrew fifth, Frederick sixth, Louis seventh and eighth"),
    ]),
    # Asides: an ordinal used once, outside the book's count
    ("sd2-1896-howells-impressions", [
        P(count="aside", exp="C", ordinal=9, phrase="the amusing aspects of the Ninth Crusade, which the Venetians so cannily turned aside",
          notes="a slip or a joke, not a scheme (v1 notes)"),
    ]),
    ("sd2-1894-smith-historical-geography", [
        P(count="aside", exp="L1", ordinal=9,
          phrase="in the Ninth Crusade, when an expedition of Louis of France conquered all the Jordan Valley",
          locator="text", notes="Louis's Palestine years after 1250; the footnote's count is main"),
    ]),
    ("sd2-1858-taylor-students-manual", [
        P(count="aside", exp="L1", ordinal=9, phrase="Louis IX. of France, commonly called St. Louis, led the ninth crusade",
          locator="text", notes="kept from the American edition; the table's modern eight is main"),
    ]),
    ("sd2-1844-taylor-manual-us", [
        P(count="main", exp="L1", ordinal=None, phrase="Louis IX., of France, commonly called St. Louis, led the ninth crusade", attach=True),
    ]),
    # Referents outside the thirteen expeditions
    ("sd2-1851-colquhoun-civil-law", [
        P(ordinal=9, ref="crusade projected at the Second Council of Lyons (1274)",
          phrase="The ninth Crusade was determined on in the second Council at Lyons"),
    ]),
    ("sd2-1890-beazley-james-aragon", [
        P(ordinal=9, ref="crusade projected at the Second Council of Lyons (1274)",
          phrase="to preach a ninth crusade up and down his land, at the Council of Lyons"),
    ]),
    ("sd2-1944-anderson-biography-cathedral", [
        P(ordinal=9, ref="crusade of 1344 (Smyrna)", phrase="XIII. Ninth Crusade, 1344", notes="earlier items of the list not read"),
        P(ordinal=10, ref="crusade of 1353", phrase="XIV. Tenth Crusade, 1353"),
    ]),
    # Encyclopaedia Americana chronological table (1831): a count of its own
    ("sd2-1831-americana-chron-table", [
        P(exp="E1", ordinal=1, phrase="First Crusade"),
        P(ordinal=2, ref="crusade of 1101", phrase="Second crusade", notes="placed after Henry I's accession"),
        P(exp="E2", ordinal=3, phrase="Third crusade", notes="with Conrad III (1147)"),
        P(exp="E3", ordinal=4, phrase="Fourth crusade (Richard I, Coeur de Lion, Philip Augustus of France, emperor Frederic)"),
        P(ordinal=6, ref="Albigensian crusade", phrase="Crusade against the Albigenses (the sixth)"),
        P(exp="L1", ctype="unnumbered", label="last", phrase="Last crusade (Louis IX)"),
        P(count="main", exp="B", ordinal=None, phrase="Ninth crusade (Thibaut)", attach=True),
    ]),
    # Myers, General History (1889; read in the 1906 revised edition and the 1921 printing), reread today
    ("sd2-1889-myers-general-history", [
        P(ctype="total", ordinal=8, phrase="Historians usually enumerate eight of these expeditions as worthy of special narration",
          locator="§570 (1906 revised edition)", checked=TODAY, coder="Claude", verif="full_text",
          notes="the first four 'Principal', the last four 'Minor' Crusades"),
        *[P(ordinal=n, ref="one of 'the last four expeditions' (after 1212), not identified",
            phrase="The last four expeditions—the Fifth, Sixth, Seventh, and Eighth", locator="§579 (1906); §450 (1921)",
            checked=TODAY, coder="Claude", verif="full_text") for n in (5, 6, 7, 8)],
    ]),
    # Lenfant 1724: contents list a sixth, seventh and eighth; v1 identified only H6 as fifth
    ("sr-1724-lenfant-concile-pise", [
        *[P(ordinal=n, ref="not identified (section in the contents)", locator="p. 48 (contents)") for n in (6, 7)],
        P(ordinal=8, ref="not identified (section in the contents)", phrase="Huitieme Croisade", locator="p. 48 (contents)"),
    ]),
    # Fifths named but not identified
    ("sd2-1849-sargent-sketches", [
        P(ordinal=5, ref="not identified (after Henry VI's fourth, before the sixth preached by Robert de Courçon)",
          phrase="the Inquisition, established between the fourth and fifth Crusades, by Innocent III"),
    ]),
    ("sd2-1915-west-modern-world", [
        *[P(ordinal=n, ref="not identified (before Frederick II's recovery of Jerusalem)",
            phrase="after a terrible loss of life in the Fifth and Sixth Crusades, the Emperor Frederick II recovered Jerusalem")
          for n in (5, 6)],
    ]),
    # Known gaps: the entries exist but were not read
    ("sd2-1923-nuttall-encyclopaedia", [
        *[P(ordinal=n, ctype="unread", notes="the fifth and sixth entries were not captured by the OCR search")
          for n in (5, 6)],
    ]),
    # numberings_unparsed.csv
    ("1140-orderic-vitalis", [P(ordinal=3, ref="Bohemond's expedition of 1107", notes='v1: Calls the 1107 expedition the "third expedition"')]),
    ("1550-carion-bullinger", [P(ctype="total", ordinal=12, notes="v1: Twelve crusades, the Third counted as three")]),
    ("1590-etienne-pasquier", [P(ctype="total", ordinal=6, notes="v1: Six")]),
    ("1709-g-c-muller", [P(ctype="total", ordinal=5, notes="v1: Five")]),
    ("1858-pomba-nuova-enciclopedia-popolare", [P(ctype="total", ordinal=7, notes="v1: Seven")]),
    ("1907-nuttall-encyclopaedia", [P(ctype="total", ordinal=8, phrase="to the number of eight")]),
    ("1823-friedrich-von-raumer", [P(exp="F", ctype="unnumbered", phrase="Der Kreuzzug Friedrichs II")]),
    ("1854-herder-conversations-lexikon", [P(exp="L2", ctype="unnumbered", phrase="kaum", notes='v1: No numbers; L2 "kaum" a crusade')]),
    ("1846-joaquin-avendano", [
        P(ordinal=4, ref="unverified", phrase="Cuarta", notes="contents of 4-6 unverified"),
        P(ordinal=5, ref="unverified", phrase="Quinta y sesta", notes="one heading for the fifth and sixth"),
        P(ordinal=6, ref="unverified", phrase="Quinta y sesta", notes="one heading for the fifth and sixth"),
        P(ordinal=7, ref="unverified", phrase="Sétima y octava", notes="one heading for the seventh and eighth"),
        P(ordinal=8, ref="unverified", phrase="Sétima y octava", notes="one heading for the seventh and eighth"),
    ]),
    ("2026-deutsche-nationalbibliothek", [
        P(count="reported", exp="D", ordinal=5, phrase="Fünfter Kreuzzug", notes="variant name under a dated heading"),
    ]),
    ("2026-english-wikipedia", [
        *[P(exp=e, ordinal=n, verif="secondary", notes="v1: One to eight; see the Wikipedia sub-project")
          for n, e in enumerate(["E1", "E2", "E3", "C", "D", "F", "L1", "L2"], 1)],
        P(count="reported", exp="E", ordinal=9, phrase="sometimes called the Ninth", verif="secondary"),
    ]),
]
UNCONVERTED_BY_HAND = {
    "1880-bernhard-kugler": "v1 says only 'A scheme of his own'; reread needed",
    "sd2-1904-harbottle-battles": "two entries from different counts (L1 5, L2 9) with nothing to say which is the book's own; "
                                  "left in main as in v1, flagged for review",
    "sd-1841-mackay-delusions": "v1 notes 'contents and text disagree' without saying where; index and text agree on the "
                                "slots recorded; flagged for review",
}

for wid, items in HAND:
    for it in items:
        it = dict(it)
        if it.pop("attach", False):  # put a phrase on an existing claim instead of adding one
            hit = [c for c in claims if c["work_id"] == wid and c["count"] == it.get("count", "main")
                   and c["expedition_id"] == it["exp"] and c["claim_type"] == "ordinal"]
            for c in hit:
                c["phrase"], c["evidence_scope"] = it["phrase"], "claim"
            if not hit:
                unconverted.append(dict(work_id=wid, field="phrase", value=it["phrase"], reason="no claim to attach to"))
            continue
        if it.get("ctype") == "unnumbered" and it.get("exp") == "E":
            # replaces the generic claim from step 4
            claims[:] = [c for c in claims if not (c["work_id"] == wid and c["expedition_id"] == "E"
                                                   and c["claim_type"] == "unnumbered")]
        add(wid, count=it.get("count", "main"), exp=it.get("exp", ""), ctype=it.get("ctype", "ordinal"),
            ordinal=it.get("ordinal", ""), label=it.get("label", ""), ref=it.get("ref", ""),
            phrase=it.get("phrase", ""), locator=it.get("locator", ""), verif=it.get("verif"),
            checked=it.get("checked"), coder=it.get("coder", ""), notes=it.get("notes", ""))
for wid, why in UNCONVERTED_BY_HAND.items():
    unconverted.append(dict(work_id=wid, field="numbering", value="", reason=why))

# Shared ordinals inside alt counts
for c in claims:
    if c["claim_type"] == "ordinal" and c["count"] != "main" and c["expedition_id"]:
        c["shared_with"] = ";".join(o["expedition_id"] for o in claims
                                    if o is not c and o["work_id"] == c["work_id"] and o["count"] == c["count"]
                                    and o["ordinal"] == c["ordinal"] and o["claim_type"] == "ordinal" and o["expedition_id"])

# Order: by work (as in works.csv), count, expedition order, ordinal
EXPO = ["E1", "E2", "E3", "H6", "C", "CH", "NAV", "D", "F", "B", "L1", "L2", "E", ""]
CNT = {"main": 0, "alt": 1, "alt2": 2, "reported": 3, "aside": 4}
WO = {w["work_id"]: i for i, w in enumerate(works)}
claims.sort(key=lambda c: (WO[c["work_id"]], CNT[c["count"]], c["claim_type"] == "total",
                           EXPO.index(c["expedition_id"]), int(c["ordinal"] or 0)))
for i, c in enumerate(claims, 1):
    c["claim_id"] = f"c{i:05d}"
write(DATA / "claims.csv", COLS, claims)

# 6. attributes.csv: drop the four numbering columns, add read_scope
DROP = ["fourth_identity", "fifth_identity", "edward_status", "ninth_referent"]
ncols = [c for c in acols if c not in DROP]
ncols.insert(ncols.index("notes"), "read_scope")
for a in attrs:
    a["read_scope"] = "ninth_only" if a["fourth_identity"] == "" and a["fifth_identity"] == "" else ""
    for d in DROP:
        a.pop(d)
write(DATA / "strand_d2" / "attributes.csv", ncols, attrs)

# 7. Smaller cleanups (design note, section 4)
#  country: one field, pub_country, at the level of England/Scotland/Ireland/US/Canada; from the D2 coding,
#  else from the ISO-style code and the imprint.
cp = {wid: a["country_pub"] for wid, a in A.items()}
for w in works:
    if w["work_id"] in cp:
        w["pub_country"] = cp[w["work_id"]]
    else:
        w["pub_country"] = {"US": "US", "CA": "Canada", "IE": "Ireland"}.get(w["country"], "")
        if w["country"] in ("GB", "UK", "GB?") and re.search(r"London|Oxford", w["place_publisher"]):
            w["pub_country"] = "England"
        elif w["country"] in ("GB", "UK", "GB?"):
            w["pub_country"] = "Britain"
for a in attrs:
    a.pop("country_pub")
ncols.remove("country_pub")
#  access: how_verified already holds it (plus edition and pages); keep it there.
for w in works:
    if w["access"] and w["access"] not in w["how_verified"]:
        w["how_verified"] = (w["how_verified"] + " | access: " if w["how_verified"] else "") + w["access"]
#  title_page_checked: a code plus a note.
for w in works:
    t = w["title_page_checked"].strip()
    m = re.match(r"^(yes|no|partly|by OCR|imprint only)\b\s*(?:\((.*)\))?\s*(.*)$", t, re.S)
    head, paren, rest = (m.group(1), m.group(2) or "", m.group(3)) if m else ("", "", t)
    note = "; ".join(x for x in (paren, rest) if x)
    if head == "yes":
        code = "yes" if (re.search(r"image", note) or not note) else ("yes_ocr" if re.search(r"OCR|ALTO", note) else "yes")
    elif head == "by OCR":
        code = "yes_ocr"
    elif head in ("partly", "imprint only"):
        code, note = "partly", (note if head == "partly" else t)
    elif head == "no":
        code = "no"
    else:
        code, note = ("no", t) if t else ("", "")
    w["title_page_checked"], w["title_page_note"] = code, note

#  Myers, General History: reread 2 December 2026
m = W["sd2-1889-myers-general-history"]
m["highest_ordinal"], m["checked_on"] = "8", TODAY
m["numbering_shorthand"] = "C 4; the Fifth to the Eighth named as a group, not identified; eight stated as custom"
m["notes"] += (" | [v2 2026-12-02] Reread (1906 revised edition, §§570, 579; 1921 printing, §450): 'Historians usually "
               "enumerate eight of these expeditions'; the last four, 'the Fifth, Sixth, Seventh, and Eighth', are the "
               "'Minor Crusades', none identified. Not a stop at the Fifth. The D2 fifth = Damietta was an inference.")

# works.csv: stated_count and stated_phrase now live in claims; country -> pub_country; access dropped
nw = [c for c in wcols if c not in ("stated_count", "stated_phrase", "access")]
nw[nw.index("country")] = "pub_country"
nw.insert(nw.index("title_page_checked") + 1, "title_page_note")
for w in works:
    for k in ("stated_count", "stated_phrase", "access", "country"):
        w.pop(k)
write(DATA / "works.csv", nw, works)
write(DATA / "strand_d2" / "attributes.csv", ncols, attrs)

write(ARCH / "unconverted.csv", ["work_id", "field", "value", "reason"], unconverted)
(DATA / "numberings_unparsed.csv").unlink(missing_ok=True)
from collections import Counter
print(len(claims), "claims;", Counter(c["claim_type"] for c in claims), Counter(c["count"] for c in claims))
print(len(unconverted), "unconverted (see", ARCH / "unconverted.csv", ")")
