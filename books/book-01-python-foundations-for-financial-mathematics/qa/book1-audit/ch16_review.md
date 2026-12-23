# Chapter 16 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch16_manifest.txt) identifies 16 reviewed sections based on 03ebef1. This pass covers selected portfolio formulas, financial examples, explanations, source claims and executable listings.

## Section 16.13 corrections

The proposal checker accepted weights [−0.01, 1.01] with a position tolerance of 0.01 despite the long-only scope. The budget screen also rejected two 49% caps with a one-percentage-point tolerance even though the checker accepted a 50/50 portfolio.

Both functions now relax each bound separately and limit effective positions to [0,1]. The budget screen tests whether the resulting interval of possible sums intersects the permitted budget range. It defaults to an exact budget. The proposal checker retains its 1e-10 budget tolerance. Use identical budget tolerances when comparing them. The bounds screen alone cannot certify group or turnover constraints. The general gross exposure and return helpers still permit signed exposures.

## Section evidence

| Section | Selected review |
|---|---|
| 16.1 | Check portfolio values, weights and asset order. |
| 16.2 | Distinguish unit budget from gross exposure. |
| 16.3 | Reconcile realized return with weighted asset returns. |
| 16.4 | Compare scenario-weighted expectation with the weighted vector of asset means. |
| 16.5 | Check covariance orientation and denominator against NumPy. |
| 16.6 | Evaluate the quadratic variance and component sum. |
| 16.7 | Compare volatility with sample portfolio returns and check risk contributions. |
| 16.8 | Reconcile diversification benefit, ratio and effective position count. |
| 16.9 | Check two-asset minimum variance across correlations including both endpoints. |
| 16.10 | Compare multi-asset moments and attribution with the engine and exercises. |
| 16.11 | Compare correlation matrices and portfolio volatility. |
| 16.12 | Check a 53-point grid, target filtering, minimum variance and nondominance. A discrete grid establishes only candidate-set efficiency. |
| 16.13 | Compare independent-bound feasibility with 400 linear programs. Recheck all 279 feasible solutions. |
| 16.14 | Compare proportional-cost rebalancing against an independent scalar root and reconcile the trade cash balance. |
| 16.15 | Check 100 synthetic three-asset histories, realized sample moments, component risk and volatility shocks. |
| 16.16 | Run the acceptance tests and check selected endowment, minimum-variance and drift case results. |

## Evidence and reproduction

From Book 1 run qa/book1-audit/portfolio_review.py, portfolio_checks.py, ch16_checks.py, ch16_replay.py and ch16_record.py in order. Environment used Python 3.12.16, mypy 2.5.0 visible to subprocesses, NumPy 2.3.5, SciPy 1.17.0 and Pandoc 3.1.11.1. The first two scripts refresh working logs and tracker fields. Run editorial_queue.py in a full checkout.

- [Suite log](ch16_suites.log) covers 192 passing tests and 16 strict checks. [Verbatim replay](ch16_replay.json) records hashes, stdout, stderr and exit codes for 17 Python blocks. These runs overlap the suite count.
- [Benchmarks](ch16_benchmarks.csv) record 267 checks. The [independent script](ch16_checks.py) and [results](ch16_checks.log) record 679 feasibility comparisons and 1,300 risk and rebalancing comparisons. Numeric tolerances are 1e-10 relative and 1e-11 absolute.
- [Source register](ch16_sources.tsv) maps 15 retrieved pages. The University of Washington portfolio material supports the two-asset covariance term. NumPy documents covariance orientation. Boyd and Vandenberghe discuss risk and return in portfolio optimization. CFA Institute covers rebalancing considerations. Retrieval does not establish complete attribution or rights clearance.

Independent mathematical and editorial acceptance, full regression, cross-platform testing and publication approval remain open.
