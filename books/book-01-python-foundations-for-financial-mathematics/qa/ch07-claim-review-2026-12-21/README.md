# Chapter 7 selected pandas data contracts, worked answers and static rendering — 2026-12-21

**Status:** scoped assistant validation passed after corrections. Baseline main: `bf18311c24165142b52336e3edde4afd48185bd1`. [Baseline manifest](baseline-manifest.tsv) identifies 25 verified Git blobs: twenty Chapter 7 manuscript/index files, linked runtime README, two trackers, release scope, previous render checker. [Candidate manifest](candidate-manifest.tsv) identifies the 20 reviewed chapter/index files and linked runtime README after correction. Exact per-fence SHA-256 values are retained in the runner logs: four Python fences changed (7.5 implementation/test and 7.17 analyzer/test); the 71 others including the project panel and 7.18 companion listing were unchanged. Three manuscript files changed.

Environment: Linux x86_64, Python 3.12.16, pandas 2.2.3, NumPy 2.3.5, Pandoc 3.1.11.1 and lxml. All local inputs synthetic. Windows/macOS and external independent review remain deferred under RELEASE-SCOPE.

## Reproduction and evidence

From the Book 1 directory, with pinned dependencies installed, use a fresh output directory (exact source, tests and CSV fences extracted into separate directories). The runner compiles every Python fence, including short context-dependent fragments which are not individually asserted runnable, runs each native suite via unittest with FutureWarning treated as error, runs the 17 demonstrations and compiles all 18 extracted directories. The independent checker uses scalar Fraction/Decimal, standard CSV/hash/datetime operations, literal label dictionaries and explicit bin/window membership before comparing with exact source functions.

```bash
python qa/ch07-claim-review-2026-12-21/run_native.py . /tmp/book1-ch07-replay-new
python qa/ch07-claim-review-2026-12-21/check_oracles.py /tmp/book1-ch07-replay-new
python qa/ch07-claim-review-2026-12-21/check_answers.py .
python qa/ch07-claim-review-2026-12-21/check_render.py . qa/ch07-claim-review-2026-12-21/candidate-manifest.tsv
```

| Evidence | Baseline | Corrected |
|---|---|---|
| [Native execution](native-before.log) / [corrected replay](native-after.log) | 75 Python fences compiled; 18 suites/156 existing methods, 17 demos, 18 directory compilations | Same counts, all 53 commands pass |
| [Independent source comparisons](oracle-before.log) / [corrected replay](oracle-after.log) | 154 pass, nine fail | 163 pass, zero fail |
| [Supplemental answer completeness](answers-before.log) / [corrected replay](answers-after.log) | Seven selected detail omissions | Seven groups pass |
| [Pinned static GFM baseline](baseline-render.log) / [corrected render](final-render.log) | 20 files, zero defined findings | 20 files, 345 headings/IDs, 63 tables, 142 preserved nonmath fences, no math nodes, 66 links (23 local occurrences to 20 distinct targets), zero defined findings |

[Initial native run](native-before-initial.log) also passed all 18 suites and 17 demos; its extraction runner did not separately compile the companion directory. The complete baseline replay and corrected run both include that command. [Initial static render](initial-render.log) was a successful exploratory check without a manifest; baseline and candidate reruns verify the current target blobs. No source tests were skipped. No new historical unique native method names, core workflows or exercise records.

## Findings

- **F226 (7.5 and 7.17):** an embedded NUL in a decoded CSV token could survive Python CSV structural preflight and be silently truncated by the pandas C reader. Eight independent corrupt-token tests (currency, price, identifier and valuation date or timestamp in each loader) were accepted by baseline even though the audited source bytes contained extra invalid text. Both reject embedded NUL bytes before parsing, retain bounded decoded records and require exact field-content plus shape/order agreement before conversion. The 7.5 legal quoted-delimiter control, original literal `00123` and `NA` identifiers, hashes, row order and native suite remain valid. This is scoped protection against the reproduced parser mismatch; not a general adversarial ingestion certification or F32 closure.
- **F227 (7.17):** exact-text syntax plus pandas parsing allowed second 60 to roll into the next minute. A two-row synthetic CSV with `2026-01-30T16:00:60Z` matched an expected 16:01 UTC instant and released a linked return. Python datetime independently rejects this clock value; validate calendar and clock fields after lexical checks, before pandas conversion. Valid 16:01 input still produces 10% linked return. This project does not support leap-second encoding. Section 7.9 already has calendar/offset validation and is unchanged.
- **F228 (7.18):** seven worked explanations omitted specific requested details (Series name/index and example, ordered selection, literal CSV price outputs, mask/query equivalence, final and empty OHLC bars, explicit wide and return matrices, complete-path flags and record/cell counts). Add those details; companion code remains unchanged. The supplemental answer checker tests specific displayed expectations, not every word or independent grading of all twenty exercises.

## Selected claim/reference crosswalk

Reviewed section claims against executed contracts and independent arithmetic; pinned pandas/Python documentation was located for selected API behavior. Financial examples derive from stated fixtures, not external market data. The difference between mathematical calculations, missing-data policy and upstream financial identity is retained. Existing URLs are structurally checked; selected references opened, not every external link independently fetched or copyright cleared.

| Section | Selected claim and check | Relevant source |
|---|---|---|
| 7.1 | Asset-aligned contributions .06, -.015, zero; portfolio price return .045 | [Series](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.html) and [reindex](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.reindex.html); weighted sum derived |
| 7.2 | Series labels/names, threshold and complete total 1000 | [Series](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.html) |
| 7.3 | Quantity times compatible unit price; values 600,300,100 | [DataFrame](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.html) |
| 7.4 | Requested axes preserve order; copy separates numeric edit | [DataFrame.loc](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.loc.html) |
| 7.5 | Bounded exact source byte snapshot and SHA-256 byte identity; strict field agreement; no FX | [read_csv](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.read_csv.html), [csv](https://docs.python.org/3.12/library/csv.html), [hashlib](https://docs.python.org/3.12/library/hashlib.html) |
| 7.6 | Unknown vs observed zero, whole Int64 max/overflow, Boolean tokens | [Nullable integer types](https://pandas.pydata.org/pandas-docs/version/2.2.3/user_guide/integer_na.html) |
| 7.7 | Explicit missing vs absent; withhold incomplete aggregate; complete price return .045 | [Series.sum](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.sum.html); exact label alignment |
| 7.8 | Audited normalization and all duplicate rows quarantined; source ordinals | [DataFrame.duplicated](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.duplicated.html) |
| 7.9 | UTC identity, reject equivalent offsets at same instant; sort actual timestamps | [Time series functionality](https://pandas.pydata.org/pandas-docs/version/2.2.3/user_guide/timeseries.html), [datetime](https://docs.python.org/3.12/library/datetime.html) |
| 7.10 | Authored fixed query and mask; eligibility before stable tie order and limit | [DataFrame.query](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.query.html) |
| 7.11 | Sector P&L 45 on 900, sector return .05, portfolio contribution .045; zero sector return undefined | [DataFrame.groupby](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.groupby.html); independent denominator arithmetic |
| 7.12 | Exact outer audit plus one-to-one cardinality; unmatched rows block valuation | [DataFrame.merge](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.merge.html) |
| 7.13 | Left-closed/right-labeled UTC bins; scalar OHLC and volume; empty bins unknown | [DataFrame.resample](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.resample.html) |
| 7.14 | Three-observation sample std/mean, expanding mean and prior row, warm-up gaps | [DataFrame.rolling](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.rolling.html); explicit sample denominator |
| 7.15 | Adjacent fractional return and log return, elapsed intervals, positive-price cumulative path; F38 guard retained | [Series.pct_change](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.pct_change.html), algebraic ratios/logs; existing floating-point caveats remain |
| 7.16 | Expected multi-asset axes; no bridge across a missing supplied grid observation | [DataFrame.pivot](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.pivot.html), existing pct_change/reindex links |
| 7.17 | Five source rows, 3/3 ALPHA and 2/3 BETA price coverage, zero complete intervals, linked ALPHA -.01; BETA endpoint .10 only; strict field/clock validation | read_csv, csv, hashlib, [datetime](https://docs.python.org/3.12/library/datetime.html), pivot; no source authenticity claim |
| 7.18 | Twenty prompt/answer pairs inspected, twenty native companion methods, seven supplemental detail groups | Preceding chapters and companion links; selected checks not independent grading |

## Limits and continuation

The static checker verifies markup structure, fence text, heading IDs, tables and local link targets, not browser/print rendering, platform support, assistive technology, or citation/legal acceptance. The source checker does not prove arbitrary-range floating-point accuracy, all CSV dialects, data provenance, common financial intervals or source availability. No live market feed, production operations, or external independent review. F28 notebook/platform and independent acceptance remain deferred per RELEASE-SCOPE; broader F32 shared-input integration remains open. V14 remains in progress. Next: Chapter 6 selected NumPy claims, numerical contracts, source attribution and static rendering, followed by remaining chapters, resolved dependency review and release reconciliation.
