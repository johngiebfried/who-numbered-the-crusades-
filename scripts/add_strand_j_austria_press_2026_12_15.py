"""Strand J, Austrian press 1918-1979 (15 Dec 2026): ÖNB ANNO newspaper hits for crusade ordinals and counts.

Source: ÖNB ANNO full-text search (REST) for ordinal and count phrases, then the OCR text of each hit page (annoshow), read in
John's Chrome via the Claude in Chrome extension after he passed ANNO's Cloudflare check. verification_level=full_text (OCR;
page images not viewed). Rows only for articles that number a historical crusade or state a total; fiction, metaphors with no
count and non-Levant 'crusades' are logged, not coded. Run after add_strand_j_austria2_2026_12_14.py. Rerunnable. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-15", "Claude", "[2026-12-15 JAN]"
IA = lambda i: f"https://archive.org/details/{i}"
GEI = lambda p: f"https://gei-digital.gei.de/viewer/image/{p}/1/"


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def add_note(row, field, text):
    if TAG not in row.get(field, ""):
        row[field] = (row[field] + " | " if row.get(field) else "") + f"{TAG} {text}"


ITEM = ("archive.org full-text search restricted to this item (lending copy; browser signed in to archive.org, 14 Dec 2026): "
        "hit snippets only, book not opened; imprint and date from archive.org metadata")
FTS = "archive.org full-text search hit snippet (14 Dec 2026), with a second search restricted to the item; book not opened; imprint and date from archive.org metadata"
TPN = "Imprint and date from archive.org metadata only"
LANG = {"at": ("German", "Austria"), "de": ("German", "Germany"), "fr": ("French", "France"), "en": ("English", "Britain"), "us": ("English", "US")}
S = "snippet"
FF7 = dict(scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth")
MOD = dict(scheme_family="modern_eight", signature_match="modern")


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN,
                verification_level=S, how_verified=ITEM)
    base.update(k)
    return base


GT = ("GEI-Digital whole-book OCR text (viewer plaintext API) read in the built-in browser, 14 Dec 2026; page images not viewed; "
      "imprint and date from the GEI-Digital record")
GTP = "Imprint and date from the GEI-Digital record only"


def A(wid, **k):
    return W(wid, "at", verification_level="full_text", how_verified=GT, title_page_note=GTP, **k)




AN = lambda acr, dt, p: f"https://anno.onb.ac.at/cgi-content/anno?aid={acr}&datum={dt}&seite={p}"
NT = "ÖNB ANNO OCR page text (annoshow), read in Chrome after the Cloudflare check, 15 Dec 2026; page image not viewed"


def N(wid, title, place, acr, dt, p, **k):
    y = dt[:4]
    base = dict(label=f"{title}, {int(dt[6:8])}.{int(dt[4:6])}.{y}, p. {p}", author="[newspaper]", work=title, year_label=f"{dt[:4]}-{dt[4:6]}-{dt[6:8]}", year_sort=y,
                place_publisher=place, genre="Other", census_frame="strand_j_sweep", url=AN(acr, dt, p), organized_by="newspaper article",
                verification_level="full_text", how_verified=NT, title_page_note="Masthead and date from ANNO")
    base.update(k)
    return W(wid, "at", **base)


SO = dict(scheme_family="stated_only", signature_match="no", enumerates="no", highest_ordinal="")
WORKS = [
    N("sj-1918-karnisch-julische-kriegszeitung", "Karnisch-Julische Kriegszeitung", "[field newspaper of the k.u.k. army]", "kjk", "19180116", "4",
      numbering_shorthand="total 7 (1096-1291)", **SO, notes="OCR: 'Die darauffolgenden sieben Kreuzzüge (1096—1291) hatten leider nur einen vorübergehenden Erfolg' (article on Jerusalem)."),
    N("sj-1918-arbeiter-zeitung-achte-kreuzzug", "Arbeiter-Zeitung", "Vienna", "aze", "19181002", "5", enumerates="partial", numbering_shorthand="the 1917-18 British Palestine campaign 'der achte Kreuzzug' (seven medieval implied)",
      highest_ordinal="8", scheme_family="other", signature_match="no",
      notes="OCR: 'Jetzt wird dort der achte Kreuzzug gegen die Türken ausgefochten und wieder einmal das heilige Land erobert wie zu Zeiten des Barbarossa und Richard Löwenherz.' Same text in Salzburger Wacht, 4 Oct 1918, p. 4 (sbw). Referent R0127."),
    N("sj-1920-neues-wiener-journal-acht", "Neues Wiener Journal", "Vienna", "nwj", "19200706", "12", numbering_shorthand="total 8", **SO,
      notes="OCR: 'Das frappierendste Beispiel ist aber das der acht Kreuzzüge, die von der Blüte der lateinischen und germanischen Ritterschaft ... unternommen wurden und alle elend scheiterten.' Context (Bonaparte, Alexander) reads like a translated French essay; not checked."),
    N("sj-1925-tiroler-anzeiger-sieben", "Allgemeiner Tiroler Anzeiger", "Innsbruck", "tan", "19250407", "3", numbering_shorthand="total 7", **SO,
      notes="OCR: 'Das, was den Helden der sieben Kreuzzüge nicht gelungen ist, wurde in den Stürmen des großen Ringens unserer Zeit erreicht' (Palestine). Same text in Salzburger Chronik, 3 Apr 1925, p. 1 (sch): Catholic press."),
    N("sj-1926-arbeiter-zeitung-aigues-mortes", "Arbeiter-Zeitung", "Vienna", "aze", "19260704", "9", enumerates="partial", numbering_shorthand="L1 7 (1245/48)", highest_ordinal="7", **MOD,
      notes="OCR (travel piece on Aigues-Mortes): 'Im Juni 1245 rief Papst Innozenz IV. auf dem Konzil von Lyon zum siebenten Kreuzzug auf.' French local count carried into Austrian travel writing."),
    N("sj-1930-grazer-tagblatt", "Grazer Tagblatt", "Graz", "gtb", "19300709", "11", enumerates="partial", numbering_shorthand="L1 6 (1248-54)", highest_ordinal="6", **FF7,
      notes="OCR (note on Mansura): 'Im sechsten Kreuzzug (1248—1254) hatte der König Ludwig [IX.] Damiette erobert'."),
    W("sj-1931-katholische-lehrerin", "at", label="Die katholische Lehrerin, 1931, Nr. 2, p. 2 (article on St Elisabeth of Hungary)", author="[unsigned in the page read]",
      work="Die katholische Lehrerin", year_label="1931", year_sort="1931", place_publisher="Vienna", genre="Other", census_frame="strand_j_sweep",
      url="https://anno.onb.ac.at/cgi-content/anno-plus?aid=dkl&datum=1931&page=10&size=45", organized_by="magazine article", enumerates="partial",
      numbering_shorthand="D 5 (Andreas II and Leopold VI, Egypt)", highest_ordinal="5", scheme_family="", signature_match="no",
      verification_level="full_text", how_verified="ÖNB ANNO-plus page image viewed at full size in Chrome (15 Dec 2026), after John passed the check",
      title_page_note="Issue and page from ANNO-plus",
      notes="Page image: 'Elisabeths Vater, Andreas II., war von 1205 bis 1235 König von Ungarn. Die Geschichte erzählt, daß er den fünften Kreuzzug, an dem auch Herzog Leopold VI. von Babenberg teilnahm, nach Ägypten angeführt hat.' The journal of Austria's Catholic women teachers makes the Damietta crusade, Leopold VI's, the fifth: the one Austrian source found that numbers it. Fits the modern eight or the scholarly Damietta-fifth; other slots not given."),
    N("sj-1932-ostdeutsche-rundschau", "Ostdeutsche Rundschau", "Vienna", "odr", "19320103", "6", numbering_shorthand="total 7 plus Children's Crusade", **SO,
      notes="OCR: 'Die sieben Kreuzzüge und insbesondere der Kinderkreuzzug bedeuten eine systematische Ausrottung des nordischen Blutes' (German-nationalist/antisemitic article). Same text in Der Kampfruf, 16 Jan 1932, p. 7 (kmr), Vienna/Munich Nazi paper."),
    N("sj-1933-salzburger-kirchenblatt", "Salzburger Kirchenblatt", "Salzburg", "skb", "19331116", "2", enumerates="partial", numbering_shorthand="L1 7 (1248)", highest_ordinal="7", **MOD,
      notes="OCR (travel piece, Provence): 'wie am 25. August 1248 Ludwig der Heilige mit 800 Galeeren und 40.000 Kreuzfahrern zum siebenten Kreuzzug von Aigues-mortes aufbrach'."),
    N("sj-1936-salzburger-chronik-reliquie", "Salzburger Chronik für Stadt und Land", "Salzburg", "sch", "19360410", "5", enumerates="partial", numbering_shorthand="D 6 (1217-19)", highest_ordinal="6",
      scheme_family="other", signature_match="no",
      notes="OCR (relic of the Holy Cross in Rome): 'Der sechste Kreuzzug gegen die Türken, den Innozenz III. begonnen hatte, wurde durch Honorius III. tapfer weitergeführt, der 1219 eine neue Expedition ins Heilige Land ausrüstete'. Damietta as sixth fits a Moréri-type or Italian count (H6 or 1101 counted); the story is Roman."),
    N("sj-1942-neues-wiener-tagblatt-tunis", "Neues Wiener Tagblatt (Wochen-Ausgabe)", "Vienna", "nwt", "19421120", "2", enumerates="partial", numbering_shorthand="L2 7 (Tunis 1270)", highest_ordinal="7", **FF7,
      notes="OCR: 'Im Jahre 1270 erstürmte Ludwig IX. von Frankreich Tunis ... Sein Unternehmen, der siebente Kreuzzug, mußte aber nach seinem Tode ... abgebrochen werden.'"),
    N("sj-1944-neues-wiener-tagblatt-zaehlung", "Neues Wiener Tagblatt (Tages-Ausgabe)", "Vienna", "nwg", "19441103", "2", numbering_shorthand="total 7, called a historians' count", **SO,
      notes="OCR: 'Der sogenannte erste Kreuzzug — die historische Zählung von sieben Kreuzzügen gibt leicht ein schiefes Bild, denn in Wahrheit waren die beiden Jahrhunderte ... durch eine nahezu pausenlose Heerfahrt von West nach Ost gekennzeichnet, und die gezählten Kreuzzüge stellen nur die Höhepunkte ... dar'."),
    N("sj-1947-arbeiter-zeitung-tannhaeuser", "Arbeiter-Zeitung", "Vienna", "aze", "19471101", "3", enumerates="partial", numbering_shorthand="F 5 (1227-29)", highest_ordinal="5", **FF7,
      notes="OCR (on Tannhäuser): 'seine Teilnahme am fünften Kreuzzug, den Friedrich Barbarossa [sic, for Friedrich II.] in den Jahren 1227 bis 1229 unternahm'."),
    N("sj-1948-oberoesterreichische-nachrichten", "Oberösterreichische Nachrichten", "Linz", "oon", "19480525", "2", enumerates="partial", numbering_shorthand="total 7; F 6", highest_ordinal="6",
      scheme_family="other", signature_match="no",
      notes="OCR (Jerusalem, 1948 war): 'Das römische Christentum hat sieben Kreuzzüge unternommen, um diese Stadt ... zu befreien'; 'Erst im sechsten Kreuzzug gelang es dem gebannten Staufer[kaiser] Friedrich dem Zweiten die Stadt durch einen friedlichen Vertrag ... an sich zu bringen'. Frederick sixth (modern slot) with a total of seven: mixed."),
    N("sj-1950-weltpresse-peruecke", "Die Weltpresse", "Vienna", "dwp", "19501021", "8", enumerates="partial", numbering_shorthand="L1 6 (1248-54)", highest_ordinal="6", **FF7,
      notes="OCR (feuilleton on wigs): 'Als nämlich der Monarch von dem sechsten Kreuzzug (1248 bis 1254), den er angeführt hatte, nach seinem Lande zurückkehrte'. Die Weltpresse was the British-sponsored Vienna paper."),
    N("sj-1950-neue-zeit-achte-kreuzzug", "Die neue Zeit", "Klagenfurt", "nzv", "19500212", "3", enumerates="partial", numbering_shorthand="1914-17 British campaign 'der achte Kreuzzug'", highest_ordinal="8",
      scheme_family="other", signature_match="no",
      notes="OCR: 'Der achte Kreuzzug, den die Engländer 1914 gegen das Osmanische Reich begannen, hatte zwar am 8. Dezember 1917 Jerusalem nach 673 Jahren mohammedanischer Herrschaft wieder unter christliche Kontrolle gebracht'. Same text in Klagenfurter Zeitung, 21 Jan 1950, p. 1 (kfz). Referent R0127; seven medieval implied."),
    N("sj-1952-kleines-volksblatt-null", "Das kleine Volksblatt", "Vienna", "dkv", "19520224", "17", enumerates="partial", numbering_shorthand="F 5", highest_ordinal="5", **FF7,
      notes="OCR (on the zero): 'Kaiser Friedrich II. ... weil er als Teilnehmer am fünften Kreuzzug die Königswürde von Jerusalem gewann'."),
    N("sj-1952-linzer-volksblatt-achter", "Linzer Volksblatt", "Linz", "lvb", "19521230", "6", enumerates="partial", numbering_shorthand="1948 Italian volunteers 'einen achten Kreuzzug'", highest_ordinal="8",
      scheme_family="other", signature_match="no",
      notes="OCR: 'stehen in Italien 75.000 Freiwillige zum Schutz der heiligen Stätten bereit, die Graf Vanni Theodorani für einen achten Kreuzzug zu den Fahnen rief'. Referent R0128; the count is the Italian organiser's, reported."),
    N("sj-1955-neues-oesterreich-film", "Neues Österreich", "Vienna", "nos", "19550605", "8", numbering_shorthand="total 7", **SO,
      notes="OCR (film review, De Mille's Crusades): 'De Mille hat anscheinend alle sieben Kreuzzüge auf einmal ins Rollen gebracht'."),
    N("sj-1979-burgenlaendische-freiheit", "Burgenländische Freiheit", "Wiener Neustadt/Eisenstadt", "blf", "19790530", "5", enumerates="partial", numbering_shorthand="F 5 (1229)", highest_ordinal="5", **FF7,
      notes="OCR (Landeshauptmann Kery's speech, Stoob): 'Wer denkt heute noch an den fünften Kreuzzug, an die Verbannung Friedrich II., an Dschingis Khan? Diese geschichtlichen Ereignisse des Jahres 1229'."),
]

X = {}
CL = [
    ("sj-1918-karnisch-julische-kriegszeitung", "main", "", "total", "7", "Die darauffolgenden sieben Kreuzzüge (1096—1291)", "OCR p. 4", X),
    ("sj-1918-arbeiter-zeitung-achte-kreuzzug", "main", "R0127", "ordinal", "8", "Jetzt wird dort der achte Kreuzzug gegen die Türken ausgefochten", "OCR p. 5", X),
    ("sj-1920-neues-wiener-journal-acht", "main", "", "total", "8", "das der acht Kreuzzüge", "OCR p. 12", X),
    ("sj-1925-tiroler-anzeiger-sieben", "main", "", "total", "7", "den Helden der sieben Kreuzzüge", "OCR p. 3", X),
    ("sj-1926-arbeiter-zeitung-aigues-mortes", "main", "L1", "ordinal", "7", "rief Papst Innozenz IV. auf dem Konzil von Lyon zum siebenten Kreuzzug auf", "OCR p. 9", X),
    ("sj-1930-grazer-tagblatt", "main", "L1", "ordinal", "6", "Im sechsten Kreuzzug (1248—1254) hatte der König Ludwig", "OCR p. 11", X),
    ("sj-1931-katholische-lehrerin", "main", "D", "ordinal", "5", "daß er den fünften Kreuzzug, an dem auch Herzog Leopold VI. von Babenberg teilnahm, nach Ägypten angeführt hat", "Nr. 2, p. 2, page image", X),
    ("sj-1932-ostdeutsche-rundschau", "main", "", "total", "7", "Die sieben Kreuzzüge und insbesondere der Kinderkreuzzug", "OCR p. 6", X),
    ("sj-1933-salzburger-kirchenblatt", "main", "L1", "ordinal", "7", "1248 Ludwig der Heilige ... zum siebenten Kreuzzug von Aigues-mortes aufbrach", "OCR p. 2", X),
    ("sj-1936-salzburger-chronik-reliquie", "main", "D", "ordinal", "6", "Der sechste Kreuzzug gegen die Türken, den Innozenz III. begonnen hatte, wurde durch Honorius III.", "OCR p. 5", X),
    ("sj-1942-neues-wiener-tagblatt-tunis", "main", "L2", "ordinal", "7", "Sein Unternehmen, der siebente Kreuzzug", "OCR p. 2", X),
    ("sj-1944-neues-wiener-tagblatt-zaehlung", "reported", "", "total", "7", "die historische Zählung von sieben Kreuzzügen gibt leicht ein schiefes Bild", "OCR p. 2", X),
    ("sj-1947-arbeiter-zeitung-tannhaeuser", "main", "F", "ordinal", "5", "am fünften Kreuzzug, den Friedrich Barbarossa in den Jahren 1227 bis 1229 unternahm", "OCR p. 3", X),
    ("sj-1948-oberoesterreichische-nachrichten", "main", "", "total", "7", "Das römische Christentum hat sieben Kreuzzüge unternommen", "OCR p. 2", X),
    ("sj-1948-oberoesterreichische-nachrichten", "main", "F", "ordinal", "6", "Erst im sechsten Kreuzzug gelang es dem gebannten Stauferkaiser Friedrich dem Zweiten", "OCR p. 2", X),
    ("sj-1950-weltpresse-peruecke", "main", "L1", "ordinal", "6", "von dem sechsten Kreuzzug (1248 bis 1254)", "OCR p. 8", X),
    ("sj-1950-neue-zeit-achte-kreuzzug", "main", "R0127", "ordinal", "8", "Der achte Kreuzzug, den die Engländer 1914 gegen das Osmanische Reich begannen", "OCR p. 3", X),
    ("sj-1952-kleines-volksblatt-null", "main", "F", "ordinal", "5", "als Teilnehmer am fünften Kreuzzug die Königswürde von Jerusalem gewann", "OCR p. 17", X),
    ("sj-1952-linzer-volksblatt-achter", "reported", "R0128", "ordinal", "8", "für einen achten Kreuzzug zu den Fahnen rief", "OCR p. 6", X),
    ("sj-1955-neues-oesterreich-film", "main", "", "total", "7", "alle sieben Kreuzzüge auf einmal ins Rollen gebracht", "OCR p. 8", X),
    ("sj-1979-burgenlaendische-freiheit", "main", "F", "ordinal", "5", "Wer denkt heute noch an den fünften Kreuzzug, an die Verbannung Friedrich II.", "OCR p. 5", X),
]

REFERENTS = [
    ("R0127", "event", "British Palestine campaign 1914/17-18 called 'der achte Kreuzzug' (Austrian press 1918, 1950)", "1917", "1918", "", "", "sj-1918-arbeiter-zeitung-achte-kreuzzug", "Modern war counted after seven medieval crusades"),
    ("R0128", "event", "1948 Italian volunteer call to defend the Holy Places, 'einen achten Kreuzzug' (Linzer Volksblatt 1952)", "1948", "1948", "", "", "sj-1952-linzer-volksblatt-achter", "Reported organiser's phrase"),
]
RLINKS = []
REASONS = [
    ("sj-1944-neues-wiener-tagblatt-zaehlung", "statement_of_custom", "total", "", "die historische Zählung von sieben Kreuzzügen gibt leicht ein schiefes Bild", "full_text",
     "Seven as the historians' count of peaks in a continuous movement (cf. Amon-Kraft-Rothaug 1906)."),
]
STEMMA = []
FRAME = []
WA = []
LOG = [
    ("ÖNB ANNO full-text search (REST) + annoshow OCR pages, Chrome (Claude in Chrome)", '"fünfte(n|r) Kreuzzug(e)" / "sechste(n)" / "siebente(n|r)" / "achte(n|r)" / "neunte" / "sieben|acht|sechs|neun Kreuzzüge(n)"', "1918-2001", "38", "36",
     "19 sj- press rows; not coded: Berger story 1924/26/29 (fiction, same text), Frisian crusade (Neue Zeit 1950-12-31), Abbé Pierre (Tiroler Nachrichten 1955), America as 'achter Kreuzzug' (Wiener Morgenzeitung 1920), rhetorical 'siebenten' (NWJ 1926), Innviertler 1952 and Reichspost 1920 and Salzburger Volksblatt 1918 (hit not found on OCR page); ANNO-plus magazines not read: Bettauers Wochenschrift 1926, Der Aufbau 1953"),
]

# ---------------------------------------------------------------- apply
wcols, works = read(DATA / "works.csv")
have = {w["work_id"] for w in works}
for w in WORKS:
    if w["work_id"] in have:
        continue
    row = {c: "" for c in wcols}
    row.update({k: v for k, v in w.items() if k in wcols})
    row["checked_on"] = TODAY
    works.append(row)
write(DATA / "works.csv", wcols, works)
WV = {w["work_id"]: w for w in works}

rc_, refs = read(DATA / "referents.csv")
rh = {r["referent_id"] for r in refs}
for r in REFERENTS:
    if r[0] not in rh:
        refs.append(dict(zip(rc_, r)))
write(DATA / "referents.csv", rc_, refs)
lc_, links = read(DATA / "referent_links.csv")
lh = {(r["referent_id"], r["relation"], r["other_id"]) for r in links}
for r in RLINKS:
    if r[:3] not in lh:
        links.append(dict(zip(lc_, r)))
write(DATA / "referent_links.csv", lc_, links)

ccols, claims = read(DATA / "claims.csv")
key = lambda c: (c["work_id"], c["count"], c["referent_id"], c["claim_type"], c["ordinal"])
existing = {key(c) for c in claims}
used = {c["claim_id"] for c in claims}
nxt = 4001
for wid, count, ref, ctype, ordinal, phrase, loc, extra in CL:
    k = (wid, count, ref, ctype, ordinal)
    if k in existing:
        continue
    while f"c{nxt:05d}" in used:
        nxt += 1
    c = {col: "" for col in ccols}
    c.update(claim_id=f"c{nxt:05d}", work_id=wid, count=count, referent_id=ref, claim_type=ctype, ordinal=ordinal, phrase=phrase, locator=loc,
             evidence_scope="claim", verification_level=WV[wid]["verification_level"], checked_on=TODAY, coder=CODER)
    c.update(extra)
    claims.append(c)
    used.add(c["claim_id"])
    existing.add(k)
write(DATA / "claims.csv", ccols, claims)

rc, reasons = read(DATA / "reasons" / "reasons.csv")
rhave = {(r["entry_id"], r["kind"], r["target"]) for r in reasons}
ids = {r["reason_id"] for r in reasons}
LC = {"German": "de", "French": "fr", "Italian": "it", "English": "en", "Spanish": "es", "Dutch": "nl"}
rn = 341
for wid, kind, target, exps, phrase, ver, note in REASONS:
    if (wid, kind, target) in rhave:
        continue
    while f"r{rn}" in ids:
        rn += 1
    w = WV[wid]
    reasons.append(dict(reason_id=f"r{rn}", year=w["year_sort"], work=w["work"], author=w["author"], language=LC.get(w["language"], ""), entry_id=wid, kind=kind, target=target,
                        expeditions_affected=exps, phrase=phrase, verification=ver, source="Strand J", notes=note))
    ids.add(f"r{rn}")
write(DATA / "reasons" / "reasons.csv", rc, reasons)

sc, st = read(DATA / "stemma.csv")
sk = {(r["child_work_id"], r["parent_work_id"], r["parent_text"]) for r in st}
for ch, pw, pa, pt, basis, ev in STEMMA:
    if (ch, pw, pt) not in sk:
        st.append(dict(child_work_id=ch, parent_work_id=pw, parent_agent_id=pa, parent_text=pt, basis=basis, evidence=ev))
write(DATA / "stemma.csv", sc, st)

SJ = DATA / "strand_j"
fc, fr = read(SJ / "frame.csv")
fh = {r["frame_id"] for r in fr}
fr += [dict(zip(fc, r)) for r in FRAME if r[0] not in fh]
write(SJ / "frame.csv", fc, fr)
ac, ar = read(SJ / "work_attrs.csv")
ah = {r["work_id"] for r in ar}
ar += [dict(zip(ac, r)) for r in WA if r[0] not in ah]
write(SJ / "work_attrs.csv", ac, ar)

lcols, log = read(DATA / "search_log.csv")
lhave = {(r["corpus"], r["query"], r["date_filter"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    lw = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, ex, added in LOG:
        if (corpus, q, dfilt) not in lhave:
            lw.writerow([TODAY, corpus, q, dfilt, hits, ex, added, CODER])
print("ok", len(works), "works", len(claims), "claims")
