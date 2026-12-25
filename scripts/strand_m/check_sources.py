"""Check every row of works_ve.csv, other_counts.csv and
all_crusades.csv against its source.

1. Wording: the quoted words must occur in the source (long s, accents and
   line-break hyphens are ignored; old OCR gets an approximate match).
2. Silences: a text coded without a number must hold no "fourth/fifth crusade".

Run from this folder: python3 check_sources.py
Sources are cached under $STRAND_M_CACHE (default ./.strand_m_cache).
"""
import csv
import difflib
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import lib

DATA = Path(__file__).resolve().parents[2] / "data" / "strand_m"
SILENT = {"no_crusade_noun", "crusade_unnumbered", "counted_not_a_crusade"}
ORDINAL = re.compile(
    r"(?:quarta|quinta|(?<!\w)iv|(?<!\w)v\.) ?(?:generale |gran )?croc[ij]at"
    r"|crociata (?:quarta|quinta)")


def ia_text(identifier):
    text = lib.ia(identifier)
    text = re.sub(r"(\w)[-¬]\s*\n\s*(\w)", r"\1\2", text)
    return re.sub(r"\s+", " ", text)


def normal(text, keep_dots=False):
    text = unicodedata.normalize("NFKD", text.lower().replace("ſ", "s"))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^\w.]+|_+" if keep_dots else r"[\W_]+", " ", text).strip()


def fold(text):
    """Merge letters that early type and OCR confuse."""
    return re.sub(r"[fſ]", "s", normal(text)).replace("v", "u").replace("j", "i")


def ia_match(identifier, wording, locator):
    text, target = fold(ia_text(identifier)), fold(wording)
    if target in text:
        return "exact", text.index(target) / len(text)
    best = (0.0, 0.0)
    for spot in re.findall(r"0\.\d{3,4}", locator):
        centre = int(float(spot) * len(text))
        start = max(0, centre - 9000)
        window = text[start:centre + 9000]
        for at in range(0, len(window), 12):
            piece = window[at:at + len(target) + 6]
            if difflib.SequenceMatcher(None, target, piece).quick_ratio() < 0.75:
                continue
            score = difflib.SequenceMatcher(None, target, piece).ratio()
            best = max(best, (score, (start + at) / len(text)))
    return f"approximate {best[0]:.2f}", best[1]


def check(job):
    row_id, source, wording, locator, status = job
    kind, identifier = source.split(":", 1)
    try:
        if kind == "ia":
            result, where = ia_match(identifier, wording, locator)
            silent = ""
            if status in SILENT:
                hits = ORDINAL.findall(normal(ia_text(identifier), True))
                silent = f"ordinals: {len(hits)}"
            return row_id, result, f"{where:.4f}", silent
        _, hits = lib.inside(identifier, wording)
        exact = [p for p, _, snippet in hits if normal(wording) in normal(snippet)]
        silent = ""
        if status in SILENT:
            count = sum(lib.inside(identifier, q)[0]
                        for q in ("quarta crociata", "quinta crociata"))
            silent = f"ordinals: {count}"
        pages = exact or [p for p, _, _ in hits]
        label = "exact" if exact else ("near" if hits else "NOT FOUND")
        return row_id, label, " ".join(map(str, pages[:6])), silent
    except Exception as error:  # report the row and go on
        return row_id, "ERROR", str(error)[:80], ""


def main():
    with open(DATA / "works_ve.csv", encoding="utf-8") as handle:
        works = list(csv.DictReader(handle))
    with open(DATA / "other_counts.csv", encoding="utf-8") as handle:
        others = list(csv.DictReader(handle))
    source = {w["id"]: w["source"] for w in works}
    jobs = [(w["id"], w["source"], w["wording"], w["locator"], w["status"]) for w in works]
    for o in others:
        named = re.search(r"\((\w{12,}|bub_gb_[\w-]+)\)", o["locator"])
        where = f"ia:{named.group(1)}" if named else source[o["work"]]
        jobs.append((f"{o['work']}/{o['expedition']}", where, o["wording"], o["locator"], ""))
    with open(DATA / "all_crusades.csv", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["wording"]:
                named = re.search(r"\((\w{12,}|bub_gb_[\w-]+)\)", row["locator"])
                where = f"ia:{named.group(1)}" if named else source[row["work"]]
                jobs.append((f"{row['work']}/{row['expedition']}/all", where,
                             row["wording"], row["locator"], ""))
    with ThreadPoolExecutor(6) as pool:
        for result in pool.map(check, jobs):
            print(*result, sep=" | ")


if __name__ == "__main__":
    main()
