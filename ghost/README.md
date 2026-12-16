# GHOST · Where did cybernetics go?

A field can lose its name, lose its institutions, or lose its intellectual influence. Those are three different observations. The opening study measures only a proxy for the first.

## Title visibility

We queried [OpenAlex](https://openalex.org/) for works matching `title.search:cybernetics` and all indexed works over the same dates. [Frozen counts and queries](counts.json) cover 1950–2024 in complete five-year bins. Each rate divides the sum of matches by the sum of works. There is no language or work-type restriction. Search matching is defined by the API. We have not verified every match as a literal occurrence.

| Years | Matching works | Indexed works | Matches per million |
|---|---:|---:|---:|
| 1965–69 | 259 | 3,612,314 | 71.70 |
| 1995–99 | 239 | 13,792,531 | 17.33 |
| 2020–24 | 1,329 | 52,459,363 | 25.33 |

The highest and lowest rates above were selected after inspection. There are more matching records in the most recent bin than in the peak-rate bin. Their share is much smaller. Coverage, the mix of publication types, translation, and indexing changes could all produce this divergence. Titles alone cannot establish intellectual decline, dispersal, suppression or a causal mechanism.

Replay all 15 bins with `python3 ghost/replay.py`. An optional refresh with `python3 ghost/collect.py /tmp/new-counts.json` uses two anonymous public queries. Keep dated snapshots separate. Abort on incomplete aggregates or a request for payment.

## The mark

The silhouette follows one hand-drawn opening in [Bollen et al., 2009, Figure 5](https://doi.org/10.1371/journal.pone.0004803.g005), *Clickstream Data Yields High-Resolution Maps of Science*, PLOS ONE 4(3), e4803, [CC BY](https://creativecommons.org/licenses/by/4.0/). Adaptations include a hand trace, a cut around the psychology branch and recoloring. The supplied raster was 2000 × 1903. Coordinates use its upper left corner.

[Candidate centers](centers.csv) are visual estimates. Their IDs are local. Color hints and nearby labels cannot identify journals. The original trace contains 67 candidates by construction. Revision removed 16 along the yellow branch, leaving 51. Nine of the 67 change inclusion under at least one integer displacement within ±3 pixels on each axis. This tests the chosen points only. We did not search for new centers outside the original boundary.

The authors [describe](https://doi.org/10.1371/journal.pone.0004803) how they selected links and laid out the graph. A blank area in one rendering cannot locate an absent discipline. No journal identities were recovered.

## Next test

Freeze a cohort of cybernetics works and matched same-year controls before looking at later citations. Track the fraction of citing works that drop the name while retaining a specific method, with blinded coding of examples and false positives. Repeat within stable journal and language strata. If the divergence vanishes under those controls, report that. A citation alone cannot demonstrate method transfer.
