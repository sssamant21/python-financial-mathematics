# Chapter 13 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch13_manifest.txt) identifies 15 reviewed sections based on 349c989. This pass covers selected financial claims, worked examples, code and explanations.

## Same-day netting defect in 13.10

A same-day group of 0.10, 0.20 and −0.30 followed by its opposite one year later produced a spurious XIRR of about 2.96 × 10⁻¹³. Under the example's decimal convention each day totals zero, so every admissible rate solves the equation. The previous binary summation also overflowed for two 1e308 receipts followed by two matching payments on the same date.

The revised code sums decimal representations of validated floats before discounting. Precision covers the decimal span of finite binary64 inputs plus digits for the group size. It keeps the original anchor date and requires opposite signs across net dates for XIRR. A genuine −100 outlay followed by +100 one year later still earns 0%. This change cannot restore precision lost before float conversion. Discounting uses 80 digits. It does not establish a contractual rounding policy or enumerate all IRRs.

## Evidence by section

| Section | Selected check |
|---|---|
| 13.1 | Distinguish investment gain, income and external cash flows. |
| 13.2 | Compare simple price returns with dividend-inclusive holding returns. |
| 13.3 | Reconcile gross factors with linked wealth. |
| 13.4 | Compare log sums with compounding and check the positive wealth domain. |
| 13.5 | Link successive gross factors, including a total loss. |
| 13.6 | Distinguish annualized growth from square-root volatility scaling. |
| 13.7 | Include distributions once in the holding-period result. |
| 13.8 | Compare arithmetic averages and compound growth from the same observations. |
| 13.9 | Independently track unit prices through subscriptions and redemptions. |
| 13.10 | Check dated netting, periodic and dated roots, actual days divided by 365 and residuals. Compare selected results with 10.11 and 10.13. |
| 13.11 | Verify sample variance and monthly volatility scaling. |
| 13.12 | Compare running wealth with its historical peak including the opening value. |
| 13.13 | Check excess return units and distinguish volatility from downside deviation. |
| 13.14 | Recompute seven monthly report metrics and time-weighted performance. |
| 13.15 | Review the worked exercises and compare selected strategy table entries and multiple-root examples. |

## Reproduction and limits

From Book 1 run qa/book1-audit/returns_review.py, returns_checks.py, ch13_checks.py and ch13_record.py in order using Python 3.12.16, mypy 2.5.0 visible to subprocesses and Pandoc 3.1.11.1. The first two refresh working logs and tracker fields. The last requires matching hashes. Run editorial_queue.py in a full checkout.

- [Suite evidence](ch13_suites.log) records 180 passing tests, 15 strict type checks and five demonstrations.
- [Benchmarks](ch13_benchmarks.csv) record 330 checks.
- [Independent script](ch13_checks.py) and [results](ch13_checks.log) cover 700 report comparisons, 300 unit-based return comparisons and 288 dated-flow checks. The reference uses 70-digit Decimal calculations, relative tolerance 1e-11 and absolute tolerance 1e-12.
- [Reference register](ch13_sources.tsv) maps 14 retrieved pages. The GIPS handbook discusses valuation around external flows. Sharpe defines differential returns relative to a benchmark. The CFA Institute Sortino article discusses downside deviation. These selected checks do not certify GIPS compliance, full attribution or publication rights.

Independent acceptance, cross-platform execution, full candidate regression and publication approval remain open.
