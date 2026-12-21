// Strand K school-book draw (19 December 2026). Paste into the browser console on any archive.org page.
// Protocol: notes/strand-k-protocol.md section 3.1. Writes window.R3[<lang><decade>] with the universe size,
// every examined item with its eligibility status, and the drawn items with their ordinal contexts.
// Export with: copy(JSON.stringify(R3)) and convert with scripts/strand_k_import_draw.py (or by hand into data/strand_k/draw.csv).
// MIT License.

const fnv = s => { let h = 0x811c9dc5; for (const ch of new TextEncoder().encode(s)) { h ^= ch; h = Math.imul(h, 0x01000193) >>> 0; } return h >>> 0; };

// Universe: general-history titles (topic phrase only; school status is checked on the text, rule 3 below)
const Q = {
 fr: 'mediatype:texts AND title:("moyen age" OR "moyen-age" OR "moyen âge" OR "moyen-âge" OR "histoire de france" OR "histoire universelle" OR "histoire générale" OR "histoire generale")',
 de: 'mediatype:texts AND title:(weltgeschichte OR "allgemeine geschichte" OR "allgemeinen geschichte" OR "geschichte des mittelalters" OR "mittlere geschichte" OR "mittleren geschichte" OR mittelalter OR "deutsche geschichte" OR "deutschen geschichte" OR "geschichte der deutschen" OR "vaterländische geschichte" OR "vaterländischen geschichte" OR universalgeschichte)',
 en: 'mediatype:texts AND title:("history of england" OR "english history" OR "general history" OR "universal history" OR "modern history" OR "middle ages" OR mediaeval OR medieval OR "history of europe" OR "history of the world" OR "history of great britain" OR "british history" OR "history of france" OR "history of britain" OR "ancient and modern")'
};
// Crusade stem (long s read as f by OCR is allowed)
const STEM = {fr:/croi[sfſ]ade/gi, de:/kr[eu][un]z[zf]|kreuzz/gi, en:/cru[sfſ]ade/gi};
// School marker in title + first 3,000 characters of OCR (title page, preface)
const SCHOOL = {
 fr:/(à|a) l['’ ]?usage|classes? (de |d['’]|[eé]l[eé]mentaires?|sup[eé]rieures?|moyennes?|primaires?|inf[eé]rieures?)|coll[eè]ges?|lyc[eé]es?|[eé]l[eè]ves|[eé]coles|enseignement|baccalaur[eé]at|programmes?|pensionnats?|jeunesse|jeunes gens|instruction|examens?|cours (de|d['’])/i,
 de:/sch[uü]le|gymnas|unterricht|lehranstalt|realschul|jugend|lehrer|klassen|seminar|zöglinge|bürgerschul|volksschul|lehrbuch|leitfaden/i,
 en:/schools?\b|pupils|scholars|students|classes|young (persons|people|readers)|youth|for the use of|examinations?|colleges?|teachers|instruction|juvenile|children/i };
const BRIT = /\b(London|Londres|Edinburgh|Oxford|Cambridge|Dublin|Glasgow|Manchester|Liverpool|Birmingham|Belfast|Aberdeen|Leeds|Bristol|York|Derby|Bath|Norwich|Halifax|Newcastle)\b/;
const US = /\b(New[- ]York|Boston|Philadelphia|Chicago|Cincinnati|Baltimore|Hartford|Albany|New Haven|Richmond|St\.? Louis|San Francisco|Toronto|Montreal|Cleveland|Syracuse|Louisville)\b/;
// Ordinals four and up, "last", and totals (for reading, not for eligibility)
const ORD = {
 fr: /\b(quatri[eè]me|cinqui[eè]me|sixi[eè]me|septi[eè]me|huiti[eè]me|neuvi[eè]me|dixi[eè]me|derni[eè]re|[4-9]e|[4-9]me|IVe|Ve|VIe|VIIe|VIIIe|IXe)\s+croi[sfſ]ade|croi[sfſ]ade[s]?\s*\(?\s*(quatri[eè]me|cinqui[eè]me|sixi[eè]me|septi[eè]me|huiti[eè]me|neuvi[eè]me)|\b(six|sept|huit|neuf|dix)\s+croi[sfſ]ades/gi,
 de: /\b(vierte|f[üu]nfte|sechste|siebente|siebte|achte|neunte|zehnte|letzte)[nrsm]?\s+(gro[ßs]+e[nrs]?\s+|allgemeine[nr]?\s+)?kr[eu][un]z[zf]|\b[4-9]\.\s*kr[eu][un]z[zf]|\b(sechs|sieben|acht|neun|zehn)\s+(gro[ßs]+e\s+)?kr[eu][un]z[zf][uü]/gi,
 en: /\b(fourth|fifth|sixth|seventh|eighth|ninth|tenth|last)\s+(great\s+|general\s+)?cru[sfſ]ade|\b(six|seven|eight|nine|ten)\s+(great\s+|principal\s+|general\s+)?cru[sfſ]ades/gi };
const norm = t => t.replace(/[-¬]\s*\n\s*/g,'').replace(/\s+/g,' ');
// Drop the Google Books notice(s) at the head of Google scans: everything up to the last "search the full text" sentence
// (English, French or German notice) in the first 16,000 characters. The French notice says "à l'usage des particuliers"
// and "Programme Google", which would otherwise pass rule 3, and the notices push the real title page past 3,000 characters.
const stripG = t => { if (!/Google/.test(t.slice(0, 1500))) return t; const h = t.slice(0, 16000); let last = -1;
  for (const m of h.matchAll(/full text of this book on the web|texte int[ée]gral de cet ouvrage|gesamten Buchtext/gi)) last = m.index;
  return last >= 0 ? t.slice(last + 90) : t; };

async function meta(id) {
  const m = await fetch(`https://archive.org/metadata/${id}`, {cache: 'no-store'}).then(r => r.json());
  const f = (m.files || []).find(x => x.name.endsWith('_djvu.txt'));
  return {md: m.metadata || {}, url: f ? `https://${m.server}${m.dir}/${encodeURIComponent(f.name).replace(/%2F/g, '/')}` : null};
}

// Full text without the browser cache: a cached copy of the Range request above was returned for the whole file in
// the third run (20 Dec), so texts were cut at 24,000 characters. Fetch with no-store and refetch once if the body is
// shorter than Content-Length.
async function fullText(url) {
  for (let i = 0; i < 2; i++) {
    const r = await fetch(url, {cache: 'no-store'}); const t = await r.text();
    const n = +r.headers.get('content-length') || 0;
    if (!n || new TextEncoder().encode(t).length >= n) return t;
  }
  throw new Error('short text');
}

window.R3 = {}; window.TXT = {};
async function drawCell(l, d, K = 10, MAXEX = 150) {
  const key = `${l}${d}`, b = d == 1910 ? 1914 : d + 9;
  const q = `(${Q[l]}) AND date:[${d}-01-01 TO ${b}-12-31]`;
  const cell = R3[key] = {l, d, q, status: "running", examined: [], drawn: []};
  // Pre-screen up to 10 per cell (coder screening keeps the first 4 that pass; protocol amendment 19 Dec)
  const r = await fetch('https://archive.org/advancedsearch.php?q=' + encodeURIComponent(q) + '&fl[]=identifier&fl[]=title&fl[]=date&fl[]=creator&fl[]=publisher&rows=10000&output=json').then(r => r.json());
  const docs = r.response.docs; cell.universe_n = docs.length;
  docs.forEach(x => x.h = fnv('rk2026|' + x.identifier));
  docs.sort((a, b) => a.h - b.h || (a.identifier < b.identifier ? -1 : 1));
  const seen = new Set();
  for (let i = 0; i < docs.length && cell.drawn.length < K && cell.examined.length < MAXEX; i++) {
    const x = docs[i], ex = {rank: i + 1, id: x.identifier, title: String(x.title), date: x.date, creator: String(x.creator || '')};
    cell.examined.push(ex);
    const tk = String(x.title).toLowerCase().normalize('NFD').replace(/[^a-z]/g, '').slice(0, 30);
    if (seen.has(tk)) { ex.status = 'dup_title_in_cell'; continue; }
    // Rules are a conjunction; the cheap ones (head of the OCR file) are tested first, so the status names the first rule failed in this order.
    let m; try { m = await meta(x.identifier); } catch (e) { ex.status = 'fetch_error'; continue; }
    if (!m.url) { ex.status = 'no_text'; continue; }
    ex.publisher = String(m.md.publisher || '');
    let head; try { head = stripG(norm(await fetch(m.url, {cache: 'no-store', headers: {Range: 'bytes=0-23999'}}).then(r => r.text()))); } catch (e) { ex.status = 'fetch_error'; continue; }
    const sm = (x.title + ' ' + head.slice(0, 3000)).match(SCHOOL[l]);
    if (!sm) { ex.status = 'no_school_marker'; continue; } ex.school = sm[0];
    if (l == 'en') {
      const s = ex.publisher + ' ' + head.slice(0, 6000), mb = s.search(BRIT), mu = s.search(US);
      if (mb < 0 && mu < 0) { ex.status = 'imprint_not_found'; continue; }
      if (mb < 0 || (mu >= 0 && mu < mb)) { ex.status = 'not_british'; continue; }
    }
    let t; try { t = stripG(norm(await fullText(m.url))); } catch (e) { ex.status = 'fetch_error'; continue; }
    ex.stem = (t.match(STEM[l]) || []).length;
    if (ex.stem < 3) { ex.status = 'crusades_lt3'; continue; }
    seen.add(tk); ex.status = 'prescreened';
    const all = [...t.matchAll(ORD[l])];
    cell.drawn.push({...ex, head: head.slice(0, 3000), nctx: all.length,
      ctx: all.slice(0, 40).map(m => t.slice(Math.max(0, m.index - 230), m.index + 230))});
    TXT[x.identifier] = t;
  }
  cell.status = 'done';
}

const QUEUE = []; for (const l of ['fr', 'de', 'en']) for (let d = 1800; d <= 1910; d += 10) QUEUE.push([l, d]);
const worker = async () => { while (QUEUE.length) { const [l, d] = QUEUE.shift(); await drawCell(l, d); } };
for (let i = 0; i < 36; i++) worker();
