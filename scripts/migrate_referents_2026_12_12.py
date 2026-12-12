"""Schema option 2: the referents layer (12 December 2026). Run once from the repo root on the main of 65661a1.

What it does (spec: notes/schema-rework-scope.md, "Option 2"):
  1. data/referents.csv      one row per thing a claim can point at. The thirteen expeditions keep their codes
                             (kind = standard); new referents get R-codes (R0001 ...).
  2. data/referent_links.csv comprises / part_of / overlaps / same_as between referents.
  3. claims.csv              expedition_id is renamed referent_id.
     - Bundles: every group of ordinal claims tied by shared_with (same work, count, ordinal) becomes ONE claim on
       an author_defined referent that `comprises` the members. The claim with the lowest id survives; the others
       are retired and listed in data/reconciliation/claim_merges.csv. Phrases, locators and notes of the retired
       claims are kept on the survivor. shared_with on the survivor lists all the comprised expeditions (kept one
       release as a check against referent_links; validate.py compares them).
     - referent_text: the identified values become event, unit or standard referents (hand-deduplicated in
       REFERENT_TEXT below). Unidentified values ("not identified", "unverified") keep referent_text and no referent.
     - Bare totals tagged [R:slots=none] point at a `series` referent with no links (which eight is unknown).
     - The note tags [R:comprises=...], [R:target=...] and [R:slots=none] are removed: the tables now hold them.
       [Q:] tags (qualifiers, option 1) and [W:] tags (witnesses, option 3) are left alone.
  4. strand_e/ and strand_f/ claim_loci.csv and claim_attrs.csv: rows of retired claims move to the survivor;
     exact duplicates are dropped.
Exceptions decided in code (listed for the author in the PR): the Gibbon Dublin index (c01477/c01478) is two
ordinals from one index entry, not a bundle, so its shared_with is cleared; Schoonebeek's Las Navas (c01438)
gets the existing code NAV. MIT License.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
EXP_ORDER = ["E1", "E2", "E3", "H6", "C", "CH", "NAV", "D", "F", "B", "L1", "L2", "E"]
WORDS = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth",
         9: "ninth", 10: "tenth"}
# theatre: where the expedition went (or was aimed); target: against whom
STD_THEATRE = {"E1": "levant", "E2": "levant", "E3": "levant", "H6": "levant", "C": "constantinople", "CH": "",
               "NAV": "iberia", "D": "egypt", "F": "levant", "B": "levant", "L1": "egypt", "L2": "tunis", "E": "levant"}
STD_TARGET = {k: "muslims" for k in EXP_ORDER} | {"C": "christians", "CH": ""}

# Non-bundle referents, hand-deduplicated from referent_text (12 Dec 2026). key -> row; claims -> key below.
NEW = {
    "1074": dict(kind="event", label="Gregory VII's planned expedition to the East", start="1074", end="1074",
                 theatre="levant", target="muslims", notes="Planned, not launched"),
    "1101": dict(kind="event", label="Crusade of 1101", start="1101", end="1101", theatre="levant", target="muslims",
                 notes="The 'arrière-croisade'; destroyed in Anatolia"),
    "1107": dict(kind="event", label="Bohemond's expedition of 1107", start="1107", end="1108", theatre="balkans",
                 target="christians", notes="Against Byzantium (Dyrrachium)"),
    "barbarossa": dict(kind="unit", label="Frederick Barbarossa's expedition", start="1189", end="1190",
                       theatre="levant", target="muslims", notes="The German part of the Third Crusade"),
    "richard-philip": dict(kind="unit", label="Richard I and Philip II's expedition", start="1190", end="1192",
                           theatre="levant", target="muslims",
                           notes="The Anglo-French part of the Third Crusade (Bizzarri dates it 1190-91)"),
    "albigensian": dict(kind="event", label="Albigensian crusade", start="1209", end="1229", theatre="languedoc",
                        target="heretics", notes="Against the Cathars ('Patarins' in Méhégan and Masson)"),
    "lyon-1274": dict(kind="event", label="Crusade projected at the Second Council of Lyons", start="1274",
                      end="1274", theatre="levant", target="muslims", notes="Projected, not launched"),
    "smyrna-1344": dict(kind="event", label="Crusade of 1344 (Smyrna)", start="1344", end="1344", theatre="aegean",
                        target="muslims", notes=""),
    "1353": dict(kind="event", label="Crusade of 1353", start="1353", end="1353", theatre="", target="",
                 notes="As given by Anderson 1944; not identified further"),
    "jurieu-8": dict(kind="series", label="Jurieu's eight crusades (not listed)", start="", end="", theatre="",
                     target="", defined_in="se-1685-jurieu-prejuges",
                     notes="Bare total; which eight is not stated (was [R:slots=none])"),
    "trevoux1704-8": dict(kind="series", label="Trévoux 1704's eight crusades (only the first named)", start="",
                          end="", theatre="", target="", defined_in="se-1704-trevoux",
                          notes="Bare total; the entry names only the first (was [R:slots=none])"),
}
REFERENT_TEXT = {  # claim_id -> key in NEW, or a standard code
    "c01565": "1074",
    **{c: "1101" for c in ["c00257", "c01279", "c01360", "c01376", "c01386", "c01395", "c01419", "c01515", "c01520",
                           "c01537", "c01539", "c01544", "c01561", "c01566"]},
    "c00001": "1107",
    "c01569": "barbarossa", "c01577": "barbarossa",
    **{c: "richard-philip" for c in ["c01346", "c01366", "c01445", "c01467", "c01570"]},
    **{c: "albigensian" for c in ["c00258", "c01414", "c01604", "c01608"]},
    "c00489": "lyon-1274", "c00862": "lyon-1274",
    "c01128": "smyrna-1344", "c01129": "1353",
    "c01438": "NAV",
    "c01625": "jurieu-8", "c01623": "trevoux1704-8",
}
LINKS_NEW = [("barbarossa", "part_of", "E3", ""), ("richard-philip", "part_of", "E3", "")]
NOT_BUNDLES = {"c01477", "c01478"}  # Gibbon Dublin index: "Fourth and fifth crusades, 138" is one entry, two ordinals
TAG = re.compile(r"\s*\[R:(comprises|target|slots)=[^\]]*\]\s*")


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def join(vals, sep):
    """Distinct non-blank values; a value contained in another is dropped (bundle members often quote overlapping
    stretches of one sentence)."""
    out = []
    for v in (x.strip() for x in vals):
        if not v or any(v in o for o in out):
            continue
        out = [o for o in out if o not in v] + [v]
    return sep.join(out)


def nth(n):
    n = int(n)
    return WORDS.get(n) or f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


ccols, claims = read(DATA / "claims.csv")
assert "expedition_id" in ccols, "already migrated"
_, exps = read(DATA / "expeditions.csv")
_, works = read(DATA / "works.csv")
W = {w["work_id"]: w for w in works}

ref_rows, links = [], []
for e in exps:
    ref_rows.append(dict(referent_id=e["expedition_id"], kind="standard", label=e["label"], start=e["start"],
                         end=e["end"], theatre=STD_THEATRE[e["expedition_id"]],
                         target=STD_TARGET[e["expedition_id"]], defined_in="", notes=""))
rid = {}
n = 0
for key, r in NEW.items():
    n += 1
    rid[key] = f"R{n:04d}"
    ref_rows.append(dict(referent_id=rid[key], defined_in=r.get("defined_in", ""),
                         **{k: v for k, v in r.items() if k != "defined_in"}))
for a, rel, b, note in LINKS_NEW:
    links.append(dict(referent_id=rid[a], relation=rel, other_id=b, notes=note))

# --- bundles
groups = defaultdict(list)
for c in claims:
    if c["claim_type"] == "ordinal" and c["shared_with"] and c["claim_id"] not in NOT_BUNDLES:
        groups[(c["work_id"], c["count"], c["ordinal"])].append(c)
retired, merges, problems = set(), [], []
for (wid, count, ordn), members in sorted(groups.items(), key=lambda kv: min(c["claim_id"] for c in kv[1])):
    members.sort(key=lambda c: c["claim_id"])
    exps_in = sorted({c["expedition_id"] for c in members}, key=EXP_ORDER.index)
    declared = set(exps_in)
    for c in members:
        declared |= set(c["shared_with"].split(";"))
        for m in re.findall(r"\[R:comprises=([^\]]*)\]", c["notes"]):
            if set(m.split("+")) != set(exps_in):
                problems.append(f"{c['claim_id']}: tag comprises={m} but the group is {'+'.join(exps_in)}")
    if declared != set(exps_in):
        problems.append(f"{wid} {ordn}: shared_with names {sorted(declared - set(exps_in))} with no claim")
    n += 1
    r = f"R{n:04d}"
    yrs = [int(x[k]) for x in exps if x["expedition_id"] in exps_in for k in ("start", "end")]
    ref_rows.append(dict(referent_id=r, kind="author_defined",
                         label=f"{nth(ordn)} crusade = {' + '.join(exps_in)}"
                               + ("" if count == "main" else f" ({count} count)"),
                         start=str(min(yrs)), end=str(max(yrs)), theatre="", target="", defined_in=wid,
                         notes=""))
    for e in exps_in:
        links.append(dict(referent_id=r, relation="comprises", other_id=e, notes=""))
    s = members[0]
    s["phrase"] = join([c["phrase"] for c in members], " … ")
    s["locator"] = join([c["locator"] for c in members], "; ")
    s["notes"] = join([TAG.sub(" ", c["notes"]).strip() for c in members], "; ")
    s["referent_text"] = join([c["referent_text"] for c in members], "; ")
    # evidence fields come from the best-evidenced member: claim-level evidence first, then the latest reading
    donor = max(members, key=lambda c: (c["evidence_scope"] == "claim", c["checked_on"]))
    for f in ("evidence_scope", "verification_level", "checked_on", "coder"):
        s[f] = donor[f]
    for f in ("verification_level", "label"):
        vals = {c[f] for c in members}
        if len(vals) > 1:
            problems.append(f"{s['claim_id']}: members differ on {f}: {sorted(vals)} (kept {s[f]!r})")
    s["expedition_id"] = r
    s["shared_with"] = ";".join(exps_in)
    for c in members[1:]:
        retired.add(c["claim_id"])
        merges.append(dict(retired_claim_id=c["claim_id"], claim_id=s["claim_id"], referent_id=r,
                           expedition_id=c["expedition_id"]))

# --- referent_text, series, NAV, Gibbon
for c in claims:
    k = REFERENT_TEXT.get(c["claim_id"])
    if k:
        assert not c["expedition_id"], c["claim_id"]
        c["expedition_id"] = k if k in EXP_ORDER else rid[k]
        if k in EXP_ORDER:
            c["notes"] = join([c["notes"], f"referent_text '{c['referent_text']}' mapped to {k} (12 Dec 2026)"], "; ")
            c["referent_text"] = ""
    if c["claim_id"] in NOT_BUNDLES:
        c["notes"] = join([c["notes"], f"shared_with {c['shared_with']} cleared 12 Dec 2026: one index entry gives "
                                       "two ordinals, not one ordinal to two expeditions"], "; ")
        c["shared_with"] = ""
    if c["claim_id"] not in retired:
        c["notes"] = TAG.sub(" ", c["notes"]).strip()
left = [c["claim_id"] for c in claims if c["claim_id"] not in retired and re.search(r"\[R:", c["notes"])]
assert not left, left

out = [c for c in claims if c["claim_id"] not in retired]
cols = ["referent_id" if x == "expedition_id" else x for x in ccols]
for c in out:
    c["referent_id"] = c.pop("expedition_id")
write(DATA / "claims.csv", cols, out)
write(DATA / "referents.csv", ["referent_id", "kind", "label", "start", "end", "theatre", "target", "defined_in",
                               "notes"], ref_rows)
write(DATA / "referent_links.csv", ["referent_id", "relation", "other_id", "notes"], links)
write(DATA / "reconciliation" / "claim_merges.csv", ["retired_claim_id", "claim_id", "referent_id", "expedition_id"],
      merges)

# --- companion tables
to = {m["retired_claim_id"]: m["claim_id"] for m in merges}
for p in [DATA / "strand_e" / "claim_loci.csv", DATA / "strand_e" / "claim_attrs.csv",
          DATA / "strand_f" / "claim_loci.csv", DATA / "strand_f" / "claim_attrs.csv"]:
    cols_, rows = read(p)
    seen, keep = set(), []
    for r in rows:
        r["claim_id"] = to.get(r["claim_id"], r["claim_id"])
        k = tuple(r.values())
        if k in seen:
            continue
        seen.add(k)
        keep.append(r)
    if p.name == "claim_attrs.csv":   # one row per claim
        by = defaultdict(list)
        for r in keep:
            by[r["claim_id"]].append(r)
        for cid, rs in by.items():
            if len(rs) > 1:
                problems.append(f"{p.relative_to(ROOT)} {cid}: attrs differ after merge {[tuple(r.values()) for r in rs]}"
                                f"; kept the first")
        keep = [rs[0] for rs in by.values()]
    write(p, cols_, keep)

print(f"{len(claims)} claims -> {len(out)} ({len(retired)} retired into {len(groups)} bundle claims); "
      f"{len(ref_rows)} referents, {len(links)} links")
for p in problems:
    print("CHECK", p)
