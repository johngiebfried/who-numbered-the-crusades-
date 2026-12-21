"""Strand K session 2 (20 December 2026): the k_school draw, coded.
Protocol: notes/strand-k-protocol.md. Findings: notes/findings/2026-12-19-strand-k-session-1.md (section 3 onward).

Inputs written by hand from the browser run of scripts/browser/strand_k_draw.js:
  data/strand_k/draw.csv           every examined item (rank, status, screening decision, work_id)
  scripts/strand_k_coding.json     the coded books: work rows and claims

Adds work rows (research_pass=strand_k, census_frame=k_school, ids rk-<year>-<slug>) and claims (c07001+).
A drawn book already in works.csv gets k_school added to its census_frame and no new row; "updates" in the
JSON may also change fields of such a row (where the full text corrected an earlier snippet coding) and append a
dated note.
Rerunnable: rows and claims already present are skipped. Then run derive_from_claims.py, make_datapackage.py,
validate.py and strand_k_rates.py. MIT License.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TODAY, CODER = "2026-12-20", "Claude"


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
    coding = json.loads((ROOT / "scripts" / "strand_k_coding.json").read_text(encoding="utf-8"))
    wcols, works = read(DATA / "works.csv")
    ccols, claims = read(DATA / "claims.csv")
    have_w = {w["work_id"]: w for w in works}
    have_c = {c["claim_id"] for c in claims}
    added_w = added_c = 0
    for item in coding["works"]:
        wid = item["work_id"]
        if wid in have_w:
            w = have_w[wid]
            if "k_school" not in w["census_frame"]:
                w["census_frame"] = (w["census_frame"] + ";" if w["census_frame"] else "") + "k_school"
            continue
        row = {c: "" for c in wcols}
        row.update(research_pass="strand_k", census_frame="k_school", genre="School", verification_level="full_text",
                   checked_on=TODAY)
        row.update({k: v for k, v in item.items() if k in wcols})
        works.append(row)
        have_w[wid] = row
        added_w += 1
    for u in coding.get("updates", []):
        w = have_w[u["work_id"]]
        if "k_school" not in w["census_frame"]:
            w["census_frame"] = (w["census_frame"] + ";" if w["census_frame"] else "") + "k_school"
        for k, v in u["fields"].items():
            w[k] = v
        if u["note"] and u["note"] not in w["notes"]:
            w["notes"] = (w["notes"] + " | " if w["notes"] else "") + u["note"]
    for cl in coding["claims"]:
        if cl["claim_id"] in have_c:
            continue
        row = {c: "" for c in ccols}
        row.update(count="main", evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER)
        row.update({k: v for k, v in cl.items() if k in ccols})
        claims.append(row)
        added_c += 1
    write(DATA / "works.csv", wcols, works)
    write(DATA / "claims.csv", ccols, claims)
    print(f"works +{added_w}, claims +{added_c}")


if __name__ == "__main__":
    main()
