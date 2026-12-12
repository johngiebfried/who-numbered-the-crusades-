// archiveorg_d2.js: the browser-side code of Strand D2 (English print 1800-1945), session of 28 November 2026.
//
// WHY THIS FILE EXISTS
// The archive.org counts in data/usage/archiveorg_d2_*.csv and the "ninth crusade" second pass were produced by
// JavaScript run inside a browser tab on archive.org, because the project workspace cannot reach archive.org.
// Until 30 November 2026 that code existed only in the tab. This file preserves it so the counts can be audited
// and rerun.
//
// PROVENANCE (exported from the live tab on 30 November 2026)
//   Verbatim from the session: fx, iaMeta, iaText, iaSearch, kw, bg, norm, ctx, analyze, fmt, runIds, fts, fmt2,
//     runIds2, nt, g2, ctxs, cls9, fullt; the classifiers CL; the query set SWQ.
//   Reconstructed (the session's loops were typed into the console and not kept): ORD, D2.sweep, D2.ninthSecondPass
//     and the exporters D2.fourthCSV, D2.referentsCSV, D2.phrasesCSV, D2.hitsCSV. On 30 November the exporters were
//     run against the hits still held in the session tab and reproduced the committed CSVs line for line (see
//     scripts/browser/README.md for the check and the one labeling error it found).
//
// HOW TO RUN
//   1. Open https://archive.org in a desktop browser and open the developer console.
//   2. Paste this whole file.
//   3. await D2.sweep();            // 9 queries x 15 decades, plus page 2 for "fourth crusade"; a few minutes
//   4. D2.download('d2_hits.csv', D2.hitsCSV());                 // every classified hit, one row each
//      D2.download('d2_fourth_referent_by_decade.csv', D2.fourthCSV());
//      D2.download('d2_referents_by_decade.csv', D2.referentsCSV());
//      D2.download('d2_phrases_by_decade.csv', D2.phrasesCSV());
//   5. Optional: await D2.ninthSecondPass();  D2.download('d2_ninth_second_pass.csv', D2.ninthCSV());
// Archive.org's index and OCR change, so a fresh run will not reproduce the 2026 totals exactly; compare shares,
// not counts.
//
// CLASSIFICATION RULES (what the numbers mean)
//   A hit is one archive.org item (not one occurrence). The "year" is archive.org's year field, which is often a
//   reprint or scan date; misdated items were not corrected in the counts.
//   CL.fourth / fifth / ninth / eighth classify the item from the full-text search highlight snippets only (up to
//   three snippets of about 100 characters around the phrase). A snippet that names nothing decisive is "?".
//   The fourth-crusade table excludes items whose title matches /gibbon|decline and fall/i, so Gibbon's own text
//   does not count as a witness for 1202-04.
//   The ninth-crusade second pass (cls9) reclassifies the "?" items on +-450 characters of the full djvu text.
//   In the ninth and eighth classifiers the class "tunis" matches any mention of Louis; the exports call it "louis".
// MIT License.

// ---------------------------------------------------------------- state used by the helpers
window.J = window.J || {};      // background jobs: J[name] = {status, result, secs}
window.IA = window.IA || {};    // raw djvu text by identifier
window.META = window.META || {};// item metadata by identifier
window.NT = window.NT || {};    // normalized text cache
window.SW = window.SW || {};    // SW[key_decade] = {total, hits} : raw full-text search pages
window.SW2 = window.SW2 || {};  // SW2[phrase_decade_page] = {total, cls:[{id, year, title, c, hl}]} : classified
window.N2 = window.N2 || {};     // ninth second pass
window.ORD = 'first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|last|final';
// ORD is reconstructed: the session defined it in an earlier console scope that no longer exists.

// ---------------------------------------------------------------- verbatim helpers
window.fx = async (u, ms=45000) => { const ac=new AbortController(); const t=setTimeout(()=>ac.abort(),ms); try { const r=await fetch(u,{signal:ac.signal}); return {s:r.status, t: await r.text()}; } catch(e){ return {s:-1,t:String(e)} } finally {clearTimeout(t)} };

window.iaMeta = async id => { if (META[id]) return META[id]; const r = await fx('/metadata/'+id, 30000); try { META[id]=JSON.parse(r.t); } catch(e) { META[id]={error:r.t.slice(0,200)}; } return META[id]; };

window.iaText = async id => { if (IA[id]) return IA[id]; const m = await iaMeta(id); const files=(m.files||[]); const f = files.find(f=>/_djvu\.txt$/.test(f.name)) || files.find(f=>/\.txt$/.test(f.name) && !/_meta|_files|_reviews/.test(f.name)); if(!f) return ''; const d = m.d1 || m.server; const r = await fx(`https://${d}${m.dir}/${encodeURIComponent(f.name)}`, 60000); IA[id] = r.s===200 ? r.t : ''; return IA[id]; };

window.iaSearch = async (q, rows=50, fl='identifier,title,date,creator,publisher,volume,year') => { const u='/advancedsearch.php?q='+encodeURIComponent(q)+fl.split(',').map(f=>'&fl[]='+f).join('')+'&rows='+rows+'&output=json'; const r=await fx(u,30000); try { return JSON.parse(r.t).response.docs; } catch(e){ return [{error:r.t.slice(0,200)}]; } };

window.kw = (t, re, w=350, max=20) => { const out=[]; let m; const rx=new RegExp(re,'gi'); while((m=rx.exec(t)) && out.length<max){ out.push('@'+m.index+': '+t.slice(Math.max(0,m.index-w), m.index+w).replace(/\s+/g,' ')); } return out.join('\n---\n'); };

window.bg = (name, fn) => { J[name] = {status:'running', t0:Date.now()}; fn().then(r=>{J[name]={status:'done', result:r, secs:(Date.now()-J[name].t0)/1000}}).catch(e=>{J[name]={status:'error', result:String(e)}}); return 'started '+name; };

window.norm = s => s.replace(/\s+/g,' ');

window.ctx = (t, i, w=150) => norm(t.slice(Math.max(0,i-w), i+w));

// analyze(): reads one book's text and reports ordinal+crusade phrases, Henry VI and Edward contexts, the ninth,
// Gibbon near the word crusade, and named authorities near the word crusade. Used to read individual books.
window.analyze = (t, opt={}) => {
  const W = opt.w || 140, maxPer = opt.maxPer || 3;
  const out = {len:t.length};
  out.tp = norm(t.slice(0, opt.tpLen||900));
  const rx = new RegExp('\\b('+ORD+')\\b(\\s*(,|and|or|&)\\s*(the\\s+)?('+ORD+'))?\\s+(crusades?|croisades?|holy\\s+wars?|expeditions?)\\b','gi');
  const by = {}; let m;
  while ((m = rx.exec(t))) { const k = (m[1]+(m[5]?'+'+m[5]:'')).toLowerCase()+' '+m[6].toLowerCase().replace(/s$/,''); (by[k]=by[k]||[]).push(m.index); }
  out.ord = Object.fromEntries(Object.entries(by).map(([k,v])=>[k, {n:v.length, ex:v.filter((x,i,a)=>i===0||x-a[i-1]>400).slice(0,maxPer).map(i=>ctx(t,i,W))}]));
  const near = (re, re2, d, max) => { const res=[]; const r1=new RegExp(re,'gi'); let mm; while((mm=r1.exec(t)) && res.length<max){ const s=t.slice(Math.max(0,mm.index-d), mm.index+d); if (new RegExp(re2,'i').test(s)) res.push(norm(s.slice(Math.max(0,d-W), d+W))); } return res; };
  out.henry = near('Henry (VI|the Sixth)|Celestin|Celestine', '(fourth|fifth|crusade)', 400, opt.maxH||4);
  out.edward = near('Edward', '(crusade|Acre|Tunis|Palestine)', 500, 40).filter(s=>/(crusade|Acre|Tunis)/i.test(s) && /(ninth|eighth|last|seventh|ninth|crusade)/i.test(s)).slice(0, opt.maxE||4);
  out.ninth = []; { const r9=/ninth\s+(crusade|expedition)|crusade[^.]{0,40}ninth/gi; let k; while((k=r9.exec(t)) && out.ninth.length<6) out.ninth.push(ctx(t,k.index,W)); }
  const gib=[]; { const rg=/Gibbon/g; let g; while((g=rg.exec(t))){ const s=t.slice(Math.max(0,g.index-3000), g.index+3000); if(/crusad/i.test(s)) gib.push(g.index);} }
  out.gibbon = {n:gib.length, ex:gib.filter((x,i,a)=>i===0||x-a[i-1]>600).slice(0,opt.maxG||4).map(i=>ctx(t,i,110))};
  const names = ['Gibbon','Michaud','Mills','Wilken','Hallam','Robertson','Mosheim','Heeren','Sismondi','Voltaire','Hume','Fuller','Maimbourg','Milman','Guizot','Keightley','Stebbing','James','Mackay','Röhricht','Rohricht','Kugler','Sybel','Riant','Prutz','Pears','Stubbs','Lane-Poole','Archer','Cox','Munro','Barker','Bréhier','Brehier','Michelet','Raumer','Vertot','Fleury','Lingard','Turner','Gieseler','Neander','Schlosser','Muller','Koch','Tytler','Duruy','Sharon Turner','Proctor','Procter','Besant','Conder','Stevenson','Grousset','Mombert','Ludlow'];
  const crus=[]; { const rc=/crusad/gi; let c; while((c=rc.exec(t))) crus.push(c.index); }
  const nearCr = i => { let lo=0,hi=crus.length-1; while(lo<=hi){const mid=(lo+hi)>>1; if(Math.abs(crus[mid]-i)<=3000) return true; if(crus[mid]<i) lo=mid+1; else hi=mid-1;} return false; };
  out.src = {}; for (const nm of names) { const r=new RegExp('\\b'+nm+'\\b','g'); let c=0, mm; while((mm=r.exec(t))) if(nearCr(mm.index)) c++; if(c) out.src[nm]=c; }
  out.ncrus = crus.length;
  return out;
};

window.fmt = (id, a) => { let s = `## ${id} [len ${a.len}, crusad* ${a.ncrus}]\nTP: ${a.tp.slice(0,500)}\n`; for (const [k,v] of Object.entries(a.ord).sort()) s += `  ${k} (${v.n}): ` + v.ex.map(e=>'«'+e+'»').join(' ‖ ') + '\n'; if (a.henry.length) s += '  HENRY: '+a.henry.map(e=>'«'+e+'»').join(' ‖ ')+'\n'; if (a.edward.length) s+='  EDWARD: '+a.edward.map(e=>'«'+e+'»').join(' ‖ ')+'\n'; if (a.ninth.length) s+='  NINTH: '+a.ninth.map(e=>'«'+e+'»').join(' ‖ ')+'\n'; s += `  GIBBON(${a.gibbon.n}): `+a.gibbon.ex.map(e=>'«'+e+'»').join(' ‖ ')+'\n  SRC: '+JSON.stringify(a.src)+'\n'; return s; };

window.runIds = (name, ids, opt={}) => bg(name, async () => { const outs=[]; for (const id of ids) { try { const t = await iaText(id); if(!t) { outs.push(`## ${id}: NO TEXT`); continue; } outs.push(fmt(id, analyze(t, opt))); } catch(e){ outs.push(`## ${id}: ERR ${e}`);} } return outs.join('\n'); });

// fts(): archive.org full-text search (the endpoint behind the site's "Search text contents"), one page of hits
// with up to three highlight snippets each, filtered by archive.org year.
window.fts = async (q, y0, y1, n=100, page=1) => { const fm = (y0||y1) ? '&filter_map='+encodeURIComponent(JSON.stringify({year:{[y0]:'gte',[y1]:'lte'}})) : ''; const u='/services/search/beta/page_production/?service_backend=fts&user_query='+encodeURIComponent(q)+'&hits_per_page='+n+'&page='+page+fm; const r=await fx(u,60000); try { const j=JSON.parse(r.t); const hits=j.response.body.hits; return {total:hits.total, hits:hits.hits.map(h=>({id:h.fields.identifier, title:(h.fields.title||'').slice(0,70), year:h.fields.year, hl:(h.highlight&&h.highlight.text||[]).map(x=>x.replace(/\s+/g,' ')).slice(0,3)}))}; } catch(e) { return {err:r.s+' '+r.t.slice(0,300)}; } };

window.fmt2 = (id, a) => { let s = `## ${id} [${a.len}; cr ${a.ncrus}] TP: ${a.tp.slice(0,260)}\n`; for (const [k,v] of Object.entries(a.ord).sort()) { if (!/^(fourth|fifth|sixth|seventh|eighth|ninth|tenth|last|final)/.test(k) && !/\+/.test(k)) continue; if (/expedition/.test(k) && !/crusade/.test(v.ex.join(' '))) continue; s += `  ${k} (${v.n}): ` + v.ex.slice(0,2).map(e=>'«'+e.slice(40,250)+'»').join(' ‖ ') + '\n'; } if (a.henry.length) s += '  HENRY: '+a.henry.slice(0,2).map(e=>'«'+e.slice(40,250)+'»').join(' ‖ ')+'\n'; if (a.edward.length) s+='  EDWARD: '+a.edward.slice(0,2).map(e=>'«'+e.slice(40,250)+'»').join(' ‖ ')+'\n'; s += `  GIB(${a.gibbon.n}): `+a.gibbon.ex.slice(0,2).map(e=>'«'+e.slice(30,200)+'»').join(' ‖ ')+' SRC: '+JSON.stringify(a.src)+'\n'; return s; };

window.runIds2 = (name, ids, opt={}) => bg(name, async () => { const outs=[]; for (const id of ids) { try { const t = await iaText(id); if(!t) { outs.push(`## ${id}: NO TEXT`); continue; } outs.push(fmt2(id, analyze(t, opt))); } catch(e){ outs.push(`## ${id}: ERR ${e}`);} } return outs.join('\n'); });

window.nt = id => (NT[id] = NT[id] || norm(IA[id]||''));

window.g2 = (id, re, a=300, b=600, k=0) => { const t=nt(id); const rx=new RegExp(re.source, re.flags.includes('g')?re.flags:re.flags+'g'); let m, n=0, out=[]; while((m=rx.exec(t))) { if (n++>=k) { out.push(t.slice(Math.max(0,m.index-a), m.index+b)); break; } } return out[0]||'NONE'; };

window.ctxs = async (id, re, w=450, max=6) => { const m = await iaMeta(id); const files=(m.files||[]); const f = files.find(f=>/_djvu\.txt$/.test(f.name)) || files.find(f=>/\.txt$/.test(f.name) && !/_meta|_files|_reviews/.test(f.name)); if(!f) return null; const d = m.d1 || m.server; const r = await fx(`https://${d}${m.dir}/${encodeURIComponent(f.name)}`, 120000); if (r.s!==200) return null; const t=r.t.replace(/\s+/g,' '); const out=[]; for (const mm of t.matchAll(re)) { out.push({i:mm.index, c:t.slice(Math.max(0,mm.index-w), mm.index+w)}); if(out.length>=max) break; } return {len:t.length, n:out.length, ctx:out}; };

// cls9(): the second-pass classifier for "ninth crusade", applied to +-450 characters of full text.
window.cls9 = c => { const E=/\bEdward\b(?! Gibbon)/.test(c) || /Prince of Wales/.test(c); const L=/\b(Louis|Lewis|Lonis|Tunis|Carthage)\b/.test(c); const T=/\b(Thibaut|Thibault|Theobald|Thibaud|Champagne|Navarre|Richard of Cornwall|Cornwall)\b/.test(c); const F=/\bFrederic/.test(c); const M=/(temperance|negro|Negro|suffrage|prohibition|liquor|saloon|missionar|Allenby|Great War|Kaiser|1914|1917|1918|Bolshev|Zionis|Christian Endeavor|Salvation Army|anti-slavery|abolition)/i.test(c); const Lst=/(eighth|seventh|tenth)\s+crusade/i.test(c); let k = E&&L?'louis+edward':E?'edward':L?'louis':T?'thibaut':F?'frederick':M?'modern':Lst?'list':'?'; return k; };

window.fullt = async (id) => { const m = await iaMeta(id); const files=(m.files||[]); const f = files.find(f=>/_djvu\.txt$/.test(f.name)) || files.find(f=>/\.txt$/.test(f.name) && !/_meta|_files|_reviews/.test(f.name)); if(!f) return ''; const d = m.d1 || m.server; const r = await fx(`https://${d}${m.dir}/${encodeURIComponent(f.name)}`, 180000); return r.s===200 ? r.t.replace(/\s+/g,' ') : ''; };

// ---------------------------------------------------------------- verbatim classifiers (snippet level)
window.CL = {
  fourth: h => { const s=h.join(' '); const c=/(1202|1203|1204|Constantinople|Zara|Dandolo|Baldwin|Venice|Venetian|Latin empire|Boniface|Villehardouin|Montferrat|Byzanti)/i.test(s); const hh=/(Henry VI|Henry the Sixth|Celestin|1195|1196|1197|Emperor Henry)/i.test(s); return c&&hh?'both':c?'C':hh?'H6':'?'; },
  ninth: h => { const s=h.join(' '); const e=/Edward/i.test(s), t=/(Tunis|Louis|St\.? Louis|Saint Louis|1270)/i.test(s), b=/(Thibaut|Theobald|Navarre|Champagne|Richard of Cornwall|1239|1240)/i.test(s), m=/(temperance|negro|education|crusade for|liquor|prohibition|war on)/i.test(s); return m?'metaphor':(e&&t)?'tunis+edward':e?'edward':t?'tunis':b?'barons':'?'; },
  fifth: h => { const s=h.join(' '); const c=/(1202|1203|1204|Constantinople|Zara|Dandolo|Baldwin|Venetian|Latin empire|Villehardouin)/i.test(s); const d=/(Damietta|Andrew|Hungary|1217|1218|1219|1221|John of Brienne|Pelagius)/i.test(s); const f=/(Frederick II|Frederick the Second|1228|1229|excommunicat)/i.test(s); return [c?'C':'',d?'D':'',f?'F':''].filter(Boolean).join('+')||'?'; },
  eighth: h => { const s=h.join(' '); const t=/(Tunis|1270|Carthage)/i.test(s), eg=/(Damietta|Egypt|Mansura|Mansourah|1248|1249|1250|captiv)/i.test(s), e=/Edward/i.test(s); return [t?'tunis':'', eg?'egypt':'', e?'edward':''].filter(Boolean).join('+')||'?'; }
};

// ---------------------------------------------------------------- verbatim query set (counts only)
// fourthH6 and fifthC are Boolean queries that the full-text endpoint answered with 0 hits in every decade; they
// were dropped from the published tables. eighthE ("eighth crusade" AND Edward) did return hits.
window.SWQ = {"ninth":"\"ninth crusade\"","fourth":"\"fourth crusade\"","fourthH6":"\"fourth crusade\" AND (\"Henry VI\" OR Celestine OR \"Henry the Sixth\")","fifthC":"\"fifth crusade\" AND (Zara OR Dandolo OR Baldwin OR Constantinople)","sixth":"\"sixth crusade\"","eighthE":"\"eighth crusade\" AND Edward","eight":"\"eight crusades\"","seven":"\"seven crusades\"","nine":"\"nine crusades\""};

// ---------------------------------------------------------------- reconstructed drivers and exporters
window.D2 = {
  decades: [1800,1810,1820,1830,1840,1850,1860,1870,1880,1890,1900,1910,1920,1930,1940],
  // Phrases classified hit by hit, with the number of 100-hit pages read per decade.
  classified: {fourth: ['"fourth crusade"', 2], ninth: ['"ninth crusade"', 1], fifth: ['"fifth crusade"', 1],
               eighth: ['"eighth crusade"', 1]},
  sleep: ms => new Promise(r => setTimeout(r, ms)),

  async sweep() {
    for (const [k, q] of Object.entries(SWQ)) for (const d of D2.decades) {
      SW[k+'_'+d] = await fts(q, d, d+9, 100, 1); await D2.sleep(300);
    }
    for (const [k, [q, pages]] of Object.entries(D2.classified)) for (const d of D2.decades) for (let p=1; p<=pages; p++) {
      const r = await fts(q, d, d+9, 100, p); await D2.sleep(300);
      if (r.err) { SW2[k+'_'+d+'_'+p] = {total: null, err: r.err, cls: []}; continue; }
      if (p > 1 && (p-1)*100 >= r.total) continue;
      SW2[k+'_'+d+'_'+p] = {total: r.total, cls: r.hits.map(h => ({id:h.id, year:h.year, title:h.title, c:CL[k](h.hl), hl:h.hl}))};
    }
    return Object.keys(SW2).length;
  },

  rows(k, d) { return Object.keys(SW2).filter(x => x.startsWith(k+'_'+d+'_')).sort().flatMap(x => SW2[x].cls || []); },
  total(k, d) { const x = SW2[k+'_'+d+'_1']; return x ? x.total : ''; },
  lab: c => c.replace(/tunis/g, 'louis'),   // the 'tunis' class matches any Louis, so exports call it 'louis'
  q: s => /[",\n]/.test(String(s)) ? '"'+String(s).replace(/"/g,'""')+'"' : String(s),

  hitsCSV() {
    const out = ['phrase,decade,page,identifier,year,title,class,snippet'];
    for (const key of Object.keys(SW2).sort()) {
      const [k, d, p] = key.split('_');
      for (const h of SW2[key].cls || []) out.push([D2.classified[k][0], d+'s', p, h.id, h.year, h.title, D2.lab(h.c),
        (h.hl||[])[0] || ''].map(D2.q).join(','));
    }
    return out.join('\n')+'\n';
  },

  fourthCSV() {
    const G = /gibbon|decline and fall/i;
    const out = ['decade,items_total,items_classified,gibbon_items,C,H6,both,unclear,C_excl_gibbon,H6_excl_gibbon,both_excl_gibbon,unclear_excl_gibbon,H6_or_both_share_of_decided_excl_gibbon'];
    for (const d of D2.decades) {
      const rows = D2.rows('fourth', d), ex = rows.filter(r => !G.test(r.title));
      const n = (a, c) => a.filter(r => r.c === c).length;
      const dec = n(ex,'C') + n(ex,'H6') + n(ex,'both');
      out.push([d+'s', D2.total('fourth', d), rows.length, rows.length - ex.length, n(rows,'C'), n(rows,'H6'), n(rows,'both'),
        n(rows,'?'), n(ex,'C'), n(ex,'H6'), n(ex,'both'), n(ex,'?'),
        dec ? ((n(ex,'H6') + n(ex,'both')) / dec).toFixed(2) : ''].join(','));
    }
    return out.join('\n')+'\n';
  },

  referentsCSV() {
    const out = ['phrase,decade,items_total,items_classified,referent,items'];
    for (const k of ['fifth', 'ninth', 'eighth']) for (const d of D2.decades) {
      const rows = D2.rows(k, d); const c = {};
      rows.forEach(r => { c[r.c] = (c[r.c]||0) + 1; });   // count and sort by the classifier's own label, then relabel
      for (const ref of Object.keys(c).sort()) out.push([D2.classified[k][0], d+'s', D2.total(k, d), rows.length, D2.lab(ref), c[ref]].map(D2.q).join(','));
    }
    return out.join('\n')+'\n';
  },

  phrasesCSV(note='archive.org full-text search, mediatype texts, items per decade by archive.org year') {
    const out = ['phrase,'+D2.decades.map(d=>d+'s').join(',')+',query_note'];
    for (const k of ['ninth','fourth','sixth','eighthE','eight','seven','nine']) out.push([SWQ[k], ...D2.decades.map(d => (SW[k+'_'+d]||{}).total), note].map(D2.q).join(','));
    out.push([D2.classified.fifth[0], ...D2.decades.map(d => D2.total('fifth', d)), note].map(D2.q).join(','));
    return out.join('\n')+'\n';
  },

  // Second pass on "ninth crusade" hits the snippet classifier left as "?": +-450 characters of full text, cls9.
  async ninthSecondPass(workers=4) {
    const items = []; for (const d of D2.decades) D2.rows('ninth', d).forEach(h => { if (h.c === '?') items.push(h); });
    let k = 0; const res = [];
    async function w() { while (k < items.length) { const h = items[k++]; try {
      const r = await ctxs(h.id, /ninth\s*[-,]?\s*crus/ig, 450, 4);
      if (!r) { res.push({id:h.id, year:h.year, title:h.title, k:'notext'}); continue; }
      const ks = r.ctx.map(o => cls9(o.c));
      const best = ks.find(x => !['?','list','modern'].includes(x)) || ks.find(x => x==='modern') || ks.find(x => x==='list') || '?';
      res.push({id:h.id, year:h.year, title:h.title, k:best, n:r.n, c0:(r.ctx[0]||{}).c});
    } catch(e) { res.push({id:h.id, year:h.year, title:h.title, k:'err '+e}); } } }
    await Promise.all(Array.from({length: workers}, w));
    N2.res = res; return res.length;
  },
  ninthCSV() {
    const out = ['identifier,year,title,class_second_pass,context'];
    for (const r of N2.res || []) { const c = r.c0 || ''; const i = c.search(/ninth\s*[-,]?\s*crus/i);
      out.push([r.id, r.year, r.title, r.k, i >= 0 ? c.slice(Math.max(0,i-90), i+70) : ''].map(D2.q).join(',')); }
    return out.join('\n')+'\n';
  },

  download(name, text) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], {type:'text/csv'})); a.download = name; a.click(); },
};
