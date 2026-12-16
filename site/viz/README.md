# Visualization demos (15 December 2026)

Ten working demos of the views the finished site could offer, plus an overview page (`index.html`) with a rationale for each. They run on the project's real data. Open `index.html` in a browser, from disk or from GitHub Pages; there is no build step.

**Start here: `history.html`** (added 16 December 2026). A scrolling history of crusade numbering from Mamerot (1474) to Wikipedia: a short story of 14 texts and a long one of 32, grouped in six eras. Each text has its own words (verbatim from the record), a translation, a short account and links into the views below. A sticky row of boxes shows how the current text numbers each expedition (blue = today's usual number), over a timeline of the whole record. The texts, eras, quotations and blurbs are hand-written in `data/history.js`, keyed by `work_id`; slots and links come from `viz-data.js`. Edit the blurbs there when findings change.

| # | Page | Question it answers | Form |
|---|---|---|---|
| 1 | `timeline.html` | What is in the record, and how did counts change over five centuries? | Beeswarm by tradition, coloured by counting scheme, story beats marked |
| 2 | `assembly.html` | When did each piece of the modern eight appear, and when were they first combined? | Dot rows per component, earliest attestation ringed |
| 3 | `decoder.html` | What does "the Fifth" mean in a book of a given time and place? | Question form with answer and evidence; ordinal-by-period grid |
| 4 | `builder.html` | Which works counted the way I would? | Interactive count builder over parallel lines of every count |
| 5 | `genome.html` | How many distinct counts exist; is the total steadier than its contents? | Barcode matrix of distinct complete schemes |
| 6 | `nations.html` | Which count won in each country, and when? | Small multiples of stacked columns |
| 7 | `ladders.html` | How did one long-running title change its count, edition by edition? | Series rows, one marker per edition |
| 8 | `network.html` | Do numbers travel by citation or by copying? | Arc diagram: copying above, citation below, agreement as line style |
| 9 | `map.html` | Where were the counts printed, and how did the modern eight spread? | Animated map, pies per city, 40-year window |
| 10 | `explorer.html` | Show me the evidence for any work | Searchable, sortable ledger with evidence card; rows linkable as `#work_id` |

## Files

- `data/viz-data.js`: all the data the pages use, written by `scripts/build_viz_data.py` from `data/`. Do not edit by hand.
- `data/history.js`: the curated texts for `history.html` (hand-written; not generated).
- `data/geo.js`: land outlines (Natural Earth 1:50m via world-atlas 2.0.2, public domain), clipped to Europe and North America.
- `lib/d3.min.js` (D3 7.9.0, ISC licence), `lib/common.js` (shared helpers: colours, tooltip, evidence card, navigation), `lib/common.css`.
- `evidence/`: a few page images (Choiseul-Daillecourt 1809, Desmichels 1823, Anquetil 1805, BnF fr. 5594), reduced from `/mnt/project-files/evidence/`. Sources: Google Books and Gallica (BnF) scans of public-domain editions.
- `thumbs/`: screenshots for the overview cards.
- Add `?embed=1` to any page to drop its header and text, for embedding in an essay page.

## Rebuilding the data

```
python3 scripts/build_viz_data.py            # reads ./data, writes site/viz/data/viz-data.js
```

The committed `viz-data.js` was built from main after PRs 19–22 were merged (15 Dec 2026): 813 works, 2,397 claims. Rerun the script whenever data/ changes and commit the result.

## Display rules (all in `scripts/build_viz_data.py`)

- Counting schemes are folded into nine display families, each with one colour across every page: modern eight, Moréri eight (with variants), Frederick-fifth seven (with variants), Gibbon's seven, nines (all four nine codes), near-modern, sixes, other, and no full count (`none`, `stated_only`, blank).
- A row coded `other` or blank whose main count after the Third is exactly C 4, L1 5, L2 6 is shown with the sixes (Hénault's six). The codebook value is unchanged.
- Slots come from main-count ordinal claims, with author-defined bundles expanded through `referent_links.csv`, as in `derive_from_claims.py`.
- Series (for the edition ladders), story beats and the city gazetteer for the map are lists at the top of the script.

Colours: the scheme palette is the validated eight-slot categorical palette (blue, orange, aqua, yellow, magenta, green, violet, grey), checked for colour-vision deficiency on light and dark backgrounds; expeditions use a separate chronological ramp from deep indigo (Henry VI, 1197) to crimson (Edward, 1271).
