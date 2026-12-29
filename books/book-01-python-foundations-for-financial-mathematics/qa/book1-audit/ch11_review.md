# Chapter 11 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch11_manifest.txt) identifies 14 sections reviewed against 30c932c. This pass covers selected formulas, explanations, references, worked examples and executable listings.

## Payment allocation defect

Before the change, the 11.13 audit accepted a one-period loan with 100 principal and 10 interest when the 110 payment was labeled 5 scheduled and 105 extra. Both payment totals and the closing balance reconciled. But 5 of interest was incorrectly classified as extra principal. The audit now requires scheduled payment at least equal to interest and extra payment no greater than principal repaid. Equality is allowed because reported floats can hide a small difference. This is an internal consistency test for the fully amortizing model. Contract terms and servicing rules require separate checks.

## Evidence by section

| Section | Selected review |
|---|---|
| 11.1 | Match principal with present value of end-of-period payments under the Chapter 10 ordinary annuity convention. |
| 11.2 | Match the quoted nominal rate and term to periodic units. |
| 11.3 | Check equal installments, including the zero-rate limit. |
| 11.4 | Compare the solved payment against discounted unit receipts. |
| 11.5 | Compute interest on opening balance before allocating principal. |
| 11.6 | Reconcile remaining payments with balances immediately after payment. |
| 11.7 | Distinguish unrounded schedules from cent rounding and adjusted final payments. |
| 11.8 | Separate principal and interest from escrow and other housing costs. |
| 11.9 | Compare earlier and later prepayments, interest saved and capped final payments. |
| 11.10 | Compare refinancing with fees and residual debt at a common horizon. Lower installments alone do not establish savings. |
| 11.11 | Use net proceeds in the borrowing-cost equation. Distinguish annualized and effective yields from regulatory APR. |
| 11.12 | Execute both rounding demonstrations and the reference tests. |
| 11.13 | Check reported row components, payoff date and invalid allocations against the model above. |
| 11.14 | Run 12 reference tests and check selected quoted results, including mortgage payments and refinancing differences. |

## Reproduction

From Book 1, run the scripts in qa/book1-audit in order using Python 3.12.16 with mypy 2.5.0 visible to subprocesses and Pandoc 3.1.11.1 on PATH. Run loans_review.py, loans_checks.py, ch11_checks.py and ch11_record.py. The first two refresh working evidence and the tracker. The last checks manuscript hashes. Run editorial_queue.py in a full checkout.

- [Suite log](ch11_suites.log) records 168 tests, 14 strict mypy runs and two demonstrations. All passed.
- [Benchmark results](ch11_benchmarks.csv) record 346 checks.
- [Independent script](ch11_checks.py) and [output](ch11_checks.log) cover 128 schedules, 44,926 row comparisons and nine invalid allocations. The reference uses 80-digit Decimal arithmetic on the represented rates and sums discount factors directly. Relative tolerance is 1e-12 and absolute tolerance 1e-9. These are unrounded model comparisons.
- [Reference register](ch11_sources.tsv) records 13 pages retrieved. OpenStax Finance 8.3 supports payment decomposition. CFPB pages distinguish principal and interest from escrow, explain conditional prepayment penalties, and identify charges in loan estimates. Python documentation covers decimal arithmetic and binary representation. Retrieval does not establish complete attribution or rights clearance.

Independent acceptance, cross-platform execution, rights review, full regression and publication approval remain open.
