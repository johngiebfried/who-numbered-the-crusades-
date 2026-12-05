"""A2-A7. Descriptive tests: conservation of the total, positional instability,
merge gravity, genre roles, numbering rates by language."""
import math
from collections import Counter, defaultdict
import pandas as pd
from lib import *

w, c = load(); S = build_schemes(w, c)
yr = lambda s: s.meta.get("year")
G = lambda s: genre_group(s.meta.get("genre"), s.meta.get("organized_by"), s.work_id)
valid = [s for s in S.values() if yr(s) == yr(s)]

def unit_label(es): return "+".join(sorted(es, key=POST3.index))

print("=== A2 conservation of the total ===")
rich = [s for s in valid if s.n_post3_ordinals() >= 3]
by_hi = Counter(s.highest() for s in rich)
print("highest ordinal among works numbering >=3 post-Third:", sorted(by_hi.items()))
cfg_by_hi = defaultdict(set)
for s in rich:
    cfg_by_hi[s.highest()].add(tuple((n, unit_label(es)) for n, es in s.units()))
for h in sorted(cfg_by_hi): print(f"  total {h}: {len(cfg_by_hi[h])} distinct configurations")
# entropy of totals vs configurations
cfgs = Counter(tuple((n, unit_label(es)) for n, es in s.units()) for s in rich)
print("entropy(total)=%.2f bits; entropy(configuration)=%.2f bits; n=%d" % (entropy(by_hi), entropy(cfgs), len(rich)))
# stated totals
tot = Counter(s.total for s in valid if s.total)
print("stated totals:", sorted(tot.items()))
# stated totals vs own highest ordinal
mis = [(s.work_id, s.total, s.highest()) for s in valid if s.total and s.highest() and s.total != s.highest() and s.highest()>3]
print("stated total != highest ordinal:", mis)
# by period
for per in ["<1700","1700-1770","1771-1799","1800-1822","1823-1849","1850-1879","1880-1909","1910-1945",">=1946"]:
    ss = [s for s in rich if period(yr(s)) == per]
    if ss:
        h = Counter(s.highest() for s in ss)
        print(f"  {per}: n={len(ss)} share8={h[8]/len(ss):.2f} dist={sorted(h.items())}")

print("\n=== A3 positional instability: referent of each ordinal ===")
pos = defaultdict(Counter)
for s in rich:
    for n, es in s.units():
        pos[n][unit_label(es)] += 1
for n in sorted(pos):
    cn = pos[n]
    print(f"  ordinal {n}: H={entropy(cn):.2f} bits, distinct={len(cn)}, n={sum(cn.values())}, top={cn.most_common(5)}")
print("  -- referent entropy of each ordinal by period (works numbering >=3 post-Third)")
for per in ["1700-1770","1771-1799","1800-1822","1823-1849","1850-1879","1880-1909","1910-1945"]:
    row = []
    for n in range(4, 10):
        cn = Counter()
        for s in rich:
            if period(yr(s)) == per:
                for m, es in s.units():
                    if m == n: cn[unit_label(es)] += 1
        row.append(f"{n}:{entropy(cn):.2f}({sum(cn.values())})")
    print("   ", per, " ".join(row))
print("  -- ordinal given to each expedition (entropy)")
for e in POST3:
    cn = Counter(min(s.ordinals[e]) for s in rich if s.ordinals.get(e))
    un = sum(1 for s in rich if (e in s.unnumbered or e in s.absent or e in s.included))
    print(f"  {e}: H={entropy(cn):.2f} n={sum(cn.values())} explicit-unnumbered={un} dist={sorted(cn.items())}")
print("  -- 'last' label")
last = Counter(); lastn = Counter()
for s in valid:
    for e in s.last:
        last[e] += 1
        lastn[(e, s.ord1(e))] += 1
print("  last referents:", last.most_common(), "\n  (exp, ordinal):", sorted(lastn.items(), key=lambda t: -t[1]))

print("\n=== A4 merge gravity ===")
pairs = Counter(); both = Counter()
for s in rich:
    num = [e for e in POST3 if s.ordinals.get(e)]
    for i in range(len(num)-1):
        a, b = num[i], num[i+1]
        both[(a,b)] += 1
        if s.ordinals[a] & s.ordinals[b]: pairs[(a,b)] += 1
rows = []
for (a,b), n in both.items():
    gap = START[b] - END[a]
    rows.append((a, b, gap, n, pairs[(a,b)], pairs[(a,b)]/n))
rows.sort(key=lambda r: r[2])
for r in rows:
    if r[3] >= 5: print("  %-3s->%-3s gap=%3d yrs  consecutive-numbered=%3d merged=%3d rate=%.2f" % r)
df = pd.DataFrame(rows, columns=["a","b","gap","n","merged","rate"])
df.to_csv("out/a4_merge_gravity.csv", index=False)

print("\n=== A5 genre roles ===")
seen = set(); first = {}
order = sorted(rich, key=lambda s: (yr(s), s.work_id))
for s in order:
    k = tuple((n, unit_label(es)) for n, es in s.units())
    if k not in seen:
        seen.add(k); first[s.work_id] = True
gr = defaultdict(lambda: [0,0,Counter()])
for s in order:
    g = G(s); gr[g][0] += 1; gr[g][1] += first.get(s.work_id, False)
    gr[g][2][tuple((n, unit_label(es)) for n, es in s.units())] += 1
for g, (n, nov, cn) in sorted(gr.items(), key=lambda t: -t[1][0]):
    print(f"  {g:20s} works={n:3d} novel_configs={nov:3d} novelty_rate={nov/n:.2f} distinct={len(cn)} entropy={entropy(cn):.2f}")
# enumeration rates by genre among all valid works
print("  -- share of works numbering >=3 post-Third by genre (all works with claims)")
eg = defaultdict(lambda: [0,0])
for s in valid:
    g = G(s); eg[g][0] += 1; eg[g][1] += s.n_post3_ordinals() >= 3
for g, (n, k) in sorted(eg.items(), key=lambda t: -t[1][0]): print(f"  {g:20s} {k}/{n} = {k/n:.2f}")

print("\n=== A7 numbering rates by language (works numbering >=3 post-Third) ===")
for lang in ["French","English","German","Italian","Spanish"]:
    ss = [s for s in rich if s.meta.get("language")==lang]
    if not ss: continue
    rates = {e: sum(1 for s in ss if s.ordinals.get(e))/len(ss) for e in POST3}
    print(f"  {lang:8s} n={len(ss):3d} " + " ".join(f"{e}:{rates[e]:.2f}" for e in POST3))
for per in ["1700-1770","1771-1799","1800-1822","1823-1849","1850-1879","1880-1909","1910-1945"]:
    ss = [s for s in rich if period(yr(s))==per]
    if not ss: continue
    rates = {e: sum(1 for s in ss if s.ordinals.get(e))/len(ss) for e in POST3}
    print(f"  {per:9s} n={len(ss):3d} " + " ".join(f"{e}:{rates[e]:.2f}" for e in POST3))
