"""Validate the data files against datapackage.json.

Usage: python3 scripts/validate.py [--report data/validation_report.md]

Checks every resource in datapackage.json:
  errors   - header (missing or unknown columns), required, unique, enum, pattern, integer type, primary keys,
             foreign keys (standard `foreignKeys` and `x-references` with severity "error"), list items against
             `x-itemEnum`, line endings and the UTF-8 encoding.
  warnings - the `x-warn` rules (what the data should meet but does not yet) and `x-references` with severity
             "warning".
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
