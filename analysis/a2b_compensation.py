"""A2b. Compensation: when a scheme adds an expedition, does it drop or fuse another?
ins = units made only of H6, B or E (expeditions the modern eight leaves out)
del = modern-eight expeditions (C, D, F, L1, L2) that lose their own number
      (unnumbered, or fused with another modern expedition)
Total post-Third units = 5 + ins - del, so a count of eight means ins == del.
Null model: shuffle ins across works (independence of insertions and deletions)."""
import random
from collections import Counter
from scipy.stats import spearmanr
from lib import *

random.seed(7)
w, c = load(); S = build_schemes(w, c)
MOD = ["C", "D", "F", "L1", "L2"]
rows = []
for s in S.values():
    if s.n_post3_ordinals() < 3: continue
    covers_end = ("L2" in s.ordinals) or ("L2" in s.unnumbered) or ("L2" in s.included) or bool(s.last)
    if not covers_end: continue
    units = s.units()
    ins = sum(1 for n, es in units if es <= {"H6", "B", "E"})
    dele = 0
    for n, es in units:
        m = [e for e in es if e in MOD]
        if len(m) > 1: dele += len(m) - 1
    dele += sum(1 for e in MOD if not s.ordinals.get(e))
    total = len(units) + 3
    rows.append((s.work_id, s.meta.get("year"), ins, dele, total, s.meta.get("scheme_family")))
print("works covering the end of the series:", len(rows))
obs = sum(1 for r in rows if r[2] == r[3]) / len(rows)
ins = [r[2] for r in rows]; dels = [r[3] for r in rows]
null = []
for _ in range(20000):
    sh = ins[:]; random.shuffle(sh)
    null.append(sum(1 for a, b in zip(sh, dels) if a == b) / len(rows))
null.sort()
p = sum(1 for x in null if x >= obs) / len(null)
print(f"observed share with ins == del (i.e. eight): {obs:.3f}; null mean {sum(null)/len(null):.3f}, 95th pct {null[int(.95*len(null))]:.3f}; p={p:.4f}")
rho, pv = spearmanr(ins, dels)
print(f"Spearman(ins, del) = {rho:.2f}, p = {pv:.2g}")
print("joint distribution (ins, del) -> count:", sorted(Counter(zip(ins, dels)).items()))
# among schemes that insert something, how often do they compensate fully?
withins = [r for r in rows if r[2] > 0]
print(f"schemes that number H6, B or E on their own: {len(withins)}; of these fully compensated (eight): {sum(1 for r in withins if r[2]==r[3])}; partly: {sum(1 for r in withins if 0<r[3]<r[2])}; not at all: {sum(1 for r in withins if r[3]==0)}")
for r in sorted(withins, key=lambda r: r[1]):
    print("  ", r)

# Robustness: one vote per distinct configuration (removes series inflation)
seen = {}
for r in rows:
    s = S[r[0]]
    key = tuple((n, tuple(sorted(es))) for n, es in s.units())
    seen.setdefault(key, r)
rt = list(seen.values())
obs_t = sum(1 for r in rt if r[2] == r[3]) / len(rt)
ins_t = [r[2] for r in rt]; del_t = [r[3] for r in rt]
null_t = []
for _ in range(20000):
    sh = ins_t[:]; random.shuffle(sh)
    null_t.append(sum(1 for a, b in zip(sh, del_t) if a == b) / len(rt))
null_t.sort()
p_t = sum(1 for x in null_t if x >= obs_t) / len(null_t)
print(f"\nTYPE-WEIGHTED: {len(rt)} distinct configurations; share eight {obs_t:.3f}; null mean {sum(null_t)/len(null_t):.3f}; 95th {null_t[int(.95*len(null_t))]:.3f}; p={p_t:.4f}")
wi = [r for r in rt if r[2] > 0]
print(f"  configurations numbering H6/B/E separately: {len(wi)}; fully compensated {sum(1 for r in wi if r[2]==r[3])}; partly {sum(1 for r in wi if 0<r[3]<r[2])}; none {sum(1 for r in wi if r[3]==0)}")
wo = [r for r in rt if r[2] == 0]
print(f"  configurations numbering none of H6/B/E: {len(wo)}; of these with del==0 (modern-type eight) {sum(1 for r in wo if r[3]==0)}; del>=1 {sum(1 for r in wo if r[3]>=1)}")
