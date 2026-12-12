"""Assemble data/strand_f/sweep_hits.csv from the raw sweep lists in data/strand_f/sweep_raw/ (Strand F, Session 0).

EarlyPrint (EEBO-TCP keyed text), DTA (keyed text) and archive.org (OCR control). Statuses: archive.org rows carry the
light triage made from the snippet (other_referent, no_crusade, misdated, known); every crusade-context row is
'untriaged' until read in context (Session 4), except the rows already read in Session 0 (TRIAGE below).
Rerunnable; overwrites sweep_hits.csv. MIT License.
"""
import csv
from pathlib import Path

SF = Path(__file__).resolve().parents[1] / "data" / "strand_f"
COLS = ["corpus", "family", "query", "identifier", "year", "author", "title", "snippet", "status", "work_id", "note"]
# EarlyPrint and DTA rows read in context in Session 0 (status) or recognizably outside the question
TRIAGE = {
    "A05310": ("untriaged", "read in context (3 ordinals: second journey, second universal passage, third general voyage); a start-node candidate (FN09); English translation of Lemaire de Belges"),
    "A19602": ("untriaged", "read in context (first to fourth expeditions, keyed to popes, 1101 second); start-node candidate (FN10); English translation of Crespin"),
    "A00580": ("untriaged", "read in context (second, third, fourth voyages to the Holy Land, French; fourth 1198); start-node candidate (FN11); English translation of Favyn 1620"),
    "A07363": ("untriaged", "read in context (Lateran IV 'the fifth expedition made by publike decree'); FN12; English translation of Mayerne Turquet"),
    "A01342": ("known", "Fuller 1639"), "A40669": ("known", "Fuller 1647"),
}
OTHER = ("Antiochus", "St Paul", "Bible", "Gospel", "Don Quixote", "Roman", "Punic", "devotional", "play", "Turks", "Ottoman", "Bosnia",
         "Jacob", "Canaan", "acres", "scripture", "coin", "sugar", "oath", "Semiramis", "Welsh", "Egypt", "Philip the 2d", "Sixtus", "indulgences", "France)", "Maryland", "days journey", "saint's life")


def tsv(name):
    with open(SF / "sweep_raw" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


rows = []
for h in tsv("earlyprint_hits.tsv"):
    st, note = TRIAGE.get(h["id"], ("untriaged", ""))
    if h["id"] not in TRIAGE and h["kwic"].startswith("(") and any(o in h["kwic"] for o in OTHER):
        st = "other_referent" if not any(w in h["kwic"] for w in ("coin", "sugar", "oath", "devotional", "play", "Don Quixote", "scripture", "Gospel", "acres", "days journey", "saint's life", "indulgences")) else "no_crusade"
    rows.append(dict(corpus="EarlyPrint (EEBO-TCP)", family=h["family"], query="see sweep_raw/earlyprint_queries.tsv", identifier=h["id"], year=h["year"],
                     title=h["title"], snippet=h["kwic"], status=st, note=note))
for h in tsv("dta_hits.tsv"):
    st = "no_crusade" if any(w in h["kwic"] for w in ("botany", "devotional", "not a crusade")) else ("other_referent" if "Hungary" in h["kwic"] or "Corsaren" in h["kwic"] else "untriaged")
    rows.append(dict(corpus="DTA", family=h["family"], query="see data/search_log.csv (DTA, 8 Dec 2026)", identifier=h["id"], year=h["year"], title=h["title"],
                     snippet=h["kwic"], status=st))
for h in tsv("archiveorg_hits.tsv"):
    rows.append(dict(corpus="archive.org full text (OCR)", family=h["family"], query="see sweep_raw/archiveorg_queries.txt", identifier=h["id"], year=h["year"],
                     author=h["creator"], title=h["title"], snippet=h["snippet"], status=h["status"]))
with open(SF / "sweep_hits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in COLS})
from collections import Counter
print(len(rows), Counter(r["status"] for r in rows))
