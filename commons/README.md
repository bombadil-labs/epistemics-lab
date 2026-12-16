# Community Archive · How widely does a phrase travel?

Two phrases can appear equally often while reaching very different numbers of writers. We use the [Community Archive](https://www.community-archive.org/docs) to study the online scene often called TPOT. The archive is a changing sample of contributors. Membership does not establish a person's affiliation with a community.

## First census · exploratory, unreviewed

**Source** — Carvalho, F. (2024). [Community Archive](https://www.community-archive.org) [Data set]. Accessed 2026-12-16 UTC, export `2026-12-15T07-08-17Z`.

Of 28,105,914 records in the export, 14,518,390 posts from 2,592 accounts met the pilot criteria. We used UTC calendar years 2020–2025, required text and an account ID, excluded marked retweets and text starting with `RT @`, and retained replies and quote posts. We found 38 timestamps before 2006 across the full export. The study window excludes them. Other timestamp errors remain possible.

| Case-insensitive expression | Posts | Distinct posting accounts | Accounts with ≥2 matching posts |
|---|---:|---:|---:|
| cybernetics | 1,373 | 218 | 112 |
| feedback loop(s) | 4,108 | 731 | 456 |
| complex system(s) | 1,925 | 425 | 236 |
| systems thinking | 1,911 | 164 | 75 |

The last two expressions differ by only 14 posts but by 261 accounts. All counts use word boundaries. The feedback expression also permits a hyphen. A post can match several rows. Incidental mentions, quotations and prolific accounts can drive totals. These are measures of word use. We cannot infer readership, endorsement, idea transmission or the prevalence of cybernetics from this table.

**Next test** — Hold posting volume and active months fixed by stratified resampling. Measure the difference in distinct accounts and repeat use. Compare matched phrases chosen before looking at outcomes. Check whether a few high-volume accounts or partial histories explain the difference.

## Reproduction and consent

Use Python 3.10+ and DuckDB 1.5.6 in a disposable environment. Run the synthetic tests first. The live command downloads the current tweets file (about 2.55 GB at launch) and requires extra local scratch space. Never place temporary data in a synced or backed-up folder.

```sh
python3 -m pip install duckdb==1.5.6
python3 -m unittest discover -s tests -v
python3 commons/study.py
```

The live reader follows the [official pointer](https://www.community-archive.org/llms.txt), checks the manifest and checksum and rechecks publication before and after analysis. If the export moves or is withdrawn, stop and refresh. New consent snapshots can change historical counts. Do not retrieve a withdrawn version. Discard temporary files after interruption. No personal API key, profiles or social graph are needed.

Publish coarse counts only. Suppress small groups below 20 accounts, avoid differencing releases that could expose a contributor, and never publish post text, handles, identifiers or inferred personal traits. Check current access terms before each study.
