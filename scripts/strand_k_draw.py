"""Strand K school-book draw from the command line (port of scripts/browser/strand_k_draw.js), 21 December 2026.

Used for the Italian and US cells (protocol amendment of 21 Dec). Rules, order string and regexes are those of the
browser script; only the transport differs: full texts come from archive.org/stream/<id>/<file>_djvu.txt.

Usage: python3 scripts/strand_k_draw.py OUTDIR it us   (writes OUTDIR/<lang><decade>.json per cell; resumable)
MIT License.
"""
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

EN_Q = ('mediatype:texts AND title:("history of england" OR "english history" OR "general history" OR "universal history" '
        'OR "modern history" OR "middle ages" OR mediaeval OR medieval OR "history of europe" OR "history of the world" '
        'OR "history of great britain" OR "british history" OR "history of france" OR "history of britain" OR "ancient and modern")')
Q = {
    "it": 'mediatype:texts AND title:("storia d\'italia" OR "storia italiana" OR "storia universale" OR "storia generale" '
          'OR "medio evo" OR "medio-evo" OR medioevo OR "evo medio")',
    "us": EN_Q,
}
STEM = {"it": re.compile(r"crociat", re.I), "us": re.compile(r"cru[sfſ]ade", re.I)}
SCHOOL = {
    "it": re.compile(r"ad uso|scuol[ae]|ginnas|lice[io]\b|licei|alunni|allievi|scolar|studenti|class[ei]\b|giovan[ie]|"
                     r"giovent[uù]|fanciull|istruzione|insegnamento|programm[ai]|collegi|seminari|educazione|esami", re.I),
    "us": re.compile(r"schools?\b|pupils|scholars|students|classes|young (persons|people|readers)|youth|for the use of|"
                     r"examinations?|colleges?|teachers|instruction|juvenile|children", re.I),
}
BRIT = re.compile(r"\b(London|Londres|Edinburgh|Oxford|Cambridge|Dublin|Glasgow|Manchester|Liverpool|Birmingham|Belfast|"
                  r"Aberdeen|Leeds|Bristol|York|Derby|Bath|Norwich|Halifax|Newcastle)\b")
US = re.compile(r"\b(New[- ]York|Boston|Philadelphia|Chicago|Cincinnati|Baltimore|Hartford|Albany|New Haven|Richmond|"
                r"St\.? Louis|San Francisco|Toronto|Montreal|Cleveland|Syracuse|Louisville)\b")
CANADA = re.compile(r"^(Toronto|Montreal)$")
ORD = {
    "it": re.compile(r"\b(quarta|quinta|sesta|settima|ottava|nona|decima|ultima)\s+(grande\s+)?crociata|"
                     r"crociata\s*\(?\s*(quarta|quinta|sesta|settima|ottava|nona)|\b(sei|sette|otto|nove|dieci)\s+(grandi\s+)?crociate|"
                     r"\b[4-9]\.?\s*[aª]\s+crociata|\b(IV|V|VI|VII|VIII|IX)\.?\s+crociata", re.I),
    "us": re.compile(r"\b(fourth|fifth|sixth|seventh|eighth|ninth|tenth|last)\s+(great\s+|general\s+)?cru[sfſ]ade|"
                     r"\b(six|seven|eight|nine|ten)\s+(great\s+|principal\s+|general\s+)?cru[sfſ]ades", re.I),
}


def fnv(s):
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[-¬]\s*\n\s*", "", t))


def strip_g(t):
    if "Google" not in t[:1500]:
        return t
    last = -1
    for m in re.finditer(r"full text of this book on the web|texte int[ée]gral de cet ouvrage|gesamten Buchtext|"
                         r"testo completo di questo libro", t[:16000], re.I):
        last = m.start()
    return t[last + 90:] if last >= 0 else t


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script"}), timeout=90) as r:
                return r.read().decode("utf-8", "replace")
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def meta(ident):
    m = json.loads(get(f"https://archive.org/metadata/{ident}"))
    f = next((x["name"] for x in m.get("files", []) if x["name"].endswith("_djvu.txt")), None)
    return m.get("metadata", {}), f


def text(ident, fname):
    page = get(f"https://archive.org/stream/{ident}/{urllib.parse.quote(fname)}")
    m = re.search(r"<pre[^>]*>(.*?)</pre>", page, re.S)
    return html.unescape(m.group(1)) if m else ""


def s(v):
    return "; ".join(v) if isinstance(v, list) else str(v or "")


def examine(l, x):
    ex = {"id": x["identifier"], "title": s(x.get("title")), "date": s(x.get("date")), "creator": s(x.get("creator"))}
    try:
        md, fname = meta(x["identifier"])
    except Exception:
        ex["status"] = "fetch_error"
        return ex, None
    if not fname:
        ex["status"] = "no_text"
        return ex, None
    ex["publisher"] = s(md.get("publisher"))
    try:
        t = strip_g(norm(text(x["identifier"], fname)))
    except Exception:
        ex["status"] = "fetch_error"
        return ex, None
    head = t[:24000]
    sm = SCHOOL[l].search(ex["title"] + " " + head[:3000])
    if not sm:
        ex["status"] = "no_school_marker"
        return ex, None
    ex["school"] = sm.group(0)
    if l == "us":
        sp = ex["publisher"] + " " + head[:6000]
        mb, mu = BRIT.search(sp), US.search(sp)
        if not mb and not mu:
            ex["status"] = "imprint_not_found"
            return ex, None
        if mb and (not mu or mb.start() < mu.start()):
            ex["status"] = "not_us"
            return ex, None
        if CANADA.match(mu.group(0)):
            ex["status"] = "not_us"
            return ex, None
        ex["place"] = mu.group(0)
    ex["stem"] = len(STEM[l].findall(t))
    if ex["stem"] < 3:
        ex["status"] = "crusades_lt3"
        return ex, None
    ex["status"] = "prescreened"
    ctx = [t[max(0, m.start() - 230): m.start() + 230] for m in ORD[l].finditer(t)]
    return ex, {"head": head[:3000], "nctx": len(ctx), "ctx": ctx[:40]}


def draw_cell(l, d, out, K=10, MAXEX=150):
    p = out / f"{l}{d}.json"
    if p.exists():
        return
    b = 1914 if d == 1910 else d + 9
    q = f"({Q[l]}) AND date:[{d}-01-01 TO {b}-12-31]"
    url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
           "&fl[]=identifier&fl[]=title&fl[]=date&fl[]=creator&fl[]=publisher&rows=10000&output=json")
    docs = json.loads(get(url))["response"]["docs"]
    for x in docs:
        x["h"] = fnv("rk2026|" + x["identifier"])
    docs.sort(key=lambda x: (x["h"], x["identifier"]))
    cell = {"l": l, "d": d, "q": q, "universe_n": len(docs), "examined": [], "drawn": []}
    seen = set()
    for i, x in enumerate(docs):
        if len(cell["drawn"]) >= K or len(cell["examined"]) >= MAXEX:
            break
        tk = re.sub(r"[^a-z]", "", s(x.get("title")).lower().encode("ascii", "ignore").decode())[:30]
        if tk in seen:
            cell["examined"].append({"rank": i + 1, "id": x["identifier"], "title": s(x.get("title")),
                                     "date": s(x.get("date")), "status": "dup_title_in_cell"})
            continue
        ex, dr = examine(l, x)
        ex["rank"] = i + 1
        cell["examined"].append(ex)
        if dr:
            seen.add(tk)
            cell["drawn"].append({**ex, **dr})
    cell["stop"] = ("universe exhausted" if len(cell["examined"]) == len(docs) and len(cell["drawn"]) < K
                    else f"{K} pre-screened" if len(cell["drawn"]) >= K else f"{MAXEX} examined")
    p.write_text(json.dumps(cell, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{l}{d}: universe {len(docs)}, examined {len(cell['examined'])}, prescreened {len(cell['drawn'])}", flush=True)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(l, d) for l in sys.argv[2:] for d in range(1800, 1911, 10)]
    with ThreadPoolExecutor(8) as ex:
        for f in [ex.submit(draw_cell, l, d, out) for l, d in jobs]:
            f.result()


if __name__ == "__main__":
    main()
