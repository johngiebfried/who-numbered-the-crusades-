// strand_f.js: browser-side code for Strand F (printed numbering before Miraeus, 1450-1675), Session 0, 8 December 2026.
// The project workspace cannot reach archive.org, the MDZ, the catalogs or the keyed corpora, so these run in the
// console of a browser tab (javascript_tool). The base helpers are those of strand_e.js and strand_e_session2.js.
// Catalog helpers must run in a tab of their own origin (ISTC: data.cerl.org); the SRU helpers (VD17, BnF) and the
// DTA helper answer cross-origin and run from the archive.org tab. Results are kept in window.F and mirrored to
// localStorage['strandF'] after every query. MIT License.

window.J = window.J || {}; window.IA = window.IA || {}; window.META = window.META || {};
window.fx = async (u, ms=45000) => { const ac=new AbortController(); const t=setTimeout(()=>ac.abort(),ms); try { const r=await fetch(u,{signal:ac.signal}); return {s:r.status, t: await r.text()}; } catch(e){ return {s:-1,t:String(e)} } finally {clearTimeout(t)} };
window.bg = (name, fn) => { const t0=Date.now(); J[name]={status:'running'}; fn().then(r=>{J[name]={status:'done',result:r,secs:(Date.now()-t0)/1000}}).catch(e=>{J[name]={status:'error',result:String(e)}}); return 'started '+name; };
window.F = window.F || JSON.parse(localStorage.getItem('strandF')||'{}');
window.Fsave = () => { try { localStorage.setItem('strandF', JSON.stringify(F)); } catch(e) {} };

// ---------------------------------------------------------------- archive.org (as in strand_e.js)
window.iaMeta = async id => { if (META[id]) return META[id]; const r = await fx('/metadata/'+id, 30000); try { META[id]=JSON.parse(r.t); } catch(e) { META[id]={error:r.t.slice(0,200)}; } return META[id]; };
window.iaText = async id => { if (IA[id]) return IA[id]; const m = await iaMeta(id); const files=(m.files||[]); const f = files.find(f=>/_djvu\.txt$/.test(f.name)) || files.find(f=>/\.txt$/.test(f.name) && !/_meta|_files|_reviews/.test(f.name)); if(!f) return ''; const d = m.d1 || m.server; const r = await fx(`https://${d}${m.dir}/${encodeURIComponent(f.name)}`, 90000); IA[id] = r.s===200 ? r.t : ''; return IA[id]; };
window.fts = async (q, y0, y1, n=100, page=1) => { const fm = (y0||y1) ? '&filter_map='+encodeURIComponent(JSON.stringify({year:{[y0]:'gte',[y1]:'lte'}})) : ''; const u='/services/search/beta/page_production/?service_backend=fts&user_query='+encodeURIComponent(q)+'&hits_per_page='+n+'&page='+page+fm; const r=await fx(u,60000); try { const j=JSON.parse(r.t); const hits=j.response.body.hits; return {total:hits.total, hits:hits.hits.map(h=>({id:h.fields.identifier, title:(h.fields.title||'').slice(0,80), creator:String(h.fields.creator||'').slice(0,40), year:h.fields.year, hl:(h.highlight&&h.highlight.text||[]).map(x=>x.replace(/\s+/g,' ')).slice(0,3)}))}; } catch(e) { return {err:r.s+' '+r.t.slice(0,300)}; } };
window.inside = async (id, q) => { const m = await iaMeta(id); const srv = m.server || m.d1; const u = `https://${srv}/fulltext/inside.php?item_id=${id}&doc=${id}&path=${encodeURIComponent(m.dir)}&q=${encodeURIComponent(q)}`; const r = await fx(u, 60000); try { const j = JSON.parse(r.t); return (j.matches || []).map(x => ({page: (x.par && x.par[0] && x.par[0].page), text: x.text.replace(/\s+/g, ' ').slice(0, 160)})); } catch (e) { return {err: r.s + ' ' + r.t.slice(0, 200)}; } };
window.adv = async (q,rows=50,fl=['identifier','title','date','volume','creator','language']) => { const r=await fx('/advancedsearch.php?q='+encodeURIComponent(q)+fl.map(f=>'&fl[]='+f).join('')+'&rows='+rows+'&sort[]=date+asc&output=json'); try{const j=JSON.parse(r.t).response; return {total:j.numFound, docs:j.docs};}catch(e){return {err:r.t.slice(0,200)}} };
// Long-s and accent tolerant matching (Amendment 1.5): collapse whitespace, then match with '.' for s/ſ/f and accented vowels.
window.strip = s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/ſ/g,'s');
window.ctx = async (id, rx, b=200, a=200, max=30) => { const t=(await iaText(id)).replace(/\s+/g,' '); const out=[]; let x; const R=new RegExp(rx.source, rx.flags.includes('g')?rx.flags:rx.flags+'g'); while((x=R.exec(t)) && out.length<max) out.push({i:x.index, pos:+(x.index/t.length).toFixed(4), s:t.slice(Math.max(0,x.index-b), x.index+a)}); return {len:t.length, n:out.length, out}; };
// leaf of a text offset (Amendment 1.5: position / length x image count)
window.leafOf = async (id, pos) => { const m = await iaMeta(id); const n = +(m.metadata && m.metadata.imagecount) || 0; return Math.round(pos * n); };

// ---------------------------------------------------------------- MDZ (Amendment 1.5)
window.mdzMan = async bsb => { const r = await fx(`https://api.digitale-sammlungen.de/iiif/presentation/v2/${bsb}/manifest`); try { const j=JSON.parse(r.t); return {label:j.label, meta:(j.metadata||[]).map(m=>[m.label, String(m.value).replace(/<[^>]+>/g,'').slice(0,120)]), canvases:(j.sequences[0].canvases||[]).length}; } catch(e) { return {err:r.s}; } };
window.mdzIn = async (bsb, q) => { const r = await fx(`https://api.digitale-sammlungen.de/iiif/services/search/v1/${bsb}?q=${encodeURIComponent(q)}`); try { const j=JSON.parse(r.t); return (j.resources||[]).map(x=>({canvas:(x.on||'').split('/').pop().split('#')[0], text:String(x.resource&&x.resource.chars||'').slice(0,160)})); } catch(e) { return {err:r.s}; } };
window.mdzImg = (bsb, n, w=1600) => `https://api.digitale-sammlungen.de/iiif/image/v2/${bsb}_${String(n).padStart(5,'0')}/full/,${w}/0/default.jpg`;

// ---------------------------------------------------------------- SRU catalogs (cross-origin: VD17 via K10plus, BnF)
const xmlDoc = t => new DOMParser().parseFromString(t, 'text/xml');
const sub = (rec, tag, code) => [...rec.querySelectorAll(`datafield[tag="${tag}"] subfield[code="${code}"]`)].map(x=>x.textContent);
// VD17: CQL on K10plus, e.g. pica.tit=creutz*; returns the VD17 number (MARC 024 $a with 'VD17'), author, title, year, place.
window.vd17 = async (cql, max=100, start=1) => { const u=`https://sru.k10plus.de/vd17?version=1.1&operation=searchRetrieve&query=${encodeURIComponent(cql)}&maximumRecords=${max}&startRecord=${start}&recordSchema=marcxml`; const r=await fx(u,60000); const d=xmlDoc(r.t); const total=+(d.getElementsByTagName('zs:numberOfRecords')[0]||{}).textContent||0; const recs=[...d.getElementsByTagName('record')].filter(x=>x.querySelector('datafield')); return {total, rows: recs.map(rec=>({vd17: sub(rec,'024','a').filter(s=>/^\d+:\d+/.test(s)||/VD17/.test(s)).join(';'), author:(sub(rec,'100','a')[0]||sub(rec,'110','a')[0]||''), title:(sub(rec,'245','a')[0]||'').slice(0,150), year:(sub(rec,'264','c')[0]||sub(rec,'260','c')[0]||''), place:(sub(rec,'264','a')[0]||sub(rec,'260','a')[0]||'')}))}; };
// BnF catalogue général, SRU: e.g. bib.title all "croisade" and bib.date < "1676"
window.bnf = async (cql, max=100, start=1) => { const u=`https://catalogue.bnf.fr/api/SRU?version=1.2&operation=searchRetrieve&query=${encodeURIComponent(cql)}&maximumRecords=${max}&startRecord=${start}&recordSchema=dublincore`; const r=await fx(u,60000); const d=xmlDoc(r.t); const total=+(d.getElementsByTagName('srw:numberOfRecords')[0]||{}).textContent||0; const recs=[...d.getElementsByTagName('srw:record')]; const g=(rec,t)=>[...rec.getElementsByTagName(t)].map(x=>x.textContent); return {total, rows: recs.map(rec=>({id:(g(rec,'srw:recordIdentifier')[0]||''), creator:(g(rec,'dc:creator')[0]||'').slice(0,60), title:(g(rec,'dc:title')[0]||'').slice(0,150), date:(g(rec,'dc:date')[0]||''), pub:(g(rec,'dc:publisher')[0]||'').slice(0,60)}))}; };

// ---------------------------------------------------------------- ISTC / GW (run in a data.cerl.org tab)
window.istc = async (q, size=500) => { const r = await fetch('/istc/_search?query='+encodeURIComponent(q)+'&size='+size+'&format=json'); const j = await r.json(); return {total: j.hits.value, rows: j.rows.map(x=>({id:x.id, author:x.author||'', title:(x.title||'').slice(0,160), imprint:(x.imprint||'').slice(0,90), gw:(x.references||[]).filter(s=>/^GW /.test(s)).join(';')}))}; };

// ---------------------------------------------------------------- keyed corpora
// DTA via the D* (DDC) API of the DWDS; CQP-like DDC query syntax; fmt=json.
window.dta = async (q, limit=200) => { const u=`https://kaskade.dwds.de/dstar/dta/dstar.perl?fmt=json&limit=${limit}&q=${encodeURIComponent(q)}`; const r=await fx(u,60000); try { const j=JSON.parse(r.t); return {total:j.nhits_, hits:(j.hits_||[]).map(h=>({id:(h.meta_&&h.meta_.basename)||'', author:(h.meta_&&h.meta_.author||'').slice(0,50), title:(h.meta_&&h.meta_.title||'').slice(0,90), date:(h.meta_&&h.meta_.date_), page:(h.meta_&&h.meta_.page_), kwic:(h.ctx_||[]).map(c=>Array.isArray(c)?c.map(w=>Array.isArray(w)?w[1]||w[0]:(w.w||w)).join(' '):'').join(' | ').slice(0,300)}))}; } catch(e) { return {err:r.s+' '+r.t.slice(0,300)}; } };

// ---------------------------------------------------------------- sweep query families (protocol 8, Amendment 1.3)
window.Fq = () => {
  const Q = [];
  const la_f = ['altera','secunda','tertia','quarta','quinta','sexta','septima','octava','nona','decima'];
  const la_fa = ['alteram','secundam','tertiam','quartam','quintam','sextam','septimam','octavam','nonam','decimam'];
  const la_n = ['secundum','tertium','quartum','quintum','sextum','septimum','octavum','nonum','decimum'];
  for (const [i,o] of la_f.entries()) { Q.push(['la','ordinal',`"${o} expeditio"`]); Q.push(['la','ordinal',`"expeditio ${o}"`]); Q.push(['la','ordinal',`"${la_fa[i]} expeditionem"`]); Q.push(['la','ordinal',`"${o} cruciata"`]); Q.push(['la','ordinal',`"${o} profectio"`]); }
  for (const o of la_n) { Q.push(['la','ordinal',`"${o} passagium"`]); Q.push(['la','ordinal',`"passagium ${o}"`]); }
  const de_o = ['ander','andere','dritte','dritten','vierte','vierdte','vierten','fünfte','fünffte','fünfften','sechste','sechßte','siebende','siebente','achte','neunde','zehende'];
  for (const o of de_o) for (const n of ['Zug','Heerfahrt','Meerfahrt','Creutzfahrt','Kreutzfahrt','Creutzzug']) Q.push(['de','ordinal',`"${o} ${n}"`]);
  const it_o = ['secondo','terzo','quarto','quinto','sesto','settimo','ottavo','nono','decimo'];
  for (const o of it_o) Q.push(['it','ordinal',`"${o} passaggio"`]);
  for (const o of ['seconda','terza','quarta','quinta','sesta','settima','ottava','nona','decima']) { Q.push(['it','ordinal',`"${o} crociata"`]); Q.push(['it','ordinal',`"${o} impresa"`]); }
  const fr_o = ['second','seconde','troisiesme','troisième','troisieme','quatriesme','quatrième','quatrieme','cinquiesme','cinquième','sixiesme','sixième','septiesme','septième','huictiesme','huitiesme','huitième','neufiesme','dixiesme'];
  for (const o of fr_o) for (const n of ['voyage','passage','croisade','croisée']) Q.push(['fr','ordinal',`"${o} ${n}"`]);
  for (const o of ['second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth']) for (const n of ['voyage','crusade','croisade','croisado','crusado','expedition','passage']) Q.push(['en','ordinal',`"${o} ${n}"`]);
  // date-anchored signatures of the Miraeus family (protocol 8): phrase forms the phrase index can take; context read afterwards
  for (const q of ['"anno 1101"','"an. 1101"','"anno Domini 1101"','"l\'an 1101"','"en 1101"','"in the year 1101"','"im Jahr 1101"','"Anno 1101"','"anno 1195"','"an. 1195"','"l\'an 1195"','"en 1195"','"Anno 1195"','"in the year 1195"']) Q.push(['xx', /1101/.test(q)?'date1101':'date1195', q]);
  // rank words within reach of a unit noun (Amendment 1.3)
  for (const q of ['"passagium generale"','"generale passagium"','"passagium particulare"','"generalis expeditio"','"expeditio generalis"','"expeditionem generalem"','"generali expeditione"','"principales expeditiones"','"praecipuae expeditiones"','"magnae expeditiones"','"passaggio generale"','"general passage"','"general voyage"','"passage general"','"passage général"','"grand voyage"','"grands voyages"','"Haupt-Expeditiones"','"Haupt Expeditiones"','"Hauptzug"','"Haupt-Zug"','"Hauptzüge"','"Haupt-Züge"','"crociate capitali"','"crociata capitale"','"croisades capitales"','"grandes croisades"','"principales croisades"','"principal expeditions"']) Q.push(['xx','rank',q]);
  return Q;
};
// archive.org full text, 1450-1675 (OCR control; every hit is checked on the page image before it counts). Resumable.
window.Fsweep = (y0=1450, y1=1675) => bg('fsweep', async () => {
  F.ia = F.ia || {};
  for (const [lg, fam, q] of Fq()) {
    if (F.ia[q] && !F.ia[q].err) continue;
    const r = await fts(q, y0, y1, 100, 1);
    F.ia[q] = r.err ? {lg, fam, err:r.err} : {lg, fam, total:r.total, hits:r.hits};
    Fsave();
  }
  return Object.keys(F.ia).length;
});
// one row per item and family, deduplicated across queries, for data/strand_f/sweep_hits.csv
window.Fitems = (src='ia') => { const items={}; for (const [q,v] of Object.entries(F[src]||{})) { if (!v.hits) continue; for (const h of v.hits) { const k=h.id+'|'+v.fam; const it=items[k]=items[k]||{id:h.id, fam:v.fam, year:h.year, creator:h.creator||'', title:(h.title||'').slice(0,70), qs:[], hl:''}; const qq=q.replace(/"/g,''); if(!it.qs.includes(qq)) it.qs.push(qq); if(!it.hl && h.hl && h.hl[0]) it.hl=h.hl[0].replace(/\{\{\{|\}\}\}/g,'').replace(/\s+/g,' ').slice(0,160); } } return Object.values(items); };

// ---- 9 December 2026 (second part): ordinal-near-unit-noun scan over archive.org djvu text, and the MDZ equivalent.
// Verbatim from the session tab (seed tab for ordScan; hits() as in the header of this file).
const S = w => w.replace(/s/g,'[sſf]');
const ORD = {
 la: ['(?:prim|secund|terti|quart|quint|sext|septim|octav|non|decim|alter)\\w{0,3}', ['expediti','profecti','pa'+S('ssag'),'cruciat','traiecti','transfretati','bell\\w{0,2} '+S('sacr')]],
 fr: ['(?:premi|'+S('second')+'|tier|troi'+S('si')+'|quatri|quart|cinqui|'+S('si')+'xi|'+S('sept')+'i|huicti|huiti|neufvi|neuvi|dixi)\\w{0,4}', ['voyage','pa'+S('ss')+'aige','pa'+S('ss')+'age','croi'+S('s'),'expedition','guerre '+S('s')+'aincte','entrepri'+S('s')]],
 it: ['(?:prim|'+S('second')+'|terz|quart|quint|'+S('sest')+'|'+S('settim')+'|ottav|non|decim)\\w{0,2}', ['pa'+S('ss')+'aggi','crociat','impre'+S('s'),'[se]?'+S('sp')+'edizion','[se]?'+S('sp')+'editione','viaggi','guerra '+S('s')+'acra','cruciat']],
 de: ['(?:er'+S('st')+'|ander|zweit|dritt|viert|f[uü]nf|f[uü]nfft|'+S('s')+'ech'+S('st')+'|'+S('s')+'ieben|acht)\\w{0,3}', ['Zug','Zuͤg','Heerfahrt','Meerfahrt','Creutz','Kreutz','Rey'+S('s')+'','Rei'+S('s')+'','Expedition','Fahrt','Heerzug']],
 en: ['(?:fir'+S('st')+'|'+S('second')+'|third|fourth|fift|'+S('sixt')+'|'+S('sevent')+'|eight|ninth|tenth)\\w{0,2}', ['voyage','pa'+S('ss')+'age','expedition','cru'+S('s')+'ad','croi'+S('s')+'ad','journey','iourney','holy war','war']],
 es: ['(?:primer|'+S('segund')+'|tercer|quart|quint|'+S('sext')+'|'+S('septim')+'|octav)\\w{0,2}', ['jornada','iornada','pa'+S('ss')+'age','pa'+S('s')+'aje','cruzada','expedici','viage','viaje']],
};
window.ORDRX = Object.fromEntries(Object.entries(ORD).map(([k,[o,n]])=>[k, new RegExp('\\b'+o+'\\W{1,3}(?:[A-Za-zÀ-ÿſ]+\\W{1,3}){0,2}?(?:'+n.join('|')+')', 'gi')]));
window.ordScan = async (id, langs, b=180, a=160, max=60) => { const t=(await iaText(id)).replace(/\s+/g,' '); const out=[]; for (const L of langs) { const R=new RegExp(ORDRX[L].source,'gi'); let x; while((x=R.exec(t)) && out.length<max) out.push((x.index/t.length).toFixed(4)+' ['+L+'] '+t.slice(Math.max(0,x.index-b), x.index+a)); } return {len:t.length, n:out.length, out}; };
window.UNITS = { la:['expeditio','expeditionem','expeditione','expeditionis','profectio','profectionem','passagium','passagio','cruciata','cruciatam','traiectio'], de:['Zug','Heerzug','Heerfahrt','Meerfahrt','Creutzfahrt','Kreutzfahrt','Reise','Reyse','Expedition','Kriegszug'], it:['passaggio','crociata','impresa','spedizione','espeditione','viaggio','passaggi','crociate'], fr:['voyage','passage','croisade','croisée','expedition'], en:['voyage','expedition','crusade','croisade','passage','journey'] };
window.ORDW = /(prim|secund|terti|quart|quint|sext|septim|octav|non[aou]|decim|alter|erst|ander|zweit|dritt|viert|f[uü]nf|sech|sieben|acht|second|terz|terzo|tiers|troisi|quatri|cinqui|sixi|first|third|fourth|fifth|sixth|seventh|eighth)/i;
window.mdzOrd = async (id, L) => { const out = []; let total = 0; for (const u of UNITS[L]) { const h = await hits(id, u); total += h.length; for (const s of h) { const m = s.match(/^(\S+) :: (.*)\[\[(.*?)\]\](.*)$/); if (!m) continue; const before = m[2].slice(-45), after = m[4].slice(0,30); if (ORDW.test(before) || ORDW.test(after)) out.push(s); } } return {total, n: out.length, out}; };
