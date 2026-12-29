# Chapter 15 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch15_manifest.txt) identifies 15 sections reviewed against ff56852. The review covers selected formulas, financial examples, explanations, implementations and references.

## Findings and corrections

- **15.11 and 15.14.** For the price path [3, 1, 3, 3], the toolkit reported a residual return of 2 × 10⁻¹⁶. Scaling the high price to 3 × 10¹⁵ produced an erroneous 10% loss. Both paths end where they started. The report now divides the terminal price by the initial price before rounding the return. With no intervening cash flows or separate distributions, the intermediate gross price ratios cancel. Periodic statistics still use individual period observations. Section 15.11 distinguishes this case from linking a supplied return series.
- **15.14 CSV.** Decimal parsing silently discarded underscores, turning 1e_2 into 100 and 1__0 into 10. The loader now validates the token before conversion. Tests cover malformed exponents and separators, valid scientific notation, surrounding spaces and preservation of integral prices. These checks do not detect stale or incorrectly adjusted prices.

## Evidence by section

| Section | Selected review |
|---|---|
| 15.1 | Compare location, sample spread and extrema with array calculations. |
| 15.2 | Check quantiles against linear interpolation, including the maximum. |
| 15.3 | Compare variance with both denominator conventions and downside deviation with 13.11. |
| 15.4 | Separate moment skewness, Pearson kurtosis and excess kurtosis. |
| 15.5 | Reconcile sample covariance with 14.11. |
| 15.6 | Compare paired correlations, including the undefined constant-window case in 15.12. |
| 15.7 | Check standard error and the finite-population correction under the sample-SD convention. |
| 15.8 | Compare Wilson intervals for zero, partial and complete successes. |
| 15.9 | Compare the one-sample t statistic, sign test excluding ties and two-sided normal probability. |
| 15.10 | Compare slope, intercept, slope standard error and R². The perfect-fit convention for constant responses is explicitly documented. |
| 15.11 | Check wealth linking, sample volatility, annualization and price-path precision. |
| 15.12 | Compare trailing windows and lagged signals. |
| 15.13 | Check information availability, survivor selection, serial dependence and multiple testing. |
| 15.14 | Recompute report values against least squares, normal intervals, rolling means and exact compounded price ratios. |
| 15.15 | Run 12 acceptance tests and cross-check selected answers including historical VaR and expected shortfall. |

## Reproduction and limits

From Book 1 run qa/book1-audit/stats_review.py, stats_checks.py, ch15_checks.py, ch15_replay.py and ch15_record.py in order. Environment used Python 3.12.16, mypy 2.5.0 visible to subprocesses, NumPy 2.3.5, SciPy 1.17.0 and Pandoc 3.1.11.1. The first two scripts refresh working logs and tracker fields. Run editorial_queue.py in a full checkout.

- [Suite log](ch15_suites.log) records 180 tests, 15 strict checks and a deterministic CSV demonstration.
- [Verbatim replay](ch15_replay.json) records source hashes, stdout, stderr and exit codes for 16 Python blocks including the toolkit and its consumer. These overlap the suite count.
- [Benchmarks](ch15_benchmarks.csv) record 195 checks. The [independent script](ch15_checks.py) and [output](ch15_checks.log) cover 2,714 comparisons across 100 synthetic price histories, 20 exact endpoint results and 14 file-based CSV cases. Numerical tolerances are 1e-10 relative and 1e-12 absolute. Price-path checks require equality to the correctly rounded rational result.
- [Source register](ch15_sources.tsv) maps 32 retrieved pages. NumPy documents linear quantiles and variance degrees of freedom. SciPy distinguishes Fisher and Pearson kurtosis. pandas describes backward as-of matching. These references support selected conventions and do not establish full attribution or rights clearance.

Independent mathematical and editorial acceptance, full regression, cross-platform execution and release approval remain open.
