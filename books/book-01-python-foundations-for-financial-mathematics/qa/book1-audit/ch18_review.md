# Chapter 18 · Monte Carlo simulation for finance · 23 December 2026

**Scoped review based on 650dc21. Release on hold.** The [manifest](ch18_manifest.txt) identifies the reviewed texts. All 15 numbered sections have selected checks. Independent acceptance, platform validation, interactive accessibility and publication approval remain open. This pass does not certify every exercise, external source or market assumption.

## Why the risk example changed

Section 18.14 said ES and VaR were never the maximum possible loss. The project's equally weighted losses are −20, 0, 0 and 20. At 75% the nearest rank is three, so VaR is 0. The upper quarter contains only the 20 loss, so ES equals the maximum. At 50% the tail averages 0 and 20. At 90% both measures equal 20. The revised explanation, exercise 22 and regression test distinguish equality in this distribution from a general worst-case bound.

With seed 42 the 10,000 simulated values had mean 99.96, estimated mean SE 0.140605, and loss frequency 0.2481. Only 2,481 of the 2,500 observations in the upper quarter had loss 20. The rest had loss zero. This explains the empirical ES of 19.848 and VaR of 0. The model mean is 100 and its theoretical mean SE is √(200/10000). Neither SE describes quantile uncertainty.

## Evidence by section

| Section | Review and comparison |
|---|---|
| 18.1 | Corrected lab parameters and gross-return wording. Checked binary mean, loss sign and standard error. |
| 18.2 | Compared Bernoulli indicators and sample variance with a separate array calculation. Finite generator resolution limits rare-event sampling. |
| 18.3 | Checked replay, counts and manifest key order. Repeating a seed does not establish independent paths. |
| 18.4 | Reconstructed the three payoff regions from uniform draws. Checked fees and discounting in the stated single-period model. |
| 18.5 | Compared log draws, terminal values and the lognormal mean, including zero dispersion. |
| 18.6 | Rebuilt grid values from cumulative log increments. A sampled barrier touch is distinct from continuous monitoring. |
| 18.7 | Compared weighted profit, terminal value and loss probability with direct matrix products. Probabilities require a model. |
| 18.8 | Checked sample moments and discounting. The assumed probabilities alone do not establish market pricing. |
| 18.9 | Checked the theoretical square-root rate. Prefixes share data and realized errors may rise. |
| 18.10 | Compared Wilson endpoints with SciPy at zero, intermediate and all successes. Sample planning and executable minimum sizes differ. |
| 18.11 | Compared two-asset moments with 16.9 and matrix calculations including perfect dependence. |
| 18.12 | Compared loss conventions with 15.11 and tested discrete and fractional tails. |
| 18.13 | Checked streaming summaries, batch handling and 202,400,000 bytes of element storage. No speed guarantee. |
| 18.14 | Added the three-level risk test and corrected the stale test count. The signed normal outcome boundary F185 remains open. |
| 18.15 | Added five tests for count, support, seeded state frequencies, mean and sample SE. The exact counts depend on the generator and draw order. |

## Reproduction

From the Book 1 directory, run the following with trusted listings. The isolated runner changes HOME. Preserve the installed user package directory for mypy. The first attempt could not locate mypy. The full rerun used Python 3.12.16, mypy 2.5.0, NumPy 2.3.5, SciPy 1.17.0 and Pandoc 3.1.11.1.

~~~sh
export PYTHONUSERBASE=$(python -m site --user-base)
q=qa/book1-audit
python "$q/simulation_review.py"
python "$q/simulation_checks.py"
python "$q/ch18_record.py"
python "$q/ch18_replay.py"
python "$q/ch18_tail.py"
~~~

[Execution log](simulation.log) records 164 passing tests, 15 strict checks and HTML conversions. [Replay](ch18_replay.json) records 24 standalone blocks. [Benchmark results](simulation_checks.csv) contain 456 checks. [Tail results](ch18_tail.csv) contain 1,584 VaR/ES pairs across two implementations, eight samples and 99 levels. The [reference calculation](ch18_tail.py) replicates each observation 100 times to make every tested percentile cut integral. It compares signed gains, ties, constant losses, a singleton and mixed samples without using the chapter's fractional-weight calculation.

[Source map](ch18_sources.tsv) covers 25 retrieved pages. Selected comparisons include MIT lecture 3 on independent Monte Carlo draws, OpenStax 7.1 on standard errors, NIST 7.2.4.1 on Wilson intervals, Python random on the uniform draw range, NumPy inverted CDF quantiles and Acerbi and Tasche on discrete tail conventions. Retrieval alone does not verify every claim. No independent model calibration or production suitability review was performed.
