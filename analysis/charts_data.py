import json
from collections import Counter, defaultdict
from lib import *
from a2d_complete import complete  # reuse definition
w, c = load(); S = build_schemes(w, c)
yr = lambda s: s.meta.get("year")
comp = [s for s in S.values() if complete(s)]
def cat(s):
    tot = max(n for n, _ in s.units())
    if s.is_modern_signature(): return "Modern eight"
    if tot == 8 and s.ord1("H6") == 4: return "Henry VI eights"
    if tot == 8: return "Other eights"
    if tot == 7: return "Sevens"
    if tot >= 9: return "Nines and tens"
    return "Sixes"
pers = [("1689–1770", 1689, 1770), ("1771–1822", 1771, 1822), ("1823–49", 1823, 1849), ("1850–79", 1850, 1879), ("1880–1909", 1880, 1909), ("1910–2026", 1910, 2026)]
A = []
for lab, a, b in pers:
    ss = [s for s in comp if a <= yr(s) <= b]
    cnt = Counter(cat(s) for s in ss)
    for k in ["Henry VI eights", "Modern eight", "Other eights", "Sevens", "Nines and tens", "Sixes"]:
        A.append({"period": lab, "group": k, "works": cnt[k], "n": len(ss)})
    print(lab, len(ss), dict(cnt), "share eight=%.2f" % ((cnt["Henry VI eights"]+cnt["Modern eight"]+cnt["Other eights"])/len(ss)))
json.dump(A, open("out/chartA.json", "w"))
# C: entropy by ordinal by language (works numbering >=3 post-Third)
rich = [s for s in S.values() if s.n_post3_ordinals() >= 3 and yr(s) == yr(s)]
def lab(es): return "+".join(sorted(es, key=POST3.index))
Cd = []
for lang in ["English", "French", "German"]:
    for n in range(4, 9):
        cn = Counter()
        for s in rich:
            if s.meta.get("language") == lang:
                for m, es in s.units():
                    if m == n: cn[lab(es)] += 1
        Cd.append({"language": lang, "ordinal": n, "bits": round(entropy(cn), 2), "referents": len(cn), "uses": sum(cn.values())})
print(Cd)
json.dump(Cd, open("out/chartC.json", "w"))
