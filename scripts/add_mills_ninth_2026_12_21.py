"""Mills's ninth (21 December 2026, Wikipedia sub-project close). Charles Mills, History of the Crusades (1820),
calls the Tunis-and-Edward expedition 'the ninth and last great transmarine expedition' in a footnote to ch. VI.
English Wikipedia credited Mills with a count of nine until October 2019 (notes/findings/2026-11-wikipedia-numbering.md).
Claim c09751 (range c09751-c09799). Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, WID, CID = "2026-12-21", "Claude", "1820-charles-mills", "c09751"
TAG = "[2026-12-21 WP]"
NOTE = (f" | {TAG} Vol. 2, ch. VI, footnote: 'Like the two preceding Crusades, the ninth and last great transmarine expedition "
        "was partly composed of Englishmen and partly of Frenchmen' (1820 text in.ernet.dli.2015.110073 and 1821 "
        "historyofcrusade02milluoft agree; OCR, page images not viewed). The chapter covers Louis IX's Tunis crusade and "
        "Prince Edward's, so Mills's series runs to nine: H6 4, C 5, D+F 6, B 7, L1 8, Tunis/Edward 9. English Wikipedia's "
        "deleted 2019 sentence (nine 'used in 1820 by historian Charles Mills') is right about the total and wrong about the "
        "slots: Mills's nine is not Wikipedia's.")


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


wc, works = read(DATA / "works.csv")
for w in works:
    if w["work_id"] == WID and TAG not in w["notes"]:
        w["numbering_shorthand"] = "H6 4, C 5, D+F 6, B 7, L1 8, L2+E 9 ('ninth and last', footnote)"
        w["E"], w["highest_ordinal"] = "9", "9"
        w["notes"] += NOTE
write(DATA / "works.csv", wc, works)
cc, claims = read(DATA / "claims.csv")
if CID not in {c["claim_id"] for c in claims}:
    c = {k: "" for k in cc}
    c.update(claim_id=CID, work_id=WID, count="main", referent_id="E", claim_type="ordinal", ordinal="9", label="last",
             phrase="Like the two preceding Crusades, the ninth and last great transmarine expedition was partly composed of Englishmen and partly of Frenchmen",
             locator="vol. 2, ch. VI, footnote (archive.org in.ernet.dli.2015.110073 and historyofcrusade02milluoft, djvu text)",
             evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER,
             notes="Chapter VI is 'The last crusade' (Tunis and Prince Edward); coded on E (Edward), the expedition the footnote describes as English and French; Tunis is told in the same chapter. Complements c00173 (chapter title 'THE LAST CRUSADE', unnumbered).")
    claims.append(c)
write(DATA / "claims.csv", cc, claims)
print("ok")
