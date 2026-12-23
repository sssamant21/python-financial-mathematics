# Chapter 21 · Integrated capstone · 23 December 2026

**Scoped validation based on d5e09ab. Release on hold.** The [manifest](ch21_manifest.txt) identifies 18 sections. The [section log](capstone.log) covers 57 Python blocks in their respective contexts, 231 tests and 18 strict mypy runs. The [installed wheel log](capstone_wheel.log) repeats a subset of 171 tests normally and with Python -O. A separate Python -S import and valuation check verified basic use without site packages. The wheel used a temporary target directory and existing build tools on Linux. A clean cross-platform consumer installation remains open.

## Changes and measured results

Section 21.10 previously allowed a weight sum within tolerance to produce a result below −1. With weights 0.5 and 0.5000000000005 and two total losses, the old output was −1.0000000000005. Section 21.9 correctly refused to link it. Another case used weights 0.75 and 0.25, with the first asset wiped out and the second retaining 2⁻⁵³ of its starting value. The portfolio still had 2⁻⁵⁵ of its initial wealth. The old calculation rounded its return to −1 and erased the distinction.

The updated function rejects impossible and falsely reported total losses without normalizing weights. It requires consistency between the reported loss and every positive-weight holding. Even a tolerated shortfall in weights can now require reconciliation when all holdings lose everything. Zero-weight positions do not determine total loss. Four tests cover these boundaries.

The [wealth comparison](ch21_edges.py) independently valued nine normalized allocations and 64 return pairs using Decimal arithmetic. Of [576 cases](ch21_edges.csv), 568 produced valid returns that linked correctly to a subsequent 25% gain. The other eight correctly raised errors because positive wealth would disappear on conversion to a float. These results do not establish accuracy for every possible portfolio.

Section 21.17 now compares the reported simulation mean with the returned outcomes. In this run, eleven outcomes at 110 and nine at 90 produced a mean of 101. The model expectation is 100. The test recomputes the mean and does not require the sample to match the expectation.

## Section checks

| Section | Selected evidence |
|---|---|
| 21.1 | One-period valuation against rational arithmetic, including total underflow. |
| 21.2 | Review readiness for passed, failed, blocked and unexecuted requirements. Evidence labels still require verification. |
| 21.3 | Scaffold, exports and offline wheel assembly with cumulative modules. |
| 21.4 | Half-even ties and isolation from a caller precision of three. |
| 21.5 | Present and future values across five rates and four horizons. |
| 21.6 | Cash-flow discounting and the tiny-rate cancellation example from 20.15. |
| 21.7 | Level payments compared with a direct sum of discount factors. |
| 21.8 | Coupon and principal present values, including negative yields. |
| 21.9 | Linked returns, true total loss, price-ratio boundaries and the 19.14 producer exercise. |
| 21.10 | Portfolio weights, loss boundaries and linkage with 21.9. |
| 21.11 | Sample variance of 5/3 before and after shifting the sample by 10¹². |
| 21.12 | Seeded two-outcome counts and probability endpoints. |
| 21.13 | Inclusive availability, future observations and currency mismatch. |
| 21.14 | Headless chart rendering, UTC tick text and plotted price data. |
| 21.15 | Loan and bond replication using the cash-flow module. |
| 21.16 | Deterministic metadata bytes and invalid status rejection. |
| 21.17 | Portfolio return 4%, cross-sectional sample variance 0.01125, bond price 100 and loan payment 1,100. The float NPV residual was about −5.05 × 10⁻¹⁶. |
| 21.18 | Two-state expectation and present-value sensitivity. Book 2 content was outside the review. |

The [168 benchmark results](capstone_checks.csv) include direct and cross-module comparisons. The [reference map](ch21_sources.tsv) groups 14 retrieved pages by section. Selected comparisons included Python sample versus population variance, aware datetimes and packaging configuration. Online documentation versions can differ from the runtime. Full source and independent model sign-off remain open.

## Reproduction

Run from the Book 1 root on trusted code. Python 3.12.16, mypy 2.5.0, Matplotlib 3.10.8, NumPy 2.3.5 and Pandoc 3.1.11.1 were used. The wheel log records the build tools.

~~~sh
export PYTHONUSERBASE=$(python -m site --user-base)
q=qa/book1-audit
python "$q/capstone_review.py"
python "$q/capstone_wheel.py"
python "$q/capstone_checks.py"
python "$q/ch21_record.py"
python "$q/ch21_edges.py"
~~~
