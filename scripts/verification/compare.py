"""Compare the blind recode (data/verification/2026-12-19/recode.txt) with the
existing record and report agreement. Read-only on data/works.csv and
data/claims.csv: nothing in the record is changed.

Outputs (in data/verification/2026-12-19/):
  recode.csv          the recode parsed into one row per work
  agreement.csv       per-field n, percent agreement, Cohen's kappa (overall and by stratum)
  disagreements.csv   one row per work x field where the two codings differ

Fields compared, for works the second coder reached (route ocr_text or page_image):
  slots E1 E2 E3 H6 C D F B L1 L2 E: the main-count ordinal for each standard
    referent (bundle claims count for every member, as in derive_from_claims.py);
    anything else (unnumbered, absent, not mentioned) = "-"
  total: main-count stated total, "-" if none
  enumerates, highest_ordinal, scheme_family, signature_match
  (blank scheme_family is read as "none", blank signature_match as "no")
  claims_exact: whether the whole set of main ordinal slot codes matches
  core_exact: the same for H6..E only (the slot columns of works.csv)
"""
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/verification/2026-12-19"
SLOTS = ["E1", "E2", "E3", "H6", "C", "D", "F", "B", "L1", "L2", "E"]
CORE = SLOTS[3:]  # the slot columns of works.csv; the record codes E1-E3 only sporadically
WORK_FIELDS = ["enumerates", "highest_ordinal", "scheme_family", "signature_match"]
REACHED = {"ocr_text", "page_image", "transcription", "snippet"}  # snippet = search-snippet recode (archive.org fts, Google Books)


def parse_recode():
    rows = []
    for line in open(D / "recode.txt", encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.rstrip("\n").split("|")]
        parts += [""] * (8 - len(parts))
        wid, route, enum, high, scheme, sig, claims = parts[:7]
        note = " | ".join(parts[7:]).strip(" |")
        slots = {s: "-" for s in SLOTS}
        total = "-"
        last = ""
        for tok in [t.strip() for t in claims.split(";") if t.strip()]:
            if re.match(r"^(alt2?|rep|aside):", tok):
                continue  # non-main counts are not compared slot by slot
            m = re.match(r"^([A-Z0-9+]+)=(\d+)(!?)$", tok)
            if not m:
                continue
            refs, n, bang = m.group(1), m.group(2), m.group(3)
            if refs == "T":
                total = n
                continue
            for r in refs.split("+"):
                if r in slots:
                    slots[r] = n
            if bang:
                last = refs
        rows.append(dict(work_id=wid, route=route, enumerates=enum, highest_ordinal=high,
                         scheme_family=scheme, signature_match=sig, total=total,
                         last_label=last, claims=claims, note=note, **slots))
    return rows


def existing_codes():
    works = {w["work_id"]: w for w in csv.DictReader(open(ROOT / "data/works.csv", encoding="utf-8"))}
    ex = defaultdict(lambda: dict({s: "-" for s in SLOTS}, total="-"))
    for c in csv.DictReader(open(ROOT / "data/claims.csv", encoding="utf-8")):
        if c["count"] != "main":
            continue
        e = ex[c["work_id"]]
        if c["claim_type"] == "total" and c["ordinal"]:
            e["total"] = c["ordinal"]
        if c["claim_type"] != "ordinal" or not c["ordinal"]:
            continue
        members = [c["referent_id"]] + [m for m in c["shared_with"].split(";") if m]
        for r in members:
            if r in SLOTS:
                # keep the first ordinal seen; a second one is logged as a note by validate.py
                if e[r] == "-":
                    e[r] = c["ordinal"]
    return works, ex


def norm(field, v):
    v = (v or "").strip()
    if field == "scheme_family" and v == "":
        return "none"
    if field == "signature_match" and v == "":
        return "no"
    if field == "highest_ordinal" and v == "":
        return "-"
    return v or "-"


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None, None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    k = None if pe == 1 else (po - pe) / (1 - pe)
    return po, k


def main():
    rec = parse_recode()
    works, ex = existing_codes()
    sample = {r["work_id"]: r for r in csv.DictReader(open(D / "sample.csv", encoding="utf-8"))}
    missing = [r["work_id"] for r in rec if r["work_id"] not in works]
    if missing:
        sys.exit(f"recoded work ids not in works.csv: {missing}")

    with open(D / "recode.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["work_id", "stratum", "route", "enumerates", "highest_ordinal", "scheme_family",
                "signature_match", "total", "last_label"] + SLOTS + ["claims", "note"]
        w = csv.DictWriter(f, cols)
        w.writeheader()
        for r in rec:
            w.writerow(dict({k: r.get(k, "") for k in cols}, stratum=sample[r["work_id"]]["stratum"]))

    fields = SLOTS + ["total"] + WORK_FIELDS + ["claims_exact", "core_exact"]
    pairs = defaultdict(list)          # (field, stratum or ALL) -> [(existing, recode)]
    dis = []
    reached = [r for r in rec if r["route"] in REACHED]
    for r in reached:
        wid, st = r["work_id"], sample[r["work_id"]]["stratum"]
        e = dict(ex[wid])
        for f_ in WORK_FIELDS:
            e[f_] = works[wid][f_]
        e_set = tuple(f"{s}={e[s]}" for s in SLOTS if e[s] != "-")
        r_set = tuple(f"{s}={r[s]}" for s in SLOTS if r[s] != "-")
        for f_ in fields:
            if f_ in ("claims_exact", "core_exact"):
                keep = SLOTS if f_ == "claims_exact" else CORE
                a = ";".join(x for x in e_set if x.split("=")[0] in keep) or "-"
                b = ";".join(x for x in r_set if x.split("=")[0] in keep) or "-"
                pair = ("x", "x") if a == b else ("x", "y")
            else:
                a, b = norm(f_, e.get(f_)), norm(f_, r.get(f_))
                pair = (a, b)
            for key in ("ALL", st):
                pairs[(f_, key)].append(pair)
            if a != b:
                dis.append(dict(work_id=wid, stratum=st, route=r["route"], field=f_,
                                existing=a, recode=b, recode_note=r["note"][:400],
                                adjudication=""))

    # work-level breakdown of the slot codes: same slot coded with different
    # ordinals (conflict), coded only in the record, coded only in the recode
    with open(D / "work_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["work_id", "stratum", "core_conflict", "core_record_only", "core_recode_only",
                    "e123_record_only", "e123_recode_only", "e123_conflict"])
        for r in reached:
            wid = r["work_id"]
            e = ex[wid]
            def cls(keys):
                conf = [f"{k}:{e[k]}/{r[k]}" for k in keys if e[k] != "-" and r[k] != "-" and e[k] != r[k]]
                ro = [f"{k}={e[k]}" for k in keys if e[k] != "-" and r[k] == "-"]
                no = [f"{k}={r[k]}" for k in keys if e[k] == "-" and r[k] != "-"]
                return conf, ro, no
            c1, r1, n1 = cls(CORE)
            c2, r2, n2 = cls(SLOTS[:3])
            w.writerow([wid, sample[wid]["stratum"], ";".join(c1), ";".join(r1), ";".join(n1),
                        ";".join(r2), ";".join(n2), ";".join(c2)])

    with open(D / "agreement.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["field", "stratum", "n", "agree", "percent_agreement", "cohen_kappa"])
        for f_ in fields:
            for key in ["ALL"] + sorted({k for (ff, k) in pairs if ff == f_ and k != "ALL"}):
                p = pairs[(f_, key)]
                po, k = kappa(p)
                if f_ in ("claims_exact", "core_exact"):
                    k = None  # kappa is not meaningful for an exact-match indicator
                w.writerow([f_, key, len(p), sum(a == b for a, b in p),
                            f"{100 * po:.1f}", "" if k is None else f"{k:.3f}"])

    # category of each difference, and manual verdicts from adjudication.csv
    # (keyed by work_id and field; field "*" covers every field of the work)
    adj = {}
    if (D / "adjudication.csv").exists():
        for a in csv.DictReader(open(D / "adjudication.csv", encoding="utf-8")):
            adj[(a["work_id"], a["field"])] = a["verdict"]
    for d in dis:
        f_, a, b = d["field"], d["existing"], d["recode"]
        if f_ in ("E1", "E2", "E3") and a == "-":
            cat = "e123_coverage"
        elif f_ in SLOTS or f_ == "total":
            cat = "recode_found_more" if a == "-" else "record_only" if b == "-" else "conflict"
        elif f_ in ("claims_exact", "core_exact"):
            cat = "summary"
        else:
            cat = "work_field"
        d["category"] = cat
        d["adjudication"] = adj.get((d["work_id"], f_)) or adj.get((d["work_id"], "*"), "")
    with open(D / "disagreements.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["work_id", "stratum", "route", "field", "category", "existing",
                               "recode", "adjudication", "recode_note"])
        w.writeheader()
        w.writerows(dis)

    routes = Counter(r["route"] for r in rec)
    print(f"sample {len(rec)} works; routes {dict(routes)}; compared {len(reached)}; "
          f"{len(dis)} field disagreements in {len({d['work_id'] for d in dis})} works")


if __name__ == "__main__":
    main()
