"""A1b. Median variants: merge-free candidates, attested configurations only,
and pre-1823 corpora split by genre (reference vs everything else)."""
from collections import Counter
from lib import POST3, build_schemes, load, genre_group
from a1_median import enumerate_schemes, score, rank_of, describe, MODERN_KEY, statements

w, c = load()
S = build_schemes(w, c)
cands_all = enumerate_schemes()
merge_free = [cd for cd in cands_all if len([v for v in cd if v is not None]) == len(set(v for v in cd if v is not None))]
# attested configurations (as post3 vectors, merges allowed, first ordinal only)
att = set()
for s in S.values():
    v = s.post3_vector()
    if sum(x is not None for x in v) >= 3:
        att.add(v)
att = sorted(att, key=lambda v: tuple(-1 if x is None else x for x in v))
print("candidates: all", len(cands_all), "merge-free", len(merge_free), "attested", len(att))

yr = lambda s: s.meta.get("year")
def G(s): return genre_group(s.meta.get("genre"), s.meta.get("organized_by"), s.work_id)
pre = [s for s in S.values() if yr(s) == yr(s) and yr(s) < 1823]
print("pre-1823 genre groups:", Counter(G(s) for s in pre))
corp = {
  "pre-1823 all": pre,
  "pre-1823 reference": [s for s in pre if G(s) == "reference"],
  "pre-1823 non-reference": [s for s in pre if G(s) != "reference"],
  "1750-1822 non-reference": [s for s in pre if G(s) != "reference" and yr(s) >= 1750],
  "English 1788-1850": [s for s in S.values() if yr(s)==yr(s) and 1788 <= yr(s) < 1851 and s.meta.get('language')=='English'],
  "English 1788-1850 non-reference": [s for s in S.values() if yr(s)==yr(s) and 1788 <= yr(s) < 1851 and s.meta.get('language')=='English' and G(s)!='reference'],
  "1823-1900 all": [s for s in S.values() if yr(s)==yr(s) and 1823 <= yr(s) <= 1900],
}
for name, cp in corp.items():
    for label, cands in (("merge-free", merge_free), ("attested", att)):
        for wt in ("token", "type"):
            res, n = score(cp, cands, wt)
            r = rank_of(res, MODERN_KEY)
            print(f"\n== {name} | {label} candidates ({len(cands)}) | {wt} n={n}")
            print(f"   modern eight rank {r[0]} (ties {r[1]-1}), score {r[2]:.3f}")
            for sc, cd in res[:4]:
                print(f"   {sc:.3f}  {describe(cd)}")
