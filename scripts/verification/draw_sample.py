"""Draw the reproducible verification sample (2026-12-19).

Unit: the work (edition read). Every claim of a sampled work is in the sample,
so the claim sample is a cluster sample. Stratified by works.verification_level;
in each stratum 12% of works rounded up, at least one. Seeded, sorted ids, so
rerunning on the same commit gives the same sample.

Writes:
  data/verification/2026-12-19/sample.csv        work_id, stratum, draw_order
  data/verification/2026-12-19/blind_packet.csv  bibliographic fields and claim
      locators only: no ordinals, referents, slot columns, quote, shorthand,
      scheme or notes. This is what the second coder works from.
"""
import csv, math, random, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/verification/2026-12-19"
SEED = 20261219
RATE = 0.12

def main():
    works = list(csv.DictReader(open(ROOT / "data/works.csv", encoding="utf-8")))
    claims = list(csv.DictReader(open(ROOT / "data/claims.csv", encoding="utf-8")))
    strata = {}
    for w in works:
        strata.setdefault(w["verification_level"] or "(blank)", []).append(w["work_id"])
    rng = random.Random(SEED)
    rows = []
    for s in sorted(strata):
        ids = sorted(strata[s])
        n = max(1, math.ceil(RATE * len(ids)))
        for i, wid in enumerate(rng.sample(ids, n), 1):
            rows.append({"work_id": wid, "stratum": s, "stratum_size": len(ids),
                         "stratum_n": n, "draw_order": i})
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "sample.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader(); wr.writerows(rows)
    byid = {w["work_id"]: w for w in works}
    keep = ["work_id", "label", "author", "work", "edition", "year_label",
            "place_publisher", "volume", "pages", "headword", "url"]
    with open(OUT / "blind_packet.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=keep + ["stratum", "n_claims", "claim_locators"])
        wr.writeheader()
        for r in rows:
            w = byid[r["work_id"]]
            cl = [c for c in claims if c["work_id"] == r["work_id"]]
            locs = sorted({c["locator"] for c in cl if c["locator"]})
            d = {k: w[k] for k in keep}
            d.update(stratum=r["stratum"], n_claims=len(cl), claim_locators=" | ".join(locs))
            wr.writerow(d)
    nclaims = sum(1 for c in claims if c["work_id"] in {r["work_id"] for r in rows})
    print(f"{len(rows)} of {len(works)} works, {nclaims} of {len(claims)} claims")

if __name__ == "__main__":
    main()
