"""12 December 2026: mechanical fixes for validation warnings in works.csv, before the merge of the PR stack.

Only fixes that need no research judgement:
- title_page_checked blank -> 'no' (rows from v1 and early strands; nobody recorded a title-page check);
- highest_ordinal with text -> the number, the text moved to notes;
- genre outside the vocabulary -> the nearest vocabulary term, the old value kept in notes;
- tradition 'Low Countries' -> 'Southern Netherlands' (Antwerp imprint);
- enumerates 'no' on a row with an ordinal claim above the first -> 'partial'.
The rest are listed by type in data/validation_report.md and the 12 Dec research-log entry. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TAG = "[2026-12-12 fix]"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def note(row, text):
    if text not in row["notes"]:
        row["notes"] = (row["notes"] + " | " if row["notes"] else "") + f"{TAG} {text}"


GENRE = {
    "Chronicle": "Chronology", "Universal chronicle": "Universal history", "Dissertation": "Scholarship", "Preface": "Other",
    "Church history (translation)": "Church history", "Source editions, monograph": "Scholarship", "National history": "History",
    "Source translation": "Scholarship", "Church history manual": "Church history", "Popular history (anthology)": "Popular history",
    "Reprint of EB11": "Reference",
}
HIGHEST = {"1 (first and last only)": "1", "7+": "7"}

cols, works = read(DATA / "works.csv")
_, claims = read(DATA / "claims.csv")
above_first = {c["work_id"] for c in claims if c["count"] == "main" and c["claim_type"] == "ordinal" and c["ordinal"].isdigit() and int(c["ordinal"]) > 1}
for w in works:
    if not w["title_page_checked"]:
        w["title_page_checked"] = "no"
    if w["highest_ordinal"] in HIGHEST:
        note(w, f"highest_ordinal was '{w['highest_ordinal']}'")
        w["highest_ordinal"] = HIGHEST[w["highest_ordinal"]]
    if w["genre"] in GENRE:
        note(w, f"genre was '{w['genre']}'")
        w["genre"] = GENRE[w["genre"]]
    if w["tradition"] == "Low Countries":
        w["tradition"] = "Southern Netherlands"
    if w["enumerates"] == "no" and w["work_id"] in above_first:
        note(w, "enumerates was 'no' though the row has an ordinal above the first")
        w["enumerates"] = "partial"
with open(DATA / "works.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    wr.writeheader()
    wr.writerows(works)
