"""A1c. Slot-wise plurality, and a Monte Carlo of 'synthesizing compilers'.

A compiler reads k sources drawn at random from the books in print and adopts
the merge-free numbering that disagrees least with them (ties broken at random).
How often does the modern eight come out?"""
import random, json
from collections import Counter, defaultdict
from lib import POST3, build_schemes, load, genre_group
from a1_median import enumerate_schemes, disagreement, statements, describe, MODERN_KEY

random.seed(20261204)
w, c = load(); S = build_schemes(w, c)
yr = lambda s: s.meta.get("year")
G = lambda s: genre_group(s.meta.get("genre"), s.meta.get("organized_by"), s.work_id)
cands = [cd for cd in enumerate_schemes() if len([v for v in cd if v is not None]) == len(set(v for v in cd if v is not None))]
full = [cd for cd in cands if cd[POST3.index("L1")] is not None]  # counts that reach Louis IX

def plurality(corp):
    out = {}
    for e in POST3:
        cnt = Counter()
        for s in corp:
            if s.ordinals.get(e):
                cnt[min(s.ordinals[e])] += 1
            elif e in s.unnumbered or e in s.absent or e in s.included:
                cnt["-"] += 1
        out[e] = cnt.most_common(3)
    return out

corpora = {
  "pre-1823 all": [s for s in S.values() if yr(s)==yr(s) and yr(s) < 1823],
  "1750-1822 non-reference": [s for s in S.values() if yr(s)==yr(s) and 1750 <= yr(s) < 1823 and G(s)!='reference'],
  "English 1788-1850": [s for s in S.values() if yr(s)==yr(s) and 1788 <= yr(s) < 1851 and s.meta.get('language')=='English'],
}
res = {}
for name, corp in corpora.items():
    corp = [s for s in corp if statements(s)]
    print(f"\n### {name}: {len(corp)} works")
    pl = plurality(corp)
    for e in POST3: print(f"  {e:3s} {pl[e]}")
    sts = [statements(s) for s in corp]
    for cset_name, cset in (("merge-free", cands), ("merge-free, reaches Louis IX", full)):
        for k in (2, 3, 4, 5):
            outs = Counter()
            N = 3000
            for _ in range(N):
                pick = random.sample(sts, k)
                best = None; tied = []
                for cd in cset:
                    d = sum(disagreement(cd, st) for st in pick)
                    if best is None or d < best - 1e-12:
                        best = d; tied = [cd]
                    elif abs(d - best) <= 1e-12:
                        tied.append(cd)
                for cd in tied:
                    outs[cd] += 1/len(tied)
            pm = outs[MODERN_KEY]/N
            top = [(round(v/N,3), describe(cd)) for cd, v in outs.most_common(4)]
            rank = 1 + sum(1 for cd, v in outs.items() if v > outs[MODERN_KEY] + 1e-9)
            print(f"  [{cset_name}] k={k}: P(modern eight)={pm:.3f} (rank {rank}); top: {top}")
            res[f"{name}|{cset_name}|k={k}"] = {"p_modern": round(pm,4), "rank": rank, "top": top}
json.dump(res, open('out/a1c_compilers.json','w'), indent=1)
