# Chapter 17 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch17_manifest.txt) identifies 15 reviewed sections based on c6247f8. This pass covers selected numerical claims, exercises, source comparisons and executable listings.

## Changes and evidence

The previous 17.15 demonstration printed NPV after a successful solver exit. It had no embedded tests or explicit residual acceptance decision. The revised example checks the final currency residual separately from the decimal rate tolerance. Eight tests cover one- and two-period roots, coupon repricing, separate brackets, an endpoint, invalid inputs, a currency limit and nonfinite residuals. The chapter harness now expects eight tests for this section. The benchmark calls the solver directly so importing the example no longer runs the demonstration.

The separate comparison script deliberately uses a loose rate tolerance of 0.01 for [−100, 60, 60] at scales 1, 10⁶ and 10¹². Brent's method reported convergence for all three. Each residual exceeded 10⁻⁸ currency units, and the acceptance check rejected all three. This illustrates why a method's stopping rule cannot establish pricing accuracy. The 17.15 implementation remains a short-stream classroom example. Section 17.14 retains the scaled objective and exact rational repricing.

## Section evidence

| Section | Selected review |
|---|---|
| 17.1 | Compare the computed IRR with the positive root of a quadratic. |
| 17.2 | Compare annuity formulas with sums including the zero-rate limit. |
| 17.3 | Check sign changes, rejected brackets and separate roots at 10% and 20%. |
| 17.4 | Reprice annual coupon bonds against 12.3 and check actual-day fractions. |
| 17.5 | Check bounded objectives and distinguish convergence from optimality. |
| 17.6 | Check caps, constraints and infeasible bounds. |
| 17.7 | Compare minimum variance with 16.9 and grid Sharpe results with an independent calculation. |
| 17.8 | Check normal tails and quadrature against analytic integrals. |
| 17.9 | Compare interpolation at knots and interior points. |
| 17.10 | Check discount factors, curve interpolation and repricing conventions. |
| 17.11 | Compare small changes, log-sum-exp and the log-return formula in 13.4. |
| 17.12 | Review bracket radius after rounding and trapezoidal error under refinement. |
| 17.13 | Check residuals, tolerances and portfolio variance. |
| 17.14 | Check scaled root finding, non-identifiability, finite one-basis-point shifts and residual decisions. |
| 17.15 | Check worked examples including alternative IRRs, covariance effects, coupon prices and quadrature. |

## Reproduction and limits

From Book 1 run qa/book1-audit/numerics_review.py, numerics_checks.py, ch17_checks.py, ch17_replay.py and ch17_record.py in order. Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, Pandoc 3.1.11.1, mypy 2.5.0, scipy-stubs 1.17.0.0, optype 0.15.0 and numpy-typing-compat 20261209.2.6. Ensure the subprocesses can import the typing dependencies. Regenerate editorial_queue.py in a full checkout.

- [Suite log](ch17_suites.log) records 168 passing tests and 15 strict mypy passes. [Verbatim replay](ch17_replay.json) includes all 31 Python blocks with source hashes, stdout, stderr and exit status. These runs overlap the suite count.
- [Benchmarks](ch17_benchmarks.csv) record 304 checks. The [independent script](ch17_checks.py) and [output](ch17_checks.log) cover 540 root and sensitivity comparisons on 108 streams, nine convergence and acceptance comparisons, two variance checks, 12 integration checks and five coupon checks. The reference uses 80-digit Decimal backward valuation with relative tolerance 2e-11 and absolute tolerance 2e-12.
- [Source register](ch17_sources.tsv) maps 31 distinct base URLs retrieved after removing fragments. SciPy documents continuity and sign requirements for Brent bracketing, absolute error estimates for quadrature and stopping criteria for SLSQP. Source retrieval does not establish comprehensive attribution or rights clearance.

Independent acceptance, full regression, cross-platform testing and approval remain open.
