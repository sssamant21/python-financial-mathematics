# Chapter 12 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch12_manifest.txt) identifies 17 reviewed sections based on 12fc988. This pass covers selected claims, formulas, explanations, implementations and references.

## Correction to spot valuation

Before this change, the engine rejected a three-year zero-coupon bond when only the three-year annual-effective spot quote was supplied. It looked up the first half-year rate even though the scheduled amount was zero. Sections 12.14, 12.16 and 12.17 now skip zero amounts before looking up a rate. The examples retain the schedule and require a spot rate for each nonzero payment, even for offsetting entries. No interpolation was added. At 4%, the independent value of 1,000 due in three years is 888.99635867, or 889.00 rounded to cents.

## Section evidence

| Section | Selected review |
|---|---|
| 12.1 | Distinguish contractual payments and valuation assumptions from realized returns. |
| 12.2 | Verify payment frequency, final principal and coupon timing. |
| 12.3 | Reconcile coupons with the interest-only balloon model in 11.4. |
| 12.4 | Check a single redemption against the discounted principal. |
| 12.5 | Compare direct pricing and discount factors with ordinary annuity sums from 10.4. |
| 12.6 | Reprice inferred yields and compare with periodic IRR from 10.13 under aligned units. |
| 12.7 | Inspect inverse price sensitivity for positive fixed payments. |
| 12.8 | Check coupon-period accrual, leap-year dates and clean/full price reconciliation. Actual settlement rules remain instrument-specific. |
| 12.9 | Compare Macaulay duration in years with the independently estimated price slope adjusted for frequency. |
| 12.10 | Check modified duration and the positive magnitude convention for DV01. |
| 12.11 | Compare convexity with a central second difference of prices. |
| 12.12 | Compare explicit repricing with signed yield shocks. |
| 12.13 | Check interpolated spot nodes and distinguish spot rates from Treasury par yields. |
| 12.14 | Check discount and spot conversions and the zero-amount correction. |
| 12.15 | Check forwards from discount ratios against rates under aligned conventions. |
| 12.16 | Reconcile engine analytics, yield inversion, portfolio tests and parallel shocks. |
| 12.17 | Inspect 24 exercise solutions and run 12 tests including sparse spot data. |

## Evidence and reproduction

From Book 1 run qa/book1-audit/bonds_review.py, bonds_checks.py, ch12_checks.py and ch12_record.py in order with Python 3.12.16, mypy 2.5.0 visible to subprocesses and Pandoc 3.1.11.1 on PATH. The first two refresh working logs and tracker fields. The last requires matching hashes. Run editorial_queue.py in a full checkout.

- [Suite log](ch12_suites.log) records 204 passing tests and 17 strict mypy passes. All listings converted with Pandoc.
- [Benchmarks](ch12_benchmarks.csv) record 1,299 checks including cross-chapter comparisons.
- [Independent checks](ch12_checks.py) and [output](ch12_checks.log) record 864 comparisons across 108 cases and 72 spot-data checks. The 80-digit Decimal reference rolls principal and coupons backward and estimates derivatives with a 1e-12 yield step. Relative and absolute tolerances are 1e-11 and 1e-12. Annual, semiannual and quarterly cases include negative, zero and positive yields.
- [Source register](ch12_sources.tsv) maps 24 retrieved pages to sections. Treasury describes its official curve as a par curve. Bank of England terminology distinguishes zero-coupon yields. CFA Institute readings support yield-based duration and convexity measures. FINRA Rule 11620 illustrates convention-specific interest treatment. Retrieval does not establish comprehensive attribution or rights clearance.

These checks cover the educational fixed-payment model. Market calibration, individual security conventions, independent acceptance, cross-platform regression and publication approval remain open.
