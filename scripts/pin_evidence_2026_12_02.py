"""Step 6 of 2 December 2026: claim-level evidence for the bracket rows.

Each PIN gives a work, the claim it supports (by count, expedition and ordinal, or claim type), the wording
as printed (OCR spelling kept, obvious OCR errors noted), and a locator. Existing claims get phrase,
locator, evidence_scope = claim, checked_on and coder; claims the texts show but the record lacked are
added (NEW). Rerunnable: a pin already applied is skipped. Then run derive_from_claims.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER = "2026-12-02", "Claude"

# (work_id, (count, expedition_id, claim_type, ordinal), phrase, locator, note)
PINS = [
    # Desmichels, Tableau chronologique de l'histoire du moyen âge (Colas, registered 21 Dec 1822),
    # Google Books ZcweZNLzfukC, text layer, read 2 Dec 2026
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E2", "ordinal", "2"),
     "Seconde croisade. [1147-1149] - Chefs : Conrad III et Louis-le-Jeune", "p. 63 (Google Books PA63, text view)", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E3", "ordinal", "3"),
     "Troisième croisade. [1189-1193]. - Chefs : Frédéric Barberousse, Philippe-Auguste et Richard-Cœur-de-Lion",
     "p. 63 (Google Books PA63, text view)", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "H6", "absent", ""),
     "1193-1200. Mort de Saladin … Malek-Adhel (Saphadin), son frère, s'empare de Damas, 1196, et de l'Égypte, 1200",
     "p. 63 (Google Books PA63, text view)",
     "NEW: the 1193-1200 paragraph does not mention Henry VI's expedition; the next heading is the fourth"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "C", "ordinal", "4"),
     "Cuat ième croisade. [1202-1204]. - Chefs: Baudouin IX, de Flandre; Boniface II, de Montferrat",
     "p. 63 (Google Books PA63, text view)", "OCR 'Cuat ième' for 'Quatrième'"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "D", "ordinal", "5"),
     "Cinquième croisade. [1217-1221]. - Chefs : André II, de Hongrie, et Jean de Brienne",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "F", "ordinal", "6"),
     "Sixième croisade. [1228-1229]. - Chef: Frédéric II", "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "B", "unnumbered", ""),
     "L'arrivée de Thibaut de Champagne n'est d'aucun secours aux chrétiens",
     "pp. 64-66 (Google Books PA66-IA1, text view), paragraph 1230-1245", "NEW"),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "L1", "ordinal", "7"),
     "Septième croisade. [1248-1254]. - Chefs Saint-Louis et les princes français",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "L2", "ordinal", "8"),
     "Huitième et dernière croisade. [1270]. - C'est la seconde de Saint-Louis",
     "pp. 64-66 (Google Books PA66-IA1, text view)", ""),
    ("sb-1823-desmichels-tableau-chronologique", ("main", "E", "unnumbered", ""),
     "1270-1291. Le prince Édouard d'Angleterre se rend en Syrie et obtient une trêve de Bibars",
     "pp. 64-66 (Google Books PA66-IA1, text view)", "NEW: after the 'dernière', unnumbered"),
    # Koch, Tableau des révolutions de l'Europe (Lausanne and Strasbourg, 1771), archive.org
    # tableaudesrvolu07kochgoog, djvu text, read 2 Dec 2026 (long s as in the OCR)
    ("sb-1771-koch-tableau", ("main", "", "total", "7"),
     "On en compte proprement fept de ces expéditions, entreprifes en Orient", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "C", "ordinal", "4"),
     "La quatrième en 1202, par les François & les Vénitiens, fous la conduite de Boniface Marquis de Montferrat",
     "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "D", "ordinal", "5"),
     "La cinquième en 1217, par André, Roi d'Hongrie", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "F", "ordinal", "6"),
     "La fixieme en 1228, par l'Empereur Frédéric II", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "L1", "ordinal", "7"),
     "La feptieme enfin, en 1248 par Louis IX", "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", ""),
    ("sb-1771-koch-tableau", ("main", "E3", "ordinal", "3"),
     "La troifieme en 1189, par l'Empereur Frédéric I, dit Barberouffe, Philippe Augufte, Roi de France, & Richard cœur de Lion",
     "pp. 64-65 (archive.org tableaudesrvolu07kochgoog, djvu text)", "NEW"),
]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


cols, claims = read(DATA / "claims.csv")
W = {w["work_id"]: w for w in read(DATA / "works.csv")[1]}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
applied = added = skipped = 0
for wid, (count, exp, ctype, ordinal), phrase, loc, note in PINS:
    assert wid in W, wid
    hit = [c for c in claims if c["work_id"] == wid and c["count"] == count and c["expedition_id"] == exp
           and c["claim_type"] == ctype and c["ordinal"] == ordinal]
    if hit:
        c = hit[0]
        if c["evidence_scope"] == "claim" and c["checked_on"] == TODAY:
            skipped += 1
            continue
        c.update(phrase=phrase, locator=loc, evidence_scope="claim", checked_on=TODAY, coder=CODER,
                 verification_level="full_text" if W[wid]["verification_level"] != "snippet" else "snippet")
        if note and not note.startswith("NEW"):
            c["notes"] = (c["notes"] + "; " if c["notes"] else "") + note
        applied += 1
    else:
        if not note.startswith("NEW"):
            raise SystemExit(f"no claim to pin and not marked NEW: {wid} {count} {exp} {ctype} {ordinal}")
        claims.append(dict(claim_id=f"c{nxt:05d}", work_id=wid, count=count, expedition_id=exp, claim_type=ctype,
                           ordinal=ordinal, label="last" if ctype == "ordinal" and "dernière" in phrase else "",
                           shared_with="", referent_text="", phrase=phrase, locator=loc, evidence_scope="claim",
                           verification_level=W[wid]["verification_level"], checked_on=TODAY, coder=CODER,
                           notes=note[len("NEW"):].lstrip(": ") if note.startswith("NEW") else note))
        nxt += 1
        added += 1
# label 'last' wherever the pinned phrase says so
for c in claims:
    if c["checked_on"] == TODAY and c["coder"] == CODER and c["claim_type"] == "ordinal" and \
            any(k in c["phrase"].lower() for k in ("dernière", "derniere", " last", "letzte")):
        c["label"] = "last"
with open(DATA / "claims.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(claims)
print(f"{applied} pinned, {added} added, {skipped} already done")
