"""A2d. Complete schemes only: a fourth, Louis IX's first crusade numbered,
Tunis numbered or explicitly placed (unnumbered, included, or labelled last),
and no gaps between 4 and the highest ordinal."""
from collections import Counter, defaultdict
from statistics import mean
import random
from lib import *
random.seed(11)
w, c = load(); S = build_schemes(w, c)
def complete(s):
    u = s.units()
    if not u: return False
    ns = [n for n, _ in u]
    if ns[0] != 4 or ns != list(range(4, ns[-1] + 1)): return False
    if not s.ordinals.get("L1"): return False
    if not (s.ordinals.get("L2") or "L2" in s.unnumbered or "L2" in s.included or s.last): return False
    return True
comp = [s for s in S.values() if complete(s)]
print("complete schemes (works):", len(comp))
cfg = defaultdict(list)
for s in comp:
    cfg[tuple((n, "+".join(sorted(es, key=POST3.index))) for n, es in s.units())].append(s)
tot = Counter(max(n for n,_ in k) for k in cfg)
wtot = Counter()
for k, v in cfg.items(): wtot[max(n for n,_ in k)] += len(v)
print("distinct complete configurations by total:", sorted(tot.items()), " works by total:", sorted(wtot.items()))
print("entropy total (works) %.2f bits vs configuration (works) %.2f bits" % (entropy(wtot), entropy(Counter({k: len(v) for k, v in cfg.items()}))))
for k in sorted(cfg, key=lambda k: (max(n for n,_ in k), -len(cfg[k]))):
    ys = sorted(int(s.meta['year']) for s in cfg[k])
    print(f"  total {max(n for n,_ in k)} | {len(cfg[k]):2d} works | {ys[0]}-{ys[-1]} | " + ", ".join(f"{u} {n}" for n, u in k))
