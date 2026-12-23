# Chapter 9 review · 23 December 2026

**Hold.** The [manifest](ch09_manifest.txt) identifies 17 reviewed listings based on 112f762. This pass checks selected claims, implementations and explanations. It does not certify every claim or platform.

## Findings and corrections

Tripling a balance in 0.001 years caused an uncaught overflow in the exponential used to infer the annual rate. A negative 50% annual rate over 1,100 years also overflowed the project audit factor. Two simultaneous inflows of 1e308 overflowed the running sum in both APIs. The affected paths in 9.13, 9.15 and 9.16 now signal ValueError for those range failures and reject unrepresentable frequencies. Regression assertions are inside existing validation tests. A later offset can leave a mathematically finite total even if a subtotal fails. The examples now explain this distinction. The audit needs a representable factor in addition to the discounted amount.

The chapter opening labels now separate manuscript coverage from acceptance. Prior review records remain historical.

## Evidence by section

| Section | Check and interpretation |
|---|---|
| 9.1 | Compare equivalents at one date using a stated periodic rate. Discounting alone does not measure inflation. |
| 9.2 | Keep individual events and compare the four period totals, including the empty period. |
| 9.3 | Check principal plus linear interest and the 90/360 fraction. |
| 9.4 | Contrast repeated growth on accumulated balances with interest on original principal. |
| 9.5 | Discount a future payment using the matching periodic horizon. |
| 9.6 | Accumulate forward and check direction against 9.5. |
| 9.7 | Check reciprocal factors. Negative rates can produce factors above one. |
| 9.8 | Value each signed flow at the same date before adding. |
| 9.9 | Include dated acquisition cost once and interpret surplus at the valuation date. |
| 9.10 | Distinguish annual nominal quotes from realized annual compounding under the model. |
| 9.11 | Match periodic rate and period count to frequency. |
| 9.12 | Compare exponential accumulation with discrete growth at equivalent rates. |
| 9.13 | Inspect same-sign balances, short horizons and range handling. |
| 9.14 | Check logarithmic time and distinguish fractional time from a whole credit date. |
| 9.15 | Verify signed NPV and implied nominal rates against rational powers. |
| 9.16 | Reverse event order, compare each audit row, and exercise CSV and JSON tests. |
| 9.17 | Run 20 exercise tests and compare selected rounded answers and schedule data. |

## Reproduction

From Book 1 run Python on qa/book1-audit/tvm_review.py, tvm_checks.py, ch09_checks.py and ch09_record.py in order. The first two refresh working logs and tracker fields. The last requires matching manuscript hashes. Regenerate editorial_queue.py in a full checkout.

- [Suite log](ch09_suites.log) · 152 tests passed and 17 strict mypy checks passed. All listings converted with Pandoc.
- [Benchmarks](ch09_benchmarks.csv) · 659 selected checks including numerical results, exceptions and answer text.
- [Independent script](ch09_checks.py) and [result](ch09_checks.log) · 1,600 comparisons using exact rational reference powers on 100 deterministic schedules. Relative tolerance 1e-12 and absolute tolerance 1e-9. Binary float comparisons do not validate ledger rounding.
- [Source register](ch09_sources.tsv) · 14 pages retrieved. California BOE lessons 2 and 3 support forward and present worth. OpenStax Finance 8.4 distinguishes stated and effective rates and 16.2 compares discounted inflows and outflows. Python math documents small-argument logarithms and exponentials. Retrieval does not establish sentence-level attribution or permissions.

Independent mathematical and editorial acceptance, rights, cross-platform checks, full regression and approval remain open. Continue with Chapter 10.
