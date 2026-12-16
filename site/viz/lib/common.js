// Shared helpers for the visualization demos. Needs d3 and data/viz-data.js loaded first.
(function () {
  const D = window.VIZ_DATA;
  const W = D.works;
  const byId = new Map(W.map(w => [w.id, w]));

  const PAGES = [
    ['timeline.html', 'Five centuries of counting'],
    ['assembly.html', 'Who assembled the eight?'],
    ['decoder.html', 'What does “the Fifth” mean?'],
    ['builder.html', 'Count them yourself'],
    ['genome.html', 'Many ways to make eight'],
    ['nations.html', 'National chains'],
    ['ladders.html', 'One title, many editions'],
    ['network.html', 'Who copied whom'],
    ['map.html', 'Where the counts were printed'],
    ['explorer.html', 'The ledger'],
  ];

  // Display families. Order = colour slot order (validated palette, see README).
  const GROUPS = [
    { id: 'modern', label: 'Modern eight', desc: 'C 4, D 5, F 6, L1 7, L2 8' },
    { id: 'moreri', label: 'Moréri eight', desc: 'Henry VI 4, 1204 5, a long 6th, L1 7, L2 8' },
    { id: 'ff7', label: 'Frederick-fifth seven', desc: 'C 4, F 5, L1 6, L2 7 (Damietta unnumbered or merged)' },
    { id: 'gibbon', label: "Gibbon's seven", desc: 'C 4, D 5, L1 6, L2 7 (Frederick unnumbered)' },
    { id: 'nine', label: 'Nines', desc: 'Any count running to nine (Henry VI, Barons or Edward added)' },
    { id: 'near', label: 'Near-modern', desc: 'Three or four of the modern slots, e.g. Koch: C 4, D 5, F 6, L1 7' },
    { id: 'six', label: 'Sixes', desc: "Hénault's six (C 4, L1 5, L2 6) and Brockhaus's (D 4, F 5, L1 6)" },
    { id: 'other', label: 'Other schemes', desc: 'Coded schemes outside the families above' },
    { id: 'none', label: 'No full count', desc: 'Total only, partial, or no ordinals past the Third' },
  ];
  const G = Object.fromEntries(GROUPS.map(g => [g.id, g]));
  const gcol = id => `var(--g-${id})`;

  // Expeditions after the Third, in time order
  const EXP = ['H6', 'C', 'D', 'F', 'B', 'L1', 'L2', 'E'];
  const EXPL = { E1: 'First (1096)', E2: 'Second (1147)', E3: 'Third (1189)', H6: 'Henry VI 1197', C: 'Constantinople 1202–04', CH: "Children's 1212", NAV: 'Las Navas 1212', D: 'Damietta 1217–21', F: 'Frederick II 1228–29', B: "Barons' 1239–41", L1: 'Louis IX, Egypt 1248', L2: 'Louis IX, Tunis 1270', E: 'Lord Edward 1271–72' };
  const EXPS = { H6: 'Henry VI', C: 'Constantinople', D: 'Damietta', F: 'Frederick II', B: "Barons'", L1: 'Louis IX (Egypt)', L2: 'Tunis', E: 'Edward', 'D+F': 'Damietta + Frederick' };
  const xcol = k => `var(--x-${k === 'D+F' ? 'DF' : (EXP.includes(k) ? k : 'other')})`;

  // What a work calls its nth crusade, as one key ('D', 'D+F', 'other')
  function slotKey(w, n) {
    const v = w.slots[n];
    if (!v || !v.length) return null;
    const std = v.filter(c => EXP.includes(c) || ['E1', 'E2', 'E3', 'CH', 'NAV'].includes(c));
    if (std.length !== v.length) return 'other';
    if (v.length === 1) return EXP.includes(v[0]) ? v[0] : 'other';
    const s = v.slice().sort((a, b) => EXP.indexOf(a) - EXP.indexOf(b)).join('+');
    return s === 'D+F' ? 'D+F' : 'other';
  }
  // expedition -> ordinals (main count)
  function ordOf(w) {
    const m = {};
    for (const [o, codes] of Object.entries(w.slots)) for (const c of codes) (m[c] = m[c] || []).push(+o);
    return m;
  }
  const slotText = w => {
    const m = ordOf(w);
    const s = EXP.filter(k => m[k]).map(k => `${k} ${m[k].join('/')}`).join(' · ');
    return s || (w.total ? `total ${w.total}` : 'no ordinals after the Third');
  };

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // Evidence images shipped with the demos (page images read in the project)
  const EVIDENCE = {
    'sc-1809-choiseul-daillecourt-influence': [['evidence/choiseul-1809-p224.jpg', 'Choiseul-Daillecourt 1809, Preuves, note 12, p. 224'], ['evidence/choiseul-1809-p225-note12.jpg', 'p. 225: the eighth "et dernière"']],
    'sb-1823-desmichels-tableau-chronologique': [['evidence/desmichels-1823-p64-quatrieme.jpg', 'Desmichels 1823, p. 64: quatrième croisade'], ['evidence/desmichels-1823-p65-cinquieme.jpg', 'p. 65: cinquième croisade'], ['evidence/desmichels-1823-p66-huitieme.jpg', 'p. 66: huitième et dernière']],
    'sg-1805-anquetil-histoire-de-france': [['evidence/anquetil-1805-p486-sixieme.jpg', 'Anquetil 1805, t. II: Tunis the sixth']],
    'sf-1474-mamerot-passages-fr5594': [['evidence/mamerot-fr5594-ch43.jpg', 'BnF fr. 5594, table: "La tierce grant croisee"']],
  };

  // ---------- page furniture ----------
  const EMBED = /[?&]embed=1/.test(location.search);
  if (EMBED) {
    const st = document.createElement('style');
    st.textContent = 'main>h1,main>.dek,main>.note,.vz-top{display:none!important}main{padding:8px 10px}';
    document.head.appendChild(st);
  }
  function top(current) {
    if (EMBED) return;
    const el = document.createElement('header');
    el.className = 'vz-top';
    const i = PAGES.findIndex(p => p[0] === current);
    el.innerHTML = `<a class="vz-home" href="index.html">Who Numbered the Crusades?</a>
      <nav aria-label="Demos"><a class="vz-story" href="history.html" ${current === 'history.html' ? 'aria-current="page"' : ''}>The story</a>${PAGES.map((p, j) => `<a href="${p[0]}" title="${esc(p[1])}" ${j === i ? 'aria-current="page"' : ''}>${j + 1}</a>`).join('')}</nav>`;
    document.body.prepend(el);
  }

  const tipEl = document.createElement('div');
  tipEl.className = 'tip';
  tipEl.setAttribute('role', 'tooltip');
  document.addEventListener('DOMContentLoaded', () => document.body.appendChild(tipEl));
  const tip = {
    show(ev, html) {
      tipEl.innerHTML = html; tipEl.style.opacity = 1;
      const r = tipEl.getBoundingClientRect();
      let x = ev.clientX + 14, y = ev.clientY + 14;
      if (x + r.width > innerWidth - 8) x = ev.clientX - r.width - 14;
      if (y + r.height > innerHeight - 8) y = ev.clientY - r.height - 14;
      tipEl.style.left = Math.max(4, x) + 'px'; tipEl.style.top = Math.max(4, y) + 'px';
    },
    hide() { tipEl.style.opacity = 0; },
  };
  const workTip = w => `<b>${esc(w.label)}</b><br><span class="m">${esc(w.yl || w.year)} · ${esc(w.trad_raw || w.trad)} · ${esc(w.genre || 'genre not coded')}</span><br>${esc(slotText(w))}<br><span class="m">${esc(G[w.group].label)} · ${esc(w.ver)}</span>`;

  function chip(gid) { return `<span class="chip"><i style="background:${gcol(gid)}"></i>${esc(G[gid].label)}</span>`; }

  function strip(w) {
    const m = ordOf(w);
    return `<div class="strip">${EXP.map(k => `<div class="h">${k}</div>`).join('')}${EXP.map(k => {
      const v = m[k]; const modern = { C: 4, D: 5, F: 6, L1: 7, L2: 8 }[k];
      return `<div class="${v ? 'n' + (v.length === 1 && v[0] === modern ? ' m' : '') : ''}">${v ? v.join('/') : '·'}</div>`;
    }).join('')}</div>`;
  }

  function card(el, w) {
    if (!w) { el.innerHTML = '<p class="empty">Click a mark to see the work, its claims and its evidence.</p>'; return; }
    const ev = EVIDENCE[w.id] || [];
    const claims = w.claims.filter(c => c[3] !== 'total' || true);
    el.innerHTML = `<h3>${esc(w.label)}</h3>
      <div class="m">${esc(w.yl || w.year)} · ${esc(w.place || 'imprint not recorded')}</div>
      <div class="m">${esc(w.trad_raw)} · ${esc(w.lang)} · ${esc(w.genre || 'genre not coded')}</div>
      <p style="margin:8px 0 0">${chip(w.group)} <span class="m">${esc(w.family || 'no family code')}</span></p>
      ${strip(w)}
      <div class="m" style="font-size:12px">Ordinals in the main count; blue = the modern number. ${w.total ? `States a total of ${w.total}.` : ''} ${w.last ? `Calls the ${w.last}th the last.` : ''}</div>
      ${w.quote ? `<blockquote>${esc(w.quote)}</blockquote>` : ''}
      ${ev.map(([src, cap]) => `<figure style="margin:8px 0"><img src="${src}" alt="${esc(cap)}" style="width:100%;border-radius:6px;border:1px solid var(--line)"><figcaption class="m" style="font-size:12px">${esc(cap)}</figcaption></figure>`).join('')}
      <table><thead><tr><th>Claim</th><th>Says</th><th>Evidence</th></tr></thead><tbody>
      ${claims.map(c => `<tr><td>${esc(c[0])}<br><span class="m">${esc(c[1])}</span></td><td>${esc(describeClaim(c))}${c[6] ? `<br><i>${esc(c[6])}</i>` : ''}</td><td>${esc(c[8])}${c[7] ? `<br><span class="m">${esc(c[7])}</span>` : ''}</td></tr>`).join('')}
      </tbody></table>
      <p class="m" style="font-size:12px">Verification: ${esc(w.ver)}. ${w.url ? `<a href="${esc(w.url)}" target="_blank" rel="noopener">Read it where we read it</a>` : ''}</p>`;
  }
  function describeClaim(c) {
    const [, , rid, type, o, label] = c;
    const r = D.referents[rid];
    const what = r ? r.label : (rid || 'unidentified');
    if (type === 'ordinal') return `${what} = ${o}${label === 'last' ? ' (last)' : ''}`;
    if (type === 'total') return `total of ${o}`;
    return `${what}: ${type}`;
  }

  const beatTitle = Object.fromEntries(D.beats.map(b => [b.id, b.title]));
  function short(w) {
    if (beatTitle[w.id]) return beatTitle[w.id];
    let a = (w.author || '').split(/;| and | und | et /)[0].split('(')[0].replace(/[\[\]?]/g, '').trim();
    if (!a || /^(anon|not |unknown|ed\.|various)/i.test(a) || a[0] === a[0].toLowerCase()) a = '';
    const name = a ? a.split(/[ ,]+/).filter(t => t && !/^(ed|trans|tr|eds)\.?$/i.test(t)).pop() : w.label.split(/[,(:]/)[0].trim().split(' ').slice(0, 4).join(' ');
    return `${name} ${w.year}`;
  }
  function resize(el, draw) { const ro = new ResizeObserver(() => draw()); ro.observe(el); return ro; }

  window.VZ = { short, D, W, byId, PAGES, GROUPS, G, gcol, EXP, EXPL, EXPS, xcol, slotKey, ordOf, slotText, esc, top, tip, workTip, chip, strip, card, resize, EVIDENCE };
})();
