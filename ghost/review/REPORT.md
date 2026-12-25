# Independent Review Report · GHOST-01 (Epistemics Lab)

- **Target:** `.`, frozen commit `963b504da527e575d9f75824d0f5a5f19b32bbae`, folder `ghost/` (`README.md`, `counts.json`, `centers.csv`, `gap.svg`, `original.svg`, `collect.py`, `replay.py`)
- **Request:** `bombadil-labs/epistemics-lab` issue #1 (`GHOST-01 · Independently check title visibility and the hand trace`)
- **Review date:** 2026-12-25
- **Verdict:** **Narrowed** (all reported arithmetic and polygon-membership numbers on the frozen files are **upheld** with zero numerical disagreements; the substantive scope of the title-visibility proxy and the hand-trace geometry census must be **narrowed** as specified below).

---

## 1. Prior Exposure

None. Before this review I had zero prior exposure to GHOST-01, `bombadil-labs/epistemics-lab`, its code, data, SVGs, issue #1, or prior discussions of this study.

---

## 2. What Was Checked and How

All repository files were read exclusively via `git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:<path>` without modifying the repository or executing `ghost/replay.py`.

1. **Five-year rates reconstruction ([verify_ghost01.py](verify_ghost01.py)):**
   - Parsed `ghost/counts.json` directly, verified all 75 annual keys (`1950`–`2024`) were present in both `titles` and `all`, and recomputed all 15 complete five-year bins using exact `Decimal` division (checking both `ROUND_HALF_UP` and Python round-to-even `round()`).
   - Computed single-year extrema and all 5 alternative five-year bin phase alignments (starting at 1950, 1951, 1952, 1953, 1954) to quantify sensitivity to post-hoc peak/trough and bin-boundary selection.
2. **OpenAlex API semantics and denominator audit (`analyze_openalex.py`, `openalex_probes.json`):**
   - Retrieved official OpenAlex documentation (`https://docs.openalex.org/how-to-use-the-api/get-lists-of-entities/search-entities`, last updated Dec 21, 2026, and `filter-works`).
   - Ran a small set of anonymous read-only OpenAlex API queries to test stemming (`title.search:cybernetics` vs `title.search.exact:cybernetics`), related word forms (`title.search:cybernetic` and `title.search.exact:cybernetic`), translated/alternate titles (`language:!en` sample), language composition (`group_by=language` and `language:en` by year), and work-type composition (`group_by=type` and `type:article,language:en` by year).
3. **Independent SVG polygon geometry and ±3 px shift sensitivity ([verify_ghost01.py](verify_ghost01.py), `verify_results.json`):**
   - Wrote an independent SVG path parser (`M`/`L`/`Z` token state machine) and verified both polygons (`original.svg`: 66 vertices, area 365,995.5 px²; `gap.svg`: 80 vertices, area 350,234.5 px²) are simple (0 self-intersections).
   - Classified all 67 unique points from `centers.csv` using exact integer arithmetic: explicit point-on-segment collinearity check first, then exact integer winding number cross-checked against exact `fractions.Fraction` ray casting.
   - Tested all 49 integer shifts $(\Delta x, \Delta y) \in \{-3,-2,-1,0,1,2,3\}^2$ on both `gap.svg` and `original.svg`, separately recording outcomes under three boundary conventions: (a) boundary = inside, (b) boundary = outside, and (c) `replay.py`'s half-open `+x` ray-casting rule. Also computed Euclidean distances from each point to the shared outer boundary vs the 16 cutout-only edges of `gap.svg`.
4. **Selection-effects and claim-by-claim audit:**
   - Evaluated post-hoc peak/trough selection, hand-placed points on an unarchived raster, and the omission of exterior points outside `original.svg`.
   - Audited every statement in `ghost/README.md` (and cross-checked repo root `README.md`) against the frozen evidence.

---

## 3. Exact Commands Run

```bash
# Inspect frozen repository contents and public issue #1 (read-only)
git -C . ls-tree -r --name-only 963b504da527e575d9f75824d0f5a5f19b32bbae ghost/
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/README.md
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/counts.json
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/centers.csv
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/original.svg
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/gap.svg
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/collect.py
git -C . show 963b504da527e575d9f75824d0f5a5f19b32bbae:ghost/replay.py
curl -sS -m 15 https://api.github.com/repos/bombadil-labs/epistemics-lab/issues/1

# Fetch OpenAlex search/filter documentation
curl -sSL -m 15 https://docs.openalex.org/how-to-use-the-api/get-lists-of-entities/search-entities
curl -sSL -m 15 https://docs.openalex.org/api-entities/works/filter-works

# Run independent verification and OpenAlex probe analysis
python3 verify_ghost01.py
python3 analyze_openalex.py
```

---

## 4. Tables: Reviewer Numbers vs. Study Numbers

### 4.1 All 15 Five-Year Rates from Frozen `counts.json` (plus Live English-Only Comparison)

| Years | Frozen Matches | Frozen Indexed Works | Reviewer Rate (/M) | README Rate (/M) | Exact Rate (/M) | Live EN-Only Rate (/M) | Live EN Share of All |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1950–54 | 81 | 1,639,053 | 49.42 | *(not in table)* | 49.418780 | 57.78 | 60.2% |
| 1955–59 | 83 | 1,966,319 | 42.21 | *(not in table)* | 42.210852 | 50.47 | 60.5% |
| 1960–64 | 162 | 2,647,741 | 61.18 | *(not in table)* | 61.184232 | 71.73 | 64.2% |
| **1965–69** | **259** | **3,612,314** | **71.70** | **71.70** | **71.699193** | **84.58** | **65.8%** |
| 1970–74 | 269 | 4,699,533 | 57.24 | *(not in table)* | 57.239730 | 74.57 | 67.3% |
| 1975–79 | 299 | 5,573,629 | 53.65 | *(not in table)* | 53.645479 | 70.77 | 70.0% |
| 1980–84 | 257 | 6,801,949 | 37.78 | *(not in table)* | 37.783288 | 48.49 | 71.2% |
| 1985–89 | 190 | 8,367,931 | 22.71 | *(not in table)* | 22.705732 | 29.30 | 72.2% |
| 1990–94 | 206 | 10,655,585 | 19.33 | *(not in table)* | 19.332585 | 26.50 | 72.6% |
| **1995–99** | **239** | **13,792,531** | **17.33** | **17.33** | **17.328219** | **24.02** | **68.5%** |
| 2000–04 | 493 | 20,653,821 | 23.87 | *(not in table)* | 23.869675 | 34.16 | 62.9% |
| 2005–09 | 803 | 30,458,479 | 26.36 | *(not in table)* | 26.363759 | 40.88 | 60.3% |
| 2010–14 | 803 | 41,753,519 | 19.23 | *(not in table)* | 19.231912 | 29.29 | 61.6% |
| 2015–19 | 1,069 | 48,704,955 | 21.95 | *(not in table)* | 21.948486 | 30.70 | 67.6% |
| **2020–24** | **1,329** | **52,459,363** | **25.33** | **25.33** | **25.333895** | **31.53** | **76.6%** |
| **Total (75 yr)** | **6,542** | **253,786,722** | **25.78** | *(not stated)* | **25.777550** | **35.10** | **67.4%** |

*Rounding note:* `ROUND_HALF_UP` and Python round-to-even agree on all 15 bins. All three README table rows match identically.

### 4.2 Geometry and ±3 px Shift Sensitivity (`original.svg`, `gap.svg`, `centers.csv`)

| Quantity | Reviewer Value | Study Value (README / CSV) | Agreement |
|---|---:|---:|---|
| Total candidate points (unique) | 67 (67) | 67 | Exact |
| Strictly inside `original.svg` (unshifted) | 67 (0 on edge, 0 outside) | 67 | Exact |
| Strictly inside `gap.svg` (unshifted) | 51 (0 on edge) | 51 (`retained`) | Exact |
| Strictly outside `gap.svg` (unshifted) | 16 (0 on edge) | 16 (`excluded`) | Exact |
| `centers.csv` `revised_cutout` mismatches | 0 / 67 | 0 / 67 | Exact |
| Points changing sides on `gap.svg` for $(\Delta x, \Delta y) \in [-3,3]^2$, **boundary = inside** | 9 (`10,13,14,18,23,31,32,58,63`) | 9 | Exact |
| Points changing sides on `gap.svg` for $(\Delta x, \Delta y) \in [-3,3]^2$, **boundary = outside** | 9 (`10,13,14,18,23,31,32,58,63`) | 9 | Exact |
| Points changing sides on `gap.svg` for $(\Delta x, \Delta y) \in [-3,3]^2$, **exact ray-cast** | 9 (`10,13,14,18,23,31,32,58,63`) | 9 | Exact |
| Points changing sides on `original.svg` for $(\Delta x, \Delta y) \in [-3,3]^2$ | 9 (same 9 IDs) | *(not stated)* | — |
| Points changing sides across the **psychology cutout** edges for $[-3,3]^2$ | **0** (nearest point ID 54 is 4.34 px away; nearest excluded ID 55 is 8.12 px away) | *(not distinguished)* | — |
| Points changing sides under Euclidean disk $\Delta x^2 + \Delta y^2 \le 9$ | 7 (`10,14,18,31,32,58,63`; IDs 13 & 23 are 3.52 & 3.58 px from edge) | *(uses $L_\infty \le 3$ square)* | Consistent with "within ±3 px on each axis" |
| Max points changed by any single shift $(\Delta x, \Delta y) \in [-3,3]^2$ | 5 (both boundary conventions) | *(not stated)* | — |

---

## 5. Detailed Findings on Checklist Items 2–5

### 5.1 OpenAlex API Semantics and Denominator (Item 2)
- **What `title.search:cybernetics` matches (per OpenAlex docs and live API probes on 2026-12-25):**
  1. **Fields searched:** OpenAlex docs state that works title search covers **both `title` and `alternate_titles`** (publisher-deposited alternative-language titles). Internally, `meta.x_query.oqo` executes `title.search:cybernetics` as `display_name.search:cybernetics`.
  2. **Translated / alternate titles confirmed empirically:** Of 6,561 live matches (1950–2024), 538 (8.2%) are tagged non-English (`language:!en`: Russian 109, Chinese 96, German 71, Japanese 57, French 48, Spanish 31, Polish 20, etc.). Sampling `language:!en` immediately surfaced `2017 [ru] 'Big data и экономическая кибернетика'`, whose primary title contains no English word `"cybernetics"` and matched via `alternate_titles`, alongside French/Italian/Spanish/Polish/Russian records carrying English titles (including reviews of Wiener's *Cybernetics*). Crucially, this non-English hit share is strongly non-stationary: ~22% of matches in 1965–69 (259 total vs 201 live EN) versus ~5% in 2020–24 (1,329 total vs 1,267 live EN).
  3. **Stemming and word forms:** OpenAlex default search is case-insensitive, accent-insensitive, whole-word, possessive-stripping, and stemmed; unstemmed exact search uses `title.search.exact:` (`title.search.no_stem:` returns HTTP 400 under the current API). Empirically, `title.search:cybernetics` (6,561) and `title.search.exact:cybernetics` (6,560) differ by **only 1 work** across 75 years. Meanwhile, `title.search:cybernetic` matches **3,430** works (`title.search.exact:cybernetic`: 3,336). Thus stemming does **not** conflate the noun `"cybernetics"` with the adjective `"cybernetic"`, and the query omits ~3.4k `"cybernetic"` titles as well as non-English cognates (`Kybernetik`, `cybernétique`, `кибернетика`, `cibernética`, etc.) lacking an English alternate title.
- **Denominator suitability:**
  - The denominator is all 253.79M frozen OpenAlex works (254.73M live) with no language or work-type filter.
  - **Language mismatch:** 91.8% of live `title.search:cybernetics` matches are English (`language:en`), whereas only 67.4% of the denominator is English, and English share fluctuates between 60.2% (1950–54), 72.6% (1990–94), 60.3% (2005–09), and 76.6% (2020–24). Restricting both numerator and denominator to `language:en` shifts the 2005–09 rate from 26.36 to 40.88/M (+55%) and the 2020–24 rate from 25.33 to 31.53/M (+24.5%), though the qualitative drop from 1965–69 (84.58/M) to 1995–99 (24.02/M, 3.52×) and 2020–24 (31.53/M, 2.68×) persists.
  - **Work-type heterogeneity:** Only 60.7% of the 1950–2024 live denominator is `article` (154.7M); the rest spans `book-chapter` (22.5M), `conference-paper` (16.9M), `dissertation` (12.1M), `dataset` (7.7M), `conference-abstract` (7.4M), `book` (5.9M), `other` (5.9M), plus paratext/errata/components. Because post-2000 OpenAlex growth heavily reflects datasets, preprints, repository items, and non-journal records, an unrestricted denominator is not a clean baseline for measuring disciplinary naming in scholarly literature.

### 5.2 Boundary Handling in the SVG Geometry Test (Item 3)
- **Method:** Explicit exact-integer point-on-segment test before exact-integer winding number (cross-checked with `Fraction` ray casting).
- **Unshifted (0, 0):** 0 of 67 points lie on any edge or vertex of `original.svg` or `gap.svg`. Edge convention does not affect the 67 / 51 / 16 counts.
- **Shifted $(\Delta x, \Delta y) \in [-3, 3]^2$:** Across all $67 \times 49 = 3{,}283$ point-shift evaluations, **5 evaluations** land exactly on a polygon vertex or edge:
  - ID 10 at $(+2,+1) \to (1440, 361)$ (vertex; `replay.py` ray-cast = `False`)
  - ID 14 at $(-1,-3) \to (1488, 429)$ and $(+2,+2) \to (1491, 434)$ (edge `(1482,419)–(1500,449)`; `replay.py` = `False`)
  - ID 23 at $(-2,+3) \to (1169, 600)$ (vertex; `replay.py` = `True`)
  - ID 31 at $(-2,-2) \to (1112, 922)$ (vertex; `replay.py` = `True`)
- **Does boundary handling matter?** **No for the reported headline count (9 points):** every one of IDs 10, 14, 23, and 31 also crosses strictly outside `gap.svg` under other shifts in $[-3, 3]^2$ (e.g., ID 23 crosses strictly outside at $(-3, +3)$). Thus all three conventions (boundary=inside, boundary=outside, half-open ray-cast) yield the exact same 9 sensitive IDs (`10, 13, 14, 18, 23, 31, 32, 58, 63`) and the same maximum single-shift change (5 points). It changes only the per-point count of flipping shifts (by 1–2 shifts out of 49 for IDs 10, 14, 23, 31).

### 5.3 Selection Effects (Item 4)
1. **Post-hoc peak and trough selection (moderate effect on magnitude, not direction):** Picking the 1965–69 peak (71.70/M) and 1995–99 trough (17.33/M) after inspecting all 15 bins yields a **4.14×** decline (and picking single-year extrema 1963 vs 1997 would yield 8.14×). By contrast, a pre-specified endpoint comparison (1950–54 → 2020–24: 49.42 → 25.33/M) is **1.95×**, and 1965–69 → 2020–24 is **2.83×**. Across all 5 alternative five-year bin alignments (offsets 0–4), peak-to-trough ranges from 3.67× to 4.64× and peak-to-last from 2.83× to 3.15×. So post-hoc selection inflates the headline contrast by roughly 1.5–2×, though the multi-decade decline in share is not purely a bin-boundary artifact.
2. **Hand-placed points and hand-traced outlines by the same observer (severe effect on external validity):** Both `original.svg`/`gap.svg` and the 67 points in `centers.csv` were placed visually on an unarchived 2000 × 1903 raster of Bollen et al. (2009) Fig. 5, without journal IDs or independent re-digitization. This reduces the geometry exercise to an internal consistency check of the author's own trace and point list rather than an independent measurement of the map.
3. **No search for unmatched points outside `original.svg` (severe effect on shift-sensitivity interpretation):** All 9 ±3 px sensitive points lie on the **unchanged shared outer perimeter** of `original.svg` and `gap.svg`, and all 9 start inside (`retained`); zero points are near the psychology cutout (closest point ID 54 is 4.34 px away; closest excluded point ID 55 is 8.12 px away). Because exterior nodes outside `original.svg` were never recorded, shifting the polygon can only lose retained points (retained count across all 49 shifts is 46–51, never >51) and can never gain exterior points. Thus "9 of 67" is strictly a **one-sided lower bound** on perimeter-sensitive nodes, and tells us nothing about nodes just outside the original hand trace.

### 5.4 Claim Audit of `ghost/README.md` (Item 5)
The README is unusually restrained: it explicitly notes post-hoc extrema selection, unrestricted language/work-type denominator, API-defined matching, no literal verification, no causal inference from titles or geometry, and that the geometry test covers only the chosen points. No causal claim is made from the geometry. Three narrow wording issues remain:
1. **"The opening study measures only a proxy for the first [losing its name]."** — Overly broad if read as tracking the cybernetics word family; `title.search:cybernetics` tracks only the single English noun `"cybernetics"` in `title`/`alternate_titles` (omitting ~3,430 `"cybernetic"` titles and untranslated non-English cognates) against an all-language, all-work-type denominator.
2. **"Revision removed 16 along the yellow branch, leaving 51."** — While all 16 excluded rows in `centers.csv` are labeled `Social and personality psychology branch`, 3 retained rows (`39, 53, 56`) are labeled `Yellow · specialty unknown`, and the source raster is not archived, so "along the yellow branch" is unverified against the image.
3. **"Nine of the 67 change inclusion under at least one integer displacement within ±3 pixels on each axis."** — Numerically exact, but omits that (a) all 9 are retained points along the unchanged outer perimeter (0 along the psychology-branch cutout), and (b) omitting exterior points makes 9 a one-sided lower bound.

---

## 6. Disagreements

- **Numerical disagreements on frozen files:** **None** (0/15 rate bins, 0/3 README table rows, 0/67 polygon classifications, 0 difference on the sensitivity count of 9).
- **Methodological / scope disagreements:**
  1. `title.search:cybernetics` misses `"cybernetic"` (~3,430 works) while pulling in non-English works via `alternate_titles` at a strongly time-varying rate (~22% in 1965–69 vs ~5% in 2020–24).
  2. The all-language, all-work-type denominator materially distorts intermediate bins (e.g., 2005–09 is 26.36/M all-language vs 40.88/M English-only).
  3. The ±3 px sensitivity figure ("9 of 67") reflects only one-sided outer-perimeter sensitivity of the 51 retained candidates, not two-sided sensitivity or cutout sensitivity.

---

## 7. What Could Not Be Checked

1. **External fidelity to Bollen et al. (2009) Figure 5:** The 2000 × 1903 raster is not in the repository, so I could not verify that `original.svg`, `gap.svg`, the 67 point coordinates, or the color/field labels in `centers.csv` accurately correspond to actual nodes and edges in Figure 5.
2. **Exact 2026-12-16 OpenAlex snapshot state:** OpenAlex updates daily; live 2026-12-25 totals were slightly higher (6,561 vs 6,542 frozen matches; 254.73M vs 253.79M frozen works), so exact point-in-time reproduction of the Dec 16 query is impossible.
3. **Full literal-title audit of all 6,542 matches** and **English `type:article` numerator by year:** Avoided bulk API downloads per ground rules; the single `type:article,language:en` numerator `group_by` probe returned HTTP 429 under OpenAlex's anonymous search rate limit, so only the `language:en` (all work types) series was reconstructed across all 15 bins.

---

## 8. Verdict and Corrected Wording

- **Verdict:** **Narrowed**
  - **Scope upheld:** All 15 five-year rates derived from frozen `ghost/counts.json` (including the 3 README rows) and all polygon-membership / ±3 px sensitivity counts (`67`, `16`, `51`, `9`) computed on frozen `ghost/original.svg`, `ghost/gap.svg`, and `ghost/centers.csv`.
  - **Scope narrowed:** Substantive interpretation of the OpenAlex query as a proxy for the field's name, and interpretation of the geometry census and sensitivity test.

### Suggested Corrected Sentences for `ghost/README.md`

- Replace *"The opening study measures only a proxy for the first."* with:
  > "The opening study measures only a narrow proxy for the first: the share of all OpenAlex-indexed works (across all languages and work types) matching the English noun `cybernetics` in `title` or `alternate_titles`, which excludes the adjective `cybernetic` (~3,400 titles) and untranslated non-English cognates."
- Replace *"Revision removed 16 along the yellow branch, leaving 51. Nine of the 67 change inclusion under at least one integer displacement within ±3 pixels on each axis."* with:
  > "Revision removed 16 candidate points labeled as the social and personality psychology branch, leaving 51 (external correspondence to the unarchived 2000 × 1903 raster is unverified here). Nine of the 67—all retained points along the unchanged outer perimeter, and none along the psychology-branch cutout—change inclusion under at least one integer displacement within ±3 pixels on each axis; because no points outside the original boundary were recorded, this is a one-sided lower bound."
