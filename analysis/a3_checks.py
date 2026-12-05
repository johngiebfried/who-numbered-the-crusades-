from collections import Counter, defaultdict
from lib import *
w, c = load(); S = build_schemes(w, c)
yr = lambda s: s.meta.get("year")
rich = [s for s in S.values() if s.n_post3_ordinals() >= 3 and yr(s)==yr(s)]
print("== Edward and Henry VI numbering rates by language, 1788-1945, works numbering >=3 post-Third")
for lang in ["English","French","German","Italian"]:
    ss = [s for s in rich if s.meta.get("language")==lang and 1788 <= yr(s) <= 1945]
    if not ss: continue
    E = sum(1 for s in ss if s.ordinals.get("E")); H = sum(1 for s in ss if s.ordinals.get("H6")); B = sum(1 for s in ss if s.ordinals.get("B"))
    Ealone = sum(1 for s in ss if s.ordinals.get("E") and not (s.ordinals["E"] & s.ordinals.get("L2", set())))
    print(f"  {lang:8s} n={len(ss):3d}  E numbered {E} ({E/len(ss):.2f}; alone {Ealone})  H6 {H} ({H/len(ss):.2f})  B {B} ({B/len(ss):.2f})")
print("\n== entropy of the referent of each ordinal, by language (works numbering >=3 post-Third)")
def lab(es): return "+".join(sorted(es, key=POST3.index))
for lang in ["English","French","German"]:
    row=[]
    for n in range(4,10):
        cn=Counter()
        for s in rich:
            if s.meta.get("language")==lang:
                for m, es in s.units():
                    if m==n: cn[lab(es)]+=1
        row.append(f"{n}:{entropy(cn):.2f}/{len(cn)}({sum(cn.values())})")
    print("  ", lang, " ".join(row))
print("\n== Henry VI: ordinal when numbered; who numbers it later than 1850")
hs = sorted([s for s in rich if s.ordinals.get("H6")], key=lambda s: yr(s))
print("  ordinals:", Counter(min(s.ordinals['H6']) for s in hs))
print("  last ten:", [(s.work_id, int(yr(s))) for s in hs[-10:]])
print("\n== fourth = C vs H6 by language and period")
for lang in ["English","French","German"]:
    for per in ["1771-1799","1800-1822","1823-1849","1850-1879","1880-1909","1910-1945"]:
        ss=[s for s in rich if s.meta.get("language")==lang and period(yr(s))==per]
        if not ss: continue
        f = Counter(lab(es) for s in ss for n, es in s.units() if n==4)
        print(f"  {lang:8s} {per}: {dict(f)}")
