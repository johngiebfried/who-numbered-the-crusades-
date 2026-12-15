"""Strand J session 2 (numbering 1960-2001, up to 11 September 2001: English, French, German, Italian, Spanish), 14 December 2026.
Findings: notes/findings/2026-12-14-strand-j-session-2.md. Protocol: notes/strand-j-protocol.md (amendment of 14 Dec 2026).

Reads: archive.org full-text search (fts) in the built-in browser signed in to John's archive.org account; lending copies read by
fts restricted to one item (hit snippets only: verification_level=snippet). Open copies (the 1950 Columbia Encyclopedia, Million
Books copy; Constable 2001) read in their djvu text (full_text). After the browser device went offline, item searches for the
Brockhaus Enzyklopadie 1970 and the Grand Larousse encyclopedique 1960 were read through a web-fetch tool (summarised JSON; the
snippets quoted are as returned); when the browser came back the same day, these and the other FR/DE/IT/ES snippet rows were re-checked in it and corrected (Robert, Micro-Robert L2 8 explicit; Mayer 1965 note adds D 5). New scheme family nine_E9. Work ids sj-; claims and reasons continue after session 1;
referents R0123-R0125. Run after add_strand_j_2026_12_14.py. Rerunnable. Then make_datapackage.py, derive_from_claims.py,
validate.py. MIT License.
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
TODAY, CODER, TAG = "2026-12-14", "Claude", "[2026-12-14 J2]"
IA = lambda i: f"https://archive.org/details/{i}"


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


TXT = "archive.org djvu text read in the built-in browser (14 Dec 2026); imprint and date from archive.org metadata; page images not viewed"
ITEM = ("archive.org full-text search restricted to this item (lending copy; browser signed in to archive.org, 14 Dec 2026): "
        "hit snippets only, book not opened; imprint and date from archive.org metadata")
WF = ("archive.org full-text search restricted to this item, fetched with a web-fetch tool that returns a model's summary of the JSON "
      "(14 Dec 2026; the browser device was offline): snippets as returned, book not opened; imprint and date from archive.org metadata")
FTS = "archive.org full-text search hit snippet only (14 Dec 2026); book not opened; imprint and date from archive.org metadata"
TPN = "Imprint and date from archive.org metadata only"
LANG = {"de": ("German", "Germany"), "fr": ("French", "France"), "it": ("Italian", "Italy"), "en": ("English", "Britain"),
        "us": ("English", "US"), "es": ("Spanish", "Spain")}


def W(wid, lg, **k):
    language, tradition = LANG[lg]
    base = dict(work_id=wid, language=language, tradition=tradition, research_pass="strand_j", title_page_checked="no", title_page_note=TPN)
    base.update(k)
    return base


S, F = "snippet", "full_text"
E9 = dict(scheme_family="nine_E9", signature_match="near_modern", differing_slots="ninth")

WORKS = [
    # ------------------------------------------------------------------ English: reference
    W("sj-1953-columbia-viking-desk", "us", label="The Columbia-Viking Desk Encyclopedia (New York: Viking, 1953)", author="William Bridgwater (ed.)",
      work="The Columbia-Viking Desk Encyclopedia", year_label="1953", year_sort="1953", place_publisher="New York: Viking Press", headword="Crusades",
      genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4, D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72)",
      highest_ordinal="9", organized_by="narrative", how_verified=ITEM, url=IA("bwb_S0-ELF-693"), verification_level=S, **E9,
      notes="Abridgment of the Columbia Encyclopedia 2nd ed. (1950). Item snippets: 'The Fifth Crusade, 1217-21, preached by Innocent III, was aimed at Egypt and failed. The Sixth Crusade, 1228-29, undertaken by Emperor Frederick II'; 'led to the Seventh Crusade, 1248-54, led by Louis IX'; 'his death cut short the Eighth Crusade (1270). The Ninth Crusade, 1271-72, led by Prince Edward (later Edward I)'."),
    W("sj-1956-pictorial-history-world", "us", label="Pictorial History of the World (1956)", author="[not in metadata; to check]",
      work="Pictorial history of the world; the story of mankind", year_label="1956", year_sort="1956", genre="Popular history", census_frame="strand_j_sweep",
      enumerates="partial", numbering_shorthand="C 4, F 6 (1228), L1 7 (1248-54), L2 8 (1270), E 9 (1271)", highest_ordinal="9", organized_by="narrative",
      how_verified=ITEM, url=IA("pictorialhistory0000year"), verification_level=S, **E9,
      notes="Item snippets: 'He tried again in 1228 and in this Sixth Crusade succeeded in gaining Jerusalem by treaty'; 'SEVENTH CRUSADE (1248-54), by Louis IX of France'; 'In 1270 St. Louis started on Eighth Crusade but died of the plague. Ninth Crusade of Edward of England (1271) failed also'. Tradition US assumed from the item: to check."),
    W("sj-1960-guinness-book-records", "en", label="Guinness Book of Records (London: Guinness Superlatives, 1960; same sentence to 1992 and in French 1992-97, Spanish 1985)",
      author="Norris McWhirter, Ross McWhirter (eds.)", work="The Guinness Book of Records", year_label="1960 (sentence to 1992)", year_sort="1960",
      place_publisher="London: Guinness Superlatives", genre="Reference", census_frame="j_ref", enumerates="partial",
      numbering_shorthand="total 9; First 1096-1104; Ninth 1270-91 (Tunis, Edward and on to the fall of Acre)", highest_ordinal="9", organized_by="one sentence (longest war)",
      scheme_family="other", how_verified=ITEM, url=IA("guinnessbookofre0000ross"), verification_level=S,
      notes="Item snippet (1960): 'it may be said that the Holy War comprising nine Crusades from the First (1096-1104) to the Ninth (1270-91)'. The same sentence in guinessbookofwor0000norr (1960 US), 1966, 1969, 1971, 1974, 1980, 1983 and 1992 printings (fts), and in the French 'Livre Guinness des records' 1992-97 ('les neuf croisades, depuis la première (1096-1104)') and the Spanish 1985 ('las nueve Cruzadas'). A mass-circulation nine with a ninth that runs to 1291."),
    W("sj-1961-mcsorley-outline-history-church", "us", label="McSorley, An Outline History of the Church by Centuries (St. Louis: Herder, 1961 ed.)", author="Joseph McSorley",
      work="An Outline History of the Church by Centuries", year_label="1961", year_sort="1961", place_publisher="St. Louis: B. Herder", genre="Church history",
      census_frame="j_church", enumerates="yes", numbering_shorthand="C 4; F 5 (1228-29), L1 6 (1248-54), L2 7 (1270); chronology table: D 5 ('1217 Honorius III organizes Fifth Crusade')",
      highest_ordinal="7", organized_by="narrative and chronological tables", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("outlinehistoryof0000mcso"), verification_level=S,
      notes="Item snippets: 'In the Fifth Crusade (1228-1229) Emperor Frederick II'; 'The Sixth Crusade (1248-1254), led by St. Louis IX'; 'The Seventh Crusade (1270)'; chronology '1217 Honorius III organizes Fifth Crusade'; 'The numbering of the Crusades is arbitrary— a conventional highlighting'. American Catholic seminary text (first ed. 1943) with the Frederick-fifth seven in the narrative."),
    W("sj-1964-wedeck-concise-dictionary", "us", label="Wedeck, Concise Dictionary of Medieval History (New York: Philosophical Library, 1964)", author="Harry E. Wedeck",
      work="A Concise Dictionary of Medieval History", year_label="1964", year_sort="1964", place_publisher="New York: Philosophical Library", genre="Reference",
      census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4 (1201-04), D 5 (1219-21), F 6 (1229), L1 7 (1248), L2 8 (1270); total 9; also B 6 (Gaza 1239) and L1 6 (Joinville, Charles of Anjou) in other entries",
      highest_ordinal="8", organized_by="dictionary entries", scheme_family="other", how_verified=ITEM, url=IA("concisedictionar0000wede"), verification_level=S,
      notes="Item snippets: 'Fourth Crusade, 1201-1204'; 'Fifth Crusade 1219-1221. Inspired by Innocent III, abortive'; 'Sixth Crusade 1229. Under Frederick II'; 'Seventh Crusade Under Louis IX of France, 1248'; 'In all, there were nine crusades, mostly abortive. Eighth Crusade 1270'; elsewhere 'Gaza Sixth Crusade collapsed at Gaza, 1239' and Joinville 'Attached to Louis IX on Sixth Crusade'. The Crusades entry lists the modern eight but states nine; other entries use other slots."),
    W("sj-1964-world-book-4", "us", label="The World Book Encyclopedia, vol. 4 (Chicago: Field Enterprises, 1964), art. Crusades", author="Field Enterprises Educational Corporation (publisher)",
      work="The World Book Encyclopedia", year_label="1964", year_sort="1964", place_publisher="Chicago: Field Enterprises", volume="4", headword="Crusades",
      genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4; D 'sometimes called the Fifth Crusade, and sometimes not numbered'; F 'the Fifth ... by some historians, and the Sixth by others'; L1 'Sixth (or Seventh)'; L2 'Seventh (or Eighth)'",
      highest_ordinal="8", organized_by="narrative with alternative numbers in parentheses", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("worldbookencyclo0004fiel"), verification_level=S,
      notes="Item snippets: 'The Fourth Crusade (1202-1204)'; 'between 1217 and 1221 is sometimes called the Fifth Crusade, and sometimes not numbered'; Frederick's 'in 1228-1229 is called the Fifth Crusade by some historians, and the Sixth by others'; 'The Sixth (or Seventh) Crusade (1248-1254) and the Seventh (or Eighth) Crusade (1270), both led by Louis IX'. The leading American school encyclopedia prints both counts with the Frederick-fifth seven first (cf. Meyers 1939). The 1960 vol. 4 (worldbookencyclo0004unse_n3x4) gave no hits."),
    W("sj-1965-colliers-7", "us", label="Collier's Encyclopedia, vol. 7 (New York: Crowell-Collier, 1965), art. Crusades", author="Crowell-Collier (publisher)",
      work="Collier's Encyclopedia", year_label="1965", year_sort="1965", place_publisher="New York: Crowell-Collier", volume="7", headword="Crusades",
      genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4; F 5 (1228-29), L1 6 (1248-50), L2 7 (1270)", highest_ordinal="7",
      organized_by="numbered sections", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("colliersencyclop07shor"), verification_level=S,
      notes="Item snippets: 'Fifth Crusade (1228-1229). Often called the [diplomatic?]' (OCR damaged); 'The Sixth Crusade (1248-1250). Led by King Louis IX'; 'Seventh Crusade (1270). Disregarding his advisers'; 'The Seventh Crusade was the last major Christian attempt'. Damietta not hit as a numbered crusade."),
    W("sj-1972-funk-wagnalls-new-encyclopedia-7", "us", label="Funk & Wagnalls New Encyclopedia, vol. 7 (New York: Funk & Wagnalls, 1972; same text 1973, 1979)", author="Joseph Laffan Morse (ed.)",
      work="Funk & Wagnalls New Encyclopedia", year_label="1972", year_sort="1972", place_publisher="New York: Funk & Wagnalls", volume="7", headword="Crusades",
      genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4 (1202-04), D 5 (1218-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270)",
      highest_ordinal="8", organized_by="numbered sections", scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("funkwagnallsnewe07mors"), verification_level=S,
      notes="Item snippets: 'Fourth Crusade (1202-04)'; 'Fifth Crusade (1218-21). This designation is usually applied to the campaign in Egypt'; 'Sixth Crusade (1228-29)'; 'Seventh Crusade (1248-54)'; 'Eighth Crusade (1270)'; 'The numbering of the Crusades as here presented has become traditional, but the Crusades were in fact almost a continuous movement, the numbered Crusades only marking periods of major effort'. Same in funkwagnallsnewe0000will (1973) and funkwagnallsnewe07bram (1979)."),
    W("sj-1974-eb15-macropaedia-5", "us", label="The New Encyclopaedia Britannica, 15th ed., Macropaedia vol. 5 (Chicago, 1974; read in the 1976 printing), art. Crusades",
      author="Encyclopaedia Britannica (publisher)", work="The New Encyclopaedia Britannica (Macropaedia)", edition="15th", year_label="1974 (1976 printing)", year_sort="1974",
      place_publisher="Chicago: Encyclopaedia Britannica", volume="5", headword="Crusades", genre="Reference", census_frame="j_ref", enumerates="partial",
      numbering_shorthand="C 4, D 5, F 6, L1 unnumbered heading ('The Crusade of Louis IX of France'), L2 8", highest_ordinal="8", organized_by="section headings",
      scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("newencyclopaedia05chic"), verification_level=S, tradition="Britain/US",
      notes="Item snippets: contents 'The Fourth Crusade and the Latin Empire of Constantinople ... The Fifth Crusade The Sixth Crusade The Crusade of Louis IX of France'; 'The Sixth Crusade. The failure of the Fifth Crusade placed'; 'the French king's second venture, the Eighth Crusade, never reached the East'. Louis's first crusade is a named heading; the eighth implies it is the seventh."),
    W("sj-1975-new-columbia-encyclopedia", "us", label="The New Columbia Encyclopedia, 4th ed. (New York: Columbia University Press, 1975)", author="William H. Harris, Judith S. Levey (eds.)",
      work="The New Columbia Encyclopedia", edition="4th", year_label="1975", year_sort="1975", place_publisher="New York: Columbia University Press", headword="Crusades",
      genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4, D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72)",
      highest_ordinal="9", organized_by="narrative", how_verified=ITEM + ". The Digital Library of India copies are dated 1935 on archive.org; the text is the 1975 edition (Strand D2 excluded them for that reason)",
      url=IA("in.ernet.dli.2015.147441"), verification_level=S, **E9,
      notes="Item snippets: 'his successor, Honorius III, began to preach the Fifth Crusade, 1217-21'; 'The Sixth Crusade, 1228-29, undertaken by Holy Roman Emperor Frederick II'; 'This event led to the Seventh Crusade, 1248-54, due solely to the idealistic enterprise'; 'caused Louis IX to undertake the Eighth Crusade, 1270, which was cut short by his death in Tunisia The Ninth Crusade, 1271-72, was led by Prince Edward (later EDWARD I'. The 1950 text, revised."),
    W("sj-1989-new-joy-of-knowledge", "en", label="The New Joy of Knowledge Encyclopedia (London: Mitchell Beazley, 1989)", author="Mitchell Beazley (publisher)",
      work="The New Joy of Knowledge", year_label="1989", year_sort="1989", place_publisher="London: Mitchell Beazley", genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4 (1202-04), D 5 (1218-21), F 6 (1228-9), L1 7 (1248-50), L2 8 (1270) with Edward inside", highest_ordinal="8", organized_by="narrative and map key",
      scheme_family="modern_eight", signature_match="modern", how_verified=ITEM, url=IA("thenewjoyofknowl0027unse"), verification_level=S,
      notes="Item snippets: map key 'Fourth Crusade 1202-04 Venice-Constantinople Fifth Crusade 1218-21 Sixth and Seventh Crusades 1228-9 and'; 'sailed on the Sixth Crusade (1228-9) while actually excommunicate'; 'made another attack on Cairo in the Seventh Crusade of 1248-50'; 'Louis IX, mortally ill, set out again on the Eighth Crusade (1270) but died in Tunis; Prince Edward (later'."),
    W("sj-1995-bunson-encyclopedia-middle-ages", "us", label="Bunson, Encyclopedia of the Middle Ages (New York: Facts on File, 1995)", author="Matthew Bunson",
      work="Encyclopedia of the Middle Ages", year_label="1995", year_sort="1995", place_publisher="New York: Facts on File", genre="Reference", census_frame="j_ref",
      enumerates="yes", numbering_shorthand="C 4 (1202-04), D 5 (1217-21), L1 7 (implied), L2 8 (1270), E 9 (1271-72)", highest_ordinal="9", organized_by="chronology and entries",
      how_verified=ITEM, url=IA("encyclopediaofmi00buns"), verification_level=S, **E9,
      notes="Item snippets (chronology): '1202-1204 The Fourth Crusade is called by Pope Innocent III'; '1217-1221 The Fifth Crusade is launched at the behest of Pope Innocent'; 'recapture Jerusalem, spurring the Seventh Crusade'; '1270 The Eighth Crusade is launched by King Louis IX. He dies'; '1271-1272 The Ninth Crusade is led by Prince Edward (later King'. Sixth not hit."),
    W("sj-2001-historical-dictionary-world-political-geography", "en", label="The Historical Dictionary of World Political Geography (2001)", author="[not in metadata; to check]",
      work="The historical dictionary of world political geography", year_label="2001", year_sort="2001", genre="Reference", census_frame="j_ref", enumerates="yes",
      numbering_shorthand="C 4 (1202-04), D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270), E 9; total 9 'and one Children's Crusade'", highest_ordinal="9",
      organized_by="entry", how_verified=ITEM, url=IA("historicaldictio0000rami"), verification_level=S, **E9,
      notes="Item snippets: 'The Fourth Crusade (1202-1204) became infamous'; 'During the Fifth Crusade (1217—1221) the port of Damietta'; 'The Sixth Crusade (1228-1229) ended in a truce'; 'The Seventh Crusade (1248-1254) was the personal doing of Louis'; 'the abortive Eighth Crusade of 1270. The Ninth Crusade was purely English, led by Prince Edward'; 'In all, there were nine Crusades and one Children's Crusade'. Tradition Britain assumed: to check."),
    # ------------------------------------------------------------------ English: popular and church books
    W("sj-1969-laymans-guide-christian-terms", "us", label="A Layman's Guide to Christian Terms (1969)", author="[archive.org creator key 'shan'; to check]",
      work="A layman's guide to Christian terms", year_label="1969", year_sort="1969", genre="Reference", census_frame="strand_j_sweep", enumerates="yes",
      numbering_shorthand="C 4 (1202-04), D 5 (1217-21), F 6 (1228), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72)", highest_ordinal="9", organized_by="entry",
      how_verified=ITEM, url=IA("laymansguidetoch0000shan"), verification_level=S, **E9,
      notes="Item snippets: 'The Fourth Crusade (1202-1204) degenerated'; 'The Fifth Crusade (1217-1221) ended in failure, but the Sixth'; 'He preached the cause of the Sixth Crusade (1228)'; 'the Seventh Crusade (1248-1254) as well as the Eighth (1270)'; 'The Ninth Crusade (1271-1272) led by Edward I of England never'."),
    W("sj-1969-christian-pagan", "us", label="The Christian Pagan (1969)", author="[archive.org creator key 'john'; to check]", work="The Christian pagan", year_label="1969", year_sort="1969",
      genre="Popular history", census_frame="strand_j_sweep", enumerates="partial", numbering_shorthand="C 4 (1202), D 5 (1217), F 6, E 9 (1271)", highest_ordinal="9",
      organized_by="numbered list", how_verified=ITEM, url=IA("christianpagan0000john"), verification_level=S, **E9,
      notes="Item snippets: 'Fourth Crusade. (1202) Pope Innocent III'; 'Fifth Crusade. (1217) Pope Innocent III once again'; 'Sixth Crusade. Emperor Frederick II led his armies'; 'Ninth Crusade. (1271) Edward I of England concluded the long'."),
    W("sj-1982-edelstein-unacknowledged-harmony", "us", label="Edelstein, An Unacknowledged Harmony: Philo-Semitism and the Survival of European Jewry (Westport: Greenwood, 1982)",
      author="Alan Edelstein", work="An Unacknowledged Harmony", year_label="1982", year_sort="1982", place_publisher="Westport, CT: Greenwood Press", genre="Scholarship",
      census_frame="strand_j_sweep", enumerates="yes", numbering_shorthand="C 4 (1202-04), D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72); total 9",
      highest_ordinal="9", organized_by="list in one sentence", how_verified=ITEM, url=IA("unacknowledgedha0000edel"), verification_level=S, **E9,
      notes="Item snippets: 'there were nine Crusades in all'; '... the Third Crusade (1189-93), the Fourth Crusade (1202-1204), the Fifth Crusade (1217-21), the Sixth Crusade (1228-29), the Seventh Crusade (1248-54), the Eighth Crusade (1270), and the Ninth Crusade (1271-72). The Sixth Crusade is also known as the Crusade of Frederick II'. The full nine_E9 list in one sentence."),
    W("sj-1991-watt-muslim-christian-encounters", "en", label="Watt, Muslim-Christian Encounters (London: Routledge, 1991)", author="W. Montgomery Watt",
      work="Muslim-Christian Encounters: Perceptions and Misperceptions", year_label="1991", year_sort="1991", place_publisher="London: Routledge", genre="Scholarship",
      census_frame="strand_j_sweep", enumerates="no", numbering_shorthand="total 8 ('There are reckoned to have been eight Crusades in all')", organized_by="narrative",
      scheme_family="stated_only", how_verified=ITEM, url=IA("muslimchristiane0000watt"), verification_level=S,
      notes="fts snippets: 'There are reckoned to have been eight Crusades in all, and there were other expeditions'; also reports Muslims calling Napoleon's invasion of Egypt 'the Ninth Crusade'. Italian translation 'Cristiani e musulmani' (Il Mulino, 1994): 'In tutto gli storici hanno identificato otto Crociate'."),
    W("sj-1999-handy-history-answer-book", "us", label="The Handy History Answer Book (Detroit: Visible Ink, 1999)", author="Rebecca Nelson Ferguson (ed.)",
      work="The Handy History Answer Book", year_label="1999", year_sort="1999", place_publisher="Detroit: Visible Ink Press", genre="Reference", census_frame="strand_j_sweep",
      enumerates="partial", numbering_shorthand="CH 9 ('A ninth Crusade, in 1212 ... Children's')", highest_ordinal="9", organized_by="question and answer",
      scheme_family="other", how_verified=ITEM, url=IA("handyhistoryansw00nels"), verification_level=S,
      notes="Item snippet: 'ending Christian rule in the East. A ninth Crusade, in 1212, was particularly tragic: Called the Children's Crusade'. Editor from the series (to check)."),
    W("sj-2001-knight-middle-ages-uxl", "us", label="Knight, Middle Ages: Almanac (Detroit: UXL/Gale, 2001)", author="Judson Knight",
      work="Middle Ages (UXL reference library)", year_label="2001", year_sort="2001", place_publisher="Detroit: UXL (Gale Group)", genre="Reference", census_frame="j_school",
      enumerates="yes", numbering_shorthand="C 4 (1202-04), D 5 (1217-21), F 6 (1228-29), B 7 (1239-40), L1 8 (1248-54), L2 9 (1270-72, 'last of the numbered crusades')",
      highest_ordinal="9", organized_by="narrative and timeline", scheme_family="nine_B7", signature_match="near_modern", differing_slots="seventh;eighth;ninth",
      how_verified=ITEM, url=IA("middleages0000knig"), verification_level=S,
      notes="Item snippets: 'By the time of the Fourth Crusade (1202-04)'; 'The Fifth Crusade (1217-21), also ordered by Innocent III'; 'Frederick II ... led the Sixth Crusade (1228-29)'; 'Gregory also organized the Seventh Crusade (1239-40), another failure. The last two numbered Crusades, the Eighth (1248-54) and Ninth (1270-72)'; timeline '1270-72 In the Ninth Crusade, last of the numbered crusades, King Louis IX'. A school reference series; the nine of the Universal Self-Instructor (1882) family. The same timeline in the series' Biographies and Primary Sources volumes (2001)."),
    # ------------------------------------------------------------------ English: scholarship
    W("sj-1972-mayer-crusades-gillingham", "en", label="Mayer, The Crusades, trans. John Gillingham (Oxford: Oxford University Press, 1972; 2nd ed. 1988)", author="Hans Eberhard Mayer",
      work="The Crusades", year_label="1972 (2nd ed. 1988)", year_sort="1972", place_publisher="Oxford: Oxford University Press", genre="Scholarship", census_frame="j_scholar",
      enumerates="partial", numbering_shorthand="C 4 ('The Fourth Crusade (1198-1204)'), D 5; L1 named ('Saint Louis's First Crusade (1248-1254)')", highest_ordinal="5",
      organized_by="chapters", scheme_family="", how_verified=ITEM, url=IA("crusades0000maye"), verification_level=S,
      notes="Item snippets: chapter '9. The Fourth Crusade (1198-1204) and Frankish Greece'; 'During the Fifth Crusade, the climax of his career'; chapter '13. Saint Louis's First Crusade (1248-1254) and the Mongol Invasions'; note: '— in any event somewhat dubious — numbering of the crusades lacks all consistency. Many scholars ...' (2nd ed. 1988, crusades1988maye, same). Constable (2001) quotes the note in full: some count D and not F, some F and not D, others D 5, F 6, L1 7."),
    W("sj-1987-riley-smith-short-history", "en", label="Riley-Smith, The Crusades: A Short History (London: Athlone; New Haven: Yale, 1987)", author="Jonathan Riley-Smith",
      work="The Crusades: A Short History", year_label="1987", year_sort="1987", place_publisher="London: Athlone Press", genre="Scholarship", census_frame="j_scholar",
      enumerates="partial", numbering_shorthand="C 4, D 5; F named ('The crusade of Frederick II')", highest_ordinal="5", organized_by="chapters", scheme_family="",
      how_verified=ITEM, url=IA("crusadesshorthis0000rile"), verification_level=S,
      notes="Item snippets: contents 'The Fourth Crusade 121 ... the preaching of the Fifth Crusade 141 The course of the Fifth Crusade 145 The crusade of Frederick'. No Sixth-Ninth hits. Same pattern in his Atlas of the Crusades (1991: 'The Fifth Crusade 96 The Crusades of St Louis') and What Were the Crusades? (1992 ed.)."),
    W("sj-1989-hallam-chronicles-of-the-crusades", "en", label="Hallam (ed.), Chronicles of the Crusades: Nine Crusades and Two Hundred Years of Bitter Conflict for the Holy Land (London: Weidenfeld & Nicolson, 1989)",
      author="Elizabeth Hallam (ed.)", work="Chronicles of the Crusades", year_label="1989", year_sort="1989", place_publisher="London: Weidenfeld & Nicolson", genre="Popular history",
      census_frame="j_scholar", enumerates="partial", numbering_shorthand="total 9 (subtitle); C 4 (1202-04), D 5 (1217-19)", highest_ordinal="5", organized_by="chapters",
      scheme_family="", how_verified=ITEM, url=IA("chroniclesofcrus0000unse"), verification_level=S,
      notes="Item snippets: subtitle 'Nine Crusades and Two Hundred Years of Bitter Conflict for the Holy Land'; 'THE FOURTH CRUSADE 1202-1204'; 'the itinerary of the Fifth Crusade (1217-19), whose forces had captured Damietta'; index 'Sixth Crusade, 257' (referent not seen). The nine of the title is cited in later bibliographies (1997-2001)."),
    W("sj-1995-riley-smith-oxford-illustrated", "en", label="Riley-Smith (ed.), The Oxford Illustrated History of the Crusades (Oxford: Oxford University Press, 1995)", author="Jonathan Riley-Smith (ed.)",
      work="The Oxford Illustrated History of the Crusades", year_label="1995 (1997 printing read)", year_sort="1995", place_publisher="Oxford: Oxford University Press", genre="Scholarship",
      census_frame="j_scholar", enumerates="partial", numbering_shorthand="C 4 (1202-04); fifth = 1217-29 (Damietta and Frederick II together)", highest_ordinal="5", organized_by="narrative",
      scheme_family="", how_verified=ITEM, url=IA("oxfordillustrate00rile"), verification_level=S,
      notes="Item snippets: 'sailed to the East in 1202—4 (the Fourth Crusade, diverted to Constantinople'; '1217—29 (the Fifth Crusade, which ended with the recovery of Jerusalem'; 'The initial forces of the Fifth Crusade (1217—29)'. No Sixth or Seventh hits. Riley-Smith's fifth includes Frederick II's crusade (referent R0124), as Cognasso's did in 1931 (R0122)."),
    W("sj-1999-madden-concise-history", "us", label="Madden, A Concise History of the Crusades (Lanham: Rowman & Littlefield, 1999)", author="Thomas F. Madden",
      work="A Concise History of the Crusades", year_label="1999", year_sort="1999", place_publisher="Lanham, MD: Rowman & Littlefield", genre="Scholarship", census_frame="j_scholar",
      enumerates="partial", numbering_shorthand="C 4 (1201-04), D 5 (1218-21); F and L named", highest_ordinal="5", organized_by="chapters", scheme_family="",
      how_verified=ITEM, url=IA("concisehistoryof00madd"), verification_level=S,
      notes="Item snippets: 'The Fourth Crusade, 1201-1204'; 'Map 11. The Fifth Crusade, 1218-1221 7 THE FIFTH CRUSADE AND THE CRUSADE OF FREDERICK'; '12. The Crusades of St'; 'expeditions to the East (i.e., the \"numbered\" crusades)'."),
    W("sj-2001-constable-historiography", "en", label="Constable, 'The Historiography of the Crusades', in Laiou and Mottahedeh (eds.), The Crusades from the Perspective of Byzantium and the Muslim World (Washington: Dumbarton Oaks, 2001)",
      author="Giles Constable", work="The Historiography of the Crusades", year_label="2001", year_sort="2001", place_publisher="Washington, DC: Dumbarton Oaks", pages="1-22",
      genre="Scholarship", census_frame="j_scholar", enumerates="no", numbering_shorthand="none (discusses numbering)", organized_by="essay", scheme_family="none", tradition="US",
      how_verified=TXT, url=IA("laiou-mottahedeh-the-crusades-from-the-perspective-of-byzantium-and-the-muslim-world"), verification_level=F,
      notes="p. 16-17: 'This raises the question, to which no satisfactory answer has so far been given, of the numbering of the crusades, which differs widely both in the sources and in subsequent histories'; quotes Mayer (1988 n. 117) and a letter from Mayer (26 Feb. 1997); 'The numbers given to the crusades by later writers ... also deserve to be studied'; Fuller's thirteen voyages; 'Maimbourg and Gibbon both counted seven crusades, but Wilken used no system of numbering, and some modern scholars identify the crusades simply by date'. Already in the prior-literature list (with Constable 2008 App. B); entered here as the 2001 endpoint."),
    # ------------------------------------------------------------------ French
    W("sj-1960-grand-larousse-encyclopedique-3", "fr", label="Grand Larousse encyclopédique, vol. 3 (Paris: Larousse, 1960)", author="Librairie Larousse (publisher)",
      work="Grand Larousse encyclopédique", year_label="1960", year_sort="1960", place_publisher="Paris: Larousse", volume="3", headword="croisades",
      genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="C 4 (IVe 1202-1204), D 5 (Ve 1217-1221), L1 7 (VIIe 1248-1254)", highest_ordinal="7",
      organized_by="map key and narrative", scheme_family="modern_eight", signature_match="near_modern", how_verified=ITEM, url=IA("grandlarousseenc0003vari"), verification_level=S,
      notes="Snippets: map key 'IVe croisade 1202-1204 ===> VIIe croisade 1248-1254 ... Ve croisade 1217-1221'; 'cinquième croisade. En 1217, le roi André II de Hongrie débarquait à Acre'. Volume date from archive.org (no year field; vol. 3 of the 1960-64 edition). Checked 14 Dec in the signed-in browser (item fts, raw snippets): wording confirmed. The OCR of the map key reads 'Ve croisade 1202-1204'; the first 'Ve' is read as IVe (1202-04 is the fourth on the same key's sequence and in the text)."),
    W("sj-1967-encyclopedie-de-la-jeunesse", "fr", label="L'Encyclopédie de la jeunesse (1967)", author="[various]", work="L'Encyclopédie de la jeunesse", year_label="1967", year_sort="1967",
      genre="Popular history (juvenile)", census_frame="strand_j_sweep", enumerates="no", numbering_shorthand="total 9 ('Il y eut en tout neuf croisades')", organized_by="narrative",
      scheme_family="stated_only", how_verified=FTS, url=IA("lencyclopediedel0000vari"), verification_level=S,
      notes="fts snippet: 'Louis part pour la croisade Il y eut en tout neuf croisades.' Contrast the same title's 1949 index (session 1 sweep) and the Larousse jeunesse 1959 'huit'."),
    W("sj-1974-robert-dictionnaire-noms-propres", "fr", label="Robert, Dictionnaire universel des noms propres (Paris: Le Robert, 1974); same sentence in Le Petit Robert 2 (1993) and Le Petit Robert des noms propres (1999)",
      author="Paul Robert (ed.)", work="Dictionnaire universel des noms propres (Le Petit Robert 2)", year_label="1974 (also 1993, 1999)", year_sort="1974", place_publisher="Paris: Le Robert",
      headword="croisades", genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="L2 8 ('huitième croisade, mais mourut devant Tunis'); alt ninth = 1291, failure to save Acre ('On peut compter aussi une neuvième croisade')",
      highest_ordinal="9", organized_by="entry", scheme_family="other", how_verified=FTS, url=IA("dictionnaireuniv0000robe"), verification_level=S,
      notes="fts snippets: 1974 'Tunis. — On peut compter aussi une neuvième croisade qui ne réussit pas à sauver Acre'; Petit Robert 2 (1993, lepetitrobert2di0000unse) '... qui ne réussit pas à sauver Acre en 1291'; Petit Robert des noms propres (1999). The eighth is Tunis; the optional ninth is the response to the fall of Acre, not Edward. Checked 14 Dec in the browser: '... huitième croisade, mais mourut devant Tunis. — On peut compter aussi une neuvième croisade qui ne réussit pas à sauver Acre en'. Main count not read beyond L2 8."),
    W("sj-1988-micro-robert", "fr", label="Le Micro-Robert: langue française (Paris: Le Robert, 1988; same text 1990-2000 and in the Robert dictionnaire d'aujourd'hui 1991-96)",
      author="Le Robert (publisher)", work="Le Micro-Robert", year_label="1988 (to 2000)", year_sort="1988", place_publisher="Paris: Le Robert", headword="croisade",
      genre="Reference", census_frame="j_ref", enumerates="partial", numbering_shorthand="L2 8 (1270); ninth = 1291 Acre; total 9 ('neuf croisades se succédèrent')",
      highest_ordinal="9", organized_by="dictionary entry", scheme_family="other", how_verified=FTS, url=IA("lemicrorobertlan0000unse"), verification_level=S,
      notes="fts snippets: 'De la fin du XIe s. à la fin du XIIIe s., neuf croisades se succédèrent en Orient'; 'la huitième croisade (1270), mort de Louis IX devant Tunis. la neuvième croisade (1291), échec devant Acre' (checked 14 Dec in the browser). Same in Micro-Robert 2 (1990), Le Robert dictionnaire d'aujourd'hui (1991, 1992), Dictionnaire québécois d'aujourd'hui (1993), Robert illustré (1996), Robert Micro (2000)."),
    W("sj-2001-le-moyen-age-juvenile", "fr", label="Le Moyen Âge (2001)", author="[various]", work="Le Moyen Âge", year_label="2001", year_sort="2001", genre="Popular history (juvenile)",
      census_frame="strand_j_sweep", enumerates="no", numbering_shorthand="total 9 ('Il y eut en tout neuf croisades')", organized_by="narrative", scheme_family="stated_only",
      how_verified=FTS, url=IA("lemoyenage0000unse_s3l5"), verification_level=S,
      notes="fts snippet: 'Jérusalem, reperdue en 1187. Il y eut en tout neuf croisades, avec des résultats militaires peu durables'."),
    # ------------------------------------------------------------------ German
    W("sj-1965-mayer-geschichte-der-kreuzzuege", "de", label="Mayer, Geschichte der Kreuzzüge (Stuttgart: Kohlhammer, 1965)", author="Hans Eberhard Mayer",
      work="Geschichte der Kreuzzüge (Urban-Bücher 86)", year_label="1965", year_sort="1965", place_publisher="Stuttgart: W. Kohlhammer", genre="Scholarship", census_frame="j_scholar",
      enumerates="partial", numbering_shorthand="C 4 ('der vierte Kreuzzug'); D named ('Der Kreuzzug gegen Damiette (1217-1221)'); a note reports others giving D 5, F 6, L1 7",
      highest_ordinal="4", organized_by="numbered chapters (named crusades)", scheme_family="", how_verified=ITEM, url=IA("bwb_S0-EDZ-120"),
      verification_level=S,
      notes="Item snippets: 'ERSTE KREUZZUG 1096-1099'; '7. DER DRITTE KREUZZUG 1187-1192'; '10. DER KINDERKREUZZUG VON 1212 UND DER KREUZZUG GEGEN DAMIETTE (1217-1221)'; 'da der vierte Kreuzzug seiner Führung'; note (checked 14 Dec in the browser): '... den fünften Kreuzzug und rechnen Friedrich II. den sechsten, Ludwig d. Hl. den siebten Kreuzzug zu'; the words before 'den fünften' are outside every snippet window. The German original of the 1972 English text: numbers to the fourth, then names."),
    W("sj-1970-brockhaus-enzyklopaedie-10", "de", label="Brockhaus Enzyklopädie, 17th ed., vol. 10 KAT-KZ (Wiesbaden: Brockhaus, 1970), art. Kreuzzüge", author="F. A. Brockhaus (publisher)",
      work="Brockhaus Enzyklopädie in zwanzig Bänden", edition="17th", year_label="1970", year_sort="1970", place_publisher="Wiesbaden: F. A. Brockhaus", volume="10", headword="Kreuzzüge",
      genre="Reference", census_frame="j_ref", enumerates="yes", numbering_shorthand="C 4 (1202-04), F 5 (1228), L1 6 (1248-54), L2 7 (1270); vol. 6 (1968, Joinville): L1 7",
      highest_ordinal="7", organized_by="narrative with numbers in parentheses", scheme_family="frederick_fifth_seven", signature_match="no", differing_slots="fifth;sixth;seventh;eighth",
      how_verified=ITEM, url=IA("brockhaus-enzyklopadie-kat-kz-1970-vol-10_1970_10"), verification_level=S,
      notes="Snippets: 'Der von Papst Innozenz III. betriebene 4. Kreuzzug 1202-04'; 'Trotzdem brach er 1228 auf (5. Kreuzzug), erreichte kampflos durch Verhandlungen'; 'Während der französ. König Ludwig IX. 1248-54 einen 6. Kreuzzug unternahm'; 'sein Zug gegen Tunis 1270 (7. Kreuzzug)'. No hit for 'Kreuzzug 1217'. Vol. 6 (1968, art. Joinville, read in the browser): 'nahm an der Seite des hl. Ludwig am siebten Kreuzzug teil' (the modern slot; coded alt). The Brockhaus article keeps the Frederick-fifth seven of 1931. Checked 14 Dec in the signed-in browser (item fts, raw snippets): wording confirmed."),
    W("sj-1976-propylaeen-weltgeschichte-islam", "de", label="Propyläen Weltgeschichte, Summa Historica / Islam volume (Berlin: Propyläen, 1976 printing)", author="Golo Mann et al. (eds.)",
      work="Propyläen Weltgeschichte (Islam volume)", year_label="1976", year_sort="1976", place_publisher="Berlin: Propyläen", genre="Universal history", census_frame="j_scholar",
      enumerates="partial", numbering_shorthand="L1 7 ('im Siebenten Kreuzzug Damiette besetzt')", highest_ordinal="7", organized_by="narrative", scheme_family="",
      how_verified=FTS, url=IA("propylenweltgesc0000na_w0w1"), verification_level=S,
      notes="fts snippet: 'starb, eben als Ludwig IX., der Heilige, im Siebenten Kreuzzug Damiette besetzt hatte'. The 1932 Propyläen (session 1) had F 5. Volume and authorship to check (the Islam chapter may be a translation)."),
    W("sj-1980-kuhn-imperium-der-paepste", "de", label="Kühner, Das Imperium der Päpste (1980)", author="[archive.org creator key 'kuhn'; Hans Kühner? to check]",
      work="Das Imperium der Päpste: Kirchengeschichte", year_label="1980", year_sort="1980", genre="Church history", census_frame="j_church", enumerates="no",
      numbering_shorthand="total 8 ('Die willkürlich gezählten acht Kreuzzüge')", organized_by="narrative", scheme_family="stated_only", how_verified=FTS, url=IA("dasimperiumderpa0000kuhn"),
      verification_level=S, notes="fts snippet: 'Die willkürlich gezählten acht Kreuzzüge wurden von einer [gan]zen Reihe von Nebenkreuzzügen'. A German count of eight, called arbitrary."),
    W("sj-1984-wisniewski-kreuzzugsdichtung", "de", label="Wisniewski, Kreuzzugsdichtung: Idealität in der Wirklichkeit (Darmstadt, 1984)", author="Roswitha Wisniewski",
      work="Kreuzzugsdichtung: Idealität in der Wirklichkeit", year_label="1984", year_sort="1984", place_publisher="Darmstadt: Wissenschaftliche Buchgesellschaft", genre="Scholarship",
      census_frame="j_scholar", enumerates="no", numbering_shorthand="total 7 or 8 ('sieben oder acht Kreuzzüge')", organized_by="narrative", scheme_family="stated_only",
      how_verified=FTS, url=IA("kreuzzugsdichtun0000wisn"), verification_level=S,
      notes="fts snippet: '[man] hat sich daran gewöhnt, sieben oder acht Kreuzzüge zu unterscheiden, obwohl diese Zählung'."),
    W("sj-1986-ohler-reisen-im-mittelalter", "de", label="Ohler, Reisen im Mittelalter (Munich: Artemis, 1986)", author="Norbert Ohler", work="Reisen im Mittelalter", year_label="1986",
      year_sort="1986", place_publisher="Munich: Artemis", genre="Scholarship", census_frame="j_scholar", enumerates="no", numbering_shorthand="total 7 or 8 ('von eins bis sieben bzw. acht')",
      organized_by="narrative", scheme_family="stated_only", how_verified=FTS, url=IA("reisenimmittelal0000ohle"), verification_level=S,
      notes="fts snippet: 'Die Zählung der Kreuzzüge von eins bis sieben bzw. acht ist nicht'."),
    W("sj-1993-archaeologie-grosse-abenteuer", "de", label="Archäologie: die großen Abenteuer (1993)", author="[not in metadata; probably a translation; to check]",
      work="Archäologie: die großen Abenteuer", year_label="1993", year_sort="1993", genre="Popular history", census_frame="strand_j_sweep", enumerates="partial",
      numbering_shorthand="L2 9, alt L2 8 ('neunten (nach einer anderen Zählung auf dem achten) Kreuzzug vor Tunis')", highest_ordinal="9", organized_by="narrative",
      scheme_family="other", how_verified=FTS, url=IA("isbn_9783860702031"), verification_level=S,
      notes="fts snippet: '[auf dem] neunten (nach einer anderen Zählung auf dem achten) Kreuzzug vor Tunis einer Seuche erlegen'. A German book giving Tunis as ninth, with eighth as the other count."),
    # ------------------------------------------------------------------ Italian, Spanish
    W("sj-1995-enciclopedia-zanichelli", "it", label="Enciclopedia Zanichelli 1995 (Bologna: Zanichelli, 1994)", author="Edigeo (ed.)", work="Enciclopedia Zanichelli 1995: dizionario enciclopedico",
      year_label="1994 (title 1995)", year_sort="1994", place_publisher="Bologna: Zanichelli", headword="crociate", genre="Reference", census_frame="j_ref", enumerates="no",
      numbering_shorthand="total 7, alt 8 ('sette (o otto) crociate')", organized_by="entry", scheme_family="stated_only", how_verified=FTS, url=IA("enciclopediazani00edig"),
      verification_level=S, notes="fts snippet: 'Tradizionalmente si considerano sette (o otto) crociate, ma tale formalizzazione non rende conto'."),
    W("sj-1960-enciclopedia-barsa", "es", label="Enciclopedia Barsa (Chicago and Mexico: Encyclopaedia Britannica, 1960)", author="Encyclopaedia Britannica (publisher)",
      work="Enciclopedia Barsa", year_label="1960", year_sort="1960", place_publisher="Chicago, Mexico: Encyclopaedia Britannica", genre="Reference", census_frame="j_ref",
      enumerates="no", numbering_shorthand="total 7 ('Las siete cruzadas que se realizaron de 1096 a 1279' [sic])", organized_by="narrative", scheme_family="stated_only",
      tradition="US", how_verified=FTS, url=IA("bwb_S0-DSE-831_6"), verification_level=S,
      notes="fts snippet: 'Las siete cruzadas que se realizaron de 1096 a 1279 no llegaron'. Britannica's Spanish-language encyclopedia for Latin America counts seven while the English Britannica counted eight; volume and article not identified (snippet only)."),
]

# (work_id, count, referent, claim_type, ordinal, phrase, locator, extra)
X = {}
FT = {"verification_level": "full_text"}
CL = [
    # Columbia 1950 (existing row; open copy read in full)
    ("sj-1950-columbia-encyclopedia-2", "main", "C", "ordinal", "4", "Innocent III, who became pope in 1198, launched the Fourth Crusade, 1202-4", "art. CRUSADES; djvu text of columbiaencyclop030445mbp", FT),
    ("sj-1950-columbia-encyclopedia-2", "main", "E", "ordinal", "9", "The Ninth Crusade, 1271-72, was led by Prince Edward (later EDWARD I of England)", "art. CRUSADES; djvu text of columbiaencyclop030445mbp", FT),
    ("sj-1953-columbia-viking-desk", "main", "D", "ordinal", "5", "The Fifth Crusade, 1217-21, preached by Innocent III, was aimed at Egypt", "item search snippet", X),
    ("sj-1953-columbia-viking-desk", "main", "F", "ordinal", "6", "The Sixth Crusade, 1228- 29, undertaken by Emperor Frederick II", "item search snippet", X),
    ("sj-1953-columbia-viking-desk", "main", "L1", "ordinal", "7", "led to the Seventh Crusade, 1248-54, led by Louis IX of France", "item search snippet", X),
    ("sj-1953-columbia-viking-desk", "main", "L2", "ordinal", "8", "his death cut short the Eighth Crusade (1270)", "item search snippet", X),
    ("sj-1953-columbia-viking-desk", "main", "E", "ordinal", "9", "The Ninth Crusade, 1271-72, led by Prince Edward (later Edward", "item search snippet", X),
    ("sj-1956-pictorial-history-world", "main", "C", "ordinal", "4", "Pope Innocent III launched the Fourth Crusade", "item search snippet", X),
    ("sj-1956-pictorial-history-world", "main", "F", "ordinal", "6", "He tried again in 1228 and in this Sixth Crusade succeeded in gaining Jerusalem by treaty", "item search snippet", X),
    ("sj-1956-pictorial-history-world", "main", "L1", "ordinal", "7", "SEVENTH CRUSADE (1248-54), by Louis IX of France", "item search snippet", X),
    ("sj-1956-pictorial-history-world", "main", "L2", "ordinal", "8", "In 1270 St. Louis started on Eighth Crusade but died of the plague", "item search snippet", X),
    ("sj-1956-pictorial-history-world", "main", "E", "ordinal", "9", "Ninth Crusade of Edward of England (1271) failed also", "item search snippet", X),
    ("sj-1960-guinness-book-records", "main", "", "total", "9", "the Holy War comprising nine Crusades from the First (1096-1104) to the Ninth (1270-91)", "item search snippet (longest war)", X),
    ("sj-1960-guinness-book-records", "main", "R0123", "ordinal", "9", "to the Ninth (1270-91)", "item search snippet (longest war)", {**X, "shared_with": "L2;E"}),
    ("sj-1961-mcsorley-outline-history-church", "main", "C", "ordinal", "4", "He inspired the Fourth Crusade", "item search snippet", X),
    ("sj-1961-mcsorley-outline-history-church", "main", "F", "ordinal", "5", "In the Fifth Crusade (1228-1229) Emperor Frederick II", "item search snippet", X),
    ("sj-1961-mcsorley-outline-history-church", "main", "L1", "ordinal", "6", "The Sixth Crusade (1248-1254), led by St. Louis IX", "item search snippet", X),
    ("sj-1961-mcsorley-outline-history-church", "main", "L2", "ordinal", "7", "The Seventh Crusade (1270), also under the leadership of", "item search snippet", X),
    ("sj-1961-mcsorley-outline-history-church", "alt", "D", "ordinal", "5", "1217 Honorius III organizes Fifth Crusade", "item search snippet (chronological table)", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "C", "ordinal", "4", "Fourth Crusade, 1201-1204", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "D", "ordinal", "5", "Fifth Crusade 1219-1221. Inspired by Innocent III, abortive", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "F", "ordinal", "6", "Sixth Crusade 1229. Under Frederick II", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "L1", "ordinal", "7", "Seventh Crusade Under Louis IX of France, 1248", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "L2", "ordinal", "8", "Eighth Crusade 1270. Under Louis IX of France", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "main", "", "total", "9", "In all, there were nine crusades, mostly abortive", "item search snippet", X),
    ("sj-1964-wedeck-concise-dictionary", "alt", "B", "ordinal", "6", "Gaza Sixth Crusade collapsed at Gaza, 1239", "item search snippet (entry Gaza)", X),
    ("sj-1964-wedeck-concise-dictionary", "alt", "L1", "ordinal", "6", "Attached to Louis IX on Sixth Crusade. Author of History of St. Louis", "item search snippet (entry Joinville)", X),
    ("sj-1964-world-book-4", "main", "C", "ordinal", "4", "The Fourth Crusade (1202-1204) followed the vigorous preaching", "item search snippet", X),
    ("sj-1964-world-book-4", "main", "D", "unnumbered", "", "between 1217 and 1221 is sometimes called the Fifth Crusade, and sometimes not numbered", "item search snippet", X),
    ("sj-1964-world-book-4", "alt", "D", "ordinal", "5", "between 1217 and 1221 is sometimes called the Fifth Crusade", "item search snippet", X),
    ("sj-1964-world-book-4", "main", "F", "ordinal", "5", "in 1228-1229 is called the Fifth Crusade by some historians, and the Sixth by others", "item search snippet", X),
    ("sj-1964-world-book-4", "alt", "F", "ordinal", "6", "and the Sixth by others", "item search snippet", X),
    ("sj-1964-world-book-4", "main", "L1", "ordinal", "6", "The Sixth (or Seventh) Crusade (1248- 1254)", "item search snippet", X),
    ("sj-1964-world-book-4", "alt", "L1", "ordinal", "7", "The Sixth (or Seventh) Crusade (1248- 1254)", "item search snippet", X),
    ("sj-1964-world-book-4", "main", "L2", "ordinal", "7", "the Seventh (or Eighth) Crusade (1270), both led by Louis IX", "item search snippet", X),
    ("sj-1964-world-book-4", "alt", "L2", "ordinal", "8", "the Seventh (or Eighth) Crusade (1270)", "item search snippet", X),
    ("sj-1965-colliers-7", "main", "C", "ordinal", "4", "Initiated by Pope Innocent III, the Fourth Crusade", "item search snippet", X),
    ("sj-1965-colliers-7", "main", "F", "ordinal", "5", "Fifth Crusade (1228-1229)", "item search snippet", X),
    ("sj-1965-colliers-7", "main", "L1", "ordinal", "6", "The Sixth Crusade (1248-1250). Led by King Louis IX", "item search snippet", X),
    ("sj-1965-colliers-7", "main", "L2", "ordinal", "7", "Seventh Crusade (1270). Disregarding his advisers, King", "item search snippet", X),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "main", "C", "ordinal", "4", "Fourth Crusade (1202-04)", "item search snippet", X),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "main", "D", "ordinal", "5", "Fifth Crusade (1218-21). This designation is usually applied to the campaign in Egypt", "item search snippet", X),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "main", "F", "ordinal", "6", "Sixth Crusade (1228-29)", "item search snippet", X),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "main", "L1", "ordinal", "7", "Seventh Crusade (1248-54)", "item search snippet", X),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "main", "L2", "ordinal", "8", "Eighth Crusade (1270)", "item search snippet", X),
    ("sj-1974-eb15-macropaedia-5", "main", "C", "ordinal", "4", "THE FOURTH CRUSADE AND THE LATIN EMPIRE OF CONSTANTINOPLE", "item search snippet (heading)", X),
    ("sj-1974-eb15-macropaedia-5", "main", "D", "ordinal", "5", "The Fifth Crusade. In Europe after the Fourth Crusade", "item search snippet (heading)", X),
    ("sj-1974-eb15-macropaedia-5", "main", "F", "ordinal", "6", "The Sixth Crusade. The failure of the Fifth Crusade placed", "item search snippet (heading)", X),
    ("sj-1974-eb15-macropaedia-5", "main", "L1", "unnumbered", "", "The Crusade of Louis IX of France", "item search snippet (contents)", X),
    ("sj-1974-eb15-macropaedia-5", "main", "L2", "ordinal", "8", "the French king's second venture, the Eighth Crusade, never reached the East", "item search snippet", X),
    ("sj-1975-new-columbia-encyclopedia", "main", "D", "ordinal", "5", "began to preach the Fifth Crusade, 1217-21", "item search snippet", X),
    ("sj-1975-new-columbia-encyclopedia", "main", "F", "ordinal", "6", "The Sixth Crusade, 1228-29, undertaken by Holy Roman Emperor FREDERICK", "item search snippet", X),
    ("sj-1975-new-columbia-encyclopedia", "main", "L1", "ordinal", "7", "This event led to the Seventh Crusade, 1248-54", "item search snippet", X),
    ("sj-1975-new-columbia-encyclopedia", "main", "L2", "ordinal", "8", "caused Louis IX to undertake the Eighth Crusade, 1270", "item search snippet", X),
    ("sj-1975-new-columbia-encyclopedia", "main", "E", "ordinal", "9", "The Ninth Crusade, 1271-72, was led by Prince Edward (later EDWARD", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "C", "ordinal", "4", "The Fourth Crusade (1202-04), supported by Pope Innocent III", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "D", "ordinal", "5", "After the failure of the Fifth Crusade, 1218-21", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "F", "ordinal", "6", "sailed on the Sixth Crusade (1228-9) while actually excommunicate", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "L1", "ordinal", "7", "made another attack on Cairo in the Seventh Crusade of 1248-50", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "L2", "ordinal", "8", "set out again on the Eighth Crusade (1270) but died in Tunis", "item search snippet", X),
    ("sj-1989-new-joy-of-knowledge", "main", "E", "included", "", "died in Tunis; Prince Edward (later", "item search snippet", {"shared_with": "L2"}),
    ("sj-1995-bunson-encyclopedia-middle-ages", "main", "C", "ordinal", "4", "1202-1204 The Fourth Crusade is called by Pope Innocent III", "item search snippet (chronology)", X),
    ("sj-1995-bunson-encyclopedia-middle-ages", "main", "D", "ordinal", "5", "1217-1221 The Fifth Crusade is launched at the behest of Pope Innocent", "item search snippet (chronology)", X),
    ("sj-1995-bunson-encyclopedia-middle-ages", "main", "L1", "ordinal", "7", "recapture Jerusalem, spurring the Seventh Crusade", "item search snippet (chronology)", X),
    ("sj-1995-bunson-encyclopedia-middle-ages", "main", "L2", "ordinal", "8", "1270 The Eighth Crusade is launched by King Louis IX", "item search snippet (chronology)", X),
    ("sj-1995-bunson-encyclopedia-middle-ages", "main", "E", "ordinal", "9", "1271-1272 The Ninth Crusade is led by Prince Edward (later King", "item search snippet (chronology)", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "C", "ordinal", "4", "The Fourth Crusade (1202-1204) became infamous", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "D", "ordinal", "5", "During the Fifth Crusade (1217—1221) the port of Damietta", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "F", "ordinal", "6", "The Sixth Crusade (1228-1229) ended in a truce", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "L1", "ordinal", "7", "The Seventh Crusade (1248-1254) was the personal doing of Louis", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "L2", "ordinal", "8", "the abortive Eighth Crusade of 1270", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "E", "ordinal", "9", "The Ninth Crusade was purely English, led by Prince Edward", "item search snippet", X),
    ("sj-2001-historical-dictionary-world-political-geography", "main", "", "total", "9", "In all, there were nine Crusades and one 'Children's Crusade'", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "C", "ordinal", "4", "The Fourth Crusade (1202-1204) degenerated from its inception", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "D", "ordinal", "5", "The Fifth Crusade (1217-1221) ended in failure, but the Sixth", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "F", "ordinal", "6", "He preached the cause of the Sixth Crusade (1228)", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "L1", "ordinal", "7", "the Seventh Crusade (1248-1254) as well as the Eighth (1270)", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "L2", "ordinal", "8", "as well as the Eighth (1270)", "item search snippet", X),
    ("sj-1969-laymans-guide-christian-terms", "main", "E", "ordinal", "9", "The Ninth Crusade (1271-1272) led by Edward I of England", "item search snippet", X),
    ("sj-1969-christian-pagan", "main", "C", "ordinal", "4", "Fourth Crusade. (1202) Pope Innocent III again summoned", "item search snippet", X),
    ("sj-1969-christian-pagan", "main", "D", "ordinal", "5", "Fifth Crusade. (1217) Pope Innocent III once again appealed", "item search snippet", X),
    ("sj-1969-christian-pagan", "main", "F", "ordinal", "6", "Sixth Crusade. Emperor Frederick II led his armies", "item search snippet", X),
    ("sj-1969-christian-pagan", "main", "E", "ordinal", "9", "Ninth Crusade. (1271) Edward I of England concluded", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "C", "ordinal", "4", "the Fourth Crusade (1202-1204)", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "D", "ordinal", "5", "the Fifth Crusade (1217-21)", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "F", "ordinal", "6", "the Sixth Crusade (1228-29) ... The Sixth Crusade is also known as the Crusade of Frederick II", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "L1", "ordinal", "7", "the Seventh Crusade (1248-54)", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "L2", "ordinal", "8", "the Eighth Crusade (1270)", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "E", "ordinal", "9", "and the Ninth Crusade (1271-72)", "item search snippet", X),
    ("sj-1982-edelstein-unacknowledged-harmony", "main", "", "total", "9", "there were nine Crusades in all", "item search snippet", X),
    ("sj-1991-watt-muslim-christian-encounters", "main", "", "total", "8", "There are reckoned to have been eight Crusades in all", "fts snippet", X),
    ("sj-1999-handy-history-answer-book", "main", "CH", "ordinal", "9", "A ninth Crusade, in 1212, was particularly tragic: Called the Children's", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "C", "ordinal", "4", "By the time of the Fourth Crusade (1202-04)", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "D", "ordinal", "5", "The Fifth Crusade (1217-21), also ordered by Innocent III", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "F", "ordinal", "6", "led the Sixth Crusade (1228-29)", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "B", "ordinal", "7", "Gregory also organized the Seventh Crusade (1239-40), another failure", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "L1", "ordinal", "8", "The last two numbered Crusades, the Eighth (1248-54) and Ninth (1270-72)", "item search snippet", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "L2", "ordinal", "9", "1270-72 In the Ninth Crusade, last of the numbered crusades, King Louis IX", "item search snippet (timeline)", X),
    ("sj-2001-knight-middle-ages-uxl", "main", "E", "included", "", "Ninth (1270-72)", "item search snippet (dates include Edward's expedition)", {"shared_with": "L2"}),
    ("sj-1972-mayer-crusades-gillingham", "main", "C", "ordinal", "4", "9. The Fourth Crusade (1198-1204) and Frankish Greece", "item search snippet (contents)", X),
    ("sj-1972-mayer-crusades-gillingham", "main", "D", "ordinal", "5", "During the Fifth Crusade, the climax of his career", "item search snippet", X),
    ("sj-1972-mayer-crusades-gillingham", "main", "L1", "unnumbered", "", "13. Saint Louis's First Crusade (1248-1254) and the Mongol Invasions", "item search snippet (contents)", X),
    ("sj-1987-riley-smith-short-history", "main", "C", "ordinal", "4", "The Fourth Crusade 121", "item search snippet (contents)", X),
    ("sj-1987-riley-smith-short-history", "main", "D", "ordinal", "5", "The course of the Fifth Crusade 145", "item search snippet (contents)", X),
    ("sj-1987-riley-smith-short-history", "main", "F", "unnumbered", "", "The crusade of Frederick", "item search snippet (contents)", X),
    ("sj-1989-hallam-chronicles-of-the-crusades", "main", "", "total", "9", "Nine Crusades and Two Hundred Years of Bitter Conflict for the Holy Land", "item search snippet (title page)", X),
    ("sj-1989-hallam-chronicles-of-the-crusades", "main", "C", "ordinal", "4", "THE FOURTH CRUSADE 1202-1204", "item search snippet", X),
    ("sj-1989-hallam-chronicles-of-the-crusades", "main", "D", "ordinal", "5", "the Fifth Crusade (1217-19), whose forces had captured Damietta", "item search snippet", X),
    ("sj-1995-riley-smith-oxford-illustrated", "main", "C", "ordinal", "4", "sailed to the East in 1202—4 (the Fourth Crusade", "item search snippet", X),
    ("sj-1995-riley-smith-oxford-illustrated", "main", "R0124", "ordinal", "5", "1217—29 (the Fifth Crusade, which ended with the recovery of Jerusalem", "item search snippet", {**X, "shared_with": "D;F"}),
    ("sj-1999-madden-concise-history", "main", "C", "ordinal", "4", "The Fourth Crusade, 1201-1204", "item search snippet (contents)", X),
    ("sj-1999-madden-concise-history", "main", "D", "ordinal", "5", "The Fifth Crusade, 1218-1221", "item search snippet (map list)", X),
    ("sj-1999-madden-concise-history", "main", "F", "unnumbered", "", "THE FIFTH CRUSADE AND THE CRUSADE OF FREDERICK", "item search snippet (contents)", X),
    # French
    ("sj-1960-grand-larousse-encyclopedique-3", "main", "C", "ordinal", "4", "IVe croisade 1202-1204", "snippet (map key)", X),
    ("sj-1960-grand-larousse-encyclopedique-3", "main", "D", "ordinal", "5", "Ve croisade 1217-1221", "snippet (map key)", X),
    ("sj-1960-grand-larousse-encyclopedique-3", "main", "L1", "ordinal", "7", "VIIe croisade 1248-1254", "snippet (map key)", X),
    ("sj-1967-encyclopedie-de-la-jeunesse", "main", "", "total", "9", "Il y eut en tout neuf croisades", "fts snippet", X),
    ("sj-1974-robert-dictionnaire-noms-propres", "main", "L2", "ordinal", "8", "huitième croisade, mais mourut devant Tunis", "fts snippet (browser check 14 Dec)", X),
    ("sj-1974-robert-dictionnaire-noms-propres", "alt", "R0125", "ordinal", "9", "On peut compter aussi une neuvième croisade qui ne réussit pas à sauver Acre", "fts snippet", X),
    ("sj-1988-micro-robert", "main", "", "total", "9", "neuf croisades se succédèrent en Orient", "fts snippet", X),
    ("sj-1988-micro-robert", "main", "L2", "ordinal", "8", "la huitième croisade (1270), mort de Louis IX devant Tunis", "fts snippet (browser check 14 Dec)", X),
    ("sj-1988-micro-robert", "main", "R0125", "ordinal", "9", "la neuvième croisade (1291), échec devant Acre", "fts snippet", X),
    ("sj-2001-le-moyen-age-juvenile", "main", "", "total", "9", "Il y eut en tout neuf croisades", "fts snippet", X),
    # German
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "main", "C", "ordinal", "4", "da der vierte Kreuzzug seiner Führung", "item search snippet", X),
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "main", "D", "unnumbered", "", "DER KREUZZUG GEGEN DAMIETTE (1217-1221)", "item search snippet (chapter 10 heading)", X),
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "reported", "D", "ordinal", "5", "den fünften Kreuzzug und rechnen Friedrich II. den sechsten", "item search snippet (note on counts; referent of 'den fünften' inferred from Damiette context)", X),
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "reported", "F", "ordinal", "6", "Friedrich II. den sechsten, Ludwig d. Hl. den siebten Kreuzzug zu", "item search snippet (note on counts)", X),
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "reported", "L1", "ordinal", "7", "Ludwig d. Hl. den siebten Kreuzzug zu", "item search snippet (note on counts)", X),
    ("sj-1970-brockhaus-enzyklopaedie-10", "main", "C", "ordinal", "4", "Der von Papst Innozenz III. betriebene 4. Kreuzzug 1202-04", "snippet", X),
    ("sj-1970-brockhaus-enzyklopaedie-10", "main", "F", "ordinal", "5", "Trotzdem brach er 1228 auf (5. Kreuzzug)", "snippet", X),
    ("sj-1970-brockhaus-enzyklopaedie-10", "main", "L1", "ordinal", "6", "Ludwig IX. 1248-54 einen 6. Kreuzzug unternahm", "snippet", X),
    ("sj-1970-brockhaus-enzyklopaedie-10", "main", "L2", "ordinal", "7", "sein Zug gegen Tunis 1270 (7. Kreuzzug)", "snippet", X),
    ("sj-1970-brockhaus-enzyklopaedie-10", "alt", "L1", "ordinal", "7", "JOINVILLE nahm an der Seite des hl. Ludwig am siebten Kreuzzug teil", "fts snippet, vol. 6 (1968), art. Joinville", X),
    ("sj-1976-propylaeen-weltgeschichte-islam", "main", "L1", "ordinal", "7", "Ludwig IX., der Heilige, im Siebenten Kreuzzug Damiette besetzt hatte", "fts snippet", X),
    ("sj-1980-kuhn-imperium-der-paepste", "main", "", "total", "8", "Die willkürlich gezählten acht Kreuzzüge", "fts snippet", X),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "main", "", "total", "7", "sieben oder acht Kreuzzüge zu unterscheiden", "fts snippet", X),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "alt", "", "total", "8", "sieben oder acht Kreuzzüge zu unterscheiden", "fts snippet", X),
    ("sj-1986-ohler-reisen-im-mittelalter", "main", "", "total", "7", "Die Zählung der Kreuzzüge von eins bis sieben bzw. acht", "fts snippet", X),
    ("sj-1986-ohler-reisen-im-mittelalter", "alt", "", "total", "8", "von eins bis sieben bzw. acht", "fts snippet", X),
    ("sj-1993-archaeologie-grosse-abenteuer", "main", "L2", "ordinal", "9", "neunten (nach einer anderen Zählung auf dem achten) Kreuzzug vor Tunis", "fts snippet", X),
    ("sj-1993-archaeologie-grosse-abenteuer", "alt", "L2", "ordinal", "8", "nach einer anderen Zählung auf dem achten", "fts snippet", X),
    # Italian, Spanish
    ("sj-1995-enciclopedia-zanichelli", "main", "", "total", "7", "Tradizionalmente si considerano sette (o otto) crociate", "fts snippet", X),
    ("sj-1995-enciclopedia-zanichelli", "alt", "", "total", "8", "sette (o otto) crociate", "fts snippet", X),
    ("sj-1960-enciclopedia-barsa", "main", "", "total", "7", "Las siete cruzadas que se realizaron de 1096 a 1279", "fts snippet", X),
]

REASONS = [
    ("sj-1950-columbia-encyclopedia-2", "disclaimer", "ordinal", "", "The later Crusades were for the most part only expeditions to assist those who already were in the Holy Land; they are a single current, and dates are given them only for convenience",
     "full_text", "Columbia 2nd ed. 1950, art. CRUSADES (open copy). The same sentence frames the numbered list that ends with Edward's ninth."),
    ("sj-1961-mcsorley-outline-history-church", "disclaimer", "ordinal", "", "The numbering of the Crusades is arbitrary— a conventional highlighting", "snippet", ""),
    ("sj-1964-world-book-4", "alternative_reckoning", "ordinal", "D;F;L1;L2", "is called the Fifth Crusade by some historians, and the Sixth by others", "snippet", "Both counts printed; Frederick-fifth first."),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "statement_of_custom", "ordinal", "", "The numbering of the Crusades as here presented has become traditional, but the Crusades were in fact almost a continuous movement, the numbered Crusades only marking periods of major effort",
     "snippet", ""),
    ("sj-1972-mayer-crusades-gillingham", "disclaimer", "ordinal", "", "— in any event somewhat dubious — numbering of the crusades lacks all consistency", "snippet", "Mayer lists the three later counts (Constable 2001 quotes the note in full)."),
    ("sj-1965-mayer-geschichte-der-kreuzzuege", "alternative_reckoning", "ordinal", "D;F;L1", "den fünften Kreuzzug und rechnen Friedrich II. den sechsten, Ludwig d. Hl. den siebten Kreuzzug zu", "snippet", "German original of the note; the start of the sentence is outside the snippet window."),
    ("sj-2001-constable-historiography", "explanation", "ordinal", "", "This raises the question, to which no satisfactory answer has so far been given, of the numbering of the crusades, which differs widely both in the sources and in subsequent histories",
     "full_text", "Also: 'The numbers given to the crusades by later writers ... also deserve to be studied.'"),
    ("sj-1962-pernoud-crusades", "statement_of_custom", "ordinal", "", "The customary numbering of the Crusades has been followed in the above chronology", "snippet", "Note to the chronology (1963 printing, crusades0000pern; also pernoud0000unse)."),
    ("sj-1980-kuhn-imperium-der-paepste", "disclaimer", "total", "", "Die willkürlich gezählten acht Kreuzzüge", "snippet", ""),
    ("sj-1984-wisniewski-kreuzzugsdichtung", "statement_of_custom", "total", "", "hat sich daran gewöhnt, sieben oder acht Kreuzzüge zu unterscheiden, obwohl diese Zählung", "snippet", ""),
    ("sj-1986-ohler-reisen-im-mittelalter", "disclaimer", "total", "", "Die Zählung der Kreuzzüge von eins bis sieben bzw. acht ist nicht", "snippet", ""),
    ("sj-1995-enciclopedia-zanichelli", "disclaimer", "total", "", "Tradizionalmente si considerano sette (o otto) crociate, ma tale formalizzazione non rende conto", "snippet", ""),
    ("sj-1991-watt-muslim-christian-encounters", "statement_of_custom", "total", "", "There are reckoned to have been eight Crusades in all, and there were other expeditions", "snippet", ""),
    ("sj-1974-robert-dictionnaire-noms-propres", "alternative_reckoning", "ordinal", "", "On peut compter aussi une neuvième croisade qui ne réussit pas à sauver Acre", "snippet", "Optional ninth = 1291."),
]

STEMMA = [
    ("sj-1953-columbia-viking-desk", "sj-1950-columbia-encyclopedia-2", "", "", "documented", "Desk abridgment of the Columbia Encyclopedia; same sentences."),
    ("sj-1975-new-columbia-encyclopedia", "sj-1950-columbia-encyclopedia-2", "", "", "documented", "Next edition of the same work; same sentences revised."),
    ("sj-1988-micro-robert", "sj-1974-robert-dictionnaire-noms-propres", "", "", "inferred", "Same publisher; ninth = 1291 Acre in both."),
    ("sj-1972-mayer-crusades-gillingham", "sj-1965-mayer-geschichte-der-kreuzzuege", "", "", "documented", "English translation (John Gillingham) of the German book."),
]

REFERENTS = [
    ("R0123", "author_defined", "ninth crusade = 1270-91 (Guinness Book of Records)", "1270", "1291", "", "", "sj-1960-guinness-book-records", "Tunis, Edward's expedition and on to the fall of Acre"),
    ("R0124", "author_defined", "fifth crusade = 1217-29 (Riley-Smith, Oxford Illustrated History)", "1217", "1229", "", "", "sj-1995-riley-smith-oxford-illustrated", "Damietta and Frederick II together"),
    ("R0125", "event", "Fall of Acre, 1291 (Le Robert's optional 'neuvième croisade')", "1291", "1291", "levant", "muslims", "", "No Western expedition; Le Robert 1974-2000"),
]
RLINKS = [("R0123", "comprises", "L2", ""), ("R0123", "comprises", "E", ""), ("R0124", "comprises", "D", ""), ("R0124", "comprises", "F", "")]

FRAME = [
    ("JR02", "j_ref", "General encyclopedias and dictionaries, 1960-2001", "Columbia family, Britannica 15th ed., World Book, Collier's, Funk & Wagnalls, Guinness, Grand Larousse encyclopédique, Le Robert, Brockhaus Enzyklopädie, Zanichelli, Barsa",
     "1950-2001", "English;French;German;Italian;Spanish", "reference", "archive.org (lending copies by item search)",
     "sj-1953-columbia-viking-desk;sj-1975-new-columbia-encyclopedia;sj-1974-eb15-macropaedia-5;sj-1964-world-book-4;sj-1965-colliers-7;sj-1972-funk-wagnalls-new-encyclopedia-7;sj-1960-guinness-book-records;sj-1964-wedeck-concise-dictionary;sj-1989-new-joy-of-knowledge;sj-1995-bunson-encyclopedia-middle-ages;sj-2001-historical-dictionary-world-political-geography;sj-1960-grand-larousse-encyclopedique-3;sj-1974-robert-dictionnaire-noms-propres;sj-1988-micro-robert;sj-1970-brockhaus-enzyklopaedie-10;sj-1995-enciclopedia-zanichelli;sj-1960-enciclopedia-barsa",
     "partial", "Session 2. Not reached: Americana 1960s-90s Crusades volume, EB15 Micropaedia and the 1985 Macropaedia, Encyclopaedia Universalis, Meyers Enzyklopädisches Lexikon (1971-79), Brockhaus 19th ed. (1986-94), Lexikon des Mittelalters (1991), Dictionary of the Middle Ages (1983), Treccani appendices, Garzanti, Espasa supplements; the browser device went offline before the French, German, Italian and Spanish item reads returned",
     "1", "full"),
    ("JK02", "j_scholar", "Scholarship and syntheses, 1960-2001", "Mayer (1965, 1972), Riley-Smith (1987, 1991, 1995), Madden (1999), Hallam (1989), Constable (2001), Wisniewski, Ohler",
     "1960-2001", "English;German", "high_narrative", "archive.org", "sj-1965-mayer-geschichte-der-kreuzzuege;sj-1972-mayer-crusades-gillingham;sj-1987-riley-smith-short-history;sj-1995-riley-smith-oxford-illustrated;sj-1999-madden-concise-history;sj-1989-hallam-chronicles-of-the-crusades;sj-2001-constable-historiography;sj-1984-wisniewski-kreuzzugsdichtung;sj-1986-ohler-reisen-im-mittelalter;sj-1976-propylaeen-weltgeschichte-islam",
     "partial", "Setton's Wisconsin History vols. 1-6 (1955-89) not reached beyond the existing 1962 row; Prawer, Richard, Tyerman, Housley not read", "1", "sample"),
    ("JS02", "j_school", "School and juvenile books, 1960-2001", "UXL Middle Ages, Encyclopédie de la jeunesse, Le Moyen Âge (juvenile)", "1960-2001", "English;French", "school", "archive.org",
     "sj-2001-knight-middle-ages-uxl;sj-1967-encyclopedie-de-la-jeunesse;sj-2001-le-moyen-age-juvenile", "partial", "Found by sweep. Official programmes and the standard French and German textbooks of 1960-2001 not read", "2", "sample"),
]
WA = [
    ("sj-1953-columbia-viking-desk", "JR02", "reference", "general", "none_stated", "Viking", "Columbia", "Snippet"),
    ("sj-1975-new-columbia-encyclopedia", "JR02", "reference", "general", "none_stated", "Columbia University Press", "Columbia", "Snippet"),
    ("sj-1974-eb15-macropaedia-5", "JR02", "reference", "general", "none_stated", "Encyclopaedia Britannica", "Britannica 15th ed.", "Snippet"),
    ("sj-1964-world-book-4", "JR02", "reference", "school", "none_stated", "Field Enterprises", "World Book", "Snippet"),
    ("sj-1965-colliers-7", "JR02", "reference", "general", "none_stated", "Crowell-Collier", "Collier's", "Snippet"),
    ("sj-1972-funk-wagnalls-new-encyclopedia-7", "JR02", "reference", "general", "none_stated", "Funk & Wagnalls", "", "Snippet"),
    ("sj-1960-guinness-book-records", "JR02", "reference", "general", "none_stated", "Guinness Superlatives", "Guinness", "Snippet; sentence to 1992"),
    ("sj-1970-brockhaus-enzyklopaedie-10", "JR02", "reference", "general", "none_stated", "Brockhaus", "Brockhaus Enzyklopädie", "Snippet (browser item fts)"),
    ("sj-1960-grand-larousse-encyclopedique-3", "JR02", "reference", "general", "none_stated", "Larousse", "Grand Larousse encyclopédique", "Snippet via web-fetch"),
    ("sj-1974-robert-dictionnaire-noms-propres", "JR02", "reference", "general", "none_stated", "Le Robert", "Petit Robert 2", "Snippet"),
    ("sj-1988-micro-robert", "JR02", "reference", "school", "none_stated", "Le Robert", "Micro-Robert", "Snippet"),
    ("sj-2001-knight-middle-ages-uxl", "JS02", "school", "school", "none_stated", "UXL/Gale", "UXL Middle Ages Reference Library", "Snippet"),
    ("sj-2001-constable-historiography", "JK02", "high_narrative", "scholarly", "none_stated", "Dumbarton Oaks", "", ""),
]

FC = "archive.org full-text search (fts), browser console (signed in)"
LOG = [(FC, q, "year 1960-2001", n, ex, added) for q, n, ex, added in [
    ('"ninth crusade"', "352", "200", "sj-1956-pictorial-history-world; sj-1969-laymans-guide-christian-terms; sj-1969-christian-pagan; sj-1982-edelstein-unacknowledged-harmony; sj-1995-bunson-encyclopedia-middle-ages; sj-1999-handy-history-answer-book; sj-2001-knight-middle-ages-uxl; sj-2001-historical-dictionary-world-political-geography (most hits are Du Bois's 'Ninth Crusade' of 1903, the Pontifical Zouaves and Lovecraft)"),
    ('"eighth crusade"', "1211", "200", "first 200 read"),
    ('"seventh crusade"', "2452", "200", "first 200 read"),
    ('"sixth crusade"', "2329", "200", "first 200 read"),
    ('"fifth crusade"', "3311", "200", "first 200 read"),
    ('"eight crusades"', "479", "200", "sj-1991-watt-muslim-christian-encounters"),
    ('"nine crusades"', "318", "200", "sj-1960-guinness-book-records; sj-1964-wedeck-concise-dictionary; sj-1989-hallam-chronicles-of-the-crusades"),
    ('"seven crusades"', "292", "200", "none coded (statements of custom listed in the findings)"),
    ('"numbered crusades" / "numbering of the crusades"', "49", "49", "sj-1972-funk-wagnalls-new-encyclopedia-7; sj-1972-mayer-crusades-gillingham; sj-1961-mcsorley-outline-history-church; sj-2001-constable-historiography"),
    ('"neuvième croisade" / "neuf croisades" / "sept croisades"', "66", "66", "sj-1974-robert-dictionnaire-noms-propres; sj-1988-micro-robert; sj-1967-encyclopedie-de-la-jeunesse; sj-2001-le-moyen-age-juvenile"),
    ('"huitième croisade" / "septième croisade" / "sixième croisade" / "cinquième croisade" / "huit croisades"', "1443", "500", "none new coded"),
    ('German ordinals 5-9 and "sieben/acht Kreuzzüge", "Zählung der Kreuzzüge"', "134", "134", "sj-1980-kuhn-imperium-der-paepste; sj-1984-wisniewski-kreuzzugsdichtung; sj-1986-ohler-reisen-im-mittelalter; sj-1993-archaeologie-grosse-abenteuer; sj-1976-propylaeen-weltgeschichte-islam; sj-1965-mayer-geschichte-der-kreuzzuege"),
    ('Italian ordinals 5-9 and "otto/sette/nove crociate"', "129", "129", "sj-1995-enciclopedia-zanichelli"),
    ('Spanish ordinals 6-9 and "siete/ocho/nueve cruzadas"', "306", "300", "sj-1960-enciclopedia-barsa"),
]] + [
    (FC, '"ninth crusade"', "year 1700-1959", "521", "300", "context: Columbia 1950 found as the earliest split ninth (Edward alone, Tunis eighth); sj-1956-pictorial-history-world"),
    ("archive.org full-text search restricted to one item (filter_map identifier), browser console (signed in)",
     "ordinals 4-9 and totals in about 45 items (see the rows' notes); Columbia 1935 and 1950 checked for 'Ninth Crusade'", "items named", "", "", "see rows"),
    ("archive.org item fts through a web-fetch tool (browser offline)", "Kreuzzug 1202/1217/1228/1248/Tunis; croisade Tunis", "Brockhaus Enzyklopädie vol. 10 (1970); Grand Larousse encyclopédique vol. 3 (1960); Mayer 1965", "", "", "sj-1970-brockhaus-enzyklopaedie-10; sj-1960-grand-larousse-encyclopedique-3"),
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
for w in works:
    if w["work_id"] == "sj-1950-columbia-encyclopedia-2":
        add_note(w, "notes", "Read in full in the open Million Books copy (columbiaencyclop030445mbp), art. CRUSADES: Fourth 1202-4, Fifth 1217-21, Sixth 1228-29, Seventh 1248-54, Eighth 1270 'cut short by his death before Tunis', 'The Ninth Crusade, 1271-72, was led by Prince Edward (later EDWARD I of England)'; framed by 'dates are given them only for convenience'. Earliest 'Tunis eighth, Edward ninth' split found (Strand D2 had none before 1945). The 1935 1st ed. numbers only the fifth.")
        w["scheme_family"], w["signature_match"], w["differing_slots"] = "nine_E9", "near_modern", "ninth"
        w["numbering_shorthand"] = "C 4 (1202-4), D 5 (1217-21), F 6 (1228-29), L1 7 (1248-54), L2 8 (1270), E 9 (1271-72)"
        w["highest_ordinal"] = "9"
        w["verification_level"] = "full_text"
        w["url"] = IA("columbiaencyclop030445mbp")
        w["how_verified"] = TXT + " (open copy); session 1 read the lending copy by item search"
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
rn = 301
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
