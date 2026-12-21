"""Le Prévost d'Iray, the fourth named entrant in the Institut's 1808 crusade prize (21 December 2026).
His prize memoir (no. 9, honourable mention) was not printed, as far as the bibliographies show. His government-adopted
lycée chart, the Tableau comparatif de l'histoire moderne (1804), numbers C 4 and D 6. Run after
add_chain_evidence_2026_12_19.py. Claims use the chain thread's reserved range c09001-c09199. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-21", "Claude"
FIRST_CLAIM = 9015

LP = "sc-1804-leprevost-diray-tableau-histoire-moderne"
AG = "leprevost-diray-chretien-simeon"
URL = "https://gallica.bnf.fr/ark:/12148/bpt6k6529733j"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


W = dict(
    work_id=LP,
    label="Le Prévost d'Iray, Tableau comparatif de l'histoire moderne (Paris 1804), adopted by the government for the lycées",
    author="Chrétien-Siméon Le Prévost d'Iray",
    work="Tableau comparatif de l'histoire moderne, ouvrage adopté comme classique ou élémentaire par le gouvernement, pour les lycées, les écoles secondaires, &c. Faisant suite au Tableau comparatif de l'histoire ancienne du même auteur",
    edition="1st ed.", year_label="1804", year_sort="1804", place_publisher="Paris (Gallica record)",
    pages="p. 2 (Époques générales); p. 34 (Hongrie et Bohême)",
    language="French", tradition="France", genre="School", census_frame="strand_c_gallica", enumerates="partial",
    numbering_shorthand="C 4 ('la quatrième croisade', 1204); D 6 (André II and Jean de Brienne 1217, 'la sixième croisade'); first crusade 1095 named; no other ordinals, no total",
    highest_ordinal="6", organized_by="synchronic chart: twenty country columns by époque",
    scheme_family="other", signature_match="no",
    quote="et la quatrième croisade, dont la prise de Constantinople est la suite, en 1204",
    how_verified="Gallica IIIF page images f10 (p. 2) and f43 (p. 34), and the ContentSearch hits for croisade, quatrième, cinquième, septième, précédentes; Claude desktop browser, 21 Dec 2026",
    url=URL, verification_level="full_text", title_page_checked="yes_ocr",
    title_page_note="Title and author line from the Gallica OCR hit list ('LE PREVOST-D'IRAY, Censeur des Etudes du Lycée Impérial, ci-devant Professeur d'Histoire aux Ecoles centrales de Paris'); date from the Gallica record",
    research_pass="strand_c",
    notes="Found while tracing the fourth named entrant in the Institut's 1808 crusade prize (Moniteur 1808 p. 726: no. 9, honourable mention, 'M. le Prévost d'Iray, censeur des études du Lycée impérial'). He won the Institut's prizes of 1805 (George Syncellus) and 1807 (Roman Egypt, printed 1816), and shared the 1810 prize on the historians of Alexius Comnenus with Wilken. His crusade memoir is not in Brunet's Manuel, the BnF catalogue entries seen in archive.org snippets, or Dantès 1875, so it was probably never printed; the manuscript may be in the Institut's archives. This chart is his school book. Its numbers do not form one series: C is 4th (p. 2, 1204), but Andrew II's 1217 expedition with John of Brienne is 'la sixième croisade, plus funeste encore que les précédentes' (p. 34). The D 6 matches Moréri's slots (H6 4, C 5, D 6); the C 4 does not. It is a government-adopted lycée text of 1804 with C 4, five years before Choiseul. Gallica ark bpt6k6529733j.",
)

CL = [
    (LP, "C", "ordinal", "4", "Nous plaçons à l'an 1200 l'invention de la boussole, et la quatrième croisade, dont la prise de Constantinople est la suite, en 1204", "p. 2, Époques générales, 4e époque du 1er ordre (page image f10)", {}),
    (LP, "D", "ordinal", "6", "André II, en 1217, est, avec Jean de Brienne, à la tête de la sixième croisade, plus funeste encore que les précédentes", "p. 34, Suite de la Hongrie et Bohême (page image f43)", {}),
]

AGENT = dict(agent_id=AG, name="Chrétien-Siméon Le Prévost d'Iray", kind="person", wikidata="",
             notes="1768-1849. Censeur des études at the Lycée impérial, later inspector general of the Université; Institut prize winner 1805, 1807, 1810; no. 9 (honourable mention) in the 1808 crusade prize.")

LOG = [
    ("Gallica (homepage search, then ContentSearch in bpt6k6529733j)", "Tableau comparatif de l'histoire moderne Prévost d'Iray; in-book: croisade, quatrième, cinquième, septième, précédentes", "1804", "17 'croisade' hits", "all",
     f"{LP}: C 4 (p. 2) and D 6 (p. 34); no other crusade ordinals"),
    ("Google Books data feed; archive.org full text (fts)", "\"Prévost d'Iray\" croisades; \"d'Iray\" \"influence des croisades\"; inauthor:\"Prévost d'Iray\"", "all", "about 90", "all titles, snippets",
     "No printed crusade memoir by Le Prévost d'Iray. Histoire de la Classe (Mémoires de l'Académie, 1833, archive.org histoireetmmoir07letgoog) lists his prizes of 1805, 1807 and the shared 1810 Comnenus prize; Moniteur 1808 p. 726 gives his 1808 crusade entry no. 9 an honourable mention"),
]

# ---- apply ----
acols, agents = read(DATA / "agents.csv")
if AG not in {a["agent_id"] for a in agents}:
    agents.append({c: AGENT.get(c, "") for c in acols})
write(DATA / "agents.csv", acols, agents)

wacols, was = read(DATA / "work_agents.csv")
if (LP, AG) not in {(r["work_id"], r["agent_id"]) for r in was}:
    was.append({c: "" for c in wacols} | dict(work_id=LP, agent_id=AG, role="author", attribution="stated", seq="1"))
write(DATA / "work_agents.csv", wacols, was)

wcols, works = read(DATA / "works.csv")
if LP not in {w["work_id"] for w in works}:
    row = {c: "" for c in wcols}
    row.update({k: v for k, v in W.items() if k in wcols})
    row["checked_on"] = TODAY
    works.append(row)
write(DATA / "works.csv", wcols, works)

ccols, claims = read(DATA / "claims.csv")
existing = {(c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"]) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = FIRST_CLAIM
for wid, ref, ctype, ordinal, phrase, loc, extra in CL:
    if (wid, ref, ctype, ordinal) in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase,
             locator=loc, evidence_scope="claim", verification_level=W["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    nxt += 1
assert nxt <= 9200, "claim range c09001-c09199 exhausted"
write(DATA / "claims.csv", ccols, claims)

lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q) not in have:
            w.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
