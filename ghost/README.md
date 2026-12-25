# GHOST · Where did cybernetics go?

A field can lose its name, lose its institutions, or lose its intellectual influence. Those are three different observations. The opening study measures only a narrow proxy for the first: the share of all OpenAlex-indexed works, in every language and work type, that match the English noun `cybernetics` in a title or alternate title. It leaves out about 3,400 works matching only the adjective `cybernetic`, and foreign-language forms with no English alternate title.

**Status** — An [independent agent check](review/) on 2026-12-25 reproduced every number from the frozen files and narrowed the wording. This page carries the narrowed version.

## Title visibility

We queried [OpenAlex](https://openalex.org/) for works matching `title.search:cybernetics` and all indexed works over the same dates. [Frozen counts and queries](counts.json) cover 1950–2024 in complete five-year bins. Each rate divides the sum of matches by the sum of works. There is no language or work-type restriction. Search matching is defined by the API. We have not verified every match as a literal occurrence.

| Years | Matching works | Indexed works | Matches per million |
|---|---:|---:|---:|
| 1965–69 | 259 | 3,612,314 | 71.70 |
| 1995–99 | 239 | 13,792,531 | 17.33 |
| 2020–24 | 1,329 | 52,459,363 | 25.33 |

The highest and lowest rates above were selected after inspection. There are more matching records in the most recent bin than in the peak-rate bin. Their share is much smaller. Coverage, the mix of publication types, translation, and indexing changes could all produce this divergence. Matches come from titles and alternate titles, so some non-English works count when they carry an English title.

Titles alone cannot establish intellectual decline, dispersal, suppression or a causal mechanism.

Replay all 15 bins with `python3 ghost/replay.py`. An optional refresh with `python3 ghost/collect.py /tmp/new-counts.json` uses two anonymous public queries. Keep dated snapshots separate. Abort on incomplete aggregates or a request for payment.

### Does the drop depend on the search?

**Exploratory, unreviewed.** After the review we repeated the bins with the adjective included, with English works only, and with English articles only. The [counts and queries](variants.json) are from 2026-12-25, so they differ slightly from the frozen pilot. Each cell is matches per million works of the same kind.

| Search and works | 1965–69 | 1995–99 | 2020–24 | 2020–24 as a share of 1965–69 |
|---|---:|---:|---:|---:|
| cybernetics, all works | 71.01 | 17.49 | 25.30 | 36% |
| cybernetics or cybernetic, all works | 112.14 | 27.34 | 38.40 | 34% |
| cybernetics, English works | 84.58 | 24.02 | 31.53 | 37% |
| cybernetics or cybernetic, English works | 125.83 | 38.10 | 47.33 | 38% |
| cybernetics, English articles | 71.11 | 23.75 | 25.06 | 35% |
| cybernetics or cybernetic, English articles | 106.67 | 37.86 | 40.56 | 38% |

In all six versions 1965–69 has the highest rate of the 15 bins, and 2020–24 sits at 34 to 38 percent of it. For English articles the lowest bin is 2010–14. These versions share most of their records, so they are not separate confirmations. We chose them after seeing the original series. Language and type labels come from OpenAlex and may be wrong. Journal mix and other coverage changes remain untested. Replay with `python3 ghost/variants.py`.

## The mark

The silhouette follows one hand-drawn opening in [Bollen et al., 2009, Figure 5](https://doi.org/10.1371/journal.pone.0004803.g005), *Clickstream Data Yields High-Resolution Maps of Science*, PLOS ONE 4(3), e4803, [CC BY](https://creativecommons.org/licenses/by/4.0/). Adaptations include a hand trace, a cut around the psychology branch and recoloring. The supplied raster was 2000 × 1903. Coordinates use its upper left corner.

[Candidate centers](centers.csv) are visual estimates. Their IDs are local. Color hints and nearby labels cannot identify journals. The original trace contains 67 candidates by construction. Revision removed 16 points labeled as the social and personality psychology branch, leaving 51. Nine of the 67 change inclusion under at least one integer displacement within ±3 pixels on each axis. All nine are retained points along the unchanged outer perimeter, and none lie along the psychology cut. We recorded no points outside the original boundary, so nine is a lower bound. The source raster is not in this repository, and nobody has independently checked the trace or labels against it.

The authors [describe](https://doi.org/10.1371/journal.pone.0004803) how they selected links and laid out the graph. A blank area in one rendering cannot locate an absent discipline. No journal identities were recovered.

## Next test

Freeze a cohort of cybernetics works and matched same-year controls before looking at later citations. Track the fraction of citing works that drop the name while retaining a specific method, with blinded coding of examples and false positives. Repeat within stable journal and language strata. If the divergence vanishes under those controls, report that. A citation alone cannot demonstrate method transfer.
