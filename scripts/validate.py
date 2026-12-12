"""Validate the data files against datapackage.json.

Usage: python3 scripts/validate.py [--report data/validation_report.md]

Checks every resource in datapackage.json:
  errors   - header (missing or unknown columns), required, unique, enum, pattern, integer type, primary keys,
             foreign keys (standard `foreignKeys` and `x-references` with severity "error"), list items against
             `x-itemEnum`, line endings and the UTF-8 encoding.
  warnings - the `x-warn` rules (what the data should meet but does not yet) and `x-references` with severity
             "warning".
  claims   - row rules for data/claims.csv that one column cannot express (see check_claims), and the
             consistency of works.enumerates and works.highest_ordinal with the claims.
Exits 1 if there is any error, 0 otherwise. Standard library only. MIT License.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    raw = (ROOT / path).read_bytes()
    issues = []
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return None, None, [("error", "encoding", f"not UTF-8: {e}")]
    crlf, lf = text.count("\r\n"), text.count("\n") - text.count("\r\n")
    if crlf and lf:
        issues.append(("error", "line endings", f"mixed: {crlf} CRLF and {lf} LF"))
    rows = list(csv.DictReader(text.splitlines()))
    header = next(csv.reader(text.splitlines()[:1]), [])
    return header, rows, issues


def values(field, cell):
    if field.get("type") == "list":
        return [v.strip() for v in cell.split(field.get("delimiter", ";")) if v.strip()]
    return [cell] if cell != "" else []


def check_rules(rules, field, rows, sev, out, label):
    name = field["name"]
    for i, r in enumerate(rows, start=2):
        cell = r.get(name, "")
        if rules.get("required") and cell.strip() == "":
            out.append((sev, f"{label}.{name}: required", f"line {i} ({first(r)}) is blank"))
            continue
        for v in values(field, cell):
            if "enum" in rules and v not in rules["enum"]:
                out.append((sev, f"{label}.{name}: not in vocabulary", f"line {i} ({first(r)}): {v!r}"))
            if "pattern" in rules and not re.search(rules["pattern"], v):
                out.append((sev, f"{label}.{name}: pattern {rules['pattern']}", f"line {i} ({first(r)}): {v!r}"))
    if rules.get("unique"):
        c = Counter(r.get(name, "") for r in rows if r.get(name, ""))
        for v, n in c.items():
            if n > 1:
                out.append((sev, f"{label}.{name}: not unique", f"{v!r} occurs {n} times"))


def check_claims(tables, out):
    """Row rules for claims.csv, and works fields that must agree with it."""
    claims, works = tables.get("claims"), {w["work_id"]: w for w in tables.get("works", [])}
    if claims is None:
        return
    seen = Counter()
    for i, c in enumerate(claims, start=2):
        t, lab = c["claim_type"], f"line {i} ({c['claim_id']})"
        if t in ("ordinal", "total", "unread", "relative") and not c["ordinal"]:
            out.append(("error", "claims: ordinal required for ordinal, total, unread and relative claims", lab))
        if t in ("unnumbered", "absent") and c["ordinal"]:
            out.append(("error", "claims: no ordinal on unnumbered or absent claims", lab))
        if t in ("ordinal", "relative") and not (c["expedition_id"] or c["referent_text"]):
            out.append(("error", "claims: an ordinal or relative claim needs expedition_id or referent_text", lab))
        if t in ("unnumbered", "absent", "included") and not c["expedition_id"]:
            out.append(("error", "claims: unnumbered, absent and included claims need expedition_id", lab))
        if t == "included" and not c["shared_with"]:
            out.append(("error", "claims: an included claim names its container in shared_with", lab))
        if t == "total" and c["expedition_id"]:
            out.append(("error", "claims: a total claim has no expedition_id", lab))
        if c["evidence_scope"] == "claim" and not (c["phrase"] or c["locator"]):
            out.append(("error", "claims: evidence_scope claim needs a phrase or locator", lab))
        seen[(c["work_id"], c["count"], c["expedition_id"], c["referent_text"], t, c["ordinal"])] += 1
    for k, n in seen.items():
        if n > 1:
            out.append(("error", "claims: duplicate claim", f"{k} occurs {n} times"))
    main, anyc = defaultdict(list), defaultdict(list)
    for c in claims:
        if c["claim_type"] == "ordinal":
            anyc[c["work_id"]].append(int(c["ordinal"]))
            if c["count"] == "main":
                main[c["work_id"]].append(int(c["ordinal"]))
    for wid, w in works.items():
        n = main.get(wid, [])
        # "the first crusade" alone is a name, not a count (Strand A coded such books enumerates = no)
        if w["enumerates"] == "no" and any(o > 1 for o in n):
            out.append(("warning", "works.enumerates: 'no' but the work has ordinal claims above the first", wid))
        if w["enumerates"] in ("yes", "partial") and not anyc.get(wid):
            out.append(("warning", "works.enumerates: yes/partial but no ordinal claim", wid))
        h = w["highest_ordinal"]
        if n and h.isdigit() and int(h) < max(n):
            out.append(("warning", "works.highest_ordinal: below the highest ordinal claim", f"{wid}: {h} < {max(n)}"))


def check_links(tables, out):
    """citations: exactly one target; stemma: some parent information."""
    for i, c in enumerate(tables.get("citations", []), start=2):
        if bool(c["cited_work_id"]) == bool(c["cited_agent_id"]):
            out.append(("error", "citations: exactly one of cited_work_id and cited_agent_id", f"line {i}"))
    for i, s in enumerate(tables.get("stemma", []), start=2):
        if not (s["parent_work_id"] or s["parent_agent_id"] or s["parent_text"]):
            out.append(("error", "stemma: a row needs a parent id or parent_text", f"line {i}"))


def first(r):
    return next(iter(r.values()), "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default=None)
    args = ap.parse_args()
    dp = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    tables, out = {}, []
    for res in dp["resources"]:
        header, rows, issues = load(res["path"])
        label = res["name"]
        out += [(s, f"{label}: {k}", m) for s, k, m in issues]
        if rows is None:
            continue
        tables[label] = rows
        names = [f["name"] for f in res["schema"]["fields"]]
        for n in names:
            if n not in header:
                out.append(("error", f"{label}: missing column", n))
        for n in header:
            if n not in names:
                out.append(("error", f"{label}: column not in schema", n))
        if [n for n in header if n in names] != [n for n in names if n in header]:
            out.append(("error", f"{label}: column order differs from the schema", ", ".join(header)))
        for f in res["schema"]["fields"]:
            check_rules(f.get("constraints", {}), f, rows, "error", out, label)
            check_rules(f.get("x-warn", {}), f, rows, "warning", out, label)
            if "x-itemEnum" in f:
                check_rules({"enum": f["x-itemEnum"]}, f, rows, "error", out, label)
            if f.get("type") == "integer":
                for i, r in enumerate(rows, start=2):
                    v = r.get(f["name"], "")
                    if v and not re.fullmatch(r"-?\d+", v):
                        out.append(("error", f"{label}.{f['name']}: not an integer", f"line {i} ({first(r)}): {v!r}"))
        pk = res["schema"].get("primaryKey")
        if pk:
            c = Counter(r[pk] for r in rows)
            for v, n in c.items():
                if n > 1 or v == "":
                    out.append(("error", f"{label}: primary key {pk}", f"{v!r} occurs {n} times"))
    # foreign keys
    for res in dp["resources"]:
        label, rows = res["name"], tables.get(res["name"])
        if rows is None:
            continue
        refs = [(fk["fields"], fk["reference"]["resource"], fk["reference"]["fields"], "error", False)
                for fk in res["schema"].get("foreignKeys", [])]
        for f in res["schema"]["fields"]:
            if "x-references" in f:
                x = f["x-references"]
                refs.append((f["name"], x["resource"], x["field"], x.get("severity", "error"), f.get("type") == "list"))
        for fld, rres, rfld, sev, is_list in refs:
            target = {r[rfld] for r in tables.get(rres, [])}
            if rres == "works":   # old ids resolve through alt_ids and reconciliation/id_map.csv
                for r in tables["works"]:
                    target |= {a.strip() for a in r["alt_ids"].split(";") if a.strip()}
                target |= {r["old_id"] for r in tables.get("id_map", [])}
            for i, r in enumerate(rows, start=2):
                cell = r.get(fld, "")
                for v in (values({"type": "list"}, cell) if is_list else ([cell] if cell else [])):
                    if v not in target:
                        out.append((sev, f"{label}.{fld}: does not resolve to {rres}.{rfld}", f"line {i}: {v!r}"))
    check_claims(tables, out)
    check_links(tables, out)
    # report
    errs = [o for o in out if o[0] == "error"]
    warns = [o for o in out if o[0] == "warning"]
    by = defaultdict(list)
    for s, k, m in out:
        by[(s, k)].append(m)
    lines = ["# Validation report", "",
             f"`python3 scripts/validate.py` against `datapackage.json` ({len(dp['resources'])} resources). "
             f"**{len(errs)} errors, {len(warns)} warnings.** Errors fail the check; warnings are known debts.", ""]
    for sev in ("error", "warning"):
        keys = sorted(k for s, k in by if s == sev)
        lines += [f"## {sev.capitalize()}s ({sum(len(by[(sev, k)]) for k in keys)})", ""]
        if not keys:
            lines += ["None.", ""]
        for k in keys:
            ms = by[(sev, k)]
            lines.append(f"- **{k}**: {len(ms)}. " + "; ".join(ms[:4]) + (" …" if len(ms) > 4 else ""))
        lines.append("")
    text = "\n".join(lines)
    if args.report:
        (ROOT / args.report).write_text(text, encoding="utf-8")
    print(f"{len(errs)} errors, {len(warns)} warnings")
    for s, k in sorted(by):
        print(f"  {s:7} {len(by[(s, k)]):4}  {k}")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
