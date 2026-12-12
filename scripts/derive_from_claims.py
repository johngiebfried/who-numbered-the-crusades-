"""Derive the numbering views from data/claims.csv, the record since data model v2 (2 December 2026).

Writes:
  data/works.csv            the eight slot columns H6 C D F B L1 L2 E, from the ordinal claims of the `main`
                            count (other columns untouched). A cell holds two ordinals ("5;6") when the
                            book gives one expedition two numbers in the same count.
  data/numberings.csv       one row per expedition numbered by an ordinal claim of the main count (all 13
                            expedition ids, not only the eight slots); `source` is the claim id, `referent_id` what
                            the claim points at.
  data/numbering_profile.csv  one row per work with claims: the D2 numbering codes, computed by the rules
                            below, plus the counts present, the highest ordinal of the main count and any
                            stated total.

Rules for the profile (they reproduce the Strand D2 protocol, rules 2 and 3):
  fourth_identity  over the main, alt and reported counts: `both` if H6 and C are each called the fourth
                   (in one count or in two); `H6` or `C`; `other` if the fourth is something else, or is not
                   identified but 1202-04 is numbered after it; `none` if the book has no fourth; blank if the
                   work was read only for the ninth (strand_d2/attributes.csv read_scope = ninth_only) or an
                   `unread` claim says the entry for that ordinal exists but was not read.
  fifth_identity   from the first of main, alt, reported that has a fifth: `D+F` if both carry it, `C`,
                   `D` or `F`, else `other` (including a fifth that is not identified); `none`; blank as above.
  edward_status    from the first of main, alt, reported that says anything about E: an ordinal 9 is
                   `ninth_with_tunis` if L2 is ninth in the same count, else `ninth_alone`; another ordinal is
                   `inside_last` if it is the count's highest and another expedition shares it, else
                   `other_number`; an `included` claim is `ninth_with_tunis` if its container is ninth, else
                   `inside_last`; `unnumbered` is `last_unnumbered` with label last, else `named_unnumbered`;
                   `absent`; blank if no claim on E.
  ninth_referent   from the first of main, alt, reported, aside that has a ninth: `tunis+edward` (L2 and E),
                   `tunis`, `edward`, else `other`; blank if no ninth.
Referents (schema option 2, 12 December 2026): claims point at referents. A claim on an author_defined referent
(a bundle such as Moréri's sixth = D + F + B) fills the slot of each standard expedition the referent `comprises`,
with `shared_with` = the others, which reproduces the v2 output. Claims on events, units and series fill no slot.
The expansion is scripts/referents_lib.py.
Run after any change to claims.csv, referents.csv or referent_links.csv; CI checks that the outputs are up to date.
MIT License.
"""
import csv
from collections import defaultdict
from pathlib import Path

from referents_lib import expanded_claims

DATA = Path(__file__).resolve().parents[1] / "data"
SLOTS = ["H6", "C", "D", "F", "B", "L1", "L2", "E"]
ORDER = ["main", "alt", "alt2", "reported"]  # counts that speak for the book; `aside` only for the ninth


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


claims = expanded_claims(DATA)
wcols, works = read(DATA / "works.csv")
_, attrs = read(DATA / "strand_d2" / "attributes.csv")
scope = {a["work_id"]: a["read_scope"] for a in attrs}
by_work = defaultdict(list)
for c in claims:
    by_work[c["work_id"]].append(c)

# 1. Slot columns
for w in works:
    cs = [c for c in by_work.get(w["work_id"], []) if c["count"] == "main" and c["claim_type"] == "ordinal"]
    for s in SLOTS:
        w[s] = ";".join(c["ordinal"] for c in cs if c["expedition_id"] == s)
write(DATA / "works.csv", wcols, works)

# 2. numberings.csv
rows = [dict(work_id=c["work_id"], expedition_id=c["expedition_id"], ordinal=c["ordinal"],
             shared_with=c["shared_with"], source=c["claim_id"], referent_id=c["referent_id"])
        for c in claims if c["count"] == "main" and c["claim_type"] == "ordinal" and c["expedition_id"]]
write(DATA / "numberings.csv", ["work_id", "expedition_id", "ordinal", "shared_with", "source", "referent_id"], rows)


# 3. Profile
def ords(cs, count):
    return [c for c in cs if c["count"] == count and c["claim_type"] == "ordinal"]


def at(cs, count, n):
    return {c["expedition_id"] or "?" for c in ords(cs, count) if c["ordinal"] == str(n)}


def fourth(cs, wid):
    found = set().union(*(at(cs, k, 4) for k in ORDER))
    if {"H6", "C"} <= found:
        return "both"
    if "H6" in found or "C" in found:
        return "H6" if "H6" in found else "C"
    if found or any(c["expedition_id"] == "C" and int(c["ordinal"]) > 4 for k in ORDER for c in ords(cs, k)):
        return "other"
    return "" if scope.get(wid) == "ninth_only" or unread(cs, 4) else "none"


def unread(cs, n):
    return any(c["claim_type"] == "unread" and c["ordinal"] == str(n) for c in cs)


def fifth(cs, wid):
    for k in ORDER:
        f = at(cs, k, 5)
        if f:
            if {"D", "F"} <= f:
                return "D+F"
            return f.pop() if len(f) == 1 and f <= {"C", "D", "F"} else "other"
    return "" if scope.get(wid) == "ninth_only" or unread(cs, 5) else "none"


def edward(cs):
    for k in ORDER:
        es = [c for c in cs if c["count"] == k and c["expedition_id"] == "E"]
        if not es:
            continue
        o = [c for c in es if c["claim_type"] == "ordinal"]
        if o:
            n = int(o[0]["ordinal"])
            if n == 9:
                return "ninth_with_tunis" if "L2" in at(cs, k, 9) else "ninth_alone"
            top = max(int(c["ordinal"]) for c in ords(cs, k))
            shared = at(cs, k, n) - {"E"}
            return "inside_last" if n == top and shared else "other_number"
        t = {c["claim_type"] for c in es}
        if "included" in t:
            cont = [c["shared_with"] for c in es if c["claim_type"] == "included"][0]
            return "ninth_with_tunis" if cont in at(cs, k, 9) else "inside_last"
        if "unnumbered" in t:
            return "last_unnumbered" if any(c["label"] == "last" for c in es) else "named_unnumbered"
        if "absent" in t:
            return "absent"
    return ""


def ninth(cs):
    for k in ORDER + ["aside"]:
        nine = at(cs, k, 9)
        inc = {c["expedition_id"] for c in cs if c["count"] == k and c["claim_type"] == "included"
               and c["shared_with"] in nine}
        nine |= inc
        if nine:
            return {frozenset({"L2", "E"}): "tunis+edward", frozenset({"L2"}): "tunis",
                    frozenset({"E"}): "edward"}.get(frozenset(nine), "other")
    return ""


prof = []
for w in works:
    wid = w["work_id"]
    cs = by_work.get(wid, [])
    if not cs and wid not in scope:
        continue
    main = [int(c["ordinal"]) for c in ords(cs, "main")]
    tot = [c["ordinal"] for c in cs if c["claim_type"] == "total" and c["count"] == "main"]
    prof.append(dict(work_id=wid, fourth_identity=fourth(cs, wid), fifth_identity=fifth(cs, wid),
                     edward_status=edward(cs), ninth_referent=ninth(cs),
                     counts=";".join(k for k in ORDER + ["aside"] if any(c["count"] == k for c in cs)),
                     highest_main_ordinal=str(max(main)) if main else "", stated_total=";".join(tot)))
write(DATA / "numbering_profile.csv", ["work_id", "fourth_identity", "fifth_identity", "edward_status",
                                       "ninth_referent", "counts", "highest_main_ordinal", "stated_total"], prof)
print(f"{len({c['claim_id'] for c in claims})} claims ({len(claims)} expanded) -> {len(rows)} numbering rows, {len(prof)} profile rows; slots rewritten in works.csv")
