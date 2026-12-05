"""A2c. Is 'eight' favored at birth (mutation) or in copying (replication)?
For each distinct configuration: its total and how many works carry it."""
from collections import Counter, defaultdict
from statistics import mean, median
from lib import *
w, c = load(); S = build_schemes(w, c)
cfg_works = defaultdict(list)
for s in S.values():
    if s.n_post3_ordinals() < 3: continue
    key = tuple((n, "+".join(sorted(es, key=POST3.index))) for n, es in s.units())
    cfg_works[key].append(s)
by_total = defaultdict(list)
for key, ss in cfg_works.items():
    tot = max(n for n, _ in key)
    by_total[tot].append(len(ss))
for t in sorted(by_total):
    v = by_total[t]
    print(f"total {t}: configurations {len(v):3d}  works {sum(v):3d}  works/config mean {mean(v):.2f} median {median(v)}  singletons {sum(1 for x in v if x==1)}")
eights = [k for k in cfg_works if max(n for n,_ in k)==8]
print("\nconfigurations totalling eight, by number of works:")
for k in sorted(eights, key=lambda k: -len(cfg_works[k])):
    ss = cfg_works[k]; ys = sorted(int(s.meta['year']) for s in ss if s.meta.get('year')==s.meta.get('year'))
    print(f"  {len(ss):3d}  {ys[0]}-{ys[-1]}  {', '.join(f'{u} {n}' for n,u in k)}")
# share of configurations that are singletons, eight vs not eight, excluding the two giants
giants = {((4,'C'),(5,'D'),(6,'F'),(7,'L1'),(8,'L2')), ((4,'H6'),(5,'C'),(6,'D+F+B'),(7,'L1'),(8,'L2'))}
e8 = [len(cfg_works[k]) for k in eights if k not in giants]
no8 = [len(v) for k, v in cfg_works.items() if max(n for n,_ in k)!=8]
print(f"\nexcluding the modern and Moreri eights: eight-configs mean works {mean(e8):.2f} (n={len(e8)}), other totals mean {mean(no8):.2f} (n={len(no8)})")
# lifespan of each configuration (first-last year) by total
span = defaultdict(list)
for k, ss in cfg_works.items():
    ys = [s.meta['year'] for s in ss if s.meta.get('year')==s.meta.get('year')]
    if len(ys) > 1: span[max(n for n,_ in k)].append(max(ys)-min(ys))
for t in sorted(span): print(f"total {t}: multi-work configurations {len(span[t])}, mean lifespan {mean(span[t]):.0f} yrs, max {max(span[t]):.0f}")
