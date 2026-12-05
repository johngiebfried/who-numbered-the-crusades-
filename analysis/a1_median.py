"""A1. Is the modern eight the consensus (median) of the schemes before it?

Enumerates every monotone numbering of the eight post-Third expeditions
(each expedition skipped, given the next ordinal, or merged into the previous
numbered unit; numbering starts at 4) and scores each candidate by its mean
disagreement with a reference corpus of works. Disagreement for one work is the
share of that work's own statements (ordinals, explicit unnumbered/absent,
inclusions) that the candidate contradicts. Each work, or each distinct
configuration, weighs one.
"""
import itertools
import json
import sys
from collections import Counter, defaultdict

from lib import POST3, build_schemes, load

MODERN_KEY = (None, 4, 5, 6, None, 7, 8, None)


def enumerate_schemes():
    out = []
    for ops in itertools.product(("skip", "new", "merge"), repeat=len(POST3)):
        cur = 3
        have = False
        vec = []
        ok = True
        for op in ops:
            if op == "skip":
                vec.append(None)
            elif op == "new":
                cur += 1
                have = True
                vec.append(cur)
            else:
                if not have:
                    ok = False
                    break
                vec.append(cur)
        if ok and have:
            out.append(tuple(vec))
    return sorted(set(out), key=lambda v: tuple(-1 if x is None else x for x in v))


def statements(s):
    """List of (exp, kind, value) the work asserts on post-Third expeditions."""
    st = []
    for e in POST3:
        if s.ordinals.get(e):
            st.append((e, "ord", frozenset(s.ordinals[e])))
        elif e in s.included:
            st.append((e, "inc", s.included[e]))
        elif e in s.unnumbered or e in s.absent:
            st.append((e, "none", None))
    return st


def disagreement(cand, st):
    if not st:
        return None
    vec = dict(zip(POST3, cand))
    bad = 0
    for e, kind, val in st:
        v = vec[e]
        if kind == "ord":
            bad += v not in val
        elif kind == "none":
            bad += v is not None
        else:  # included in a container: no number of its own
            cont = val.split(";")[0] if isinstance(val, str) else None
            bad += (v is not None) and (cont is None or vec.get(cont) != v)
    return bad / len(st)


def describe(cand):
    by = defaultdict(list)
    for e, v in zip(POST3, cand):
        if v is not None:
            by[v].append(e)
    return ", ".join("+".join(es) + " " + str(n) for n, es in sorted(by.items()))


def config_key(s):
    return tuple((e, k, (tuple(sorted(v)) if isinstance(v, frozenset) else v))
                 for e, k, v in statements(s))


def score(corpus, cands, weighting="token"):
    items = []
    if weighting == "token":
        for s in corpus:
            st = statements(s)
            if st:
                items.append((st, 1.0))
    else:  # type: each distinct configuration once
        seen = {}
        for s in corpus:
            st = statements(s)
            if st:
                seen.setdefault(config_key(s), st)
        items = [(st, 1.0) for st in seen.values()]
    res = []
    for cnd in cands:
        tot = 0.0
        wsum = 0.0
        for st, wt in items:
            d = disagreement(cnd, st)
            tot += wt * d
            wsum += wt
        res.append((tot / wsum, cnd))
    res.sort(key=lambda t: (t[0], tuple(-1 if x is None else x for x in t[1])))
    return res, len(items)


def rank_of(res, key):
    for i, (sc, c) in enumerate(res):
        if c == key:
            # rank counting ties: 1 + number strictly better
            better = sum(1 for s2, _ in res if s2 < sc - 1e-12)
            ties = sum(1 for s2, _ in res if abs(s2 - sc) <= 1e-12)
            return better + 1, ties, sc
    return None


def main():
    w, c = load()
    S = build_schemes(w, c)
    cands = enumerate_schemes()
    print("candidate schemes:", len(cands))

    def sel(fn):
        return [s for s in S.values() if s.meta.get("year") == s.meta.get("year") and fn(s)]

    yr = lambda s: s.meta.get("year")
    lang = lambda s: s.meta.get("language")
    corpora = {
        "all works before 1823 (Desmichels's horizon)": sel(lambda s: yr(s) < 1823),
        "French works before 1823": sel(lambda s: yr(s) < 1823 and lang(s) == "French"),
        "works 1750-1822": sel(lambda s: 1750 <= yr(s) < 1823),
        "English works 1788-1850 (before Greene 1851)": sel(lambda s: 1788 <= yr(s) < 1851 and lang(s) == "English"),
        "German works 1750-1833 (before Fiedler 1834)": sel(lambda s: 1750 <= yr(s) < 1834 and lang(s) == "German"),
        "all works 1823-1900": sel(lambda s: 1823 <= yr(s) <= 1900),
        "all works, every date": sel(lambda s: True),
    }
    report = {}
    for name, corp in corpora.items():
        for wt in ("token", "type"):
            res, n = score(corp, cands, wt)
            r = rank_of(res, MODERN_KEY)
            top = [(round(sc, 4), describe(cd)) for sc, cd in res[:6]]
            report[f"{name} | {wt}"] = {"n_items": n, "modern_rank": r[0], "modern_ties": r[1],
                                        "modern_score": round(r[2], 4), "top": top}
            print(f"\n== {name} | weighting={wt} | n={n}")
            print(f"   modern eight: rank {r[0]} (tied with {r[1]-1} others), mean disagreement {r[2]:.3f}")
            for sc, d in top:
                print(f"   {sc:.4f}  {d}")
    json.dump(report, open("out/a1_median.json", "w"), indent=1)


if __name__ == "__main__":
    main()
