"""Strand F, 9 December 2026 (sixth part): Session 6 medieval-vocabulary check (Mamerot, Mer des histoires, passagium phrases).
No new works or claims: logs the searches and annotates the frame rows. Rerunnable. MIT License."""
import csv
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "data"; SF = DATA / "strand_f"
def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f); return r.fieldnames, list(r)
def write(p, cols, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
D = "2026-12-09"
LOG = [
 ("archive.org advancedsearch (browser)", "Mamerot; title passages d'outremer / passaiges / oultremer / Buillon", "", "3 + 1 + 0", "", "Only a 2016 English translation (lending only, not borrowed) and a modern essay; no early print or manuscript text. Not on archive.org", ),
 ("archive.org djvu text, ordScan fr (browser)", "Mer des histoires: rudimentumnoviti00pari (1488), LaMerDesHystoires1491, MerDesHistoires1550; 1544 copies have no text", "", "0", "", "OCR unusable (no 'Godefroy' anywhere in 1488 and 1491; 1550 is gibberish): the zero is uninformative. Weak negative stands, unresolved"),
 ("MDZ search and IIIF full text (browser)", "Mamerot passages; Rudimentum novitiorum bsb00031549; Tiers livre de la Fleur et Mer de Hystoires bsb00033809", "", "0 for Mamerot; Latin Rudimentum no text hits; French Tiers livre 4 'passage' and 13 'voyage' hits", "", "Mamerot not in MDZ. French Tiers livre hits (canvases 46, 94, 127 for passage) not read; not shown to concern the crusades"),
 ("Gallica (browser)", "ark:/12148/bpt6k15114982 (Mamerot, from data.bnf.fr)", "", "403", "", "Cloudflare check; not passed. Not reached"),
 ("archive.org full text, fts (browser)", "\"passagium generale\", \"passagium particulare\", \"primum / secundum / tertium / quartum passagium\" (single phrases, 1100-1700)", "1100-1700", "6; 0; 1; 0; 0; 0", "", "passagium generale: legal term in Bracton 1569, Coke 1642-81, Launoy 1689 (essoin for a crusade passage), no ordinal. 'primum passagium' (Sozzini consilia 1525) is a debtor's ship passage, not a crusade. Multi-phrase queries return 0 on this engine"),
 ("archive.org full text, fts (browser)", "\"premier passage d'outremer\", \"second passage d'outremer\", \"passaiges d'oultremer\"", "1400-1700", "0; 0; 0", "", "Negative. Five further single-phrase queries (premier passage, second passage, passages doultremer, general passage crusade, generale passaggio) timed out and were not rerun"),
 ("archive.org advancedsearch (browser)", "De passagiis in Terram Sanctam; Paulinus Minorita; Mezieres; Llull Liber de fine; Thomas 1879", "", "0 usable", "", "Not found online. Paulinus hits are the Trattato de regimine rectoris (not the passagia chronicle)"),
]
lc, log = read(DATA / "search_log.csv")
have = {(r["corpus"], r["query"]) for r in log}
with open(DATA / "search_log.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for corpus, q, dfilt, hits, added, note in LOG:
        if (corpus, q) not in have:
            w.writerow([D, corpus, q, dfilt, hits, note, added, "Claude"])
fc, fr = read(SF / "frame.csv")
NOTE = {
 "FS33": "Not on archive.org or MDZ; Gallica behind a bot check. BnF: three MSS (fr. 5594, 2626, 4769), 88 chapters; partial print Le Noir 1518. Whether the chapters carry ordinals is not known",
 "FS34": "Not on archive.org or MDZ; Gallica behind a bot check",
 "FM13": "Thomas 1879 and any text of De passagiis not found online (archive.org title and author queries, 9 Dec)",
 "FM03": "Liber de fine not found on archive.org (title and author queries, 9 Dec)",
 "FM14": "Not found online (9 Dec)",
}
for r in fr:
    n = NOTE.get(r["frame_id"])
    if n and "[2026-12-09f]" not in r["notes"]:
        r["notes"] = (r["notes"] + " | " if r["notes"] else "") + "[2026-12-09f] Session 6: " + n
write(SF / "frame.csv", fc, fr)
