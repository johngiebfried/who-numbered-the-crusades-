"""Strand F, 9 December 2026 (fifth part): Session 5 gap-fill of the papal-history frame (Illescas, two more Platina printings), sweep item A05310 resolved.
Same layout as add_strand_f_2026_12_09d.py. Rerunnable. MIT License."""
import csv
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "data"; SF = DATA / "strand_f"
ia = lambda i: f"https://archive.org/details/{i}"
def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f); return r.fieldnames, list(r)
def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
NEG = dict(enumerates="no", scheme_family="none", signature_match="no", verification_level="full_text", title_page_checked="no", research_pass="strand_f", census_frame="f_papal", genre="Church history", how_verified="archive.org djvu text (browser), ordinal scan (ordScan) at OCR level")
NEGS = [
 ("sf-1578-illescas-historia-pontifical", "Gonzalo de Illescas, Historia pontifical y catholica, part 1 (Salamanca 1578; part 2 Barcelona 1613, 1652)", "Gonzalo de Illescas", "1578", "Spanish", "Spain", "historiapontific00ille",
  "Weak negative: Spanish OCR with long s is poor. Three ordinal-plus-jornada hits in part 1 and five in part 2 are Frederick II's vow of a 'jornada' to Jerusalem and Italian-war 'jornadas', not a series of crusades; no 'cruzada' or 'passage' is numbered."),
 ("sf-1530-platina-vita-moribus", "Platina, De vita et moribus summorum pontificum (1530)", "Bartolomeo Platina", "1530", "Latin", "Italy", "bub_gb_l9IOvfCVVa8C",
  "One ordinal near 'expeditio' (Rudolf's promised 'expeditio pro terra sancta'), not a crusade count."),
 ("sf-1540-platina-vitis-gestis", "Platina, De vitis ac gestis summorum pontificum (1540)", "Bartolomeo Platina", "1540", "Latin", "Italy", "bub_gb_yC2IsGhJtqYC", "No ordinal near any unit noun."),
]
wc, works = read(DATA / "works.csv"); have = {w["work_id"] for w in works}
for wid, lab, au, yr, lang, tr, iid, note in NEGS:
    if wid not in have:
        d = dict(work_id=wid, label=lab, author=au, year_label=yr, year_sort=yr, language=lang, tradition=tr, url=ia(iid), notes=note, **NEG)
        works.append({c: d.get(c, "") for c in wc})
write(DATA / "works.csv", wc, works)
fc, fr = read(SF / "frame.csv")
for r in fr:
    m = {"FP10": ("read", "sf-1578-illescas-historia-pontifical"), "FP16": ("read", "sf-1530-platina-vita-moribus"), "FP17": ("read", "sf-1540-platina-vitis-gestis")}.get(r["frame_id"])
    if m and "[2026-12-09e]" not in r["notes"]:
        r["status"] = m[0]; r["existing_work_ids"] = ";".join(x for x in (r["existing_work_ids"].split(";") + [m[1]]) if x)
        r["notes"] = (r["notes"] + " | " if r["notes"] else "") + "[2026-12-09e] Session 5 gap-fill: negative at OCR level" + ("; weak (OCR poor)" if r["frame_id"] == "FP10" else "")
    if r["frame_id"] in ("FP30", "FP31", "FP32", "FP33") and "[2026-12-09e]" not in r["notes"]:
        r["status"] = "not_reached"; r["notes"] = (r["notes"] + " | " if r["notes"] else "") + "[2026-12-09e] not found on archive.org (title and author queries); BnF catalog item, Gallica not reached"
write(SF / "frame.csv", fc, fr)
hc, hits = read(SF / "sweep_hits.csv")
for h in hits:
    if h["identifier"] == "A05310" and "[2026-12-09e]" not in h["note"]:
        h["status"] = "known"; h["work_id"] = "sf-1539-lemaire-abbreuyacyon"; h["note"] += " | [2026-12-09e] this is the English Lemaire already coded as sf-1539-lemaire-abbreuyacyon ('the seconde passage vnyuersall', 'the thyrde generall viage'); 'as Platyne sayth' is Lemaire's own citation (Platina numbers nothing)"
write(SF / "sweep_hits.csv", hc, hits)
