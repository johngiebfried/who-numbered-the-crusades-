"""Strand K rates (19 December 2026). Protocol: notes/strand-k-protocol.md section 4.

Reads data/strand_k/draw.csv (the k_school draw), data/strand_k/ref_panel.csv (the k_ref shelf panel) and
data/works.csv; writes data/strand_k/rates.csv in long format:

    frame, language, bin, measure, k, n, share, lo95, hi95

Measures:
  numbering      k = books (cells) numbering any crusade past the Third, n = books drawn (cells read)
  fam:<family>   k = numbering books of that family, n = numbering books

Families (rate_family below) pool the codebook's scheme_family codes into the counts that matter for the
question "which scheme dominated": modern_eight, frederick_fifth_seven, german_six, henry_vi_fourth (Moréri
eights and nines with Henry VI fourth), near_modern, other, stated_only. A row with no scheme_family (or `none`)
is classed from its slot columns; if its numbered slots fit no family (C 4 alone, C 5 with L2 8) it is `partial`.
k_school units are draw.csv rows with status `kept` (amendment of 20 December). Bins are decades and four pools (1800-29, 1830-59, 1860-89, 1890-1914). Wilson 95% intervals.
Reference cells marked proxy count; to_read and blank cells do not. MIT License.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
K = DATA / "strand_k"
POOLS = [(1800, 1829, "1800-1829"), (1830, 1859, "1830-1859"), (1860, 1889, "1860-1889"), (1890, 1914, "1890-1914")]
FAMS = ["modern_eight", "near_modern", "frederick_fifth_seven", "german_six", "henry_vi_fourth", "other", "partial", "stated_only"]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ordv(x):
    try:
        return max(int(v) for v in str(x).split(";") if v.strip())
    except ValueError:
        return None


def numbers_past_third(w):
    vals = [ordv(w[c]) for c in ("H6", "C", "D", "F", "B", "L1", "L2", "E")]
    hi = ordv(w.get("highest_ordinal", ""))
    return any(v and v >= 4 for v in vals) or bool(hi and hi >= 4) or w["scheme_family"] == "stated_only"


def rate_family(w):
    sf = w["scheme_family"]
    if sf == "modern_eight":
        return "modern_eight"
    if sf in ("frederick_fifth_seven", "frederick_fifth_seven_variant"):
        return "frederick_fifth_seven"
    if sf == "german_six":
        return "german_six"
    if sf in ("moreri_eight", "moreri_eight_variant", "nine_H6"):
        return "henry_vi_fourth"
    if sf == "near_modern":
        return "near_modern"
    if sf == "stated_only":
        return "stated_only"
    if sf and sf != "none":
        return "other"
    s = {c: ordv(w[c]) for c in ("H6", "C", "D", "F", "B", "L1", "L2", "E")}
    if s["H6"] == 4:
        return "henry_vi_fourth"
    if s["D"] == 4 and s["F"] == 5:
        return "german_six"
    if s["C"] == 4 and s["F"] == 5:
        return "frederick_fifth_seven"
    if s["C"] == 4 and s["D"] == 5 and s["F"] == 6:
        return "modern_eight"
    return "partial"


def wilson(k, n):
    if n == 0:
        return "", "", ""
    z, p = 1.96, k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{p:.3f}", f"{max(0, c - h):.3f}", f"{min(1, c + h):.3f}"


def bins(decade):
    d = int(decade)
    out = [str(d)]
    for a, b, lab in POOLS:
        if a <= d <= b:
            out.append(lab)
    out.append("1800-1914")
    return out


def main():
    works = {w["work_id"]: w for w in read(DATA / "works.csv")}
    units = []  # (frame, language, decade, work)
    for r in read(K / "draw.csv"):
        if r["status"] == "kept" and r["work_id"]:
            units.append(("k_school", r["language"], r["decade"], works[r["work_id"]]))
    for r in read(K / "ref_panel.csv"):
        if r["fill"] in ("read", "proxy") and r["work_id"]:
            units.append(("k_ref", r["language"], r["decade"], works[r["work_id"]]))
    agg = defaultdict(lambda: {"n": 0, "num": 0, **{f: 0 for f in FAMS}})
    for frame, lang, dec, w in units:
        for b in bins(dec):
            a = agg[(frame, lang, b)]
            a["n"] += 1
            if numbers_past_third(w):
                a["num"] += 1
                a[rate_family(w)] += 1
    order = {str(d): i for i, d in enumerate(range(1800, 1920, 10))}
    order.update({lab: 20 + i for i, (_, _, lab) in enumerate(POOLS)})
    order["1800-1914"] = 30
    rows = []
    for (frame, lang, b), a in sorted(agg.items(), key=lambda kv: (kv[0][0], kv[0][1], order[kv[0][2]])):
        rows.append(dict(frame=frame, language=lang, bin=b, measure="numbering", k=a["num"], n=a["n"], **dict(zip(("share", "lo95", "hi95"), wilson(a["num"], a["n"])))))
        for f in FAMS:
            rows.append(dict(frame=frame, language=lang, bin=b, measure=f"fam:{f}", k=a[f], n=a["num"], **dict(zip(("share", "lo95", "hi95"), wilson(a[f], a["num"])))))
    with open(K / "rates.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["frame", "language", "bin", "measure", "k", "n", "share", "lo95", "hi95"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(units)} units -> {len(rows)} rate rows")


if __name__ == "__main__":
    main()
