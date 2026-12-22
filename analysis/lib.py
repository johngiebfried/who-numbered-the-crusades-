"""Analysis layer over the crusade-numbering database (data model v2).

Reads data/works.csv and data/claims.csv from the repository checkout and builds
one scheme object per work from its main-count claims. Nothing here writes to
the repository.
"""
from __future__ import annotations

import math
import os
from collections import Counter, defaultdict

import sys

import pandas as pd

REPO = os.environ.get(
    "CRUSADE_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
DATA = os.path.join(REPO, "data")
sys.path.insert(0, os.path.join(REPO, "scripts"))
from referents_lib import expanded_claims  # noqa: E402

# Post-Third expeditions in chronological order (the disputed zone).
POST3 = ["H6", "C", "D", "F", "B", "L1", "L2", "E"]
ALL13 = ["E1", "E2", "E3", "H6", "C", "CH", "NAV", "D", "F", "B", "L1", "L2", "E"]
START = {"E1": 1096, "E2": 1147, "E3": 1189, "H6": 1197, "C": 1202, "CH": 1212,
         "NAV": 1212, "D": 1217, "F": 1228, "B": 1239, "L1": 1248, "L2": 1270, "E": 1271}
END = {"E1": 1099, "E2": 1149, "E3": 1192, "H6": 1198, "C": 1204, "CH": 1212,
       "NAV": 1212, "D": 1221, "F": 1229, "B": 1241, "L1": 1254, "L2": 1270, "E": 1272}

MODERN = {"C": 4, "D": 5, "F": 6, "L1": 7, "L2": 8}  # H6, B, E unnumbered


def load():
    w = pd.read_csv(os.path.join(DATA, "works.csv"), dtype=str)
    # claims on author-defined referents (bundles) are expanded to one row per comprised expedition, so that
    # expedition_id and shared_with mean what they meant before the referents layer (12 December 2026)
    c = pd.DataFrame(expanded_claims(DATA), dtype=str).replace("", float("nan"))
    w["year"] = pd.to_numeric(w["year_sort"], errors="coerce")
    c["ordinal_i"] = pd.to_numeric(c["ordinal"], errors="coerce")
    return w, c


class Scheme:
    """What one work says in its main count."""

    def __init__(self, work_id):
        self.work_id = work_id
        self.ordinals = defaultdict(set)   # exp -> {n}
        self.unnumbered = set()
        self.absent = set()
        self.included = {}                 # exp -> container
        self.total = None
        self.last = set()                  # exps labelled last
        self.other_refs = []               # (n, referent_text)
        self.meta = {}

    # -- views -------------------------------------------------------------
    def ord1(self, exp):
        """Single ordinal for exp, or None. Two ordinals -> the lower."""
        s = self.ordinals.get(exp)
        return min(s) if s else None

    def numbered(self):
        return {e for e, s in self.ordinals.items() if s}

    def highest(self):
        ns = [n for s in self.ordinals.values() for n in s]
        ns += [n for n, _ in self.other_refs]
        return max(ns) if ns else None

    def post3_vector(self):
        return tuple(self.ord1(e) for e in POST3)

    def units(self):
        """Ordered list of (ordinal, frozenset(exps)) for post-Third numbered units."""
        by_n = defaultdict(set)
        for e in POST3:
            for n in self.ordinals.get(e, ()):
                by_n[n].add(e)
        return [(n, frozenset(by_n[n])) for n in sorted(by_n)]

    def merges(self):
        """Pairs of post-Third expeditions sharing an ordinal."""
        out = set()
        for n, es in self.units():
            es = sorted(es, key=POST3.index)
            for i in range(len(es)):
                for j in range(i + 1, len(es)):
                    out.add((es[i], es[j]))
        return out

    def n_post3_ordinals(self):
        return sum(1 for e in POST3 if self.ordinals.get(e))

    def is_modern_signature(self):
        return all(self.ord1(e) == n for e, n in MODERN.items()) and not any(
            self.ordinals.get(e) for e in ("H6", "B", "E"))


def build_schemes(w=None, c=None, count="main"):
    if w is None or c is None:
        w, c = load()
    meta_cols = ["year", "language", "tradition", "genre", "scheme_family",
                 "verification_level", "census_frame", "enumerates", "label",
                 "author", "pub_country", "place_publisher", "organized_by",
                 "research_pass", "title_page_checked"]
    meta = w.set_index("work_id")[meta_cols].to_dict("index")
    out = {}
    for wid, g in c[c["count"] == count].groupby("work_id"):
        s = Scheme(wid)
        s.meta = meta.get(wid, {})
        for _, r in g.iterrows():
            t = r["claim_type"]
            e = r["expedition_id"] if isinstance(r["expedition_id"], str) else None
            n = r["ordinal_i"]
            if t == "ordinal":
                if e:
                    s.ordinals[e].add(int(n))
                else:
                    s.other_refs.append((int(n), r["referent_text"]))
                if r["label"] == "last" and e:
                    s.last.add(e)
            elif t == "unnumbered" and e:
                s.unnumbered.add(e)
                if r["label"] == "last":
                    s.last.add(e)
            elif t == "absent" and e:
                s.absent.add(e)
            elif t == "included" and e:
                s.included[e] = r["shared_with"]
            elif t == "total" and not math.isnan(n):
                s.total = int(n)
        out[wid] = s
    return out


def entropy(counter):
    tot = sum(counter.values())
    if tot == 0:
        return 0.0
    return -sum((v / tot) * math.log2(v / tot) for v in counter.values() if v)


def period(y, edges=(1700, 1771, 1800, 1823, 1850, 1880, 1910, 1946)):
    if y is None or (isinstance(y, float) and math.isnan(y)):
        return None
    lab_prev = "<%d" % edges[0]
    if y < edges[0]:
        return lab_prev
    for a, b in zip(edges, edges[1:]):
        if a <= y < b:
            return "%d-%d" % (a, b - 1)
    return ">=%d" % edges[-1]


GENRE_MAP = {
    "Reference": "reference",
    "Reprint of EB11": "reference",
    "Catalog": "reference",
    "School": "school",
    "Syllabus": "school",
    "Popular history": "popular",
    "Popular history (juvenile)": "popular",
    "Popular history (anthology)": "popular",
    "Scholarship": "scholarship",
    "Dissertation": "scholarship",
    "Source editions, monograph": "scholarship",
    "Church and national history": "church_national",
    "Church history": "church_national",
    "Church history manual": "church_national",
    "Church history (translation)": "church_national",
    "National history": "church_national",
    "History": "history",
    "History (translation)": "history",
    "Universal history": "history",
    "Universal history (translation)": "history",
    "Chronology": "chronology_table",
    "Chronicle": "other",
    "Universal chronicle": "other",
    "Preface": "other",
    "Source translation": "other",
    "Other": "other",
}


def genre_group(row_genre, organized_by=None, work_id=""):
    g = GENRE_MAP.get(row_genre) if isinstance(row_genre, str) else None
    # Strand B rows (French and German school/table frame) carry no genre code;
    # they were drawn from a frame of school texts, tables and manuals.
    if g is None and isinstance(work_id, str) and work_id.startswith(("sb-",)):
        g = "school_table_frame"
    return g or "uncoded"
