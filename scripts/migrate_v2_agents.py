"""One-time conversion, data model v2 stage 2 (2 December 2026): people, authorship, citations, stemma.

Reads the frozen v1 citations (data/archive/2026-12-pre-v2/citations.csv) and the stemma columns of the
frozen v1 works.csv, plus the current works.csv for author strings. Writes:
  data/agents.csv        one row per person or organization (author, editor, translator, cited authority)
  data/work_agents.csv   work_id, agent_id, role, attribution, seq
  data/citations.csv     citing_work_id, cited_work_id | cited_agent_id, relation (controlled), relation_note
                         (the v1 wording), evidence, confidence
  data/stemma.csv        child_work_id, parent_work_id | parent_agent_id | parent_text, basis, evidence
and drops stemma_parent and parent_evidence from works.csv. Wikidata QIDs are added afterwards by hand
from data/archive/2026-12-pre-v2/wikidata_matches.csv: Wikidata searches run in the browser on
2 December 2026, a match kept only if it was a human whose lifespan fits the dates of the person's works,
then reviewed by name and description; ambiguous searches resolved by occupation and dates. Lossless: every v1 value
is kept, in a controlled field or in a note. MIT License.
"""
import csv
import re
import shutil
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
ARCH = DATA / "archive" / "2026-12-pre-v2"
if not (ARCH / "citations.csv").exists():
    shutil.copy2(DATA / "citations.csv", ARCH / "citations.csv")


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


wcols, works = read(DATA / "works.csv")
_, v1works = read(ARCH / "works.csv")
V1 = {w["work_id"]: w for w in v1works}
IDS = {w["work_id"] for w in works}
ALIAS = {}
for w in works:
    for a in w["alt_ids"].split(";"):
        if a.strip():
            ALIAS[a.strip()] = w["work_id"]
for m in read(DATA / "reconciliation" / "id_map.csv")[1]:
    ALIAS.setdefault(m["old_id"], m["work_id"])


def wid(x):
    x = x.strip()
    return x if x in IDS else ALIAS.get(x)


# ---------------------------------------------------------------- agents
# Canonical agents: id -> (display name, kind). Variants map here through NAMES.
AG = {}
NAMES = {}  # normalized variant -> agent_id


def agent(display, kind="person", aid=None, variants=()):
    aid = aid or person_id(display)
    if aid not in AG or len(display) > len(AG[aid][0]):
        AG[aid] = (display, kind)
    for v in (display, *variants):
        NAMES[norm(v)] = aid
    return aid


PARTICLES = {"de", "du", "von", "van", "le", "la", "di", "des", "da"}


def person_id(name):
    t = name.replace(",", " ").split()
    i = len(t) - 1
    while i > 0 and t[i - 1].lower() in PARTICLES:
        i -= 1
    sur, given = " ".join(t[i:]), " ".join(t[:i])
    return slug(sur) + ("-" + slug(given) if given else "")


def norm(s):
    return slug(s)


# People whose name varies across rows, and organizations. (display, kind, variants)
CANON = [
    ("Edward Gibbon", "person", ["Gibbon"]),
    ("Joseph-François Michaud", "person", ["J.-F. Michaud", "Michaud"]),
    ("Jean-Joseph-François Poujoulat", "person", ["J.-J.-F. Poujoulat", "Poujoulat"]),
    ("Marie-Nicolas Bouillet", "person", ["Bouillet"]),
    ("Louis Moréri", "person", ["Moréri"]),
    ("Charles-Ozanne Desmichels", "person", ["C.-O. Desmichels", "Desmichels"]),
    ("Philip Van Ness Myers", "person", ["P. V. N. Myers", "Myers"]),
    ("George Proctor", "person", ["George Procter", "Proctor", "Procter"]),
    ("Charles Mills", "person", ["Mills"]),
    ("George W. Cox", "person", ["Cox", "G. W. Cox"]),
    ("Christophe-Guillaume Koch", "person", ["Koch"]),
    ("Maximilian Samson Friedrich Schoell", "person", ["Max. Samson-Fréd. Schoell", "Friedrich (Frédéric) Schoell",
                                                       "M. S. F. Schöll", "Schöll", "Schoell"]),
    ("Antoine Furetière", "person", ["Furetière"]),
    ("Henri Basnage de Beauval", "person", ["Basnage"]),
    ("Ernest Barker", "person", []),
    ("Charles W. Previté-Orton", "person", ["C. W. Previté-Orton"]),
    ("Thomas Andrew Archer", "person", ["T. A. Archer"]),
    ("Charles Lethbridge Kingsford", "person", ["C. L. Kingsford"]),
    ("Oliver J. Thatcher", "person", ["O. J. Thatcher"]),
    ("Charles Oman", "person", ["C. W. C. Oman"]),
    ("Charles Dezobry", "person", ["Ch. Dezobry", "Dezobry"]),
    ("Théodore Bachelet", "person", ["Th. Bachelet"]),
    ("Joseph Haydn", "person", []),
    ("George Burton Adams", "person", ["G. B. Adams"]),
    ("Henry Hart Milman", "person", ["H. H. Milman", "Milman"]),
    ("Arnold Hermann Ludwig Heeren", "person", ["A. H. L. Heeren", "Heeren"]),
    ("Friedrich Wilken", "person", ["Wilken"]),
    ("René Aubert de Vertot", "person", ["Vertot"]),
    ("Paul Riant", "person", ["Riant"]),
    ("Reinhold Röhricht", "person", ["Röhricht"]),
    ("Bernhard Kugler", "person", ["Kugler"]),
    ("Sharon Turner", "person", []),
    ("Voltaire", "person", []),
    ("Jean-Baptiste Brutel de la Rivière", "person", []),
    ("Nicolas Viton de Saint-Allais", "person", []),
    ("Patrick MacChombaich de Colquhoun", "person", []),
    ("Claude Fleury", "person", ["Fleury"]),
    ("Georg Weber", "person", []),
    ("Victor Duruy", "person", []),
    ("Ambroise Rendu", "person", ["Ambroise Rendu fils"]),
    ("Académie française", "organization", []),
    ("Deutsche Nationalbibliothek", "organization", []),
    ("Library of Congress", "organization", []),
    ("Greek Ministry of Education", "organization", []),
    ("Society for the Diffusion of Useful Knowledge", "organization", []),
    ("Brothers of the Christian Schools", "organization", ["B. C. S."]),
    ("Religious Tract Society", "organization", []),
    ("Université royale de France", "organization", []),
    ("W. and R. Chambers", "organization", ["W. & R. Chambers"]),
    ("W. & A. K. Johnston", "organization", []),
    ("Furne (société de gens de lettres)", "organization", []),
    ("Larousse", "organization", []),
]
ORG_IDS = {"Henri Basnage de Beauval": "basnage-de-beauval-henri", "René Aubert de Vertot": "vertot-rene-aubert-de",
           "Jean-Baptiste Brutel de la Rivière": "brutel-de-la-riviere-jean-baptiste",
           "Nicolas Viton de Saint-Allais": "viton-de-saint-allais-nicolas",
           "Patrick MacChombaich de Colquhoun": "colquhoun-patrick-macchombaich-de",
           "Furne (société de gens de lettres)": "furne", "W. and R. Chambers": "chambers-w-and-r",
           "W. & A. K. Johnston": "johnston-w-and-a-k", "Voltaire": "voltaire", "Larousse": "larousse"}
for d, k, v in CANON:
    agent(d, k, aid=ORG_IDS.get(d) or (slug(d) if k == "organization" else None), variants=v)

# Author strings that need hand parsing: string -> [(name, role, attribution)]
# role: author, editor, translator, reviser, continuator, compiler; attribution: stated | attributed
A, E, T, R = "author", "editor", "translator", "reviser"
OVR = {
    "(Furne; société de gens de lettres)": [("Furne (société de gens de lettres)", A, "stated")],
    "A. H. L. Heeren; tr. Charles Villers": [("A. H. L. Heeren", A, "stated"), ("Charles Villers", T, "stated")],
    "August Neander; tr. Joseph Torrey": [("August Neander", A, "stated"), ("Joseph Torrey", T, "stated")],
    "Bouchitté and Charma, professeurs; Saigey and Lesieur, anciens élèves de l'École normale": [
        ("Bouchitté", A, "stated"), ("Charma", A, "stated"), ("Jacques-Frédéric Saigey", A, "stated"), ("Lesieur", A, "stated")],
    "Bouillet (adaptation)": [("Marie-Nicolas Bouillet", A, "stated")],
    "Brothers of the Christian Schools (B. C. S.)": [("Brothers of the Christian Schools", A, "stated")],
    "C. G. D. Stein (atlas); tables by K. Th. Wagner per the 1847 and 1854 title pages": [
        ("C. G. D. Stein", A, "stated"), ("K. Th. Wagner", "compiler", "stated")],
    "C. G. D. Stein (atlas; maps by Streit and others); tables by K. Th. Wagner per the 1847 and 1854 title pages": [
        ("C. G. D. Stein", A, "stated"), ("Friedrich Wilhelm Streit", "compiler", "stated"), ("K. Th. Wagner", "compiler", "stated")],
    "C.-O. Desmichels and A. Trognon (BnF attribution); issued under the Commission d'instruction publique": [
        ("C.-O. Desmichels", A, "attributed"), ("A. Trognon", A, "attributed")],
    "C.-O. Desmichels, professeur d'histoire au collège royal de Henri IV": [("C.-O. Desmichels", A, "stated")],
    "Carion; Bullinger": [("Johann Carion", A, "stated"), ("Heinrich Bullinger", A, "stated")],
    "Christophe-Guillaume Koch; continued by M. S. F. Schöll; tr. Andrew Crichton": [
        ("Christophe-Guillaume Koch", A, "stated"), ("M. S. F. Schöll", "continuator", "stated"), ("Andrew Crichton", T, "stated")],
    "Claude Augé (Larousse)": [("Claude Augé", E, "stated")],
    "Claude Fleury (table by L.-É. Rondet)": [("Claude Fleury", A, "stated"), ("L.-É. Rondet", "compiler", "stated")],
    "David Hume; abridged (Murray's Student's Manuals)": [("David Hume", A, "stated")],
    "Diderot (article marked *)": [("Denis Diderot", A, "stated")],
    "E.-M.-P.-M.-A. Courtin (ed.)": [("E.-M.-P.-M.-A. Courtin", E, "stated")],
    "Edward Gibbon (German trans.)": [("Edward Gibbon", A, "stated")],
    "Edward Gibbon; trans. Guizot": [("Edward Gibbon", A, "stated"), ("François Guizot", T, "stated")],
    "Franz Fiedler, Oberlehrer am Gymnasium in Wesel": [("Franz Fiedler", A, "stated")],
    "Furetière, rev. Basnage": [("Antoine Furetière", A, "stated"), ("Henri Basnage de Beauval", R, "stated")],
    "Furetière, rev. Basnage and Brutel de la Rivière": [("Antoine Furetière", A, "stated"), ("Henri Basnage de Beauval", R, "stated"),
                                                        ("Jean-Baptiste Brutel de la Rivière", R, "stated")],
    "Furetière, rev. Henri Basnage de Beauval": [("Antoine Furetière", A, "stated"), ("Henri Basnage de Beauval", R, "stated")],
    "G. Mercer Adam; W. J. Robertson": [("G. Mercer Adam", A, "stated"), ("W. J. Robertson", A, "stated")],
    "Georg Weber, Hauptlehrer bei der höhern Bürgerschule in Heidelberg": [("Georg Weber", A, "stated")],
    "Georg Weber, Professor ... bei der höhern Bürgerschule in Heidelberg": [("Georg Weber", A, "stated")],
    "George Ripley and Charles A. Dana (eds.)": [("George Ripley", E, "stated"), ("Charles A. Dana", E, "stated")],
    "Gilman, Peck, Colby eds.": [("Daniel Coit Gilman", E, "stated"), ("Harry Thurston Peck", E, "stated"), ("Frank Moore Colby", E, "stated")],
    "J. B. Alzog; tr. F. J. Pabisch and T. S. Byrne": [("J. B. Alzog", A, "stated"), ("F. J. Pabisch", T, "stated"), ("T. S. Byrne", T, "stated")],
    "J. L. von Mosheim; tr. James Murdock; ed. James Seaton Reid": [
        ("Johann Lorenz von Mosheim", A, "stated"), ("James Murdock", T, "stated"), ("James Seaton Reid", E, "stated")],
    "J. R. Tanner, C. W. Previté-Orton, Z. N. Brooke (eds.)": [("J. R. Tanner", E, "stated"), ("C. W. Previté-Orton", E, "stated"), ("Z. N. Brooke", E, "stated")],
    "J.-A.-C. Buchon (ed. and tr.)": [("J.-A.-C. Buchon", E, "stated"), ("J.-A.-C. Buchon", T, "stated")],
    "J.-F. Michaud; trans. William Robson": [("Joseph-François Michaud", A, "stated"), ("William Robson", T, "stated")],
    "Michaud; trans. William Robson": [("Joseph-François Michaud", A, "stated"), ("William Robson", T, "stated")],
    "Michaud; Poujoulat": [("Joseph-François Michaud", A, "stated"), ("Jean-Joseph-François Poujoulat", A, "stated")],
    "J.-F. Michaud and J.-J.-F. Poujoulat": [("Joseph-François Michaud", A, "stated"), ("Jean-Joseph-François Poujoulat", A, "stated")],
    "James Henry Breasted; James Harvey Robinson": [("James Henry Breasted", A, "stated"), ("James Harvey Robinson", A, "stated")],
    "Joh. Nep. Uschold, Professor am königl. bayer. Gymnasium in Straubing": [("Johann Nepomuk Uschold", A, "stated")],
    "Joseph Haydn; Benjamin Vincent (ed.)": [("Joseph Haydn", A, "stated"), ("Benjamin Vincent", E, "stated")],
    "K. M. Setton (ed.)": [("Kenneth M. Setton", E, "stated")],
    "Louis Moréri (posthumous ed.)": [("Louis Moréri", A, "stated")],
    "O. J. Thatcher; E. H. McNeal": [("Oliver J. Thatcher", A, "stated"), ("E. H. McNeal", A, "stated")],
    "Oliver J. Thatcher; Ferdinand Schwill": [("Oliver J. Thatcher", A, "stated"), ("Ferdinand Schwill", A, "stated")],
    "Rossiter Johnson and Charles F. Horne, eds.": [("Rossiter Johnson", E, "stated"), ("Charles F. Horne", E, "stated")],
    "T. A. Archer; C. L. Kingsford": [("T. A. Archer", A, "stated"), ("C. L. Kingsford", A, "stated")],
    "Thomas Broughton (German trans. of An Historical Dictionary of All Religions, London 1742)": [("Thomas Broughton", A, "stated")],
    "Université royale de France (question table in force under the règlement of 13 March 1821), printed in L. Hubert, Manuel des lois et règlemens sur les études et l'exercice des diverses parties de la médecine": [
        ("Université royale de France", A, "stated"), ("L. Hubert", E, "stated")],
    "Victor Duruy, trans. E. H. and M. D. Whitney, rev. G. B. Adams": [
        ("Victor Duruy", A, "stated"), ("E. H. Whitney", T, "stated"), ("M. D. Whitney", T, "stated"), ("G. B. Adams", R, "stated")],
    "W. C. Taylor; American edition by C. S. Henry": [("W. C. Taylor", A, "stated"), ("C. S. Henry", E, "stated")],
    "Walter Besant; E. H. Palmer": [("Walter Besant", A, "stated"), ("E. H. Palmer", A, "stated")],
    "Ch. Dezobry and Th. Bachelet": [("Ch. Dezobry", A, "stated"), ("Th. Bachelet", A, "stated")],
    "Dezobry and Magdeleine": [("Ch. Dezobry", A, "stated"), ("Magdeleine", A, "stated")],
    "Émile Ruelle and Alphonse Huillard-Bréholles": [("Émile Ruelle", A, "stated"), ("Alphonse Huillard-Bréholles", A, "stated")],
    "Félix Ansart and Ambroise Rendu fils": [("Félix Ansart", A, "stated"), ("Ambroise Rendu fils", A, "stated")],
    "[C. K.]": [("C. K.", A, "attributed")],
    "[Christophe-Guillaume Koch]": [("Christophe-Guillaume Koch", A, "attributed")],
    "[Clinton]": [("Clinton", A, "attributed")],
    "[Edme Ponelle]": [("Edme Ponelle", A, "attributed")],
    "[Ernest Barker, revised; signature not located]": [("Ernest Barker", A, "attributed")],
    "[G. W. Cox per paper; signature not located]": [("George W. Cox", A, "attributed")],
    "[Hubert M. Skinner per FTS metadata]": [("Hubert M. Skinner", A, "attributed")],
    "[J. D. Steele]": [("J. D. Steele", A, "attributed")],
    "[Masonic manuals; J. Yarker 1872]": [("John Yarker", A, "attributed")],
    "[Religious Tract Society]": [("Religious Tract Society", A, "attributed")],
    "[ed. G. Elgie Christ; first ed. P. Austin Nuttall]": [("G. Elgie Christ", E, "attributed"), ("P. Austin Nuttall", E, "attributed")],
    "anon.; 'bearbeitet nach den Werken von Annegarn, Döllinger, Hortig, Wiedemann u. A.'": [],
    "ed. Matthäus von Collin": [("Matthäus von Collin", E, "stated")],
    "publ. sous la direction d'un membre de l'Académie; préface de Louis Barré": [("Louis Barré", E, "stated")],
    "signed A. Mounier (main essay); E.-H. Vorzer [OCR] (Bulle de la croisade)": [("A. Mounier", A, "stated"), ("E.-H. Vorzer", A, "stated")],
    "various": [],
    "W. and R. Chambers": [("W. and R. Chambers", A, "stated")],
}
# Same person, different spellings or forms (variant -> canonical display)
SAME = {"Philip Van Ness Myers": "Philip Van Ness Myers", "C. W. Previté-Orton": "Charles W. Previté-Orton",
        "Jacques-Frédéric Saigey": "Jacques-Frédéric Saigey", "George Henry Townsend": "George Henry Townsend",
        "C. R. Conder": "Claude Reignier Conder", "T. F. Tout": "Thomas Frederick Tout"}


def resolve(name):
    """name -> agent_id, creating the agent if new."""
    n = norm(name)
    if n in NAMES:
        return NAMES[n]
    name = SAME.get(name, name)
    return agent(name)


def parse(s):
    s = s.strip()
    if s in OVR:
        return OVR[s]
    m = re.fullmatch(r"(.+?) \((eds?)\.\)", s)
    if m:
        return [(m.group(1), E, "stated")]
    parts = [p.strip() for p in re.split(r";| and ", s) if p.strip()]
    return [(p, A, "stated") for p in parts]


wa, unparsed_auth = [], []
for w in works:
    s = w["author"].strip()
    if not s:
        continue
    for seq, (name, role, attr) in enumerate(parse(s), 1):
        wa.append(dict(work_id=w["work_id"], agent_id=resolve(name), role=role, attribution=attr, seq=seq))
    if s in ("various",) or s.startswith("anon."):
        unparsed_auth.append(w["work_id"])

# ---------------------------------------------------------------- citations
REL = {
    "cites": ["cites", "cites in footnote", "cites in footnotes", "cites in entry", "cites as principal authority",
              "cites as lesser authority", "principal authority"],
    "names": ["names", "names in preface", "names as a principal history (preface)", "names as counselor (preface)",
              "praises in preface", "criticizes coverage in preface", "assesses in note on authorities"],
    "quotes": ["quotes", "quotes on the fourth crusade", "cites in footnote; quotes", "lists in bibliography; quotes"],
    "bibliography": ["bibliography", "lists in bibliography", "crusade bibliography", "lists"],
    "reading_list": ["lists in reading list", "lists in additional reading"],
    "follows": ["freely used (preface)", "chiefly based on (preface)", "follows for the Fifth Crusade (1202-04) (preface)",
                "adopts its division of the crusades", "outline of the Fourth follows"],
    "copies": ["copies entries", "copies wording", "copies wording on the Fourth", "shares error and wording",
               "echoes sentence, renumbered", "echoes footnote on why crusades were numbered", "matches count and wording"],
    "abridges": ["abridges", "abridges for Nicaea"],
    "reprints": ["reprints", "reprints extracts"],
    "revises": ["revises", "revision of", "re-splits own text to Bouillet's list"],
    "same_author": ["same author"],
    "same_series": ["same publisher or series", "same publisher (Hachette); same list"],
    "parallel": ["same seven with F for D"],
}
RELMAP = {v: k for k, vs in REL.items() for v in vs}
_, cit = read(ARCH / "citations.csv")
newc, unres = [], []
for c in cit:
    cited = c["cited"].strip()
    m = re.search(r"\(([a-z0-9][a-z0-9.\-]+);", cited)  # "Desmichels, Précis ... (sb-1827-...; edition not stated)"
    cw = wid(cited) or (wid(m.group(1)) if m else None)
    ca = "" if cw else resolve(cited)
    if c["relation"] not in RELMAP:
        unres.append(c["relation"])
    newc.append(dict(citing_work_id=wid(c["citing_work_id"]) or c["citing_work_id"], cited_work_id=cw or "",
                     cited_agent_id=ca, relation=RELMAP.get(c["relation"], ""), relation_note=c["relation"],
                     evidence=c["evidence"] + (f" [v1 cited: {cited}]" if m else ""), confidence=c["confidence"]))
assert not unres, unres

# ---------------------------------------------------------------- stemma
ST = {  # v1 free text -> list of (parent_work_id, parent_agent_name, parent_text)
    "root (earliest witness read)": [("", "", "none: earliest witness read")],
    "unknown": [("", "", "unknown")],
    "Trévoux list (edition before 1728, not read)": [("", "", "Trévoux list (edition before 1728, not read)")],
    "Voltaire and Fleury (stated in the article)": [("", "Voltaire", "stated in the article"), ("", "Claude Fleury", "stated in the article")],
    "sa-1728-chambers (frame); Hume-style narrative": [("sa-1728-chambers", "", "frame"), ("", "", "Hume-style narrative")],
    "Chambers (opening) + Gibbon-style narrative": [("sa-1728-chambers", "", "opening"), ("", "", "Gibbon-style narrative")],
    "sa-1754-encyclopedie (text) + a dated list": [("sa-1754-encyclopedie", "", "text"), ("", "", "a dated list")],
    "Moréri family": [("", "Louis Moréri", "Moréri family")],
    "Brockhaus Conversations-Lexikon (Americana is built on it)": [("", "", "Brockhaus Conversations-Lexikon (Americana is built on it)")],
    "sb-1839-koch-schoell-crichton (1823 French text)": [("sb-1839-koch-schoell-crichton", "", "1823 French text")],
    "German model (unidentified)": [("", "", "German model (unidentified)")],
    "sa-1838-furne / sa-1824-courtin": [("sa-1838-furne", "", ""), ("sa-1824-courtin", "", "")],
    "independent of Bouillet's text": [("", "", "independent of Bouillet's text")],
    "Voltaire (cited)": [("", "Voltaire", "cited")],
    "not Bouillet's wording": [("", "", "not Bouillet's wording")],
    "Michaud, Histoire des croisades": [("", "Joseph-François Michaud", "Histoire des croisades")],
    "1820-charles-mills; 1877-eb9-crusades": [("1820-charles-mills", "", ""), ("1877-eb9-crusades", "", "")],
}
stemma, unst = [], []
for w in works:
    v1 = V1.get(w["work_id"], {})
    sp, ev = v1.get("stemma_parent", "").strip(), v1.get("parent_evidence", "").strip()
    if not sp:
        continue
    parents = ST.get(sp) or ([(sp, "", "")] if wid(sp) else None)
    if parents is None:
        unst.append((w["work_id"], sp))
        continue
    b = re.match(r"(documented|inferred)\b[:\s(]*", ev)
    basis = b.group(1) if b else ("documented" if ev else "")
    for pw, pa, pt in parents:
        stemma.append(dict(child_work_id=w["work_id"], parent_work_id=wid(pw) if pw else "",
                           parent_agent_id=resolve(pa) if pa else "", parent_text=pt, basis=basis, evidence=ev))
assert not unst, unst

# ---------------------------------------------------------------- write
QID = {}
if (ARCH / "wikidata_matches.csv").exists():  # reviewed matches (2 Dec 2026), see scripts/README.md
    QID = {m["agent_id"]: m["qid"] for m in read(ARCH / "wikidata_matches.csv")[1]}
agents = [dict(agent_id=a, name=d, kind=k, wikidata=QID.get(a, ""), notes="") for a, (d, k) in sorted(AG.items())]
used = {r["agent_id"] for r in wa} | {c["cited_agent_id"] for c in newc} | {s["parent_agent_id"] for s in stemma}
agents = [a for a in agents if a["agent_id"] in used]
assert set(QID) <= {a["agent_id"] for a in agents}, set(QID) - {a["agent_id"] for a in agents}
write(DATA / "agents.csv", ["agent_id", "name", "kind", "wikidata", "notes"], agents)
write(DATA / "work_agents.csv", ["work_id", "agent_id", "role", "attribution", "seq"], wa)
write(DATA / "citations.csv", ["citing_work_id", "cited_work_id", "cited_agent_id", "relation", "relation_note",
                               "evidence", "confidence"], newc)
write(DATA / "stemma.csv", ["child_work_id", "parent_work_id", "parent_agent_id", "parent_text", "basis", "evidence"], stemma)
nw = [c for c in wcols if c not in ("stemma_parent", "parent_evidence")]
for w in works:
    w.pop("stemma_parent", None); w.pop("parent_evidence", None)
write(DATA / "works.csv", nw, works)
print(len(agents), "agents;", len(wa), "authorship rows;", len(newc), "citations",
      f"({sum(1 for c in newc if c['cited_work_id'])} to works, {sum(1 for c in newc if c['cited_agent_id'])} to agents);",
      len(stemma), "stemma rows;", "author strings with no agent:", unparsed_auth)
