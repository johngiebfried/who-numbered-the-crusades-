"""Gallica leftovers (project-status list), 21 December 2026.

1. Trévoux 1721. The 1704 first edition has 'On compte 8. Croisades' and the first only (se-1704-trevoux); the
   one-sentence-per-slot list was known from 1743 (sa-1743-trevoux) and from Chambers 1728. The 1721 edition
   (archive.org fre_b2062776, microfiche; also bub_gb_KIQ-AAAAcAAJ), s.v. CROISADE, already prints the full list:
   E1 1, E2 2, E3 3, H6 4, C 5, sixth = 1213-1244 (D+F+B bundle, as 1743), L1 7, L2 8 'la dernière de toutes'.
   So the list entered Trévoux between 1704 and 1721. New row se-1721-trevoux.

2. Velly 'Cinquième Croisade. 1244. 1246'. The Google Books snippet coded under sr-1755-velly-histoire-france
   (claim c00061, unconfirmed since Strand E) is not in Velly's text. It is a heading in the Table générale des
   matières des trente premiers volumes de l'Histoire de France (Velly, Villaret, Garnier), t. XXXI, art.
   CROISADE, pp. 396-400 (Google Books nxnWTsHFa-MC, full view, read 21 Dec in John's Chrome, text layer and title
   leaves). Headings run Première, Seconde ('2 Croisade' 1144), Troisième, Quatrième ('4 Croisade. 1205',
   Constantinople), Cinquième (Louis IX 1244-54, '5e Croisade'), and Tunis 1270 '6e Croisade' = the Hénault six.
   The index also cites Velly for 'les cinq grandes Croisades' (VI, 309). Date: after t. XXX (Garnier, 1786); the
   copy seen has no imprint, Google's dates (1775, 1798, 1755) disagree. New row sc-1786-velly-table-generale;
   c00061 moves to it; the Velly row keeps no claims.

Not reached (see findings): Moréri 1674 (Gallica bpt6k15108754, image crops failed), Leveson Émile chrétien 1764,
Étrennes du Parnasse 1770-90, Sismondi HdF VI volume date. Dictionnaire des ordres religieux 1769
(archive.org dictionnairehist00amst): no 'huit croisades' or crusade ordinal in the OCR (negative, not coded).

Claim ids c09601-c09649. Rerunnable. Then run make_datapackage.py, derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-21", "Claude", "[2026-12-21 GL] Gallica leftovers"
FIRST, LAST = 9601, 9649
TRV, VT = "se-1721-trevoux", "sc-1786-velly-table-generale"
TRV_LOC = "s.v. CROISADE, t. 2 (archive.org fre_b2062776, djvu text)"
VT_LOC = "t. XXXI, art. CROISADE, pp. 396-400 (Google Books nxnWTsHFa-MC, full view)"

WORK_ROWS = {
    TRV: dict(
        label="Dictionnaire universel françois et latin (Trévoux), 1721",
        author="[Jesuits of Trévoux]", work="Dictionnaire universel françois et latin (Trévoux)",
        edition="nouvelle édition", year_label="1721", year_sort="1721", place_publisher="Trévoux; Paris: Florentin Delaulne et al. (imprint not checked on this copy)",
        volume="t. 2", headword="CROISADE", language="French", tradition="France", genre="Reference",
        census_frame="strand_c_gallica", enumerates="yes", numbering_shorthand="H6 4, C 5, D+F+B 6, L1 7, L2 8",
        H6="4", C="5", D="6", F="6", B="6", L1="7", L2="8", highest_ordinal="8", scheme_family="moreri_eight",
        signature_match="no",
        quote="La septième fut résolue au Concile de Lyon en 1245. C'est la première de S. Louis. La huitième, "
              "qui est la seconde de S. Louis, & la dernière de toutes",
        how_verified="archive.org djvu text (microfiche OCR)", url="https://archive.org/details/fre_b2062776",
        verification_level="full_text", title_page_checked="no", research_pass="strand_c",
        notes="The one-sentence-per-slot Moréri list is in Trévoux by 1721 (not in 1704: se-1704-trevoux). "
              "Sixth = 'sous le même Pape commença tumultuairement en 12[13] & finit en 1244' (date digits garbled in "
              "the OCR; 1213 in 1743), coded as the D+F+B bundle R0016 as for 1743."),
    VT: dict(
        label="Table générale des matières des trente premiers volumes de l'Histoire de France (Velly, Villaret, Garnier), t. XXXI",
        author="[anonymous compiler]",
        work="Histoire de France ... Table générale des matières des trente premiers volumes",
        edition="t. XXXI", year_label="[after 1786]", year_sort="1786", place_publisher="",
        volume="t. XXXI", pages="396-400", headword="Croisade", language="French", tradition="France",
        genre="Reference", census_frame="strand_c_gallica", enumerates="yes",
        numbering_shorthand="E1 1, E2 2, E3 3, C 4, L1 5, L2 6", C="4", L1="5", L2="6",
        highest_ordinal="6", organized_by="index headings", scheme_family="other", signature_match="no",
        differing_slots="L1,L2", quote="Cinquième Croisade. 1244. 1246",
        how_verified="Google Books full view (text layer and title leaves, John's Chrome)",
        url="https://books.google.com/books?id=nxnWTsHFa-MC", verification_level="full_text",
        title_page_checked="yes",
        title_page_note="half-title 'Tome XXXI', no imprint on the copy seen; Google dates 1775 (copy nxnWTsHFa-MC), "
                        "1798 (7_lgAAAAcAAJ), 1755 (ZigvAAAAMAAJ), all catalogue guesses",
        research_pass="strand_c",
        notes="The Hénault six as index headings (margins '2 Croisade', '4 Croisade. 1205', '5e Croisade', '6e "
              "Croisade'). This is the source of the 'Cinquième Croisade. 1244. 1246' snippet formerly coded under "
              "sr-1755-velly-histoire-france (claim c00061 moved here). Velly's own text says 'les cinq grandes "
              "Croisades' (cited VI, 309) and numbers none. Date after t. XXX (1786); not before."),
}

NEW = [  # work, referent, type, ordinal, shared_with, phrase, locator
    (TRV, "", "total", "8", "", "On compte 8 Croisades pour la conquête de la Terre sainte.", TRV_LOC),
    (TRV, "E1", "ordinal", "1", "", "La première ... 1095 ... Clermont", TRV_LOC),
    (TRV, "E2", "ordinal", "2", "", "La seconde en 1144 sous Louis VII.", TRV_LOC),
    (TRV, "E3", "ordinal", "3", "", "La troisième en 1188", TRV_LOC),
    (TRV, "H6", "ordinal", "4", "", "La quatrième en 1195 par le Pape Célestin III & l'Empereur Henri VI.", TRV_LOC),
    (TRV, "C", "ordinal", "5", "", "La cinquième fut publiée en 1198 par ordre d'Innocent III", TRV_LOC),
    (TRV, "R0016", "ordinal", "6", "D;F;B", "La sixième sous le même Pape commença tumultuairement ... & finit en 1244",
     TRV_LOC),
    (TRV, "L1", "ordinal", "7", "", "La septième fut résolue au Concile de Lyon en 1245. C'est la première de S. Louis.",
     TRV_LOC),
    (TRV, "L2", "ordinal", "8", "", "La huitième, qui est la seconde de S. Louis, & la dernière de toutes", TRV_LOC),
    (VT, "E1", "ordinal", "1", "", "Première Croisade", VT_LOC),
    (VT, "E2", "ordinal", "2", "", "Seconde Croisade ('2 Croisade', 1144)", VT_LOC),
    (VT, "E3", "ordinal", "3", "", "Troisième Croisade ('3 Croisade')", VT_LOC),
    (VT, "C", "ordinal", "4", "", "Quatrième Croisade ('4 Croisade. 1205')", VT_LOC),
    (VT, "L2", "ordinal", "6", "", "'6e Croisade' (Tunis, 1270)", VT_LOC),
]

VELLY = "sr-1755-velly-histoire-france"
VELLY_NOTE = (f"{TAG}: RESOLVED. The 'Cinquième Croisade. 1244. 1246' snippet is from the Table générale des matières "
              f"(t. XXXI, after 1786), coded as {VT}; claim c00061 moved there. Velly's own text (1755-61) numbers no "
              "crusade globally; this row keeps no claims.")


def rw(p):
    with p.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def ww(p, cols, rows):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    cols, works = rw(DATA / "works.csv")
    ids = {w["work_id"] for w in works}
    for wid, vals in WORK_ROWS.items():
        if wid in ids:
            continue
        row = {c: "" for c in cols}
        row.update(vals, work_id=wid, checked_on=TODAY)
        row["notes"] = f"{TAG}. " + row["notes"]
        works.append(row)
    for w in works:
        if w["work_id"] == VELLY and TAG not in w["notes"]:
            w.update(enumerates="no", numbering_shorthand="", L1="", highest_ordinal="", scheme_family="none",
                     notes=w["notes"] + " | " + VELLY_NOTE)
    ww(DATA / "works.csv", cols, works)

    cols, claims = rw(DATA / "claims.csv")
    for c in claims:
        if c["claim_id"] == "c00061" and c["work_id"] == VELLY:
            c.update(work_id=VT, phrase="Cinquième Croisade. 1244. 1246 ('5e Croisade', Louis IX)", locator=VT_LOC,
                     evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER,
                     notes=f"{TAG}: moved from {VELLY}; the snippet is the Table générale, not Velly's text")
    have = {(c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"]) for c in claims}
    used = {int(c["claim_id"][1:]) for c in claims if c["claim_id"][1:].isdigit()}
    nxt = max([n for n in used if FIRST <= n <= LAST] or [FIRST - 1]) + 1
    added = 0
    for (w, ref, typ, o, sh, phrase, loc) in NEW:
        if (w, ref, typ, o) in have:
            continue
        assert nxt <= LAST
        claims.append(dict(claim_id=f"c{nxt:05d}", work_id=w, count="main", referent_id=ref, claim_type=typ, ordinal=o,
                           label="", shared_with=sh, referent_text="", phrase=phrase, locator=loc,
                           evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER,
                           notes=TAG))
        nxt += 1
        added += 1
    ww(DATA / "claims.csv", cols, claims)
    print(f"added {added} claims")


if __name__ == "__main__":
    main()
