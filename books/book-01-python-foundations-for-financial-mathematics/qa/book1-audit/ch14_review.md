# Chapter 14 review · 23 December 2026

**Hold for independent acceptance.** The [manifest](ch14_manifest.txt) identifies 17 sections reviewed against 3f53584. Scope includes selected mathematical claims, financial examples, explanations, listings and source checks.

## Corrections

- **14.13.** For a probability of 0.5000000000000001 interpreted as decimal text, the previous standard normal quantile was about 3.479 × 10⁻¹⁶. The high-precision reference gives 2.507 × 10⁻¹⁶. Near the median the solver now compares the area from zero directly using erf. The outer region retains the smaller-tail approach. Tests check both sides of the median using the derivative of the inverse CDF at 0.5.
- **14.14 and 14.16.** For observations −0.10 and 0.30 the interpolated 25th percentile was approximately −6.94 × 10⁻¹⁸. The earlier calculation mixed decimal weights with exact binary float endpoints. Consistent conversion of the decimal text gives zero and agrees with 14.17. All three listings now exercise this case. This convention does not restore information lost before the inputs reached Python.

## Section evidence

| Section | Selected review |
|---|---|
| 14.1 | Check scenario masses and expected payoff. Distinguish model weights from measured frequencies. |
| 14.2 | Enumerate the Cartesian state space and event subsets. |
| 14.3 | Reconcile unions and intersections against direct counting. |
| 14.4 | Check conditional probabilities, total default probability 0.13 and posterior stress probability 5/13. |
| 14.5 | Compare independence with joint counts, including empty events. |
| 14.6 | Check mapped outcomes and distribution moments. |
| 14.7 | Check discrete probabilities and zero-weight support. |
| 14.8 | Review continuous probabilities as interval areas. |
| 14.9 | Compare expectation of the square with variance plus squared mean. |
| 14.10 | Reconcile weighted dispersion with direct sums. |
| 14.11 | Verify covariance and correlation including a nonlinear uncorrelated example. |
| 14.12 | Check binomial, Poisson and other reference distribution calculations. |
| 14.13 | Compare normal tails, narrow intervals, inverse probabilities and model loss quantiles. |
| 14.14 | Check linear interpolation, sample dispersion and resampling. |
| 14.15 | Replay seeded examples and compare paired shocks. |
| 14.16 | Reconcile exact moments, simulated default counts, bootstrap and sample summaries. |
| 14.17 | Run the acceptance lab and compare percentile, simulation and distribution results. |

## Reproduction and limits

From Book 1 run qa/book1-audit/probability_review.py, probability_checks.py, ch14_checks.py, ch14_replay.py and ch14_record.py in order. Environment used Python 3.12.16, mypy 2.5.0 visible to subprocesses, mpmath 1.3.0 and Pandoc 3.1.11.1. The working logs and tracker fields are refreshed by the first two scripts. Run editorial_queue.py in a full checkout.

- [Suite log](ch14_suites.log) records 204 tests, 17 strict checks and three deterministic demonstration replays. The demo harness adds a print to 14.14 for output comparison.
- [Verbatim replay](ch14_replay.json) records source hashes, stdout, stderr and exit codes for all 20 unmodified Python blocks. The [repository runner](ch14_runner.json) separately passed 17/17 using tools/chapter14_source_qa.py from the repository root. These results overlap the suite count. They do not certify Python 3.13 CI.
- [Benchmarks](ch14_benchmarks.csv) record 438 checks. The [independent script](ch14_checks.py) and [results](ch14_checks.log) cover 496 event checks, 46 comparisons against a 360-digit inverse error function and 1,515 rational interpolation comparisons. Relative tolerance is 2e-14 with exact zero required.
- [Reference register](ch14_sources.tsv) maps 17 retrieved pages. OpenStax covers probability rules, ProbabilityCourse covers Bayes and covariance, and Python documents pseudorandom reproducibility limits. Repeating a seeded sample does not validate a financial model or establish cross-version equality.

Full claim attribution, independent mathematical and editorial acceptance, rights clearance, cross-platform execution and release approval remain open.
