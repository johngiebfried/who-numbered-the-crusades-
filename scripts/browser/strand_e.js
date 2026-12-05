// strand_e.js: browser-side code for Strand E (1675–1800), sessions of 5 December 2026.
// Run in the console of an https://archive.org tab (the project workspace cannot reach archive.org).
// Results are kept in window.SWEEP and mirrored to localStorage['strandE_sweep'] after every query,
// so a reloaded tab does not lose them. Export with E.sweepCSV().
// MIT License.

window.J = window.J || {}; window.IA = window.IA || {}; window.META = window.META || {};
window.fx = async (u, ms=45000) => { const ac=new AbortController(); const t=setTimeout(()=>ac.abort(),ms); try { const r=await fetch(u,{signal:ac.signal}); return {s:r.status, t: await r.text()}; } catch(e){ return {s:-1,t:String(e)} } finally {clearTimeout(t)} };
window.iaMeta = async id => { if (META[id]) return META[id]; const r = await fx('/metadata/'+id, 30000); try { META[id]=JSON.parse(r.t); } catch(e) { META[id]={error:r.t.slice(0,200)}; } return META[id]; };
window.iaText = async id => { if (IA[id]) return IA[id]; const m = await iaMeta(id); const files=(m.files||[]); const f = files.find(f=>/_djvu\.txt$/.test(f.name)) || files.find(f=>/\.txt$/.test(f.name) && !/_meta|_files|_reviews/.test(f.name)); if(!f) return ''; const d = m.d1 || m.server; const r = await fx(`https://${d}${m.dir}/${encodeURIComponent(f.name)}`, 90000); IA[id] = r.s===200 ? r.t : ''; return IA[id]; };
// archive.org full-text search (the same endpoint as scripts/browser/archiveorg_d2.js). The year filter uses
// archive.org's year field, which is often a series start date or a scan date: every hit must be triaged.
window.fts = async (q, y0, y1, n=100, page=1) => { const fm = (y0||y1) ? '&filter_map='+encodeURIComponent(JSON.stringify({year:{[y0]:'gte',[y1]:'lte'}})) : ''; const u='/services/search/beta/page_production/?service_backend=fts&user_query='+encodeURIComponent(q)+'&hits_per_page='+n+'&page='+page+fm; const r=await fx(u,60000); try { const j=JSON.parse(r.t); const hits=j.response.body.hits; return {total:hits.total, hits:hits.hits.map(h=>({id:h.fields.identifier, title:(h.fields.title||'').slice(0,80), year:h.fields.year, hl:(h.highlight&&h.highlight.text||[]).map(x=>x.replace(/\s+/g,' ')).slice(0,3)}))}; } catch(e) { return {err:r.s+' '+r.t.slice(0,300)}; } };
window.bg = (name, fn) => { const t0=Date.now(); J[name]={status:'running'}; fn().then(r=>{J[name]={status:'done',result:r,secs:(Date.now()-t0)/1000}}).catch(e=>{J[name]={status:'error',result:String(e)}}); return 'started '+name; };

window.E = window.E || {};
// The query set of the blind ordinal sweep, 1600–1750 (protocol amendment of 5 December 2026, item 1).
E.queries = () => {
  const fr_ord = ['quatrième','quatriéme','quatrieme','quatriesme','cinquième','cinquiéme','cinquieme','cinquiesme','sixième','sixiéme','sixieme','sixiesme','septième','septiéme','septieme','huitième','huitiéme','huitieme','huictiesme'];
  const fr_n = ['croisade','croifade','croizade','croisée'];
  const en_ord = ['fourth','fifth','sixth','seventh','eighth'];
  const en_n = ['crusade','croisade','croifade','croisado','croizado','cruzado','croisada'];
  const de_q = ['vierte Kreuzzug','vierten Kreuzzug','vierter Kreuzzug','fünfte Kreuzzug','fünften Kreuzzug','fünfter Kreuzzug','sechste Kreuzzug','sechsten Kreuzzug','siebente Kreuzzug','siebenten Kreuzzug','achte Kreuzzug','achten Kreuzzug','vierte Creutzzug','vierten Creutzzug','fünfte Creutzzug','fünften Creutzzug','sechste Creutzzug','vierte Kreutzzug','vierten Kreutzzug','fünften Kreutzzug','vierte Creuzzug','vierten Creuzzug','fünften Creuzzug','vierte Kreuzfahrt','vierten Kreuzfahrt','vierte Creutzfahrt','vierte Zug ins gelobte','vierten Zug ins gelobte'];
  const it_ord = ['quarta','quinta','sesta','settima','ottava'];
  const it_n = ['crociata','crocciata'];
  const la_q = ['quarta expeditio','expeditio quarta','quinta expeditio','expeditio quinta','sexta expeditio','expeditio sexta','quartum bellum sacrum','quarta cruciata','cruciata quarta','quarta peregrinatio','quartum passagium','passagium quartum','quarta sacra expeditio','sacra expeditio quarta'];
  const Q = [];
  for (const o of fr_ord) for (const n of fr_n) Q.push(['fr', `"${o} ${n}"`]);
  for (const o of en_ord) for (const n of en_n) Q.push(['en', `"${o} ${n}"`]);
  for (const q of de_q) Q.push(['de', `"${q}"`]);
  for (const o of it_ord) for (const n of it_n) Q.push(['it', `"${o} ${n}"`]);
  for (const q of la_q) Q.push(['la', `"${q}"`]);
  return Q;
};
E.save = () => { try { localStorage.setItem('strandE_sweep', JSON.stringify(window.SWEEP)); } catch(e) {} };
E.load = () => { try { window.SWEEP = JSON.parse(localStorage.getItem('strandE_sweep')||'{}'); } catch(e) { window.SWEEP = {}; } return Object.keys(window.SWEEP).length; };
// Resumable: queries already in SWEEP are skipped.
E.sweep = (y0=1600, y1=1750) => bg('sweep', async () => {
  window.SWEEP = window.SWEEP || {};
  for (const [lg, q] of E.queries()) {
    if (SWEEP[q] && !SWEEP[q].err) continue;
    const r = await fts(q, y0, y1, 100, 1);
    if (r.err) { SWEEP[q] = {lg, err: r.err}; E.save(); continue; }
    let hits = r.hits;
    if (r.total > 100) { const r2 = await fts(q, y0, y1, 100, 2); if (!r2.err) hits = hits.concat(r2.hits); }
    SWEEP[q] = {lg, total: r.total, hits}; E.save();
  }
  return Object.keys(SWEEP).length;
});
// One row per query and item: lang, query, total for the query, identifier, archive.org year, title, first snippet.
E.sweepCSV = () => { const esc = s => '"' + String(s ?? '').replace(/"/g, '""') + '"'; const rows = [['lang','query','query_total','identifier','ia_year','title','snippet'].join(',')]; for (const [q, v] of Object.entries(SWEEP)) { if (v.err) { rows.push([v.lg, esc(q), 'ERR', '', '', '', esc(v.err)].join(',')); continue; } if (!v.hits.length) rows.push([v.lg, esc(q), v.total, '', '', '', ''].join(',')); for (const h of v.hits) rows.push([v.lg, esc(q), v.total, h.id, h.year, esc(h.title), esc((h.hl||[])[0]||'')].join(',')); } return rows.join('\n'); };

// In-book search (reconstructed from the tab where it was defined at runtime, 5 December 2026). Returns the
// leaf ('page') of each match, which is the IIIF leaf number. The index is incomplete on some items
// (Corneille 1694: matches stop after the early leaves); there the leaf was found by text offset instead.
const inside = async (id, q) => { const m = await iaMeta(id); const srv = m.server || m.d1; const u = `https://${srv}/fulltext/inside.php?item_id=${id}&doc=${id}&path=${encodeURIComponent(m.dir)}&q=${encodeURIComponent(q)}`; const r = await fx(u, 60000); try { const j = JSON.parse(r.t); return (j.matches || []).map(x => ({page: (x.par && x.par[0] && x.par[0].page), text: x.text.replace(/\s+/g, ' ').slice(0, 160)})); } catch (e) { return {err: r.s + ' ' + r.t.slice(0, 200)}; } };

// Triage table written to data/strand_e/sweep_hits.csv: one row per item, deduplicated across queries (built in the tab
// as window.SWEEPOUT; statuses were assigned by hand after reading, in the workspace).
E.items = () => { const items = {}; for (const [q, v] of Object.entries(SWEEP)) { if (!v.hits) continue; for (const h of v.hits) { const it = items[h.id] = items[h.id] || {id: h.id, year: h.year, title: (h.title || '').slice(0, 70), qs: [], hl: ''}; const qq = q.replace(/"/g, ''); if (!it.qs.includes(qq)) it.qs.push(qq); if (!it.hl && h.hl[0]) it.hl = h.hl[0].replace(/\{\{\{|\}\}\}/g, '').replace(/\s+/g, ' ').slice(0, 110); } } return Object.values(items); };
