"""Restoration periodicals 1814-1822: crusade ordinals in French reviews before Desmichels (21 December 2026).

Method: archive.org full-text search (from the container) for "quatrième" ... "neuvième croisade", "dernière croisade",
"six/sept/huit/neuf croisades" and "4e" ... "8e croisade" with year 1814-1822 (255 items). archive.org dates serials
by their first year, so every periodical hit was redated from its own title page or running heads; most hits
(Journal des savants, Journal asiatique, Revue encyclopédique, Annales des mines, Turin and Brussels academy
memoirs) are later volumes and were dropped. Six dated hits remain, all read in the OCR text.

Findings: notes/findings/2026-12-21-restoration-periodicals.md. Frame periodicals_1814_1822, pass periodicals,
works sp-, claims c09651-c09699. Rerunnable. Then run make_datapackage.py, derive_from_claims.py, validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-21", "Claude", "[2026-12-21 periodicals 1814-22]"
FIRST, LAST = 9651, 9699
IA = "https://archive.org/details/"


def W(wid, label, author, work, year, place, vol, pages, enum, fam, quote, ident, notes, highest, shorthand):
    return dict(work_id=wid, label=label, author=author, work=work, year_label=year, year_sort=year[:4], place_publisher=place,
                volume=vol, pages=pages, language="French", tradition="France" if "Genève" not in place else "Switzerland",
                genre="Other", census_frame="periodicals_1814_1822", research_pass="periodicals", enumerates=enum,
                scheme_family=fam, quote=quote, how_verified="archive.org full-text search, OCR text read (container); volume dated from its title page",
                url=IA + ident, verification_level="full_text", title_page_checked="yes_ocr", highest_ordinal=highest,
                numbering_shorthand=shorthand, notes=f"{TAG} {notes}", checked_on=TODAY)


WORKS = [
    W("sp-1817-journal-des-savants-michaud", "Journal des savans, Oct. 1817: review of Michaud, Histoire des croisades, t. III",
      "[anonymous reviewer]", "Journal des savans", "1817", "Paris: Imprimerie royale", "Oct. 1817", "c. 579-590", "partial", "",
      "Sous le titre de Sixième Croisade, M. Michaud a compris l'espace de plus de trente années", "journaldessavan143frangoog",
      "Reviews Michaud's t. III ('histoire des quatrième, cinquième et sixième croisades'). The reviewer objects that Michaud's sixth "
      "lumps Jean de Brienne, Andrew II, the Damietta crusade, Frederick II and the barons' expeditions, which 'ne devoient point ... être "
      "réunis sous un titre commun': the earliest found French critique of a bundled slot. Also in journaldessavant181617acaduoft.", "6", "D+F 6 (Michaud's sixth)"),
    W("sp-1817-journal-general-litterature-michaud", "Journal général de la littérature de France, 1817: review of Michaud, Histoire des croisades, t. III",
      "[anonymous reviewer]", "Journal général de la littérature de France", "1817", "Paris: Treuttel et Würtz", "20e année (1817)", "", "yes", "",
      "Ainsi se termina la quatrième croisade, qui ne dura que quelques mois", "journalgnraldel38unkngoog",
      "Two extracts reporting Michaud's count: the fourth = the German crusade of 1197, the fifth = Fulk of Neuilly's preaching (1202-04).", "5", "H6 4, C 5"),
    W("sp-1819-journal-des-savants-daru", "Journal des savans, Jan. 1819: review of Daru, Histoire de la république de Venise",
      "[anonymous reviewer]", "Journal des savans", "1819", "Paris: Imprimerie royale", "Jan. 1819", "", "yes", "",
      "Lors de la quatrième croisade, Innocent III avoit expressément défendu aux croisés d'employer leurs armes contre les chrétiens",
      "journaldessavant1819acaduoft", "C 4 in a French review of 1819. Daru's own book calls the Damietta crusade the sixth (Henry VI fourth); the reviewer does not follow him.", "4", "C 4"),
    W("sp-1820-journal-general-litterature-etrangere-mills", "Journal général de la littérature étrangère, 1820: notice of Mills, History of the Crusades",
      "[anonymous]", "Journal général de la littérature étrangère", "1820", "Paris: Treuttel et Würtz", "20e année (1820)", "c. 202-203", "yes", "",
      "la croisade de Saint-Louis, en 1248, qui est regardée comme la huitième", "journalgnraldel33unkngoog",
      "Summarizes Mills's count chapter by chapter: fourth 1195 'sous les princes allemands' (Celestine III), fifth 1200 ending in the taking of "
      "Constantinople, sixth decreed by the Fourth Lateran, seventh the expeditions of the count of Champagne and Richard of Cornwall 1237-39, Louis IX's "
      "of 1248 'regarded as the eighth', then Edward I. Reports Mills (1820-charles-mills) to French readers in the year of publication.", "8", "H6 4, C 5, D 6, B 7, L1 8"),
    W("sp-1821-bibliotheque-universelle-mills", "Bibliothèque universelle (Geneva), Littérature t. 17 (1821): review of Mills, History of the Crusades",
      "[anonymous reviewer]", "Bibliothèque universelle des sciences, belles-lettres et arts, Littérature", "1821", "Genève; Paris", "t. 17 (6e année)", "c. 123-135", "yes", "",
      "Telle fut l'issue de la cinquième Croisade", "bibliothqueuniv33unkngoog",
      "Review-extract of Mills (Henry VI fourth): the crusade that took Constantinople (1204) is the fifth.", "5", "E1 1, E2 2, C 5"),
    W("sp-1817-annales-du-musee-salon", "Annales du musée et de l'école moderne des beaux-arts, Salon de 1817: notice of 'La mort de saint Louis'",
      "C.-P. Landon (ed.)", "Annales du musée ... Salon de 1817", "1817", "Paris: Landon", "Salon de 1817", "", "yes", "",
      "partit pour la sixième croisade ... assiégea Tunis", "annalesdumuseet02louvgoog",
      "Hénault's count (Tunis sixth) in an art-exhibition review; OCR poor, wording checked against the passage.", "6", "L2 6"),
]

CLAIMS = [
    ("sp-1817-journal-des-savants-michaud", "D", "ordinal", "6", "Sous le titre de Sixième Croisade, M. Michaud a compris l'espace de plus de trente années ... depuis ... Jean de Brienne ... jusqu'à ... Frédéric II", "Oct. 1817, p. 584", "reported (Michaud's sixth: 1217-1229, incl. Frederick II); reviewer rejects the bundle"),
    ("sp-1817-journal-general-litterature-michaud", "H6", "ordinal", "4", "Ainsi se termina la quatrième croisade, qui ne dura que quelques mois", "review of Michaud t. III, 1st extract", "German crusade of 1197"),
    ("sp-1817-journal-general-litterature-michaud", "C", "ordinal", "5", "Ce fut un curé de Neuilly-sur-Marne qui donna le premier mouvement à la cinquième Croisade", "review of Michaud t. III, 2nd extract", ""),
    ("sp-1819-journal-des-savants-daru", "C", "ordinal", "4", "Lors de la quatrième croisade, Innocent III avoit expressément défendu aux croisés d'employer leurs armes contre les chrétiens", "Jan. 1819", ""),
    ("sp-1820-journal-general-litterature-etrangere-mills", "H6", "ordinal", "4", "La quatrième croisade, sous les princes allemands, qui eut lieu en 1195, à l'instigation du pape Célestin III", "1820, Histoire section", "reports Mills"),
    ("sp-1820-journal-general-litterature-etrangere-mills", "C", "ordinal", "5", "et la cinquième, en 1200, qui a fini par la prise de Constantinople", "1820", "reports Mills"),
    ("sp-1820-journal-general-litterature-etrangere-mills", "D", "ordinal", "6", "La sixième, décrétée par le quatrième concile de Latran", "1820", "reports Mills"),
    ("sp-1820-journal-general-litterature-etrangere-mills", "B", "ordinal", "7", "la septième croisade, consistant dans les expéditions du comte de Champagne et du comte de Cornwall, en 1237 à 1239", "1820 (OCR 'septiAfne')", "reports Mills"),
    ("sp-1820-journal-general-litterature-etrangere-mills", "L1", "ordinal", "8", "la croisade de Saint-Louis, en 1248, qui est regardée comme la huitième", "1820", "reports Mills"),
    ("sp-1821-bibliotheque-universelle-mills", "E1", "ordinal", "1", "On sait que la première Croisade, dans laquelle Godefroi de Bouillon joua le principal rôle", "t. 17, Histoire", ""),
    ("sp-1821-bibliotheque-universelle-mills", "E2", "ordinal", "2", "La seconde Croisade fut prêchée par St. Bernard en 1147", "t. 17, Histoire", ""),
    ("sp-1821-bibliotheque-universelle-mills", "C", "ordinal", "5", "le détrônent et mettent à sa place Baudouin, comte de Flandre (1204). Telle fut l'issue de la cinquième Croisade", "t. 17, Histoire", "reports Mills"),
    ("sp-1817-annales-du-musee-salon", "L2", "ordinal", "6", "partit pour la sixième croisade ... assiégea Tunis en Afrique", "Salon de 1817, notice of 'La mort de saint Louis'", ""),
]


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    wcols, works = read(DATA / "works.csv")
    have = {w["work_id"] for w in works}
    for item in WORKS:
        if item["work_id"] not in have:
            row = {c: "" for c in wcols}
            row.update({k: v for k, v in item.items() if k in wcols})
            works.append(row)
    write(DATA / "works.csv", wcols, works)
    ccols, claims = read(DATA / "claims.csv")
    key = {(c["work_id"], c["referent_id"], c["claim_type"], c["ordinal"]) for c in claims}
    used = {int(c["claim_id"][1:]) for c in claims if c["claim_id"][1:].isdigit()}
    nxt = max([n for n in used if FIRST <= n <= LAST] or [FIRST - 1]) + 1
    added = 0
    for (w, ref, typ, o, phrase, loc, note) in CLAIMS:
        if (w, ref, typ, o) in key:
            continue
        row = {c: "" for c in ccols}
        row.update(claim_id=f"c{nxt:05d}", work_id=w, count="main", referent_id=ref, claim_type=typ, ordinal=o, phrase=phrase,
                   locator=loc, evidence_scope="claim", verification_level="full_text", checked_on=TODAY, coder=CODER,
                   notes=f"{TAG}{'; ' + note if note else ''}")
        claims.append(row)
        nxt += 1
        added += 1
    write(DATA / "claims.csv", ccols, claims)
    print(f"claims +{added}")


if __name__ == "__main__":
    main()
