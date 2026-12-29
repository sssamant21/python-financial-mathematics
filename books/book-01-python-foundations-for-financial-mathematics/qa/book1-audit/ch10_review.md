# Chapter 10 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch10_manifest.txt) identifies the 15 reviewed sections based on 45286ee. This review covers selected formulas, examples, explanations, implementations and references.

## Correction to IRR bisection

Before the change, 10.13, 10.14 and 10.15 returned 75% for the stream (−a, 2a) on [0, 0.75] when a was the smallest positive binary64 value. The endpoint's true NPV is a/7. The discounted second payment rounded to a, producing a false zero. The only root is 100%. Each solver now scales small payments by the same positive power of two for the root search. This preserves signs and roots while keeping reported monetary values in their original units.

All three solvers now reject the invalid bracket and find 100% on [0, 1.5] across eight scales. This fix does not guarantee reliable signs for all nearly cancelling sums or extremely long horizons. Rate tolerance alone cannot certify a residual. Each affected listing includes regression assertions and an explanation. Opening labels distinguish manuscript coverage from approval.

## Section evidence

| Section | Selected check |
|---|---|
| 10.1 | Signed offsets and shifting a common valuation date agree with Chapter 9. |
| 10.2 | Actual day differences, including 366 days, are distinct from periodic counts. |
| 10.3 | Compare level receipts with direct sums, including zero rates. |
| 10.4 | Sum receipts at dates 1 through n. The final receipt earns no further interest at date n. |
| 10.5 | Shift the stream one period earlier while keeping the valuation date fixed. |
| 10.6 | For delay three, first payment is at four. Discount the ordinary value by three periods. |
| 10.7 | Test growth below, equal to and above discount for finite streams, including signed payments. |
| 10.8 | Check positive-rate level perpetuities and finite approximations. |
| 10.9 | Reconcile finite payments plus a discounted continuation with the infinite value when discount exceeds growth. |
| 10.10 | Reconcile present and future values on a common timeline. |
| 10.11 | Check Actual/365 Fixed using calendar offsets and a fixed denominator. |
| 10.12 | Check signed investment costs and the restricted profitability index model. |
| 10.13 | Check separate brackets for 10% and 20% IRRs and the false endpoint above. |
| 10.14 | Compare explicit engine records, dated offsets and root behavior with the simpler listings. |
| 10.15 | Review 20 exercises, run 12 acceptance tests and independently verify 18 quoted monetary results. |

## Reproduction and limits

From Book 1 run Python on qa/book1-audit/streams_review.py, streams_checks.py, ch10_checks.py and ch10_record.py in order. The first two refresh working logs and tracker fields. The last requires matching manuscript hashes. Run editorial_queue.py in a full checkout.

- [Suite evidence](ch10_suites.log) covers 174 tests and 15 strict mypy passes. All 15 listings converted with Pandoc.
- [Benchmark results](ch10_benchmarks.csv) cover 630 checks.
- [Independent checks](ch10_checks.py) and [output](ch10_checks.log) cover 480 rational comparisons, 48 bracket checks and 18 decimal amounts. Comparisons use relative tolerance 1e-12 and absolute tolerance 1e-9. Monetary examples are checked at two decimal places.
- [Source register](ch10_sources.tsv) lists 12 retrieved pages. OpenStax Finance 8.1–8.2 covers perpetual and finite payment timing, and 16.2–16.3 covers NPV and IRR. Strata documents day counts. Microsoft XNPV uses a 365-day basis with its own date and input rules. The chapter lab does not establish Excel compatibility.

Source retrieval and selected checks do not establish comprehensive attribution, rights clearance, independent review, cross-platform behavior or release approval.
