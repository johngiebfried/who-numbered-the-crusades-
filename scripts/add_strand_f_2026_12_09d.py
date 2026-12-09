"""Strand F, 9 December 2026 (fourth part): Session 4a (f_medieval, FM01-FM16) and 4b (triage of the 84 untriaged sweep items).

Same method and file layout as add_strand_f_2026_12_09c.py. Page images viewed for every pre-1622 ordinal, except Bizzarri's third heading
(OCR only; the browser disconnected before leaf 607 could be viewed). Rerunnable. Then derive_from_claims.py and validate.py. MIT License.
"""
import csv, re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SF = DATA / "strand_f"
TODAY, CODER, SRC = "2026-12-09", "Claude", "strand_f"
IA = "https://iiif.archive.org/iiif/{id}${leaf}/full/,1600/0/default.jpg"
ia = lambda i: f"https://archive.org/details/{i}"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


BIZ, BIZI = "sf-1579-bizzarri-senatus-genuensis", "ARes05108"
LON, LONI = "sf-1578-lonicer-chronicorum-turcicorum", "chronicorvmtvrci00loni"
LEM, LEMI = "sf-1855-rhgf21-majus-chronicon-lemovicense", "recueildeshistor21bouq"
POSITIVE = [
    dict(work_id=BIZ, label="Pietro Bizzarri, Senatus populique Genuensis rerum domi forisque gestarum historiae atque annales (Antwerp 1579)", author="Pietro Bizzarri",
         work="Senatus populique Genuensis rerum domi forisque gestarum historiae atque annales", edition="Antwerp: Christophe Plantin, 1579", year_label="1579", year_sort="1579",
         place_publisher="Antwerp: Plantin", pages="pp. 589-616 (leaves 596-623)", language="Latin", tradition="Italy", genre="History", census_frame="strand_f_sweep", enumerates="yes",
         numbering_shorthand="1 E1, 2 E2, 3 Barbarossa, 4 Philip II and Richard I, 5 H6, 6 D (1217), 7 F, 8 L1 'et ultima'", highest_ordinal="8", organized_by="chapters headed by ordinal",
         scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser); chapter headings on the page images (I, II, IV-VIII)", url=ia(BIZI),
         verification_level="full_text", title_page_checked="no", title_page_note="Catalog record (archive.org ARes05108): Plantin, 1579; title page itself not viewed", research_pass=SRC,
         notes="A Genoese history with eight chapters headed 'De prima [...] Christianorum in Syriam expeditione' to 'De VIII. et vltima Christianorum in Syriam seu Palaestinam expeditione' (pp. 589-616). Unlike the 1561-1622 papal chronologies it counts the Third Crusade in two (Barbarossa 3, Philip and Richard 4), counts Henry VI 5, Andrew II and the Damietta crusade (1217) 6, Frederick II 7 and Louis IX's first crusade 8 'et ultima'. The Fourth Crusade (1202) has no chapter and 1101 is not counted. Chapter IV: 'Philippus Galliae, & Ricardus Angliae ... nouam expeditionem in Orietem adornarunt' (p. 604). Third heading read at OCR level only. Earlier than Gretser 1605 and Miraeus 1622, later than the Estat 1561 and Curione 1567; source unknown. Quoted by Gregorio di Lauro 1660 (sweep item, 'nonam' is OCR for 'nouam')."),
    dict(work_id=LON, label="Philipp Lonicer, Chronicorum Turcicorum (Frankfurt 1578), 'Expeditiones Germanorum contra Saracenos'", author="Philipp Lonicer (the list under the running head 'Tractatus Iohannis Auentini')",
         work="Chronicorum Turcicorum tomi duo", edition="Frankfurt: Wechel heirs?, 1578 (archive.org copy chronicorvmtvrci00loni)", year_label="1578", year_sort="1578", place_publisher="Frankfurt",
         pages="p. 128 (leaf 271), leaf 272", language="Latin", tradition="Germany", genre="History", census_frame="f_turk", enumerates="yes",
         numbering_shorthand="1 E1, 2 E2, 3 Barbarossa, 4 H6, 5 D (1218); F and L1 unnumbered", highest_ordinal="5", organized_by="list headed 'Expeditiones Germanorum contra Saracenos'",
         scheme_family="other", signature_match="no", how_verified="archive.org djvu text (browser); leaves 271 and 272 viewed on the page images", url=ia(LONI), verification_level="full_text",
         title_page_checked="no", research_pass=SRC,
         notes="'Prima expeditio ex Europa & Germania in Asiam aduersus Saracenos suscepta incidit in annum millesimum nonagesimum sextum' (1096); 'Altera expeditio ... anno Christi millesimo centesimo quadragesimo septimo'; 'Tertiam aduersus Saracenos expeditionem suscepit Fridericus Barbarossa'; Philip II and Richard I (1189) are not numbered; 'Fuitque haec quarta expeditio' for Henry VI; 'Quinta expeditio incidit in annum ... millesimum ducentesimum decimum octauum' (1218, Ludwig of Bavaria); Frederick II (1229) and Louis IX (1249) are narrated unnumbered. A German-imperial count: 1101 is not counted. The page with the quarta and quinta carries the running head 'Tractatus Iohannis Auentini' (the earlier pages of the list carry 'De rebus Turcicis'); the Tractatus says it was written while Aventinus was still composing his Annales and has the date 1529. The Annales Boiorum (1554, 1615, 1627) were scanned at OCR level and number nothing. Attested in 1578; the earlier witness is not found."),
    dict(work_id=LEM, label="Recueil des historiens des Gaules et de la France XXI (1855): Majus chronicon Lemovicense (Petro Coral et aliis)", author="Pierre Coral and continuators (ed. Brial, Delisle)",
         work="Majus chronicon Lemovicense a Petro Coral et aliis conscriptum; also Bernard Gui, Flores chronicorum (extracts)", edition="RHGF XXI (Paris 1855)", year_label="1855", year_sort="1855", place_publisher="Paris: Imprimerie impériale",
         pages="p. 766 (leaf 858), p. 775 (leaf 867)", language="Latin", tradition="France", genre="Chronology", census_frame="f_medieval", enumerates="partial",
         numbering_shorthand="Louis IX's own crossings: 'De primo passagio' (1248), 'De secundo passagio' (1270)", highest_ordinal="2", organized_by="annals with rubrics",
         scheme_family="none", signature_match="no", how_verified="archive.org djvu text (browser); pp. 766 and 775 viewed on the page images", url=ia(LEMI), verification_level="full_text",
         title_page_checked="no", research_pass=SRC,
         notes="Medieval ordinals, in a modern edition: the rubrics 'De PRIMO PASSAGIO. - M.CC.XLVIII.' (p. 766) and 'De SECUNDO PASSAGIO. - Anno Domini M.CC.LXX ...' (p. 775). The footnote says the rubric 'de secundo passagio' is missing from codex D. They count Louis IX's own crossings (the French-voyage count in miniature), not crusades; the rubrics are in the manuscripts of the edition's A and B, the date of that layer is not checked. The same volume's Bernard Gui extracts and Limousin entries have no other numbering. Same page also has 'primo generali passagio transmarino' (a penance condition for Raymond VII, 1229), a relative 'first'."),
]
NEG = dict(enumerates="no", scheme_family="none", signature_match="no", verification_level="full_text", title_page_checked="no", research_pass=SRC)
AO = "archive.org djvu text (browser), unit-noun-near-ordinal scan (medScan: passag-, viag-, voyage, expedit-)"
NEGS = [  # work_id, label, author, year, place, lang, tradition, genre, how, id, note
    ("sf-1726-ris9-pipino-chronicon", "RIS IX (Milan 1726): Francesco Pipino, Chronicon", "Francesco Pipino; ed. Muratori", "1726", "Milan", "Latin", "Italy", "Chronology", AO, "RerumItalicarumScriptores9",
     "No ordinal near any unit noun (43 passag- tokens, 42 expedit-)."),
    ("sf-1727-ris11-tolomeo-historia", "RIS XI (Milan 1727): Tolomeo of Lucca, Historia ecclesiastica nova", "Tolomeo of Lucca; ed. Muratori", "1727", "Milan", "Latin", "Italy", "Church history", AO, "RerumItalicarumScriptores11",
     "No ordinal near any unit noun (84 passag- tokens)."),
    ("sf-1574-polonus-chronicon", "Martini Poloni ... Chronicon expeditissimum (Antwerp 1574; also 1616)", "Martinus Polonus; ed. Suffridus Petri", "1574", "Antwerp", "Latin", "Low Countries", "Chronology", AO + "; also the 1616 print (bub_gb_lRW2YnPNwvYC)", "bub_gb_Y2IuxPdL__MC",
     "No numbered crusade. A sixteenth-century print, not MGH SS 22 (not found online): weak for the medieval text's own variants."),
    ("sf-1913-golubovich-biblioteca-2", "Golubovich, Biblioteca bio-bibliografica della Terra Santa II (1913): Fidenzio of Padua", "Girolamo Golubovich", "1913", "Quaracchi", "Latin", "Italy", "Other", AO, "golubovichbibliotecabi2",
     "No ordinal near any unit noun, in the volume that has Fidenzio's Liber recuperationis."),
    ("sf-1891-dubois-langlois", "Pierre Dubois, De recuperatione Terre Sancte, ed. Langlois (1891)", "Pierre Dubois; ed. Charles-Victor Langlois", "1891", "Paris", "Latin", "France", "Other", AO, "derecuperationet00dubouoft",
     "No ordinal near any unit noun. Expedit- 26 tokens, passag- 3."),
    ("sf-1906-rhc-armeniens-ii", "RHC Documents arméniens II (1906): Hayton, Guillaume Adam, Brocardus", "Hayton; Guillaume Adam; Brocardus; ed. Kohler", "1906", "Paris", "Latin", "France", "Other", AO + "; Hayton also in the French of 2014 (hetum)", "recueildeshistoriensdescroarme2",
     "No count of past crusades. Hayton's 'primum passagium' (a small advance force) against the 'generale passagium' is plan vocabulary; 17 'passagium generale' tokens, none 'particulare'. Adam and Brocardus: 'generale passagium' only."),
    ("sf-1895-revue-orient-latin-3", "Revue de l'Orient latin III (1895): Jean Germain, Discours du voyage d'oultremer", "Jean Germain; ed. Schefer", "1895", "Paris", "French", "France", "Other", AO, "RevueDeLOrientLatin3",
     "No numbered crusade. The modern editors' index says 'seconde croisade de saint Louis' (not a medieval ordinal)."),
    ("sf-1537-villani-croniche", "Croniche di Messer Giovanni Villani (Venice 1537)", "Giovanni Villani", "1537", "Venice", "Italian", "Italy", "Chronology", AO.replace("passag-", "passagg-"), "cronichedimesser00vill",
     "No ordinal near passaggio (108 tokens) or any other unit noun."),
    ("sf-1611-bongars-gesta-dei", "Bongars, Gesta Dei per Francos (Hanau 1611), vol. II: Sanudo, Liber secretorum", "Jacques Bongars; Marino Sanudo", "1611", "Hanau", "Latin", "Germany", "Other", "archive.org djvu text (browser), fuzzy scan for passag-/expedit- near ordinals",
     "GestaDeiPerFrancosSiveOrientaliuT1et2", "Weak negative: the 1611 OCR is badly degraded (long s read as f, fl); no ordinal near any unit noun in the Sanudo range. William of Tyre in the same book calls the First Crusade 'prima expeditio' six times (book 10 and after; 'expeditionem illam primam', 'in prima venerat expeditione') and has no 'secunda': a relative first, not coded because the pages were not viewed."),
]
for wid, lab, au, yr, pl, lang, tr, gen, how, iid, note in NEGS:
    POSITIVE.append(dict(work_id=wid, label=lab, author=au, year_label=yr, year_sort=yr, place_publisher=pl, language=lang, tradition=tr, genre=gen, census_frame="f_medieval",
                         how_verified=how, url=ia(iid), notes=note, **NEG))

I = lambda i, leaf, page, img="yes": [("narrative", page, img, IA.format(id=i, leaf=leaf))]
CL = [  # work, exp, ordinal, phrase, locator, referent, notes, loci, unit, mode
    (BIZ, "E1", "1", "DE PRIMA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 589 (leaf 596)", "", "chapter heading", I(BIZI, 596, "p. 589"), "expeditio", "ordinal"),
    (BIZ, "E2", "2", "DE SECVNDA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 598 (leaf 605)", "", "chapter heading; margin '1147'; Conrad III and Louis VII at Eugenius III's urging", I(BIZI, 605, "p. 598"), "expeditio", "ordinal"),
    (BIZ, "", "3", "DE TERTIA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 600 (leaf 607)", "Frederick Barbarossa's expedition (1189-90)", "OCR only: leaf 607 not viewed (browser disconnected). 'huius tertij Orientalis belli a Frederico'. Half of the Third Crusade; Philip and Richard are the fourth", I(BIZI, 607, "p. 600", "no"), "expeditio", "ordinal"),
    (BIZ, "", "4", "DE QVARTA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 604 (leaf 611)", "Philip II and Richard I (1190-91), the Anglo-French half of the Third Crusade", "chapter heading; 'Philippus Galliae, & Ricardus Angliae ... nouam expeditionem in Orietem adornarunt'. Gregorio di Lauro 1660 quotes this", I(BIZI, 611, "p. 604"), "expeditio", "ordinal"),
    (BIZ, "H6", "5", "DE QVINTA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 609 (leaf 616)", "", "chapter heading; begins 'Interea temporis, cum Henricus Caesar'", I(BIZI, 616, "p. 609"), "expeditio", "ordinal"),
    (BIZ, "D", "6", "DE SEXTA CHRISTIANORVM IN SYRIAM EXPEDITIONE", "p. 611 (leaf 618)", "", "chapter heading; 'Anno ... millesimo ducentesimo decimo septimo, Andreas' (1217). The Fourth Crusade (1202) has no chapter", I(BIZI, 618, "p. 611"), "expeditio", "ordinal"),
    (BIZ, "F", "7", "Haec septima expeditio suscepta fuit a Friderico secundo", "p. 615 (leaf 622)", "", "under the heading '[DE VII] CHRISTIANORVM IN ASIAM EXPEDITIONE'", I(BIZI, 622, "p. 615"), "expeditio", "ordinal"),
    (BIZ, "L1", "8", "DE VIII. ET VLTIMA CHRISTIANORVM IN SYRIAM SEV PALAESTINAM EXPEDITIONE", "p. 616 (leaf 623)", "", "'Vltimam expeditionem a Ludouico IX Galliarum rege suscepta fuit' (1249); Louis IX's second crusade (1270) is not in the series", I(BIZI, 623, "p. 616"), "expeditio", "ordinal"),
    (LON, "E1", "1", "Prima expeditio ex Europa & Germania in Asiam aduersus Saracenos suscepta incidit in annum millesimum nonagesimum sextum", "p. 128 (leaf 271)", "", "under 'Expeditiones Germanorum contra Saracenos'", I(LONI, 271, "p. 128"), "expeditio", "ordinal"),
    (LON, "E2", "2", "Altera expeditio aduersus Saracenos facta est, anno Christi millesimo centesimo quadragesimo septimo", "p. 128 (leaf 271)", "", "Conrad III, Louis VII, Roger of Sicily", I(LONI, 271, "p. 128"), "expeditio", "ordinal"),
    (LON, "", "3", "Tertiam aduersus Saracenos expeditionem suscepit Fridericus Barbarossa", "p. 128 (leaf 271)", "Frederick Barbarossa's expedition (1189-90)", "Philip II and Richard I are not numbered ('Anno ... 1189 in Asiam simul ... arma mouerunt')", I(LONI, 271, "p. 128"), "expeditio", "ordinal+name"),
    (LON, "H6", "4", "Fuitque haec quarta expeditio, cui interfuere Rex Vngariae, Duces Saxoniae, Boiariae, Austriae", "leaf 272", "", "Henry VI, 1198 (Lonicer's year); page number not read; running head 'Tractatus Iohannis Auentini'", I(LONI, 272, "leaf 272"), "expeditio", "ordinal"),
    (LON, "D", "5", "Quinta expeditio incidit in annum Christi millesimum, ducentesimum decimum octauum", "leaf 272", "", "Ludwig of Bavaria and the Count Palatine; Frederick II (1229) and Louis IX (1249) follow unnumbered", I(LONI, 272, "leaf 272"), "expeditio", "ordinal"),
    (LEM, "L1", "1", "De PRIMO PASSAGIO. - M.CC.XLVIII.", "p. 766 (leaf 858)", "Louis IX's first crossing (1248)", "rubric; counts Louis's own passages; medieval layer, f_medieval", I(LEMI, 858, "p. 766"), "passagium", "ordinal+date"),
    (LEM, "L2", "2", "De SECUNDO PASSAGIO. - Anno Domini M.CC.LXX", "p. 775 (leaf 867)", "Louis IX's second crossing (1270)", "rubric, absent from codex D; the page image reads LXX where the OCR has LXIX", I(LEMI, 867, "p. 775"), "passagium", "ordinal+date"),
]

wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in POSITIVE:
    if w["work_id"] not in have:
        works.append({c: w.get(c, "") for c in wcols})
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["expedition_id"], c["claim_type"], c["ordinal"], c.get("referent_text", ""))
existing = {key(c): c for c in claims}
nxt = max(int(c["claim_id"][1:]) for c in claims) + 1
ids = []
for wid, exp, ordinal, phrase, loc, ref, note, loci, unit, mode in CL:
    k = (wid, "main", exp, "ordinal", ordinal, ref)
    if k in existing:
        c = existing[k]
    else:
        c = {col: "" for col in ccols}
        c.update(claim_id=f"c{nxt:05d}", work_id=wid, count="main", expedition_id=exp, claim_type="ordinal", ordinal=ordinal, phrase=phrase, locator=loc, referent_text=ref,
                 notes=note, evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
        claims.append(c)
        existing[k] = c
        nxt += 1
    ids.append((c["claim_id"], loci, unit, mode))
write(DATA / "claims.csv", ccols, claims)

lcols, lrows = read(SF / "claim_loci.csv")
lk = {(r["claim_id"], r["locus"]) for r in lrows}
acols, arows = read(SF / "claim_attrs.csv")
ak = {r["claim_id"] for r in arows}
for cid, loci, unit, mode in ids:
    for locus, page, img, url in loci:
        if (cid, locus) not in lk:
            lrows.append(dict(claim_id=cid, locus=locus, page=page, image_checked=img, image_url=url)); lk.add((cid, locus))
    if cid not in ak:
        arows.append(dict(claim_id=cid, unit_term=unit, naming_mode=mode)); ak.add(cid)
write(SF / "claim_loci.csv", lcols, lrows)
write(SF / "claim_attrs.csv", acols, arows)

tcols, trows = read(SF / "work_attrs.csv")
tk = {r["work_id"] for r in trows}
for wid, fid, reg, aud, conf, ranks, note in [
    (BIZ, "FS42", "erudite", "scholars", "unknown", "no", "Genoese humanist history, Plantin"),
    (LON, "FT55", "propaganda", "general", "protestant", "no", "Lutheran physician-compiler; Turkish-war chronicle"),
    (LEM, "FM10", "erudite", "scholars", "catholic", "no", "modern edition of Limousin annals")]:
    if wid not in tk:
        trows.append(dict(work_id=wid, frame_id=fid, register=reg, audience=aud, confession=conf, division_match="n/a", prior_known="no", ranks=ranks,
                          notes="coded 2026-12-09 from title, imprint and author before reading; " + note))
write(SF / "work_attrs.csv", tcols, trows)

LAU = "sf-1660-lauro-ioachim"
works.append({c: ({"work_id": LAU, "label": "Gregorio di Lauro, Magni divinique prophetae Ioannis Ioachim ... vita (1660)", "author": "Gregorio di Lauro", "year_label": "1660", "year_sort": "1660", "language": "Latin", "tradition": "Italy", "genre": "Church history", "census_frame": "strand_f_sweep", "how_verified": "archive.org djvu text (browser); p. 60 on the page image", "url": ia("bub_gb_Lcf3WSGhsrMC"), "notes": "Sweep item. Quotes Bizzarri 1579; no count of its own.", **NEG}).get(c, "") for c in wcols}) if LAU not in {w["work_id"] for w in works} else None
write(DATA / "works.csv", wcols, works)
hcols, hrows = read(SF / "chains.csv")
hk = {(r["from_work"], r["to_label"]) for r in hrows}
for fw, tw, tl, ph, loc, num, hop, stop, note in [
    (LON, "", "Johannes Aventinus, 'Tractatus' (running head; internal date 1529)", "Tractatus Iohannis Auentini", "leaf 272", "yes", "1", "",
     "The tract itself is not found as a separate print; Aventinus's Annales Boiorum (1554, 1615, 1627) were read at OCR level and number nothing (stop rule 2 for the Annales). USTC 437629 (Panegyrica oratio, 1532, FT66) is the unread candidate."),
    ("sf-1660-lauro-ioachim", "", "Pietro Bizzarri, Senatus populique Genuensis historiae", "Petrum Bizzarum singula referentem audiamus", "p. 60 margin (leaf 95)", "yes", "1", "",
     "Lauro (bub_gb_Lcf3WSGhsrMC, 1660) quotes Bizzarri's chapter IV; his OCR 'nonam expeditionem' is Bizzarri's 'nouam'. Not coded as Lauro's own count."),
    (BIZ, "", "source of Bizzarri's numbered chapters", "(none named)", "pp. 589-616", "no", "1", "", "No source named in the chapters read; not traced.")]:
    if (fw, tl) not in hk:
        hrows.append(dict(from_work=fw, to_work=tw, to_label=tl, cited_phrase=ph, locator=loc, to_numbers=num, hop=hop, stop_rule=stop, notes=note))
write(SF / "chains.csv", hcols, hrows)

fcols, frows = read(SF / "frame.csv")
ST = {"FM01": "partial", "FM02": "read", "FM03": "not_reached", "FM04": "read", "FM05": "read", "FM06": "read", "FM07": "partial", "FM08": "read", "FM09": "read", "FM10": "partial",
      "FM11": "read", "FM12": "read", "FM13": "not_reached", "FM14": "not_reached", "FM15": "not_reached", "FM16": "read", "FT55": "read"}
EXW = {"FM01": "sf-1574-polonus-chronicon", "FM02": "sf-1913-golubovich-biblioteca-2", "FM04": "sf-1891-dubois-langlois", "FM05": "sf-1906-rhc-armeniens-ii", "FM06": "sf-1906-rhc-armeniens-ii",
       "FM12": "sf-1906-rhc-armeniens-ii", "FM07": "sf-1611-bongars-gesta-dei", "FM08": "sf-1726-ris9-pipino-chronicon", "FM09": "sf-1727-ris11-tolomeo-historia", "FM10": LEM,
       "FM11": "sf-1537-villani-croniche", "FM16": "sf-1895-revue-orient-latin-3", "FT55": LON}
NOTE = {"FM01": "1574 and 1616 prints only; MGH SS 22 not online", "FM03": "no online edition found (ROL IX, Kamar)", "FM13": "Thomas ed. 1879 not found online", "FM14": "RIS2 XII.1 not online; no old print found",
        "FM15": "archive.org Songe 1969 has no text layer (in copyright); Kervyn de Lettenhove not tried", "FM07": "OCR badly degraded", "FM10": "RHGF XXI extracts only; Limousin rubrics coded"}
if "FS42" not in {r["frame_id"] for r in frows}:
    frows.append({c: "" for c in fcols} | dict(frame_id="FS42", frame="f_sources", author="Bizzarri, Pietro", work="Senatus populique Genuensis historiae atque annales", editions_targeted="Antwerp 1579",
                  language="Latin", register_provisional="erudite", existing_work_ids=BIZ, status="read", notes="Found in the Session 4 sweep triage (via Gregorio di Lauro 1660)", tier="1", read_plan="sample", session="4", ranks="no"))
for r in frows:
    if r["frame_id"] in ST:
        r["status"] = ST[r["frame_id"]]
        if r["frame_id"] in EXW:
            r["existing_work_ids"] = ";".join(dict.fromkeys([x for x in (r["existing_work_ids"].split(";") + [EXW[r["frame_id"]]]) if x]))
        tag = "[2026-12-09d] Session 4a; see notes/findings/2026-12-09-strand-f-session-4.md" + (": " + NOTE[r["frame_id"]] if r["frame_id"] in NOTE else "")
        if "[2026-12-09d]" not in r["notes"]:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + tag
write(SF / "frame.csv", fcols, frows)

# ------------------------------------------------ 4b: triage
hc, hits = read(SF / "sweep_hits.csv")
OV = {  # identifier -> (status, work_id, note); applies to every untriaged row with that identifier
    "A00580": ("known", "", "English translation of Favyn 1620 (coded)"),
    "A19602": ("known", "", "English translation of the Estat de l'Eglise (Crespin; coded)"),
    "A19712": ("known", "", "English translation (Newton 1575) of Curione 1567 (coded, c01537): 'thyrde' is the translator's count of the Latin 'altera'"),
    "A07363": ("known", "", "English translation of Mayerne Turquet (coded)"),
    "A01158": ("relative", "", "Louis's 'second voyage' in a king-by-king epitome; relative"), "A35228": ("relative", "", "same text as A01158 (1639 and the other printing)"),
    "A07768": ("not_resolved", "", "'third Of the voiage to the Holie Land' (Mornay, Mysterie of iniquitie 1612, English): a chapter heading in an English translation; page image not viewed"),
    "A05310": ("not_resolved", "", "1539 English abridgement of the general councils: 'the seconde passage vnyuersall ... as Platyne sayth'; the pre-1561 English witness to chase (Platina 1479 and Lemaire in the background); page image not viewed"),
    "A04911": ("not_resolved", "", "Knolles 1603, Turkish war: 'a second expedition toward the Holy land with his sons'; referent not read in context"),
    "A04224": ("no_crusade", "", "unnumbered"), "A09632": ("other_referent", "", "'he' took Jerusalem: not a crusade count"),
    "bub_gb_3MNzhbTUjwUC": ("coded", "sf-1567-curione-sarracenicae", "c01537"), "bub_gb_wmVrraf89P0C": ("coded", "sf-1567-curione-sarracenicae", "another copy of Curione 1567"),
    "bub_gb_Tb1kV9Zga6kC": ("coded", "sf-1567-curione-sarracenicae", "another copy of Curione 1567"),
    "chronicorvmtvrci00loni": ("coded", LON, "Session 4: 'Expeditiones Germanorum', 1-5"),
    "bub_gb_Lcf3WSGhsrMC": ("known", "", "Gregorio di Lauro 1660: 'nonam expeditionem' is Bizzarri's 'nouam' (Bizzarri 1579 p. 604, image); Lauro is quoting; Bizzarri coded"),
    "bub_gb_RKRaz8JyvDcC": ("not_resolved", "", "Briani 1624, 'contra Federigo nona cruciata' (OCR; leaf about 373, not viewed); probably 'una'"),
    "bim_early-english-books-1475-1640_the-generall-historie-of-the-turkes_knolles": ("not_resolved", "", "Knolles: 'made a third expedition against the Infidels'; referent not read"),
}
OTHER = re.compile(r"Antiochus|Mandeuile|Mandeville|\(St Paul\)|tribes|Josephus|Palestines|Africans|Sophy|Saladin|Egypt and Syria|Sophy|Turkish passage|alquiere|Alquiere", re.I)
NOCRU = re.compile(r"[Cc]roisad|[Cc]roysad|[Cc]rusad|[Cc]roisado|general|generali|generalis|Croisade|grands voyages|grand voyage|died by the way|holy-land and then|Godfrey of Bullen|expedition of the Crosse|Innocent|Pius|Clement|Boloyne|recover the Holy Land|Croysade", re.I)
n = 0
for r in hits:
    if r["status"] != "untriaged":
        continue
    iid, snip = r["identifier"], r["snippet"]
    if iid in OV:
        st, wid, note = OV[iid]
    elif iid.startswith("bim_early") and "Turkes" in r["title"]:
        st, wid, note = OV["bim_early-english-books-1475-1640_the-generall-historie-of-the-turkes_knolles"]
    elif OTHER.search(snip) or OTHER.search(r["title"]) and "Sandys" in r["author"]:
        st, wid, note = "other_referent", "", "not a crusade count"
    elif "Sandys" in r["author"] or "Painter" in r["author"]:
        st, wid, note = "other_referent", "", "Saladin or Mameluke-era referent, not a crusade count"
    elif NOCRU.search(snip) or NOCRU.search(r["note"] or ""):
        st, wid, note = "no_crusade", "", "'general' or croisade/crusado vocabulary, no ordinal"
    else:
        st, wid, note = "no_crusade", "", "no ordinal on a crusade"
    r["status"], r["work_id"] = st, wid
    r["note"] = ((r["note"] + " | ") if r["note"] else "") + "[2026-12-09d] " + note
    n += 1
write(SF / "sweep_hits.csv", hc, hits)
print("works", len(works), "claims", len(claims), "triaged", n, "left", sum(1 for r in hits if r["status"] == "untriaged"))
