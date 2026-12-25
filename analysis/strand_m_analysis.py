"""Strand M: how Venetian books name and number the expedition of 1202-04.

Rates come only from data/strand_m/frame.csv. Counts from works_ve.csv are
counts of found works, not rates.
"""
import csv
import math
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "strand_m"
FRAME_PERIODS = [(1400, 1749), (1750, 1799), (1800, 1849), (1850, 1899), (1900, 2026)]
WORK_PERIODS = [(1200, 1499), (1500, 1699), (1700, 1799), (1800, 1849),
                (1850, 1899), (1900, 1949), (1950, 2026)]

CRUSADES = ["E1", "E2", "E3", "H6", "D", "F", "B", "L1", "L2", "E"]
CRUSADE_PERIODS = [(1200, 1749), (1750, 1799), (1800, 1849), (1850, 1899),
                   (1900, 1949), (1950, 2026)]


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 1.0
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def frame_rates(rows, label):
    print(f"\n{label} (n={len(rows)})")
    for lo, hi in FRAME_PERIODS:
        group = [r for r in rows if lo <= int(r["composed"]) <= hi]
        numbered = [r for r in group if r["c_number"] != "none"]
        low, high = wilson(len(numbered), len(group))
        which = dict(Counter(r["c_number"] for r in numbered))
        print(f"  {lo}-{hi}: {len(numbered)}/{len(group)} numbered, "
              f"95% interval {low:.0%} to {high:.0%} {which}")


def first_year(work):
    digits = "".join(c if c.isdigit() else " " for c in work["composed"]).split()
    years = [int(d) for d in digits if len(d) == 4]
    return years[0] if years else int(work["edition_read"][:4])


def work_counts(works, label):
    print(f"\n{label} (n={len(works)})")
    for lo, hi in WORK_PERIODS:
        group = [w for w in works if w["period_year"] in range(lo, hi + 1)]
        status = Counter(w["status"] for w in group)
        number = Counter(w["c_number"] for w in group if w["c_number"].isdigit())
        print(f"  {lo}-{hi}: {len(group)} works; {dict(status)}; numbers {dict(number)}")


def all_crusades(works, label):
    """Which crusades get a number, and which are told without one."""
    year = {w["id"]: w["period_year"] for w in works}
    rows = [r for r in read("all_crusades.csv") if r["work"] in year]
    print(f"\n{label} (n={len(works)})")
    for code in CRUSADES:
        cell = [r for r in rows if r["expedition"] == code]
        parts = []
        for lo, hi in CRUSADE_PERIODS:
            group = [r for r in cell if lo <= year[r["work"]] <= hi]
            numbered = [r for r in group if r["state"] == "numbered"]
            told = [r for r in group if r["state"] == "told_without_number"]
            parts.append(f"{lo}-{hi}: {len(numbered)} numbered, {len(told)} told without")
        earliest = sorted((year[r["work"]], r["work"], r["number"])
                          for r in cell if r["state"] == "numbered")
        print(f"  {code}: {'; '.join(parts)}")
        print(f"      in order: {earliest or 'never numbered'}")


def main():
    frame = read("frame.csv")
    frame_rates(frame, "Frame, all text versions")
    frame_rates([r for r in frame if r["venetian_layer"] == "yes"],
                "Frame, Venetian books only")

    works = read("works_ve.csv")
    for work in works:
        text = work["composed"]
        named = {"before 1428": 1428, "14th-16th c.": 1400, "before 1618": 1618,
                 "1850s": 1855}
        work["period_year"] = named.get(text) or first_year(work)
    print("\nLayers:", dict(Counter(w["layer"] for w in works)))
    venetian = [w for w in works if w["layer"] == "venetian"]
    work_counts(venetian, "Found works, Venetian layer, all evidence")
    work_counts([w for w in venetian if w["evidence"] in ("full_text", "page_image")],
                "Found works, Venetian layer, full text or page image only")
    work_counts([w for w in works if w["layer"] == "italian"],
                "Found works, comparison layer (other Italian)")

    all_crusades(venetian, "Other crusades, Venetian layer, all evidence")
    all_crusades([w for w in venetian if w["evidence"] in ("full_text", "page_image")],
                 "Other crusades, Venetian layer, full text or page image only")

    print("\nThe expedition of 1122-24 in books about Venice")
    title = {w["id"]: f"{w['author']}, {w['title']} ({w['edition_read']})" for w in works}
    for row in read("other_counts.csv"):
        if row["expedition"] == "V1122":
            print(f"  {row['number']}: {title[row['work']]}")


if __name__ == "__main__":
    main()
