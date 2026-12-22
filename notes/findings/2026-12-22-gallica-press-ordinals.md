# Gallica press and periodicals: earliest crusade ordinals (22 December 2026)

Expansive tier, item 7 (the Gallica periodicals: Moniteur, Débats, Minerve, Revue encyclopédique and the rest).
Script: scripts/add_gallica_press_ordinals_2026_12_22.py (claims c09851–c09899 reserved; c09851–c09859 used).

## Method

Rather than page through single titles, the Gallica site search (homepage form, in Claude in Chrome) was run for
each ordinal phrase, filtered to **Presse et revues** and sorted by **publication date ascending**. That covers every
OCR'd periodical on Gallica at once, the Moniteur, the Journal des débats, the Minerve, the Mercure, the Conservateur
and the Revue encyclopédique included. Every early hit was read on the page image (IIIF; no bot check), and dated
from the Gallica OAI record. Direct search URLs are blocked by Cloudflare; only the site's own form and facets work.

| phrase | press hits | earliest hits, in date order |
|---|---|---|
| "cinquième croisade" | 281 | Académie des inscriptions t. XXI, 1754 (C 5); Dijon society 1805 (L1 5, inferred); then an 1847 volume |
| "sixième croisade" | 262 | Annuaire du Bureau des longitudes an XII 1804, an XIII 1805, 1806 ('1269. Sixième croisade.'); Landon, Salon de 1817 (Tunis 1270) |
| "septième croisade" | 471 | Le Mois littéraire, Nov 1823 (Michaud summary) |
| "huitième croisade" | 292 | La France chrétienne, 28 Nov 1822 (Michaud review); Le Mois littéraire, Nov 1823 |

## Result

1. **No periodical on Gallica prints "septième" or "huitième croisade" before 28 November 1822.** The first two
   are reviews of Michaud's *Histoire des croisades* t. 4–7, using Michaud's slots (D+F+B 6, L1 7, L2 8).
   So the press got the eight from Michaud in 1822–23, not from Choiseul (1809) and not from the 1820 programme.
2. **Before that, the press and the learned bodies use Hénault's six** (Tunis sixth: the government almanac
   1804–06, Landon 1817; Louis IX's first crusade fifth: Dijon 1805), and the Académie des inscriptions in 1754 uses
   the Moréri slot (C 5).
3. Nothing in the press uses Koch's or Choiseul's slots (C 4, D 5, F 6) before 1823.

So the restoration press (PR 40's reviews, and now Gallica's full press OCR) shows two vocabularies, Hénault's six
and, from late 1822, Michaud's eight. The modern eight of Choiseul's note and Desmichels's Tableau does not show in
periodicals in this window.

## Caveats

- OCR misses are possible ("huitiéme", broken words); "quatrième croisade" was not run (C 4 is shared by Hénault,
  Koch and the modern count, so it does not discriminate).
- The Dijon referent is inferred (see the row note); the Barons' crusade (1239) is the alternative.
- Only the earliest hits per phrase were read; later 1820s press is Strand G territory.
