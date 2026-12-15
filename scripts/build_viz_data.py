#!/usr/bin/env python3
"""Build the data file for the visualization demos in site/viz/.

Reads the core tables in data/ (works, claims, referents, referent_links,
citations, stemma, reasons) and writes site/viz/data/viz-data.js, which sets
window.VIZ_DATA. A .js file rather than .json so the pages open from disk
(file://) as well as from GitHub Pages.

    python3 scripts/build_viz_data.py                 # reads ./data
    python3 scripts/build_viz_data.py --data /path/to/data

Nothing in data/ is changed. Everything the pages show is derived here, so
the display rules are in one place:

- `group`: a display family folded from works.scheme_family (eight colours
  at most). Rows coded `other` or blank whose main count is exactly the
  Hénault six (C 4, L1 5, L2 6, nothing else after the Third) join `six`.
- `slots`: the main-count ordinal claims per work, author_defined bundles
  expanded through referent_links (comprises), as {ordinal: [codes]}.
  Event and unit referents keep their R-code.
- `series`: long-running titles, matched by the rules in SERIES.
- `city`, `lat`, `lon`: first place in place_publisher, from GAZETTEER.
- `beats`: the story beats the pages annotate, by work_id.
"""
import argparse, csv, json, os, re, sys
from collections import defaultdict

STD = ['E1', 'E2', 'E3', 'H6', 'C', 'CH', 'NAV', 'D', 'F', 'B', 'L1', 'L2', 'E']

GROUP = {
    'modern_eight': 'modern', 'moreri_eight': 'moreri', 'moreri_eight_variant': 'moreri',
    'frederick_fifth_seven': 'ff7', 'frederick_fifth_seven_variant': 'ff7',
    'gibbon_seven': 'gibbon', 'nine_H6': 'nine', 'nine_F7': 'nine', 'nine_B7': 'nine',
    'nine_E9': 'nine', 'near_modern': 'near', 'german_six': 'six',
    'barons_sixth': 'other', 'barons_sixth_variant': 'other', 'larousse_eight': 'other',
    'other': 'other', 'stated_only': 'none', 'none': 'none', '': 'none',
}

TRADITION = {  # display tradition (lane); raw value kept as `trad_raw`
    'France': 'France', 'Germany': 'Germany', 'Austria': 'Austria', 'Italy': 'Italy',
    'Britain': 'Britain', 'Ireland': 'Britain', 'US': 'US', 'Canada': 'US', 'Britain/US': 'Britain',
    'Germany (in English)': 'Germany', 'Switzerland': 'Germany',
    'Southern Netherlands': 'Low Countries', 'Netherlands': 'Low Countries',
    'Belgium/Netherlands (French-derived)': 'Low Countries',
    'Spain': 'Other', 'Greece': 'Other', 'Israel': 'Other', 'prehistory': 'Before 1700',
    'Wikipedia': 'Wikipedia', '': 'Other',
}

SERIES = [  # (id, label, regex on work_id + label); first match wins
    ('moreri', 'Moréri, Grand dictionnaire', r'moreri'),
    ('eb', 'Encyclopaedia Britannica', r'britannica|-eb\d'),
    ('brockhaus', 'Brockhaus', r'brockhaus'),
    ('meyers', "Meyers Lexikon", r'meyers?-(?!reise)|meyers (lexikon|konv|gro)|meyer, neues'),
    ('haydn', "Haydn's Dictionary of Dates", r'haydn'),
    ('chambers', "Chambers's Encyclopaedia", r'chambers-enc|chambers-lippincott'),
    ('koch', 'Koch, Tableau des révolutions', r'koch'),
    ('michaud', 'Michaud and offshoots', r'michaud'),
    ('desmichels', 'Desmichels, school manuals', r'desmichels'),
    ('bouillet', 'Bouillet, Dictionnaire universel', r'bouillet'),
    ('cantu', 'Cantù, Storia universale', r'cantu'),
    ('anquetil', 'Anquetil, Histoire de France', r'anquetil'),
    ('larousse', 'Larousse', r'larousse'),
    ('gibbon', 'Gibbon and translations', r'gibbon'),
    ('columbia', 'Columbia Encyclopedia', r'columbia-(encyc|viking)|new-columbia'),
    ('gindely', 'Gindely, Austrian school books', r'gindely'),
    ('ploetz', 'Ploetz, Auszug / Epitome', r'ploetz'),
    ('herder', 'Herder, Konversations-Lexikon', r'herder-(conv|3)|neue-herder'),
]

BEATS = [  # (work_id, short title, one line). Ordered by year.
    ('se-1685-jurieu-prejuges', 'Jurieu 1685', 'A Protestant polemicist states a total of eight crusades, with no slots.'),
    ('sa-1689-moreri', 'Moréri 1689', 'The dictionary eight: Henry VI fourth, a long sixth, Tunis eighth.'),
    ('se-1744-henault-abrege-1st', 'Hénault 1744', 'The French royal six: three crusades, then 1204, then Louis IX twice.'),
    ('sc-1790-koch-tableau-t2-tablettes', 'Koch 1790', 'Strasbourg tables number C 4, D 5, F 6, L1 7: the modern middle, seven in all.'),
    ('sc-1809-choiseul-daillecourt-influence', 'Choiseul-Daillecourt 1809', 'A prize essay note prints the full modern eight, first known in print.'),
    ('sb-1823-desmichels-tableau-chronologique', 'Desmichels 1823', 'The first school text with the modern eight, for the Paris collèges.'),
    ('1842-marie-nicolas-bouillet', 'Bouillet 1842', "Hachette's dictionary carries the eight into reference books."),
    ('sb-de-1834-fiedler-tafeln', 'Fiedler 1834', 'The German Frederick-fifth seven: Damietta unnumbered, Frederick fifth.'),
    ('1851-cesare-cantu', 'Cantù 1851', 'Italy switches: Cantù moves from his own count to the modern eight.'),
    ('sj-1867-gindely-mittelalter', 'Gindely 1867', "Austria's school books settle on the Frederick-fifth seven."),
    ('sj-1950-columbia-encyclopedia-2', 'Columbia 1950', 'Tunis eighth, Edward ninth: the American nine that Wikipedia inherits.'),
    ('sj-1990-brockhaus-enzyklopaedie-19-12', 'Brockhaus 1990', 'German reference still counts seven, Frederick fifth.'),
    ('2026-english-wikipedia', 'Wikipedia 2026', 'English Wikipedia: the modern eight, after a Ninth from 2003 to 2019.'),
]

GAZETTEER = {
    'Paris': (48.86, 2.35), 'London': (51.51, -0.13), 'New York': (40.71, -74.0), 'Leipzig': (51.34, 12.37),
    'Vienna': (48.21, 16.37), 'Wien': (48.21, 16.37), 'Edinburgh': (55.95, -3.19), 'Torino': (45.07, 7.69), 'Turin': (45.07, 7.69),
    'Boston': (42.36, -71.06), 'Venice': (45.44, 12.33), 'Venezia': (45.44, 12.33), 'Philadelphia': (39.95, -75.17),
    'Cambridge': (52.2, 0.12), 'Amsterdam': (52.37, 4.9), 'Toronto': (43.65, -79.38), 'Basel': (47.56, 7.59),
    'Berlin': (52.52, 13.4), 'Antwerp': (51.22, 4.4), 'Milano': (45.46, 9.19), 'Milan': (45.46, 9.19),
    'Firenze': (43.77, 11.26), 'Florence': (43.77, 11.26), 'Brussels': (50.85, 4.35), 'Bruxelles': (50.85, 4.35),
    'Dublin': (53.35, -6.26), 'Oxford': (51.75, -1.26), 'Chicago': (41.88, -87.63), 'Lyon': (45.76, 4.84),
    'Rome': (41.9, 12.5), 'Roma': (41.9, 12.5), 'Freiburg im Breisgau': (47.99, 7.85), 'Freiburg': (47.99, 7.85),
    'Innsbruck': (47.27, 11.39), 'Napoli': (40.85, 14.27), 'Naples': (40.85, 14.27), 'Cologne': (50.94, 6.96), 'Köln': (50.94, 6.96),
    'Bologna': (44.49, 11.34), 'Frankfurt': (50.11, 8.68), 'Braunschweig': (52.27, 10.52), 'Mannheim': (49.49, 8.47),
    'Prague': (50.08, 14.44), 'Prag': (50.08, 14.44), 'Graz': (47.07, 15.44), 'La Haye': (52.08, 4.3), 'The Hague': (52.08, 4.3),
    'Baltimore': (39.29, -76.61), 'Tours': (47.39, 0.69), 'Halle': (51.48, 11.97), 'Leiden': (52.16, 4.49),
    'Hanau': (50.13, 8.92), 'Strasbourg': (48.57, 7.75), 'Strasburg': (48.57, 7.75), 'Nuremberg': (49.45, 11.08), 'Nürnberg': (49.45, 11.08),
    'Wittenberg': (51.87, 12.65), 'Detroit': (42.33, -83.05), 'Wiesbaden': (50.08, 8.24), 'Salzburg': (47.81, 13.06),
    'Linz': (48.31, 14.29), 'Rotterdam': (51.92, 4.48), 'Lausanne': (46.52, 6.63), 'Wesel': (51.66, 6.62),
    'Regensburg': (49.01, 12.1), 'Hartford': (41.76, -72.67), 'München': (48.14, 11.58), 'Munich': (48.14, 11.58),
    'Dillingen': (48.58, 10.49), 'Auburn': (42.93, -76.57), 'Calcutta': (22.57, 88.36), 'Quebec': (46.81, -71.21),
    'Halifax': (44.65, -63.57), 'Berkeley': (37.87, -122.27), 'Princeton': (40.36, -74.66), 'Garden City': (40.73, -73.63),
    'Heilbronn': (49.14, 9.22), 'Augsburg': (48.37, 10.9), 'Helmstedt': (52.23, 11.01), 'Rouen': (49.44, 1.1),
    'Valladolid': (41.65, -4.72), 'Ingolstadt': (48.77, 11.43), 'Geneva': (46.2, 6.14), 'Genève': (46.2, 6.14),
    'Madrid': (40.42, -3.7), 'Douai': (50.37, 3.08), 'Haguenau': (48.82, 7.79), 'Tournai': (50.61, 3.39),
    'Louvain': (50.88, 4.7), 'Leuven': (50.88, 4.7), 'Quaracchi': (43.81, 11.2), 'Trévoux': (45.94, 4.77),
    'Quedlinburg': (51.79, 11.15), 'Bonn': (50.74, 7.1), 'Hildburghausen': (50.43, 10.73), 'Bielefeld': (52.03, 8.53),
    'Genova': (44.41, 8.93), 'Tübingen': (48.52, 9.06), 'Hannover': (52.37, 9.73), 'Città del Vaticano': (41.9, 12.45),
    'Barcelona': (41.39, 2.17), 'St. Louis': (38.63, -90.2), 'Westport': (41.14, -73.36), 'Lanham': (38.97, -76.86),
    'Washington': (38.91, -77.04), 'Lexington': (42.45, -71.23), 'Bourges': (47.08, 2.4), 'Sternberg': (49.73, 17.3), 'Stuttgart': (48.78, 9.18), 'Darmstadt': (49.87, 8.65), 'Meline': (50.85, 4.35),
    'Athens': (37.98, 23.73), 'Lisbon': (38.72, -9.14), 'Utrecht': (52.09, 5.12), 'Göttingen': (51.54, 9.93),
    'Dresden': (51.05, 13.74), 'Hamburg': (53.55, 9.99), 'Zürich': (47.37, 8.54), 'Zurich': (47.37, 8.54),
    'Mainz': (50.0, 8.27), 'Würzburg': (49.79, 9.95), 'Münster': (51.96, 7.63), 'Padova': (45.41, 11.88), 'Padua': (45.41, 11.88),
    'Palermo': (38.12, 13.36), 'Parma': (44.8, 10.33), 'Lucca': (43.84, 10.5), 'Modena': (44.65, 10.93),
    'Glasgow': (55.86, -4.25), 'Manchester': (53.48, -2.24), 'New Haven': (41.31, -72.92), 'Cincinnati': (39.1, -84.51),
    'Montreal': (45.5, -73.57), 'Montréal': (45.5, -73.57), 'Liège': (50.63, 5.57), 'Avignon': (43.95, 4.81),
    'Toulouse': (43.6, 1.44), 'Limoges': (45.83, 1.26), 'Lille': (50.63, 3.06), 'Besançon': (47.24, 6.02),
    'Brünn': (49.2, 16.61), 'Brno': (49.2, 16.61), 'Pest': (47.5, 19.04), 'Budapest': (47.5, 19.04), 'Klagenfurt': (46.62, 14.31),
    'Troppau': (49.94, 17.9), 'Laibach': (46.05, 14.51), 'Teschen': (49.75, 18.63), 'St. Pölten': (48.2, 15.62),
    'Bamberg': (49.89, 10.89), 'Kempten': (47.73, 10.31), 'Einsiedeln': (47.13, 8.75), 'Paderborn': (51.72, 8.75),
    'Breslau': (51.11, 17.03), 'Königsberg': (54.71, 20.51), 'Gotha': (50.95, 10.7), 'Weimar': (50.98, 11.33),
    'Jena': (50.93, 11.59), 'Erlangen': (49.6, 11.0), 'Heidelberg': (49.4, 8.69), 'Karlsruhe': (49.01, 8.4),
}


def read(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def city_of(place):
    p = (place or '').strip().strip('[]')
    if not p:
        return None
    first = re.split(r'\s*(?::|;|,|\(|/| and | und | et | e )\s*', p)[0].strip().strip('[]')
    for name in (first, p.split(':')[0].strip()):
        if name in GAZETTEER:
            return name
    for name in GAZETTEER:
        if p.startswith(name):
            return name
    return None


def to_int(s):
    try:
        return int(str(s).strip())
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=os.path.join(os.path.dirname(__file__), '..', 'data'))
    ap.add_argument('--out', default=os.path.join(os.path.dirname(__file__), '..', 'site', 'viz', 'data', 'viz-data.js'))
    ap.add_argument('--built-from', default='', help='free text recorded in meta.built_from')
    a = ap.parse_args()
    D = a.data

    works = read(os.path.join(D, 'works.csv'))
    claims = read(os.path.join(D, 'claims.csv'))
    refs = {r['referent_id']: r for r in read(os.path.join(D, 'referents.csv'))}
    links = read(os.path.join(D, 'referent_links.csv'))
    cites = read(os.path.join(D, 'citations.csv'))
    stemma = read(os.path.join(D, 'stemma.csv'))
    reasons = read(os.path.join(D, 'reasons', 'reasons.csv'))
    agents = {r['agent_id']: r['name'] for r in read(os.path.join(D, 'agents.csv'))}
    agent_works = defaultdict(list)
    for r in read(os.path.join(D, 'work_agents.csv')):
        agent_works[r['agent_id']].append(r['work_id'])

    comprises = defaultdict(list)
    for l in links:
        if l['relation'] == 'comprises':
            comprises[l['referent_id']].append(l['other_id'])

    def expand(rid):
        if rid in STD:
            return [rid]
        if rid in comprises:
            return sorted(comprises[rid], key=STD.index) if all(x in STD for x in comprises[rid]) else comprises[rid]
        return [rid] if rid else ['?']

    by_work = defaultdict(list)
    for c in claims:
        by_work[c['work_id']].append(c)

    out_works = []
    for w in works:
        wid = w['work_id']
        y = to_int(w['year_sort'])
        if y is None:
            continue
        slots = defaultdict(list)       # main count: ordinal -> codes
        alt = defaultdict(list)         # alt / reported counts
        unnumbered, absent = [], []
        total, last = None, None
        cl = []
        for c in by_work.get(wid, []):
            o = to_int(c['ordinal'])
            rid = c['referent_id']
            if c['count'] == 'main' and c['claim_type'] == 'ordinal' and o is not None:
                for code in expand(rid):
                    if code not in slots[o]:
                        slots[o].append(code)
                if c['label'] == 'last':
                    last = o
            elif c['count'] in ('alt', 'alt2', 'reported') and c['claim_type'] == 'ordinal' and o is not None:
                for code in expand(rid):
                    alt[o].append(code)
            if c['claim_type'] == 'total' and c['count'] == 'main' and o is not None:
                total = o
            if c['claim_type'] == 'unnumbered' and c['count'] == 'main':
                unnumbered.append(rid)
            if c['claim_type'] == 'absent':
                absent.append(rid)
            cl.append([c['claim_id'], c['count'], rid, c['claim_type'], o, c['label'],
                       (c['phrase'] or '')[:160], (c['locator'] or '')[:60], c['verification_level'],
                       c['evidence_scope']])
        fam = w['scheme_family']
        grp = GROUP.get(fam, 'other')
        post = {o: v for o, v in slots.items() if o >= 4}
        if fam in ('other', '') and {k: sorted(v) for k, v in post.items()} == {4: ['C'], 5: ['L1'], 6: ['L2']}:
            grp = 'six'
        text = wid + ' ' + w['label']
        series = next((sid for sid, _, rx in SERIES if re.search(rx, text, re.I)), None)
        city = city_of(w['place_publisher'])
        out_works.append({
            'id': wid, 'label': w['label'], 'author': w['author'], 'year': y, 'yl': w['year_label'],
            'trad': TRADITION.get(w['tradition'], 'Other'), 'trad_raw': w['tradition'],
            'lang': w['language'], 'genre': w['genre'], 'family': fam, 'group': grp,
            'enum': w['enumerates'], 'sig': w['signature_match'], 'ver': w['verification_level'],
            'slots': {str(k): v for k, v in sorted(slots.items())},
            'alt': {str(k): v for k, v in sorted(alt.items())},
            'unnum': unnumbered, 'absent': absent, 'total': total, 'last': last,
            'high': to_int(w['highest_ordinal']), 'quote': (w['quote'] or '')[:300],
            'place': w['place_publisher'], 'city': city,
            'lat': GAZETTEER[city][0] if city else None, 'lon': GAZETTEER[city][1] if city else None,
            'url': w['url'], 'pages': w['pages'], 'series': series, 'frame': w['census_frame'],
            'claims': cl,
        })

    ids = {w['id'] for w in out_works}
    edges = []
    for c in cites:
        if c['citing_work_id'] in ids:
            edges.append({'s': c['citing_work_id'], 't': c['cited_work_id'] or None, 'ta': c['cited_agent_id'] or None,
                          'rel': c['relation'], 'conf': c['confidence'], 'kind': 'citation', 'note': c['relation_note'][:120]})
    for s in stemma:
        if s['child_work_id'] in ids and (s['parent_work_id'] or s['parent_agent_id']):
            edges.append({'s': s['child_work_id'], 't': s['parent_work_id'] or None, 'ta': s['parent_agent_id'] or None,
                          'rel': 'stemma', 'conf': s['basis'], 'kind': 'stemma', 'note': (s['evidence'] or '')[:120]})

    used_agents = {e['ta'] for e in edges if e['ta']}
    out = {
        'agents': {k: {'name': agents.get(k, k), 'works': [x for x in agent_works.get(k, []) if x in ids]}
                   for k in sorted(used_agents)},
        'meta': {'built_from': a.built_from, 'works': len(out_works), 'claims': len(claims),
                 'note': 'Generated by scripts/build_viz_data.py; do not edit.'},
        'referents': {k: {'label': v['label'], 'kind': v['kind'], 'start': to_int(v['start']), 'end': to_int(v['end'])}
                      for k, v in refs.items()},
        'series': [{'id': s, 'label': l} for s, l, _ in SERIES],
        'beats': [{'id': i, 'title': t, 'text': x} for i, t, x in BEATS if i in ids],
        'reasons': [{'year': to_int(r['year']), 'work': r['work'], 'lang': r['language'], 'kind': r['kind'],
                     'phrase': r['phrase'][:200], 'id': r['entry_id']} for r in reasons],
        'edges': edges,
        'works': sorted(out_works, key=lambda w: (w['year'], w['id'])),
    }
    missing = [i for i, _, _ in BEATS if i not in ids]
    if missing:
        print('beats not in data (skipped):', ', '.join(missing), file=sys.stderr)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('// Generated by scripts/build_viz_data.py. Do not edit.\nwindow.VIZ_DATA=')
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
        f.write(';\n')
    print(f'{len(out_works)} works, {len(claims)} claims, {len(edges)} edges -> {a.out} ({os.path.getsize(a.out)//1024} KB)')


if __name__ == '__main__':
    main()
