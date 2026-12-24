"""Strand L (Spanish-language works): tables for the findings note. Run from the repository root."""
import csv
from collections import Counter, defaultdict

D = "data/strand_l/"
PERIODS = [(1500, 1699), (1700, 1744), (1745, 1799), (1800, 1845), (1846, 1874), (1875, 1899),
           (1900, 1935), (1936, 1975), (1976, 1999), (2000, 2026)]


def read(name):
    with open(D + name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def period(year):
    for a, b in PERIODS:
        if a <= int(year or 0) <= b:
            return f"{a}-{b}"
    return "undated"


def wilson(k, n, z=1.96):
    if not n:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * ((p * (1 - p) + z * z / (4 * n)) / n) ** 0.5
    return max(0, (c - h) / d), (c + h) / d


works = read("works_es.csv")
claims = read("claims_es.csv")
iberia = read("iberia.csv")
frame = read("frame.csv")
W = {w["work_id"]: w for w in works}
main = [w for w in works if not w["duplicate_of"]]
order = [f"{a}-{b}" for a, b in PERIODS]

print("1. Frame: machine-read whole texts, and how many number a crusade past the Third")
n, k = Counter(), Counter()
for f in frame:
    if f["readable"] == "yes":
        n[period(f["year"])] += 1
        k[period(f["year"])] += f["ordinal_4plus"] == "yes"
for p in order:
    if n[p]:
        lo, hi = wilson(k[p], n[p])
        print(f"  {p}  {k[p]:4d} / {n[p]:4d}  {100*k[p]/n[p]:5.1f}%  ({100*lo:.1f}-{100*hi:.1f})")

ords = defaultdict(dict)
for c in claims:
    if c["claim_type"] == "ordinal" and c["referent"]:
        ords[c["work_id"]].setdefault(int(c["ordinal"]), c["referent"])


def table(rows, title):
    """Counts series, not copies: a series counts once per period, by its fullest text."""
    best = {}
    for w in rows:
        key = (w["series"], period(w["year"]))
        if key not in best or len(ords.get(w["work_id"], {})) > len(ords.get(best[key]["work_id"], {})):
            best[key] = w
    rows = list(best.values())
    print("\n" + title)
    t = defaultdict(Counter)
    for w in rows:
        o = ords.get(w["work_id"], {})
        p = period(w["year"])
        t[p]["works"] += bool(o)
        if 4 in o: t[p]["4=" + o[4]] += 1
        if 5 in o: t[p]["5=" + o[5]] += 1
        if 6 in o: t[p]["6=" + o[6]] += 1
        if 7 in o: t[p]["7=" + o[7]] += 1
    cols = ["works", "4=H6", "4=C", "5=C", "5=D", "5=F", "5=L1", "6=D", "6=F", "6=B", "6=L1", "7=L1", "7=L2"]
    print("  " + " " * 10 + "".join(f"{c:>7}" for c in cols))
    for p in order + ["undated"]:
        if t[p]["works"]:
            print(f"  {p:10}" + "".join(f"{t[p][c]:7d}" for c in cols))


table(main, "2a. What the numbers stand for, all works (duplicates dropped)")
table([w for w in main if w["evidence"] != "snippet"], "2b. Same, works searched in full text or in volume only")
table([w for w in main if w["translated_from"]], "2c. Translations only")
table([w for w in main if not w["translated_from"]], "2d. Not marked as translations")

print("\n3. Translations among works with a numbered crusade past the Third")
t = defaultdict(Counter)
for w in main:
    if ords.get(w["work_id"]):
        t[period(w["year"])][w["translated_from"] or "native/unknown"] += 1
for p in order:
    if t[p]:
        print(f"  {p}  {sum(t[p].values()):4d}  {dict(t[p])}")

print("\n4. Stated totals")
t = defaultdict(Counter)
for w in main:
    if w["stated_total"]:
        t[period(w["year"])][w["stated_total"]] += 1
for p in order:
    if t[p]:
        print(f"  {p}  {dict(sorted(t[p].items()))}")

print("\n5. Iberian campaigns and the count (hand-coded rows, works, duplicates dropped)")
t = defaultdict(lambda: defaultdict(set))
for r in iberia:
    w = W[r["work_id"]]
    if r["coder"] == "machine_located" or w["duplicate_of"] or r["notes"].startswith("same wording"):
        continue
    t[r["code"]][period(w["text_first_printed"] or w["year"])].add(r["work_id"])
print("  " + " " * 24 + "".join(f"{p:>11}" for p in order))
for c in sorted(t):
    print(f"  {c:24}" + "".join(f"{len(t[c][p]):11d}" for p in order))

print("\n6. Books that number eastern crusades and also carry an Iberian code")
both = [w for w in main if ords.get(w["work_id"]) and w["iberian_codes"]]
print(f"  {len(both)}", Counter(c for w in both for c in w["iberian_codes"].split(";")))

print("\n7. Navarrese kings tied to a number, by period")
print("  ", dict(Counter(period(w["year"]) for w in main if w["navarre_bridge"])))
nav = Counter((n, r) for w in main if w["navarre_bridge"] for n, r in ords[w["work_id"]].items() if r in ("B", "F", "L1", "L2"))
print("  ", nav.most_common(12))
print("\nTotals:", len(works), "works;", len(main), "after duplicates;", sum(bool(ords.get(w["work_id"])) for w in main),
      "with a number past the Third;", len(claims), "claims;", len(iberia), "Iberian rows;",
      Counter(w["evidence"] for w in main))

print("\n8. Scheme by period (works with at least two placed ordinals, duplicates dropped)")
t = defaultdict(Counter)
for w in main:
    if w["scheme"] not in ("", "too_few", "total_only"):
        t[period(w["year"])]["fits modern eight" if "modern_eight" in w["scheme"].split("/") else w["scheme"]] += 1
for p in order:
    if t[p]:
        print(f"  {p}  {dict(t[p].most_common())}")

print("\n9. Frame again, only books that mention cruzada(s) five times or more")
n, k = Counter(), Counter()
for f in frame:
    if f["readable"] == "yes" and int(f["cruzada_mentions"] or 0) >= 5:
        n[period(f["year"])] += 1
        k[period(f["year"])] += f["ordinal_4plus"] == "yes"
for p in order:
    if n[p]:
        lo, hi = wilson(k[p], n[p])
        print(f"  {p}  {k[p]:4d} / {n[p]:4d}  {100*k[p]/n[p]:5.1f}%  ({max(0, 100*lo):.1f}-{100*hi:.1f})")
