"""Strand H (German diffusion), session 2, 15 December 2026.
Findings: notes/findings/2026-12-15-strand-h-session-2.md. Run after add_strand_h_2026_12_12.py (which rewrites
data/strand_h/frame.csv and work_attrs.csv; this script appends to them and edits HR01 in place).

Reads: archive.org full-text search (fts) hit snippets, archive.org in-book search (fulltext/inside.php) and djvu text of
BSB/MDZ and Google scans, fetched with a web-fetch tool that returns a model's summary (short quotes only). No page images
viewed. "leaf n" is the archive.org leaf number, not the printed page.

Result: the Brockhaus count with the 1217 expedition fourth and Frederick II's fifth (german_six) is in the
Conversations-Lexicon by 1817-19, before the Paris programme of 1820; a D-fourth is in a German world history of 1813.
A separate older German count makes Frederick II's crusade the FOURTH (1783-1833). No German book of 1815-33 with
C 4 and F 5 was found: Fiedler 1834 stays the earliest German Frederick-fifth seven.

Claim ids c06001+, reasons none, so nothing collides with other open strands. Rerunnable. Then run
derive_from_claims.py, make_datapackage.py and validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 H]"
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


DJ = ("archive.org djvu text and in-book search (fulltext/inside.php) of the OCR, read through a summarizing web-fetch tool "
      "(15 Dec 2026); imprint and date from archive.org metadata; page images not viewed")
FTS = "archive.org full-text search hit snippet only (15 Dec 2026); book not opened"
TPN = "Imprint and date from archive.org metadata only"


def W(wid, **k):
    base = dict(work_id=wid, language="German", tradition="Germany", research_pass="strand_h", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base


SWEEP = "strand_h_sweep"
WORKS = [
    W("sh-1817-conversationslexicon-kreuzzuege", label="Conversations-Lexicon oder encyclopädisches Handwörterbuch für gebildete Stände (1817), art. Kreuzzüge",
      author="F. A. Brockhaus (publisher), or a reprint of his text", work="Conversations-Lexicon oder encyclopädisches Handwörterbuch für gebildete Stände",
      edition="not confirmed: Brockhaus 2nd/3rd ed. (1812-19) or a reprint", year_label="1817", year_sort="1817", headword="Kreuzzüge", genre="Reference",
      census_frame="h_ref", enumerates="partial", numbering_shorthand="E3 3, D 4, F 5, L1 6; C not mentioned; L2 not on the pages read", highest_ordinal="6",
      organized_by="running text", scheme_family="german_six", signature_match="no", how_verified=DJ, url=IA("bub_gb_DiZbAAAAQAAJ"), verification_level="full_text",
      notes="Printed pp. 436-437. Same sentences as the 4th ed. (1819): Andrew II's expedition of 1217 'den vierten Kreuzzug', Frederick II 'einen fünften Kreuzzug', "
            "'(sechster Kreuzzug von 1248 an,)'. The 1202-04 expedition is not mentioned at all. No total. Edition and publisher need the title page: archive.org "
            "gives only title and year. Earliest Brockhaus-text witness of german_six found."),
    W("sh-1819-brockhaus-4-5", label="Brockhaus, Conversations-Lexicon, 4th ed., Bd. 5 (Leipzig: Brockhaus, 1819), art. Kreuzzüge",
      author="F. A. Brockhaus (publisher)", work="Allgemeine deutsche Real-Encyklopädie für die gebildeten Stände (Conversations-Lexicon)",
      edition="4th ed. (1817-19), Bd. 5", year_label="1819", year_sort="1819", place_publisher="Leipzig: Brockhaus", volume="5", headword="Kreuzzüge", genre="Reference",
      census_frame="h_ref", enumerates="partial", numbering_shorthand="E2 2, E3 3, D 4, F 5, L1 6; C not mentioned; L2 unnumbered", highest_ordinal="6",
      organized_by="running text", scheme_family="german_six", signature_match="no", how_verified=DJ,
      url=IA("11113150bsb") + " ; later printings with the same D-fourth and F-fifth sentences (fts snippets): 1819 " + IA("bub_gb_Uw1CAAAAcAAJ")
          + " ; 1820 " + IA("10401927bsb") + " ; 1822 " + IA("11112620bsb") + " ; 1824 " + IA("bub_gb_NgxCAAAAcAAJ") + " ; 1827 " + IA("bub_gb_Lg1CAAAAcAAJ"),
      verification_level="full_text",
      notes="Leaf 532: 'Man rechnet dieß als den dritten Kreuzzug'; Andrew II 1217 'den vierten Kreuzzug'; Frederick II 'einen fünften Kreuzzug'; "
            "'sechster Kreuzzug von 1248 an'. Leaf 872 (Ludwig IX.): Tunis is 'einen abermaligen Kreuzzug', unnumbered. 1202-04 not mentioned. "
            "german_six is in Brockhaus by 1817-19 and runs unchanged through the 5th-7th eds. (1820-27, snippets) to the 10th (1853) and 11th (1866): "
            "the Frederick fifth was in German reference print before the Paris programme of 1820, inside the D-fourth count, not the C-fourth seven."),
    W("sh-1813-abriss-menschen-voelkergeschichte", label="Abriß der allgemeinen Menschen- und Völkergeschichte (1813)", author="not resolved from the record",
      work="Abriß der allgemeinen Menschen- und Völkergeschichte", year_label="1813", year_sort="1813", genre="School", census_frame=SWEEP + ";h_school",
      enumerates="partial", numbering_shorthand="D 4", highest_ordinal="4", how_verified=FTS, url=IA("11695171bsb"), verification_level="snippet",
      notes="Snippet: 'Den vierten Kreuzzug führte Andreas II., König von Ungarn'. Earliest German D-fourth found, four years before the Brockhaus witness; same sentence shape as Brockhaus. Other slots not read."),
    W("sh-1823-geschichte-baiern-jugend", label="Geschichte der Baiern für die vaterländische Jugend (1823)", author="not resolved from the record",
      work="Geschichte der Baiern für die vaterländische Jugend", year_label="1823", year_sort="1823", genre="School", census_frame=SWEEP + ";h_school",
      enumerates="partial", numbering_shorthand="D 4", highest_ordinal="4", how_verified=FTS, url=IA("10387156bsb"), verification_level="snippet",
      notes="Snippet: Andrew II's expedition as the fourth crusade. Brockhaus count in a Bavarian school book."),
    W("sh-1816-baierische-jahrbuecher", label="Baierische Jahrbücher (1816)", author="not resolved from the record", work="Baierische Jahrbücher",
      year_label="1816", year_sort="1816", genre="Other", census_frame=SWEEP, enumerates="partial", numbering_shorthand="D 5", highest_ordinal="5",
      how_verified=FTS, url=IA("10621978bsb"), verification_level="snippet",
      notes="Snippet: the fifth crusade is the 1217 expedition (Meran, Hungary). D 5 in Bavaria in 1816, beside Brockhaus's D 4: the 1217 slot was not settled in German before 1820."),
    W("sh-1824-neues-conversations-lexicon", label="Neues Conversations-Lexicon (1824)", author="not resolved from the record", work="Neues Conversations-Lexicon",
      year_label="1824", year_sort="1824", genre="Reference", census_frame=SWEEP + ";h_ref", enumerates="partial", numbering_shorthand="D 5", highest_ordinal="5",
      how_verified=FTS, url=IA("10401969bsb"), verification_level="snippet",
      notes="Snippet: the fifth crusade follows Innocent III's call and sails in 1217. A rival Conversations-Lexicon with D 5, against Brockhaus's D 4."),
    W("sh-1830-neues-rheinisches-cl-2", label="Neues Rheinisches Conversations-Lexicon, Bd. 2 (1830)", author="not resolved from the record",
      work="Neues Rheinisches Conversations-Lexicon", year_label="1830", year_sort="1830", volume="2", genre="Reference", census_frame=SWEEP + ";h_ref",
      enumerates="partial", numbering_shorthand="F 5", highest_ordinal="5", how_verified=FTS, url=IA("neuesrheinische02unkngoog"), verification_level="snippet",
      notes="Snippet: 'Kaiser Friedrich II. unternahm den fünften Kreuzzug'. F 5 only; whether D 4 (german_six) or C 4 (Frederick-fifth seven) stands before it was not read."),
    # Frederick-fourth count (older German): F 4, sometimes L1 5
    W("sh-1783-grundriss-staatengeschichte", label="Grundriß der Europäischen Staatengeschichte (1783)", author="not resolved from the record",
      work="Grundriß der Europäischen Staatengeschichte", year_label="1783", year_sort="1783", genre="School", census_frame=SWEEP + ";h_school",
      enumerates="partial", numbering_shorthand="F 4", highest_ordinal="4", how_verified=FTS, url=IA("10405929bsb"), verification_level="snippet",
      notes="Snippet: Frederick II 'zum vierten Kreuzzug genöthiget ... 1228'. Frederick-fourth count (C and D not counted)."),
    W("sh-1803-desing-anleitung", label="Desing, Anleitung (1803; also 1808)", author="Anselm Desing (attribution from the record; not checked)",
      work="Anleitung zu der Historie (title as given in the record, not checked)", year_label="1803 (also 1808)", year_sort="1803", genre="School",
      census_frame=SWEEP + ";h_school", enumerates="partial", numbering_shorthand="F 4", highest_ordinal="4", how_verified=FTS,
      url=IA("10034855bsb") + " ; 1808 " + IA("11165217bsb"), verification_level="snippet",
      notes="Snippets in both printings: Frederick II's crusade as the fourth. An 18th-century Benedictine school manual still reprinted after 1800."),
    W("sh-1828-allgemeine-kirchengeschichte", label="Allgemeine Kirchengeschichte (1828)", author="not resolved from the record",
      work="Allgemeine Kirchengeschichte", year_label="1828", year_sort="1828", genre="Church history", census_frame=SWEEP + ";h_church",
      enumerates="partial", numbering_shorthand="F 4, L1 5", highest_ordinal="5", how_verified=FTS, url=IA("allgemeinekirch00wilcgoog"), verification_level="snippet",
      notes="Snippets: Frederick II's 1228 crusade the fourth, Louis IX's of 1248 the fifth. Frederick-fourth count in a church history of 1828."),
    W("sh-1833-stueve-leitfaden", label="Stüve, Leitfaden (1833)", author="Stüve (attribution from the record; not checked)", work="Leitfaden (title not checked)",
      year_label="1833", year_sort="1833", genre="School", census_frame=SWEEP + ";h_school", enumerates="partial", numbering_shorthand="F 4", highest_ordinal="4",
      how_verified=FTS, url=IA("11255204bsb"), verification_level="snippet",
      notes="Snippet: the fourth crusade is Frederick II's of 1228, undertaken under the ban. The year before Fiedler's Frederick-fifth seven."),
    W("sh-1787-historisch-kritische-encyklopaedie", label="Historisch-kritische Encyklopädie (1787)", author="not resolved from the record",
      work="Historisch-kritische Encyklopädie", year_label="1787", year_sort="1787", genre="Reference", census_frame=SWEEP + ";h_ref", enumerates="partial",
      numbering_shorthand="H6 4", highest_ordinal="4", how_verified=FTS, url=IA("10919601bsb"), verification_level="snippet",
      notes="Snippet: 'Dem vierten Kreuzzug unternahm der Kaiser Heinrich VI. 1195'. The Moréri-type H6 fourth in a German reference work."),
]

SN = "archive.org fts snippet"
L = lambda n: f"leaf {n} (archive.org djvu text / in-book search)"
CL = [
    ("sh-1817-conversationslexicon-kreuzzuege", "main", "E3", "ordinal", "3", "Man rechnet dies als den dritten Kreuzzug", "printed p. 436", {"notes": "[Q:statement_of_custom]"}),
    ("sh-1817-conversationslexicon-kreuzzuege", "main", "D", "ordinal", "4", "Den vierten Kreuzzug führte der König von Ungarn, Andreas II., 1217 zu Wasser an", "printed p. 436-437", {}),
    ("sh-1817-conversationslexicon-kreuzzuege", "main", "F", "ordinal", "5", "im J. 1228 genöthigt war ... einen fünften Kreuzzug zu übernehmen", "printed p. 437", {}),
    ("sh-1817-conversationslexicon-kreuzzuege", "main", "L1", "ordinal", "6", "(sechster Kreuzzug von 1248 an,)", "printed p. 437", {}),
    ("sh-1817-conversationslexicon-kreuzzuege", "main", "C", "absent", "", "", "pp. 436-437: the 1202-04 expedition is not mentioned", {}),
    ("sh-1819-brockhaus-4-5", "main", "E2", "ordinal", "2", "einen zweiten großen ... Kreuzzug", L(532), {}),
    ("sh-1819-brockhaus-4-5", "main", "E3", "ordinal", "3", "Man rechnet dieß als den dritten Kreuzzug", L(532), {"notes": "[Q:statement_of_custom]"}),
    ("sh-1819-brockhaus-4-5", "main", "D", "ordinal", "4", "den vierten Kreuzzug ... Andreas II.", L(532), {}),
    ("sh-1819-brockhaus-4-5", "main", "F", "ordinal", "5", "einen fünften Kreuzzug", L(532), {}),
    ("sh-1819-brockhaus-4-5", "main", "L1", "ordinal", "6", "sechster Kreuzzug von 1248 an", L(532), {}),
    ("sh-1819-brockhaus-4-5", "main", "L2", "unnumbered", "", "einen abermaligen Kreuzzug", L(872) + ", art. Ludwig IX.", {}),
    ("sh-1819-brockhaus-4-5", "main", "C", "absent", "", "", L(532) + ": the 1202-04 expedition is not mentioned in the article", {}),
    ("sh-1813-abriss-menschen-voelkergeschichte", "main", "D", "ordinal", "4", "Den vierten Kreuzzug führte Andreas II., König von Ungarn", SN, {}),
    ("sh-1823-geschichte-baiern-jugend", "main", "D", "ordinal", "4", "[vierten Kreuzzug] ... Andreas", SN + " (paraphrased highlight)", {}),
    ("sh-1816-baierische-jahrbuecher", "main", "D", "ordinal", "5", "[fünften Kreuzzug] ... 1217", SN + " (paraphrased highlight)", {}),
    ("sh-1824-neues-conversations-lexicon", "main", "D", "ordinal", "5", "[fünften Kreuzzug] ... Innocenz III. ... 1217", SN + " (paraphrased highlight)", {}),
    ("sh-1830-neues-rheinisches-cl-2", "main", "F", "ordinal", "5", "Kaiser Friedrich II. unternahm den fünften Kreuzzug", SN, {}),
    ("sh-1783-grundriss-staatengeschichte", "main", "F", "ordinal", "4", "zum vierten Kreuzzug genöthiget ... 1228", SN, {}),
    ("sh-1803-desing-anleitung", "main", "F", "ordinal", "4", "[vierten Kreuzzug] ... Friedrich II.", SN + " (paraphrased highlight)", {}),
    ("sh-1828-allgemeine-kirchengeschichte", "main", "F", "ordinal", "4", "[vierten Kreuzzug] ... 1228", SN + " (paraphrased highlight)", {}),
    ("sh-1828-allgemeine-kirchengeschichte", "main", "L1", "ordinal", "5", "[fünften Kreuzzug] ... 1248", SN + " (paraphrased highlight)", {}),
    ("sh-1833-stueve-leitfaden", "main", "F", "ordinal", "4", "[vierte Kreuzzug] ... 1228 ... im Banne", SN + " (paraphrased highlight)", {}),
    ("sh-1787-historisch-kritische-encyklopaedie", "main", "H6", "ordinal", "4", "Dem vierten Kreuzzug unternahm der Kaiser Heinrich VI. 1195", SN, {}),
]

STEMMA = [
    ("sh-1819-brockhaus-4-5", "sh-1817-conversationslexicon-kreuzzuege", "", "", "inferred", "Same sentences for E3, D 4, F 5 and L1 6; the 1817 item is an earlier Brockhaus edition or a reprint of its text."),
    ("sh-1853-brockhaus-10-9", "sh-1819-brockhaus-4-5", "", "", "inferred", "Same work, later edition; D-fourth and F-fifth kept, wording revised ('gewöhnlich', 'sogenannten')."),
    ("sh-1807-koch-gemaehlde-de", "sc-1807-koch-tableau-t1", "", "", "documented", "German translation of Koch's Tableau; the French 1807 t. 1 is already in the corpus (Strand C). fts snippet of the French 1807 (tableaudesrvolu08kochgoog): 'la septième et dernière croisade en Orient, en 1248'."),
]

FR_ADD = []
WA = [
    ("sh-1817-conversationslexicon-kreuzzuege", "HR01", "reference", "general", "none_stated", "Brockhaus (not confirmed)", "Brockhaus", "Edition not confirmed"),
    ("sh-1819-brockhaus-4-5", "HR01", "reference", "general", "none_stated", "Brockhaus", "Brockhaus", ""),
    ("sh-1813-abriss-menschen-voelkergeschichte", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1823-geschichte-baiern-jugend", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1816-baierische-jahrbuecher", "", "erudite", "general", "unknown", "", "", "Snippet only"),
    ("sh-1824-neues-conversations-lexicon", "HR08", "reference", "general", "unknown", "", "", "Snippet only"),
    ("sh-1830-neues-rheinisches-cl-2", "HR08", "reference", "general", "unknown", "", "", "Snippet only"),
    ("sh-1783-grundriss-staatengeschichte", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1803-desing-anleitung", "HS01", "school", "school", "catholic", "", "", "Benedictine author (from the record); snippet only"),
    ("sh-1828-allgemeine-kirchengeschichte", "HC01", "church_manual", "general", "unknown", "", "", "Snippet only"),
    ("sh-1833-stueve-leitfaden", "HS01", "school", "school", "unknown", "", "", "Snippet only"),
    ("sh-1787-historisch-kritische-encyklopaedie", "HR08", "reference", "general", "unknown", "", "", "Snippet only"),
]

FC = "archive.org full-text search (fts), via web-fetch tool"
LOG = [
    (FC, '"fünften Kreuzzug" (session 2)', "year 1815-1833", "13", "13", "sh-1824-neues-conversations-lexicon; sh-1830-neues-rheinisches-cl-2; sh-1816-baierische-jahrbuecher; Brockhaus 1819-27 snippets"),
    (FC, '"vierten Kreuzzug" (session 2)', "year 1815-1833", "50", "50", "sh-1817-conversationslexicon-kreuzzuege; sh-1819-brockhaus-4-5; sh-1823-geschichte-baiern-jugend; sh-1828-allgemeine-kirchengeschichte; sh-1833-stueve-leitfaden; no C 4 + F 5 book"),
    (FC, '"vierten Kreuzzug" (session 2, early)', "year 1780-1814", "31", "31", "sh-1813-abriss-menschen-voelkergeschichte; sh-1783-grundriss-staatengeschichte; sh-1803-desing-anleitung; sh-1787-historisch-kritische-encyklopaedie; Bragur 1797 F 4 (not coded)"),
    (FC, '"septième et dernière croisade" Koch (session 2)', "Koch items", "", "1", "French Koch 1807 t. 1 confirms L1 7 'last'; already in corpus (sc-1807-koch-tableau-t1, sb-1771-koch-tableau)"),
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
    if w["work_id"] == "sh-1807-koch-gemaehlde-de":
        add_note(w, "notes", "Correction: Koch's seven was already in the corpus from the French 1771 (sb-1771-koch-tableau: C4 D5 F6 L1 7) and 1807 editions; "
                             "the German translation follows its original and adds no evidence on Koch versus Schöll. Session-1 findings section 4 is withdrawn on this point.")
    if w["work_id"] == "sh-1866-brockhaus-11-9":
        add_note(w, "notes", "Family call (author deferred to Claude, 15 Dec): stays 'other' with [R:family=german_six+L2 7]; no new family for one row.")
    if w["work_id"] == "sb-de-1834-fiedler-tafeln":
        add_note(w, "notes", "Session 2: the 1815-33 'vierten/fünften Kreuzzug' sweeps found no German book with C 4 and F 5 before it; still the earliest German Frederick-fifth seven.")
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 6001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, count, ref, ctype, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add((wid, count, ref, ctype, ordinal))
write(DATA / "claims.csv", ccols, claims)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SH = DATA / "strand_h"
fcols, fr = read(SH / "frame.csv")
for r in fr:
    if r["frame_id"] == "HR01":
        if "sh-1819-brockhaus-4-5" not in r["existing_work_ids"]:
            r["existing_work_ids"] += ";sh-1817-conversationslexicon-kreuzzuege;sh-1819-brockhaus-4-5"
        add_note(r, "notes", "1817 and 4th ed. 1819 read (german_six); 1819-27 printings seen as snippets with the same sentences.")
write(SH / "frame.csv", fcols, fr)
acols, wa = read(SH / "work_attrs.csv")
ahave = {r["work_id"] for r in wa}
wa += [dict(zip(acols, r)) for r in WA if r[0] not in ahave]
write(SH / "work_attrs.csv", acols, wa)

lc, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
