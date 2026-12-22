"""Strand K session 3 (21 December 2026): gap fill of the k_school draw and more k_ref shelf cells.
Protocol: notes/strand-k-protocol.md (amendments of 21 December). Findings: notes/findings/2026-12-21-strand-k-session-3.md.

Reads scripts/strand_k_coding_2026_12_21.json {works, claims, draw, universe, ref_panel} written by hand from the
browser run and the reading notes. Adds work rows (rk- ids; k_school or k_ref frame) and claims (c07164+), appends
the new pre-screened items to data/strand_k/draw.csv (or replaces a row with the same cell and identifier), updates
the eight gap-fill rows of data/strand_k/universe.csv, and fills data/strand_k/ref_panel.csv cells.
Rerunnable. Then run derive_from_claims.py, make_datapackage.py, validate.py and strand_k_rates.py. MIT License.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
K = DATA / "strand_k"
TODAY, CODER = "2026-12-21", "Claude"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    coding = json.loads((ROOT / "scripts" / "strand_k_coding_2026_12_21.json").read_text(encoding="utf-8"))
    wcols, works = read(DATA / "works.csv")
    ccols, claims = read(DATA / "claims.csv")
    have_w = {w["work_id"]: w for w in works}
    have_c = {c["claim_id"] for c in claims}
    aw = ac = 0
    for item in coding["works"]:
        if item["work_id"] in have_w:
            continue
        row = {c: "" for c in wcols}
        row.update(research_pass="strand_k", verification_level="full_text", checked_on=TODAY)
        row.update({k: v for k, v in item.items() if k in wcols})
        works.append(row)
        have_w[item["work_id"]] = row
        aw += 1
    for cl in coding["claims"]:
        if cl["claim_id"] in have_c:
            continue
        row = {c: "" for c in ccols}
        row.update(count="main", evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
        row.update({k: v for k, v in cl.items() if k in ccols})
        claims.append(row)
        ac += 1
    write(DATA / "works.csv", wcols, works)
    write(DATA / "claims.csv", ccols, claims)

    dcols, draw = read(K / "draw.csv")
    key = {(r["cell"], r["identifier"]): r for r in draw}
    for d in coding["draw"]:
        row = {c: "" for c in dcols}
        row.update({k: str(v) for k, v in d.items() if k in dcols})
        if (d["cell"], d["identifier"]) in key:
            key[(d["cell"], d["identifier"])].update(row)
        else:
            draw.append(row)
            key[(d["cell"], d["identifier"])] = row
    draw.sort(key=lambda r: ({"fr": 0, "de": 1, "en": 2}[r["cell"][:2]], int(r["decade"]), int(r["rank"])))
    write(K / "draw.csv", dcols, draw)

    ucols, uni = read(K / "universe.csv")
    for r in uni:
        if r["cell"] in coding["universe"]:
            r.update({k: str(v) for k, v in coding["universe"][r["cell"]].items()})
    write(K / "universe.csv", ucols, uni)

    pcols, panel = read(K / "ref_panel.csv")
    for r in panel:
        u = coding["ref_panel"].get(f'{r["series_id"]}|{r["decade"]}')
        if u:
            r.update(u)
    write(K / "ref_panel.csv", pcols, panel)
    print(f"works +{aw}, claims +{ac}, draw rows {len(draw)}")


if __name__ == "__main__":
    main()
