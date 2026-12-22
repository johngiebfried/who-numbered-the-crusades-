"""Independent re-implementation (no shared code with analysis/lib.py) of the
key figures in the report."""
import itertools, math, os
from collections import Counter, defaultdict
import pandas as pd
D = os.path.join(os.environ.get("CRUSADE_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data") + "/"
w = pd.read_csv(D + "works.csv", dtype=str); c = pd.read_csv(D + "claims.csv", dtype=str)
# referents layer (12 Dec 2026): expand claims on author-defined bundles to one row per comprised expedition
_std = set(pd.read_csv(D + "referents.csv", dtype=str).query("kind == 'standard'").referent_id)
_comp = pd.read_csv(D + "referent_links.csv", dtype=str).query("relation == 'comprises'").groupby("referent_id").other_id.apply(list).to_dict()
_rows = []
for _, r in c.iterrows():
    for e in _comp.get(r.referent_id, [r.referent_id]):
        x = r.copy(); x["expedition_id"] = e if e in _std else None
        if r.referent_id in _comp: x["shared_with"] = ";".join(o for o in _comp[r.referent_id] if o != e)
        _rows.append(x)
c = pd.DataFrame(_rows)
w["yr"] = pd.to_numeric(w.year_sort, errors="coerce"); meta = w.set_index("work_id")
c = c[c["count"] == "main"]
P = ["H6", "C", "D", "F", "B", "L1", "L2", "E"]
ords = defaultdict(lambda: defaultdict(set)); neg = defaultdict(set); inc = defaultdict(dict); lastlab = defaultdict(set)
for _, r in c.iterrows():
    e = r.expedition_id if isinstance(r.expedition_id, str) else None
    if r.claim_type == "ordinal" and e: ords[r.work_id][e].add(int(r.ordinal))
    if r.claim_type in ("unnumbered", "absent") and e: neg[r.work_id].add(e)
    if r.claim_type == "included" and e: inc[r.work_id][e] = r.shared_with
    if r.label == "last" and e: lastlab[r.work_id].add(e)
works = set(c.work_id)
def units(wid):
    by = defaultdict(set)
    for e in P:
        for n in ords[wid].get(e, ()): by[n].add(e)
    return sorted((n, frozenset(v)) for n, v in by.items())
def npost(wid): return sum(1 for e in P if ords[wid].get(e))
rich = [x for x in works if npost(x) >= 3]
print("works with main claims", len(works), "rich", len(rich))
# complete schemes
def complete(x):
    u = units(x)
    if not u: return False
    ns = [n for n, _ in u]
    return ns[0] == 4 and ns == list(range(4, ns[-1] + 1)) and bool(ords[x].get("L1")) and (bool(ords[x].get("L2")) or "L2" in neg[x] or "L2" in inc[x] or bool(lastlab[x]))
comp = [x for x in works if complete(x)]
cfg = Counter(tuple((n, tuple(sorted(s))) for n, s in units(x)) for x in comp)
tot = Counter(); wt = Counter()
for k, v in cfg.items(): tot[k[-1][0]] += 1; wt[k[-1][0]] += v
print("complete", len(comp), "configs", len(cfg), "eights", tot[8], "works ending at 8", wt[8])
# effective meanings by language
def H(cn):
    t = sum(cn.values()); return -sum(v / t * math.log2(v / t) for v in cn.values())
for L in ["English", "French", "German"]:
    out = []
    for n in range(4, 9):
        cn = Counter("+".join(sorted(s)) for x in rich if meta.loc[x, "language"] == L for m, s in units(x) if m == n)
        out.append(f"{n}:{2**H(cn):.2f}" if cn else f"{n}:-")
    print(L, out)
# merges
for a, b in zip(P, P[1:]):
    both = [x for x in rich if ords[x].get(a) and ords[x].get(b)]
    mg = [x for x in both if ords[x][a] & ords[x][b]]
    print(f"merge {a}-{b}: {len(mg)}/{len(both)}")
# median ranks (merge-free candidates)
cands = set()
for ops in itertools.product((0, 1), repeat=8):  # 0 skip, 1 new (merge-free)
    if not any(ops): continue
    n = 3; v = []
    for o in ops:
        if o: n += 1; v.append(n)
        else: v.append(None)
    cands.add(tuple(v))
cands = sorted(cands, key=lambda v: tuple(-1 if t is None else t for t in v))
print("merge-free candidates", len(cands))
MOD = (None, 4, 5, 6, None, 7, 8, None)
def stmts(x):
    s = []
    for e in P:
        if ords[x].get(e): s.append((e, "o", frozenset(ords[x][e])))
        elif e in inc[x]: s.append((e, "i", inc[x][e]))
        elif e in neg[x]: s.append((e, "n", None))
    return s
def dis(cd, st):
    vv = dict(zip(P, cd)); bad = 0
    for e, k, val in st:
        v = vv[e]
        if k == "o": bad += v not in val
        elif k == "n": bad += v is not None
        else:
            cont = val.split(";")[0] if isinstance(val, str) else None
            bad += (v is not None) and (cont is None or vv.get(cont) != v)
    return bad / len(st)
REF = {"Reference", "Reprint of EB11", "Catalog"}
def isref(x): return meta.loc[x, "genre"] in REF
def rank(corp, typew):
    items = [stmts(x) for x in corp if stmts(x)]
    if typew:
        seen = {}
        for st in items: seen.setdefault(tuple((e, k, tuple(sorted(v)) if isinstance(v, frozenset) else v) for e, k, v in st), st)
        items = list(seen.values())
    sc = {cd: sum(dis(cd, st) for st in items) / len(items) for cd in cands}
    m = sc[MOD]
    return 1 + sum(1 for v in sc.values() if v < m - 1e-12), len(items)
yr = lambda x: meta.loc[x, "yr"]; lang = lambda x: meta.loc[x, "language"]
cps = {"pre-1823": [x for x in works if yr(x) < 1823],
       "non-dict 1750-1822": [x for x in works if 1750 <= yr(x) < 1823 and not isref(x)],
       "English 1788-1850": [x for x in works if 1788 <= yr(x) < 1851 and lang(x) == "English"],
       "1823-1900": [x for x in works if 1823 <= yr(x) <= 1900]}
for k, v in cps.items():
    print(k, "token", rank(v, False), "type", rank(v, True))
