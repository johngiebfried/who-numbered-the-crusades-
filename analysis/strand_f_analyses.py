"""Strand F analyses (protocol section 9), rerunnable. Reads data/ only; writes data/strand_f/analysis/*.csv and prints the tables.

Scope: works dated <= 1700 (edition read), ordinal claims in any count. 'Series' = a work with ordinals on 3 or more
distinct expeditions-or-referents in its main count. Translations are listed but flagged and left out of the first-attestation table.
MIT License.
"""
import csv, collections, itertools
from pathlib import Path
D = Path(__file__).resolve().parents[1] / "data"
OUT = D / "strand_f" / "analysis"
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))
W = {r["work_id"]: r for r in rd(D / "works.csv")}
import sys; sys.path.insert(0, str(D.parent / "scripts"))
from referents_lib import expanded_claims  # bundles -> one row per comprised expedition (12 Dec 2026)
C = expanded_claims(D)
A = {r["work_id"]: r for r in rd(D / "strand_f/work_attrs.csv")}
U = {r["claim_id"]: r for r in rd(D / "strand_f/claim_attrs.csv")}
F = rd(D / "strand_f/frame.csv")
CH = rd(D / "strand_f/chains.csv")
TRANSL = {"sf-1539-lemaire-abbreuyacyon", "sf-1602-crespin-estate-church", "sf-1612-mayerne-generall-historie", "sf-1623-favyn-theater-english", "se-1685-maimbourg-nalson", "se-1694-moreri-english", "se-1695-pufendorf-english", "se-1687-jurieu-accomplishment"}
REPEAT = {"sf-1533-lemaire-promptuaire": "sf-1512-lemaire-traictie", "sf-1581-crespin-estat-eglise": "sf-1561-crespin-estat-eglise", "sf-1633-pasquier-recherches": "sf-1596-pasquier-recherches",
          "sf-1599-genebrard-chronographia": "sf-1580-genebrard-chronographia", "se-1638-miraeus-origines": "se-1622-miraeus-fasti", "se-1698-huebner-kurtze-fragen": "se-1697-huebner-kurtze-fragen",
          "sr-1686-maimbourg-croisades-2": "se-1676-maimbourg-croisades", "1675-louis-maimbourg": "se-1676-maimbourg-croisades"}
yr = lambda w: int(W[w]["year_sort"][:4]) if W[w]["year_sort"][:4].isdigit() else 9999
ordc = collections.defaultdict(list)
for c in C:
    w = c["work_id"]
    if c["claim_type"] == "ordinal" and c["ordinal"].isdigit() and yr(w) <= 1700 and c["count"] in ("main", "alt"):
        ordc[w].append(c)
def slots(w):
    s = {}
    for c in ordc[w]:
        k = c["expedition_id"] or ("R:" + c["referent_text"][:25] if c["referent_text"] else "*")
        s.setdefault(k, []).append(int(c["ordinal"]))
    return s
SER = {w: slots(w) for w in ordc if len({c["ordinal"] for c in ordc[w]}) >= 3}

def w_csv(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f, lineterminator="\n"); wr.writerow(header); wr.writerows(rows)

# 1. earliest attestation ---------------------------------------------------
rows = []
for w in sorted(SER, key=yr):
    a = A.get(w, {}); x = W[w]
    rows.append([yr(w), w, x["language"], x["census_frame"], x["genre"], a.get("register", ""), a.get("confession", ""), len({c["ordinal"] for c in ordc[w]}),
                 "translation" if w in TRANSL else ("later printing of " + REPEAT[w] if w in REPEAT else "")])
w_csv("a1_series_by_year.csv", ["year_read", "work_id", "language", "frame", "genre", "register", "confession", "n_ordinals", "flag"], rows)
print("A1 series (>=3 ordinals), <=1700, edition read:")
for r in rows: print("  ", *r)
first = [r for r in rows if not r[-1]]
print("  first independent printed series by language:", {l: min(r[0] for r in first if r[2] == l) for l in {r[2] for r in first}})
pre = [r for r in first if r[0] < 1622]
print("  independent series read before 1622:", len(pre), "of", len(first), "; works:", [r[1] for r in pre])

# 2. slot agreement along chains and across series --------------------------
EXP = ["E1", "E2", "E3", "H6", "C", "D", "F", "L1", "L2"]
def vec(w): return {e: SER[w][e][0] for e in EXP if e in SER[w]}
fam = [w for w in SER if w not in TRANSL and w not in REPEAT]
print("\nA2 slot agreement (shared coded slots, expeditions only), independent series <= 1700:")
ag = []
for a, b in itertools.combinations(sorted(fam, key=yr), 2):
    va, vb = vec(a), vec(b); sh = set(va) & set(vb)
    if len(sh) >= 2: ag.append([a, b, len(sh), sum(va[e] == vb[e] for e in sh)])
w_csv("a2_pairwise_slot_agreement.csv", ["a", "b", "shared", "agree"], ag)
print("  %d pairs; full table in data/strand_f/analysis/a2_pairwise_slot_agreement.csv" % len(ag))
for a, b, n, k in ag:
    if {a, b} <= {"sf-1561-crespin-estat-eglise", "se-1622-miraeus-fasti", "se-1636-besold-hierosolymitani", "1639-thomas-fuller", "se-1697-schoonebeek-krygsorders"}: print("  1101-family pair: %-36s %-36s %d shared, %d agree" % (a[:36], b[:36], n, k))
print("\n  chain edges and agreement:")
for e in CH:
    f, t = e["from_work"], e["to_work"]
    if f in SER and t in SER:
        va, vb = vec(f), vec(t); sh = set(va) & set(vb)
        print("  ", f, "->", t, e["to_numbers"], len(sh), "shared,", sum(va[k] == vb[k] for k in sh), "agree")
    else:
        print("  ", f, "->", t or e["to_label"][:40], "| to_numbers =", e["to_numbers"])
print("\n  slot table (ordinal held by each expedition), independent series:")
print("  %-40s" % "work", *["%4s" % e for e in EXP])
for w in sorted(fam, key=yr):
    v = vec(w); print("  %-40s" % w[:40], *["%4s" % v.get(e, ".") for e in EXP])

# 3. rates by frame (tier 1, read or partial) -------------------------------
print("\nA3 numbering rates by frame, tier 1 read/partial (a work 'numbers' if it has an ordinal >= 2):")
numbers = {w for w in ordc if any(int(c["ordinal"]) >= 2 for c in ordc[w])}
rt = collections.defaultdict(lambda: [0, 0, 0, []])
for r in F:
    if r["tier"] != "1" or r["frame"] in ("start_node", "f_medieval") or r["status"] not in ("read", "partial"): continue
    ids = [i for i in r["existing_work_ids"].split(";") if i]
    hit = any(i in numbers for i in ids)
    s = rt[r["frame"]]; s[0] += 1; s[1] += hit; s[2] += len(ids) > 0
    if hit: s[3].append(r["author"][:20])
rows = []
for k, s in sorted(rt.items()):
    print("  %-12s read/partial %2d  numbering %2d  %s" % (k, s[0], s[1], s[3])); rows.append([k, s[0], s[1], ";".join(s[3])])
w_csv("a3_rates_by_frame.csv", ["frame", "tier1_read_or_partial", "numbering", "who"], rows)
unread = collections.Counter((r["frame"], r["status"]) for r in F if r["tier"] == "1" and r["status"] in ("to_read", "not_reached") and r["frame"] != "f_medieval")
print("  tier 1 still unread:", dict(unread))

# 4. unit nouns ---------------------------------------------------------------
print("\nA4 unit noun of the ordinal, by language and year (all works <= 1700 with an ordinal claim, repeats and translations kept, flagged):")
rows = []
for w in sorted(ordc, key=yr):
    terms = collections.Counter(U.get(c["claim_id"], {}).get("unit_term", "") for c in ordc[w] if U.get(c["claim_id"], {}).get("unit_term"))
    if terms: rows.append([yr(w), W[w]["language"], w, "; ".join("%s x%d" % kv for kv in terms.most_common()), "translation" if w in TRANSL else ""])
w_csv("a4_unit_nouns.csv", ["year", "language", "work_id", "unit_terms", "flag"], rows)
for r in rows: print("  ", *r)
COLL = ("bellum", "gesta", "guerre", "holy war")
tot = sum(1 for w in ordc for c in ordc[w] if U.get(c["claim_id"], {}).get("unit_term"))
coll = sum(1 for w in ordc for c in ordc[w] if any(k in U.get(c["claim_id"], {}).get("unit_term", "").lower() for k in COLL))
print("  ordinal claims with a unit term:", tot, "; attached to a collective (bellum/gesta/guerre):", coll)
cr = [(r[0], r[1], r[2], r[3]) for r in rows if any(k in r[3].lower() for k in ("crociat", "cruciat", "croisad"))]
print("  first use of cruciata/croisade/crociata as the counted noun, by language:", sorted(cr)[:6])

# 5. confession ---------------------------------------------------------------
print("\nA5 confession of the earliest independent series (coded from imprint/author before reading):")
for w in sorted(fam, key=yr)[:10]:
    print("  ", yr(w), w, A.get(w, {}).get("confession", "(not coded)"))
