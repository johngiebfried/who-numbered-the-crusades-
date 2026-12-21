"""Fill the record-incomplete works found by the verification sample (PR 31), 21 December 2026.

The verification sample (notes/findings/2026-12-19-verification-sample.md) found that in 20 of 92 checked works
the source prints ordinals or a total that the record does not capture. This script adds those claims, so the
record matches what the source prints. Each phrase was re-read on 21 Dec in the source named in the locator:
archive.org djvu text (open items, fetched from the container), archive.org full-text search on lending items
(John's Chrome, signed in; snippets only), GEI-Digital plaintext (Gindely), or, for Le Bas 1847 and Macquer 1774,
the readings already made for the verification sample (Google Books full view; page images).

Not added, with reasons (see findings section 'Record fill, 21 Dec'):
- sj-1944-neues-wiener-tagblatt-zaehlung total 7: the record already holds it as a reported total (c04420), which
  is what the German wording supports ('die historische Zählung von sieben Kreuzzügen').
- E1 where the source only uses 'first crusade' generically (Coulton, Le Bas, Larousse 1952 articles).

Claim ids c09201-c09499 (reserved for second coding). Rerunnable: claims whose (work, count, referent, type,
ordinal) already exist are skipped. Then run make_datapackage.py, derive_from_claims.py and validate.py.
MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-21", "Claude", "[2026-12-21 VF] verification sample: record incomplete"
FIRST, LAST = 9201, 9499
IA = "archive.org djvu text"
FTS = "archive.org full-text search snippet (lending item)"

# work_id, count, referent, claim_type, ordinal, label, shared_with, phrase, locator, verification_level, note
NEW = [
    ("sd2-1849-sargent-sketches", "main", "C", "ordinal", "5", "", "",
     "The fifth Crusade introduces us to another enthusiastic preacher named Fulk, who, in the year 1198",
     f"'Summary of later crusades', c. 85% ({IA}; OCR 'ffth')", "full_text", "Fulk's preaching and the 1202-04 expedition; the Inquisition passage 'between the fourth and fifth Crusades' (c00469) agrees"),

    ("sd2-1854-willson-outlines", "main", "", "total", "6", "", "", "Six principal crusades",
     f"Part II, ch. II, contents (OCR) ({IA})", "full_text", ""),
    ("sd2-1854-willson-outlines", "main", "E2", "ordinal", "2", "", "", "35. The Second Crusade. The leading army under Conrad.",
     f"Part II, ch. II, contents ({IA})", "full_text", ""),
    ("sd2-1854-willson-outlines", "main", "L1", "ordinal", "6", "", "", "The Sixth Crusade, led by Louis IX., who attacks Egypt. The second crusade of Louis.",
     f"Part II, ch. II, contents and § 31 ({IA}; OCR garbled, read with the contents)", "full_text",
     "Louis's second crusade (Tunis) is told inside the sixth, not numbered: L2 not added"),

    ("sd2-1930-coulton-crusades-commerce", "main", "E2", "ordinal", "2", "", "", "CHAPTER VI THE SECOND AND THIRD CRUSADES",
     f"ch. VI heading, p. 82 ({IA})", "full_text", ""),
    ("sd2-1930-coulton-crusades-commerce", "main", "E3", "ordinal", "3", "", "", "CHAPTER VI THE SECOND AND THIRD CRUSADES",
     f"ch. VI heading, p. 82 ({IA})", "full_text", ""),
    ("sd2-1930-coulton-crusades-commerce", "main", "L1", "ordinal", "7", "", "", "Joinville does not write with unmixed enthusiasm even of the Seventh Crusade",
     f"ch. XI 'The Fifth to the Eighth Crusade', c. p. 170 ({IA})", "full_text", ""),
    ("sd2-1930-coulton-crusades-commerce", "main", "L2", "ordinal", "8", "", "", "the successes of the Sultan Bibars moved him to undertake the Eighth Crusade",
     f"ch. XI, c. p. 172 ({IA})", "full_text", "Frederick II's expedition is never called 'sixth' in print (only implied by 'the last four Crusades')"),

    ("se-1774-macquer-kirchengeschichte-de", "main", "L1", "ordinal", "5", "", "", "Kreutzfahrt in das gelobte Land ... fünfte 288.",
     "t. III, index s.v. Kreutzfahrt; p. 288 = 1248 (page image, archive.org 10715965bsb leaf 299)", "full_text",
     "index entry only; the text page has no ordinal"),
    ("se-1774-macquer-kirchengeschichte-de", "main", "L2", "ordinal", "6", "", "", "Der heilige Ludwig verreiset den 15. Lenzmonats zum sechsten Kreutzzug",
     "t. III, p. 329, year 1270 (page image, leaf 340)", "full_text",
     "the record's unnumbered 'Der letzte Kreutzzug' (c01464) stays as well; index 'sechste 329' agrees"),
    ("se-1774-macquer-kirchengeschichte-de", "main", "E2", "ordinal", "2", "", "", "Kreutzfahrt in das gelobte Land zwote 63.",
     "t. III, index s.v. Kreutzfahrt", "full_text", ""),

    ("sh-1895-sickenberger-deutsche-geschichte", "main", "C", "ordinal", "4", "", "", "Der vierte oder lateinische Kreuzzug 1202—1204 war eine Unternehmung des französischen Adels",
     f"V.6 'Die Kreuzzüge des 13. Jahrhunderts' ({IA}, 11609167bsb); Zeittafel '1202—1204 Der vierte oder lateinische Kreuzzug'", "full_text", ""),

    ("sh-1833-stueve-leitfaden", "main", "E1", "ordinal", "1", "", "", "§. 60. Die Kreuzzüge, 1096 — 1291. Erster Kreuzzug.",
     f"§ 60 ({IA})", "full_text", ""),
    ("sh-1833-stueve-leitfaden", "main", "E2", "ordinal", "2", "", "", "Zweiter Kreuzzug. — Bernhard von Clairvaux predigt das Kreuz",
     f"§ 60 ({IA})", "full_text", ""),
    ("sh-1833-stueve-leitfaden", "main", "E3", "ordinal", "3", "", "", "Dritter Kreuzzug, 1189 — 1192.",
     f"§ 61, p. 69 ({IA})", "full_text", ""),
    ("sh-1833-stueve-leitfaden", "main", "L1", "ordinal", "5", "last", "", "§. 62. Ende der Kreuzzüge, 1291. Fünfter Kreuzzug. Ludwig IX. von Frankreich unternimmt den letzten Zug gegen Aegypten 1248",
     f"§ 62 ({IA})", "full_text", "Tunis 1270 mentioned in parentheses, unnumbered"),

    ("sh-1803-desing-anleitung", "main", "E1", "ordinal", "1", "", "", "Den ersten Kreuzzug unternahm die ganze Christenheit zugleich im Jahre 1099",
     f"Kreuzzüge section, c. 54% ({IA}, 10034855bsb)", "full_text", ""),
    ("sh-1803-desing-anleitung", "main", "L1", "ordinal", "5", "", "", "Den fünften Kreuzzug unternahm [Ludwig] der heilige König in Frankreich. Er nahm Damiata ein",
     f"Kreuzzüge section, c. 54% ({IA})", "full_text", "1270: 'Da er auch den zweyten Zug wagte, starb er' (personal count, not coded)"),

    ("sj-1928-malet-histoire-de-france", "main", "E1", "ordinal", "1", "", "", "La première croisade (1096-1099), prêchée à Clermont par le pape Urban II",
     f"'Les Huit Croisades', p. 66 ({IA}, histoiredefrance0000unse)", "full_text", ""),
    ("sj-1928-malet-histoire-de-france", "main", "E2", "ordinal", "2", "", "", "La seconde croisade (1147-1149)",
     f"'Les Huit Croisades', p. 66 ({IA})", "full_text", ""),
    ("sj-1928-malet-histoire-de-france", "main", "E3", "ordinal", "3", "", "", "La troisième croisade (1189-1192), provoquée par la prise de Jérusalem par Saladin",
     f"'Les Huit Croisades', p. 66 ({IA})", "full_text", ""),
    ("sj-1928-malet-histoire-de-france", "main", "C", "ordinal", "4", "", "", "La quatrième croisade (1202-1204), entreprise par les seigneurs français et les Vénitiens",
     f"'Les Huit Croisades', p. 66 ({IA})", "full_text", ""),

    ("si-1851-corso-storia-geografia-2", "main", "D", "ordinal", "6", "", "", "Sesta Crociata (1203 a 1229)",
     "vol. II, § 4 heading, p. 214 (archive.org djvu text, leaf c. 217)", "full_text",
     "the sixth spans 1203-1229 and takes in Andrew's 1217 expedition and Frederick II (c03037); coded as two plain claims like the London Encyclopaedia's D 6 and F 6, not as a bundle referent"),

    ("si-1852-de-sanctis-dizionario-geografia", "main", "E1", "ordinal", "1", "", "", "1096 Prima Crociata", f"chronological table ({IA})", "full_text", ""),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "E2", "ordinal", "2", "", "", "1148 Seconda Crociata.", f"chronological table ({IA})", "full_text", ""),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "E3", "ordinal", "3", "", "", "1190 Terza Crociata.", f"chronological table ({IA})", "full_text", ""),
    ("si-1852-de-sanctis-dizionario-geografia", "main", "C", "ordinal", "4", "", "", "1203 Quarta Crociata — Conquiste del mogollo Gengis",
     f"chronological table ({IA}; OCR 'Crociala')", "full_text", ""),

    ("sj-1933-enciclopedia-militare", "main", "E3", "ordinal", "3", "", "", "La 3ª crociata era costata fiumi di sangue all'Occidente",
     f"vol. III, art. Crociate ({IA}, En._Militare_Vol._III)", "full_text", ""),
    ("sj-1933-enciclopedia-militare", "main", "H6", "ordinal", "4", "", "", "IV Crociata. La morte di Saladino (1193) ... parvero a papa Celestino III",
     f"vol. III, art. Crociate ({IA}; OCR 'IV Crociate')", "full_text", ""),
    ("sj-1933-enciclopedia-militare", "main", "C", "ordinal", "5", "", "", "Tale fine ebbe la V Crociata che ... non servì che a fondare un effimero impero latino",
     f"vol. III, art. Crociate ({IA})", "full_text", ""),
    ("sj-1933-enciclopedia-militare", "main", "D", "ordinal", "6", "", "", "VI. Crociata. Nel 1210 Filippo Augusto scelse al trono di Gerusalemme Giovanni [di Brienne]",
     f"vol. III, art. Crociate ({IA})", "full_text", "the VI runs from John of Brienne through Frederick II to Richard of Cornwall's truce (B 6 is c04083); plain claims, not a bundle referent"),
    ("sj-1933-enciclopedia-militare", "main", "F", "ordinal", "6", "", "", "VI. Crociata ... [Federico II] ... e Riccardo, rinnovata la tregua col sultano d'Egitto",
     f"vol. III, art. Crociate ({IA})", "full_text", ""),
    ("sj-1933-enciclopedia-militare", "main", "E1", "ordinal", "1", "", "", "Capitano dei Riminesi, che prese parte alla I Crociata (1096-1099)",
     f"vol. III, art. Clementino ({IA})", "full_text", ""),
    ("sj-1933-enciclopedia-militare", "main", "E2", "ordinal", "2", "", "", "II Crociata",
     f"vol. III, art. Crociate, section heading ({IA})", "full_text", ""),

    ("sj-1871-gindely-lehrbuch-2", "main", "E1", "ordinal", "1", "", "", "[Der erste Kreuzzug 1096—1100.]", "section heading (GEI-Digital plaintext PPN1736154141)", "full_text", ""),
    ("sj-1871-gindely-lehrbuch-2", "main", "E2", "ordinal", "2", "", "", "1147—1149 Der zweite Kreuzzug.", "Zeittafel (GEI-Digital plaintext)", "full_text", ""),
    ("sj-1871-gindely-lehrbuch-2", "main", "C", "ordinal", "4", "", "", "[Der vierte Kreuzzug 1202—1204.]", "section heading; Zeittafel '1203—4 Der vierte Kreuzzug' (GEI-Digital plaintext)", "full_text", ""),

    ("sj-1910-baedeker-palaestina", "main", "E1", "ordinal", "1", "", "", "Die hervorragendsten Führer des ersten Kreuzzugs (1096-99)",
     f"Geschichte, p. lxxviii ({IA}, palstinaundsyr00karluoft)", "full_text", ""),
    ("sj-1910-baedeker-palaestina", "main", "E3", "ordinal", "3", "", "", "Der Fall Jerusalems veranlaßte einen dritten Kreuzzug (1189).",
     f"Geschichte, p. lxxix ({IA})", "full_text", ""),
    ("sj-1910-baedeker-palaestina", "main", "C", "ordinal", "4", "", "", "Ein vierter Kreuzzug 1204 verlief ebenso nutzlos wie der dritte",
     f"Geschichte, p. lxxix ({IA})", "full_text", ""),

    ("sg-1847-lebas-moyen-age-t2", "main", "E2", "ordinal", "2", "", "", "§ II. DEUXIÈME CROISADE", "t. 2, section heading (Google Books v4kwAQAAMAAJ, full view)", "full_text", ""),
    ("sg-1847-lebas-moyen-age-t2", "main", "E3", "ordinal", "3", "", "", "§ III. TROISIÈME CROISADE", "t. 2, section heading (Google Books full view)", "full_text", ""),
    ("sg-1847-lebas-moyen-age-t2", "main", "D", "ordinal", "5", "", "", "DERNIÈRES CROISADES. ... § II. CINQUIÈME CROISADE",
     "t. 2, pp. 35-36 (page images, Google Books full view)", "full_text",
     "Andrew II, then John of Brienne and Frederick II run on with no heading and no § III; the sixth is not named"),

    ("sj-1955-sethe-epochen", "main", "E1", "ordinal", "1", "", "", "Im Ersten Kreuzzug war der Orden der Tempelritter gegründet worden", FTS, "snippet", ""),
    ("sj-1955-sethe-epochen", "main", "E2", "ordinal", "2", "", "", "wieder wie im Zweiten Kreuzzug waren die Könige die Führer", FTS, "snippet", ""),
    ("sj-1955-sethe-epochen", "main", "E3", "ordinal", "3", "", "", "die den Dritten Kreuzzug nach bescheidenen Anfangserfolgen zum Scheitern", FTS, "snippet", ""),
    ("sj-1955-sethe-epochen", "main", "C", "ordinal", "4", "", "", "eroberten auf dem Vierten Kreuzzug (1202-1204) Konstantinopel", FTS, "snippet", ""),
    ("sj-1955-sethe-epochen", "main", "F", "ordinal", "5", "", "", "Friedrich die Fahrt (den Fünften Kreuzzug 1227 bis 1228)", FTS, "snippet", ""),

    ("sj-1939-knaur-weltgeschichte", "main", "F", "ordinal", "5", "", "", "Fünfter Kreuzzug. Synode von Toulouse erläßt Verbot, die Bibel",
     FTS + "; chronological table", "snippet",
     "weak: the year column is not in the snippet; placed at 1228-29 by the Toulouse synod (1229) on the same line"),

    ("sj-1952-nouveau-petit-larousse", "main", "E3", "ordinal", "3", "", "", "1189 Troisième croisade", FTS + "; chronology", "snippet", ""),
    ("sj-1952-nouveau-petit-larousse", "main", "C", "ordinal", "4", "", "", "1202 Quatrième croisade.", FTS + "; chronology", "snippet", ""),
    ("sj-1952-nouveau-petit-larousse", "main", "D", "ordinal", "5", "", "", "1219 Cinquième croisade. Damiette.", FTS + "; chronology", "snippet", ""),

    ("sj-1969-laymans-guide-christian-terms", "main", "", "total", "10", "", "", "CRUSADES. There were ten crusades launched by European Christians",
     FTS + "; art. CRUSADES", "snippet", "only the first to ninth are named in the snippets; the tenth is not identified"),

    ("1834-damen-conversations-lexikon", "main", "", "total", "6", "", "", "Von da an bis 1291 zählen wir, außer vielen einzelnen, sechs Hauptkreuzzüge.",
     f"vol. 6 (1836), art. Kreuzzüge, p. 216 ({IA}, 11245471bsb)", "full_text", "Louis IX's expedition closes the series ('Die Reihe dieser Züge schließt'), the sixth by the total"),

    # Streit's atlas: the universal Zeittafel counts differently from the German table (verification: both right)
    ("sb-de-1842-streit-atlas", "alt", "E1", "ordinal", "1", "", "", "1096. Erster Kreuzzug [— 1099). Peter v. Amiens. Gottfried v. Bouillon.",
     f"universal Zeittafel ({IA}, NDIGKART022297)", "full_text", "alt count = universal table"),
    ("sb-de-1842-streit-atlas", "alt", "F", "ordinal", "4", "", "", "1228. Vierter Kreuzzug. Erneuerung des Königr. Jerusalem (— 1245)",
     f"universal Zeittafel ({IA}; OCR '1298')", "full_text", "alt count = universal table"),
    ("sb-de-1842-streit-atlas", "alt", "L1", "ordinal", "5", "last", "", "1248 Fünfter u. letzter Kreuzzug nach Ägypten (— 1250). Ludwig IX",
     "universal Zeittafel (archive.org text read for the verification sample, 20 Dec)", "full_text", "alt count = universal table; the main count stays the German table's F 5 (c00417)"),
]

# work-level fields brought into line with the added claims: shorthand, enumerates, highest_ordinal, scheme_family, signature_match
WORKS = {
    "sd2-1849-sargent-sketches": dict(numbering_shorthand="H6 4, C 5, D 6", enumerates="yes", highest_ordinal="6", signature_match="no"),
    "sd2-1854-willson-outlines": dict(numbering_shorthand="total 6 ('Six principal crusades'); C 4, D 5 (Frederick II told inside it), L1 6 (Tunis inside it)", enumerates="yes", highest_ordinal="6", scheme_family="other", signature_match="no"),
    "sd2-1930-coulton-crusades-commerce": dict(numbering_shorthand="C 4, D 5, L1 7, L2 8; Frederick II implied sixth ('the last four Crusades')", enumerates="yes", highest_ordinal="8", signature_match="near_modern"),
    "se-1774-macquer-kirchengeschichte-de": dict(numbering_shorthand="C 4, L1 5 (index), L2 6 ('zum sechsten Kreutzzug', 1270); Tunis also 'der letzte'", enumerates="yes", highest_ordinal="6", scheme_family="other", signature_match="no"),
    "sh-1895-sickenberger-deutsche-geschichte": dict(numbering_shorthand="C 4, D 5, F 6; Louis IX's two crusades unnumbered", enumerates="yes", scheme_family="near_modern", signature_match="near_modern"),
    "sh-1833-stueve-leitfaden": dict(numbering_shorthand="F 4, L1 5 (last); C and D not numbered", enumerates="yes", highest_ordinal="5", scheme_family="other", signature_match="no"),
    "sh-1803-desing-anleitung": dict(numbering_shorthand="F 4, L1 5; C and D not numbered", enumerates="yes", highest_ordinal="5", scheme_family="other", signature_match="no"),
    "sj-1928-malet-histoire-de-france": dict(numbering_shorthand="total 8 ('Il est d'usage de compter huit croisades'); C 4 (1202-04), D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270)"),
    "si-1851-corso-storia-geografia-2": dict(numbering_shorthand="H6+C as 'quarta e quinta' (1193-1203), D+F 'Sesta Crociata (1203 a 1229)', L1 7, L2 8 'ottava ed ultima'", enumerates="yes"),
    "si-1852-de-sanctis-dizionario-geografia": dict(numbering_shorthand="C 4 ('1203 Quarta'), D 5 ('1220 Quinta'), F 6 ('1228 Sesta'), L1 7 ('1250 Settima'), L2 8 ('1270 Ottava ed ultima')", enumerates="yes"),
    "sj-1933-enciclopedia-militare": dict(numbering_shorthand="art. Crociate: H6 4, C 5, D+F 6 (John of Brienne to Richard of Cornwall), L1 7, L2 8; B 6 (Gaza 1239) elsewhere", enumerates="yes", scheme_family="moreri_eight", signature_match="no"),
    "sj-1871-gindely-lehrbuch-2": dict(numbering_shorthand="C 4 (1202-04), F 5 (1228-29), L1 6 (1248), L2 7 (1270, Tunis); D unnumbered", enumerates="yes"),
    "sj-1910-baedeker-palaestina": dict(numbering_shorthand="C 4 ('Ein vierter Kreuzzug 1204'), D 5 (history essay); F 5 alt (table, Cyprus section)", enumerates="yes", scheme_family="other", signature_match="no"),
    "sg-1847-lebas-moyen-age-t2": dict(numbering_shorthand="C 4, D 5 (Frederick II run on, no sixth heading), L1 7, L2 8 (contents headings)", enumerates="yes"),
    "sj-1955-sethe-epochen": dict(numbering_shorthand="C 4, F 5 (1227-28), L1 6, L2 7", enumerates="yes", scheme_family="frederick_fifth_seven", signature_match="no"),
    "sj-1939-knaur-weltgeschichte": dict(numbering_shorthand="total 7 ('Man zählt üblicherweise sieben Kreuzzüge'); F 5 in the table (weak)", enumerates="partial", highest_ordinal="5", scheme_family=""),
    "sj-1952-nouveau-petit-larousse": dict(numbering_shorthand="C 4 (1202), D 5 (1219), L1 7 (1248), L2 8 (1270)", scheme_family="modern_eight", signature_match="modern"),
    "sj-1969-laymans-guide-christian-terms": dict(numbering_shorthand="total 10 ('There were ten crusades'); C 4 (1202-04), D 5 (1217-21), F 6 (1228), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72)"),
    "1834-damen-conversations-lexikon": dict(numbering_shorthand="total 6 ('sechs Hauptkreuzzüge'); D 4, F 5, L1 6 closes the series; C not counted", enumerates="yes", highest_ordinal="6"),
}


def main():
    p = DATA / "claims.csv"
    with p.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        cols, rows = r.fieldnames, list(r)
    have = {(c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"]) for c in rows}
    works = {w["work_id"] for w in csv.DictReader((DATA / "works.csv").open(encoding="utf-8"))}
    used = {int(c["claim_id"][1:]) for c in rows if c["claim_id"][1:].isdigit()}
    nxt = max([n for n in used if FIRST <= n <= LAST] or [FIRST - 1]) + 1
    added = 0
    for (w, cnt, ref, typ, o, lab, sh, phrase, loc, ver, note) in NEW:
        assert w in works, w
        if (w, cnt, ref, typ, o) in have:
            continue
        assert nxt <= LAST
        rows.append(dict(claim_id=f"c{nxt:05d}", work_id=w, count=cnt, referent_id=ref, claim_type=typ, ordinal=o,
                         label=lab, shared_with=sh, referent_text="", phrase=phrase, locator=loc, evidence_scope="claim",
                         verification_level=ver, checked_on=TODAY, coder=CODER,
                         notes=f"{TAG}{'; ' + note if note else ''}"))
        nxt += 1
        added += 1
    with p.open("w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)
    print(f"added {added} claims")
    p = DATA / "works.csv"
    with p.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        cols, rows = r.fieldnames, list(r)
    for w in rows:
        upd = WORKS.get(w["work_id"])
        if not upd or TAG in w["notes"]:
            continue
        w.update(upd)
        w["notes"] = (w["notes"] + " | " if w["notes"] else "") + f"{TAG}: claims added from the second coding; numbering fields updated"
    with p.open("w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


if __name__ == "__main__":
    main()
