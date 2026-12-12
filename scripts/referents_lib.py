"""Shared reader for the referents layer (schema option 2, 12 December 2026). Standard library only. MIT License.

A claim points at a referent (claims.referent_id). Most referents are the thirteen standard expeditions. An
`author_defined` referent is a grouping an author made ("the sixth crusade" = Damietta + Frederick II), and its
`comprises` links in referent_links.csv name the standard expeditions it covers.

`expand()` turns claims into the per-expedition view the slot tables, the numbering profile and the analyses were
built on: a claim on a standard referent keeps it as `expedition_id`; a claim on an author_defined referent is
repeated once per comprised expedition, with `shared_with` = the other comprised expeditions and `bundle` = the
referent; a claim on any other referent (event, unit, series) or on none gets a blank `expedition_id`.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
STANDARD = ["E1", "E2", "E3", "H6", "C", "CH", "NAV", "D", "F", "B", "L1", "L2", "E"]
KINDS = ["standard", "author_defined", "event", "unit", "series"]
RELATIONS = ["comprises", "part_of", "overlaps", "same_as"]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load(data=DATA):
    """Return (referents by id, comprises: author_defined id -> standard ids in series order)."""
    refs = {r["referent_id"]: r for r in read(Path(data) / "referents.csv")}
    comp = {}
    for l in read(Path(data) / "referent_links.csv"):
        if l["relation"] == "comprises" and refs.get(l["referent_id"], {}).get("kind") == "author_defined":
            comp.setdefault(l["referent_id"], []).append(l["other_id"])
    for k in comp:
        comp[k].sort(key=lambda e: STANDARD.index(e) if e in STANDARD else len(STANDARD))
    return refs, comp


def expand(claims, comp):
    out = []
    for c in claims:
        rid = c.get("referent_id", "")
        if rid in comp:
            for e in comp[rid]:
                out.append({**c, "expedition_id": e, "shared_with": ";".join(x for x in comp[rid] if x != e),
                            "bundle": rid})
        else:
            out.append({**c, "expedition_id": rid if rid in STANDARD else "", "bundle": ""})
    return out


def expanded_claims(data=DATA):
    _, comp = load(data)
    return expand(read(Path(data) / "claims.csv"), comp)
