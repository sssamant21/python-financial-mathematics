# Chapter 7 review · 23 December 2026

**Publication remains on hold.** The [starting revision](https://github.com/sssamant21/python-financial-mathematics/commit/76e9479a450a5d0683a860c3507fd9ab1484916d) contained two reproducible numerical issues. This pass covers Sections 7.1–7.18 and the companion.

## Findings and fixes

- **Small price changes.** A move from 10¹⁶ to 10¹⁶ + 2 produced zero log return and a simple return of about 2.22 × 10⁻¹⁶. The relative change is 2 × 10⁻¹⁶. For price ratios in [0.5, 2], Sections 7.15–7.17 now divide the price difference by the earlier price. Section 7.15 applies log1p to that change. The [additional checks](ch07_checks.py) exercise both directions.
- **Decline and recovery.** The path 1 → 10⁻¹² → 1 triggered a reconciliation error. Reconstructing the small gross factor by adding one to a rounded negative return lost significant digits. Section 7.17 now accumulates log factors using math.fsum and converts the result with expm1. The complete path reports zero. Fourteen recovery paths passed. The implementation still rejects unsupported ranges, including simple returns rounded to −1. No method restores precision already lost while reading a price into float64.
- **Gaps.** The panel uses the same shifted-price calculation in the lesson and project. Only adjacent observations qualify for grid returns. All 31 nonempty observation patterns across five dates passed checks for returns, rolling availability, coverage, linking and endpoint availability. Public input requires at least one record.

## Section evidence

| Section | Example or contract checked |
|---|---|
| 7.1 | All six asset orders yield 4.5% after label alignment. |
| 7.2 | A Boolean, masked array and reversed labeled Series fail the positional holdings contract. |
| 7.3 | Holdings reconcile to 1,000 currency units. |
| 7.4 | Requested asset order CASH, ALPHA survives selection. |
| 7.5 | The ID NA survives ingestion and a quantity of 10⁻¹⁹ at price 100 gives 10⁻¹⁷. |
| 7.6 | Decimal text 10⁻¹⁹ remains a positive price after conversion. |
| 7.7 | Missing and absent returns both block a complete weighted result. |
| 7.8 | Cleaning separates two accepted rows and four rejected rows. |
| 7.9 | Two timestamps representing the same UTC instant fail uniqueness. |
| 7.10 | The tie rule yields ALPHA then BETA. |
| 7.11 | Sector attribution reconciles to 4.5% at portfolio level. |
| 7.12 | Reordered quotes give 1,000. A missing quote blocks valuation. |
| 7.13 | Half-hour event counts are 2, 1, 0, 1. The empty interval remains visible. |
| 7.14 | Rolling means of 102, 104 and 106 each have sample standard deviation 2. |
| 7.15 | Four prior price examples and 400 new intervals checked against rational simple returns and high-precision decimal logarithms. |
| 7.16 | The missing BETA observation blocks both adjacent returns. The two panel implementations agree. |
| 7.17 | ALPHA links to −1%. BETA shows +10% for its endpoints and an unavailable linked return. Another 100 seeded complete paths reconcile to rational endpoint returns within stated script tolerances. |
| 7.18 | All 20 prompt headings match the companion. Added direct references for merge, rolling and fractional changes. |
| Companion | All 20 executable checks passed. The simplified product illustration uses ordinary fixture prices. Use the project method for extreme declines. Written reasoning still needs independent review. |

## Reproduction

Linux, CPython 3.12.16, pandas 2.2.3, NumPy 2.3.5, mypy 2.5.0, pandas-stubs 2.2.3.250527 and types-pytz 2026.6.0.20261223. Run from the Book 1 root. Expose the user site through PYTHONPATH if dependencies are installed there because the runner changes HOME.

```sh
python qa/book1-audit/pandas_review.py
python qa/book1-audit/pandas_checks.py
python qa/book1-audit/ch07_checks.py
python qa/book1-audit/ch07_record.py
python qa/book1-audit/editorial_queue.py
```

[Run log](ch07_suites.log) · [60 earlier checks rerun](ch07_benchmarks.csv) · [Additional results](ch07_checks.log) · [Reviewed file hashes](ch07_manifest.txt). All 75 Python blocks compiled. The 18 strict checks, 156 test methods and 17 demos passed. The first two scripts write pandas.log and pandas_checks.csv. The chapter copies preserve this pass separately. The [tracker script](ch07_record.py) checks the reviewed files before restoring scoped evidence.

The [source register](ch07_sources.tsv) maps 38 retrieved pages to the sections. Selected claims checked include pandas [fractional changes](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.pct_change.html), [merge cardinality](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.merge.html), NumPy [log1p](https://numpy.org/doc/2.3/reference/generated/numpy.log1p.html), [expm1](https://numpy.org/doc/2.3/reference/generated/numpy.expm1.html) and Python [fsum](https://docs.python.org/3/library/math.html#math.fsum). Retrieval does not certify every claim or fragment. Cross-platform execution, external review, rights review and final whole-book regression remain open.
