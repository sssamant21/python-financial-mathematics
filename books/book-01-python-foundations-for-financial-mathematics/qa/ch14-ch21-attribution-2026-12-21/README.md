# Chapters 14–21 — selected claim attribution and draft-status reconciliation

Date: 2026-12-21. Baseline: `c6ff0772c1b260cc7d9430e18cb6a0099b8068aa`. All 127 numbered sections included in the selected-claim crosswalk. This is scoped assistant editorial/source review; it is not independent review, legal clearance, source-vendor validation, or release acceptance. Earlier exact-source/lab evidence is indexed separately in [validation tracker](../VALIDATION-TRACKER.md) and [lab/answer tracker](../LAB-ANSWER-TRACKER.md).

## Source register

The linked public passages were inspected for the specific concepts listed, not imported as manuscript text. Existing API references and internal cross-references remain; they support software or repository contracts, not general mathematical proofs. The SEC introduction is general context only. Sources listed with specific section identifiers are for those claims alone. Penn State sampling/probability pages returned search excerpts but direct retrieval failed; no inspected-passage claim is made for those pages.

- **P:** [OpenStax Introductory Statistics 2e §3.3, probability rules](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability)
- **B:** [Pishro-Nik, Introduction to Probability, §1.4.3, Bayes’ rule](https://www.probabilitycourse.com/chapter1/1_4_3_bayes_rule.php)
- **D:** [OpenStax Introductory Statistics 2e Ch. 4 formula review, discrete moments and binomial model](https://openstax.org/books/introductory-statistics-2e/pages/4-formula-review)
- **C:** [OpenStax Introductory Statistics 2e Ch. 5, continuous uniform and exponential models](https://openstax.org/books/introductory-statistics-2e/pages/5-key-terms)
- **N:** [OpenStax Introductory Statistics 2e Ch. 6, normal model and standardization](https://openstax.org/books/introductory-statistics-2e/pages/6-key-terms)
- **K:** [Pishro-Nik, Introduction to Probability, §5.3.1, covariance and correlation](https://www.probabilitycourse.com/chapter5/5_3_1_covariance_correlation.php)
- **S:** [OpenStax Introductory Statistics 2e §1.2, sampling and bias](https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling)
- **CLT:** [OpenStax Introductory Statistics 2e §7.1, sampling means and standard error](https://openstax.org/books/introductory-statistics-2e/pages/7-1-the-central-limit-theorem-for-sample-means-averages)
- **L:** [NIST Engineering Statistics Handbook §1.3.5.1, location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm)
- **V:** [NIST Engineering Statistics Handbook §1.3.5.6, sample variance and scale](https://itl.nist.gov/div898/handbook/eda/section3/eda356.htm)
- **SK:** [NIST Engineering Statistics Handbook §1.3.5.11, skewness and kurtosis conventions](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm)
- **CI:** [NIST Engineering Statistics Handbook §7.1.4, interval interpretation](https://www.itl.nist.gov/div898/handbook/prc/section1/prc14.htm)
- **WI:** [NIST Engineering Statistics Handbook §7.2.4.1, Wilson proportion intervals](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
- **H:** [OpenStax Introductory Statistics 2e Ch. 9, testing error probabilities](https://openstax.org/books/introductory-statistics-2e/pages/9-formula-review)
- **R:** [OpenStax Introductory Statistics 2e §12.3, least-squares line](https://openstax.org/books/introductory-statistics-2e/pages/12-3-the-regression-equation)
- **Q:** [NumPy quantile, method conventions](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html?highlight=numpy+percentile)
- **PORT:** [Eric Zivot, Introduction to Portfolio Theory, §§1.1–1.2, mean–variance equations](https://faculty.washington.edu/ezivot/econ424/introductionPortfolioTheory.pdf#page=4)
- **ROOT:** [Driscoll and Braun, Fundamentals of Numerical Computation, scalar root problem](https://fncbook.com/rootproblem/)
- **NEW:** [Driscoll and Braun, Fundamentals of Numerical Computation, Newton iteration](https://fncbook.com/newton/)
- **STAB:** [Driscoll and Braun, Fundamentals of Numerical Computation, numerical stability](https://fncbook.com/stability/)
- **INT:** [Driscoll and Braun, Fundamentals of Numerical Computation, numerical integration](https://fncbook.com/integration/)
- **PL:** [Driscoll and Braun, Fundamentals of Numerical Computation, piecewise linear interpolation](https://fncbook.com/pwlin/)
- **CONV:** [Boyd and Vandenberghe, Convex Optimization lecture slides, convex optimization problems](https://web.stanford.edu/~boyd/cvxbook/bv_cvxslides.pdf#page=97)
- **MC:** [Leonid Kogan, MIT 15.450 Analytics of Finance, Lecture 3, Monte Carlo estimation](https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/4fa033082ff5ee58722a67fe81f0dce7_MIT15_450F10_lec03.pdf#page=4)
- **GBM:** [Leonid Kogan, MIT 15.450 Analytics of Finance, Lecture 2, geometric Brownian motion](https://www.ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/0d1260b891a96241316d883d4f5bfaec_MIT15_450F10_lec02.pdf#page=36)
- **RNG:** [Python 3.12 random, generator state and reproducibility](https://docs.python.org/3.12/library/random.html?highlight=random)
- **STAT:** [Python 3.12 statistics, descriptive statistics API](https://docs.python.org/3.12/library/statistics.html)
- **MATH:** [Python 3.12 math, finite checks, stable elementary functions and tolerances](https://docs.python.org/3.12/library/math.html)
- **DEC:** [Python 3.12 decimal, arithmetic contexts and rounding](https://docs.python.org/3.12/library/decimal.html)
- **FP:** [Python 3.12 floating-point tutorial, representation limits](https://docs.python.org/3.12/tutorial/floatingpoint.html)
- **TEST:** [Python 3.12 unittest, test assertions and suites](https://docs.python.org/3.12/library/unittest.html)
- **CSV:** [Python 3.12 csv, reader/writer and dialect contract](https://docs.python.org/3.12/library/csv.html)
- **JSON:** [Python 3.12 json, parsing and representation constraints](https://docs.python.org/3.12/library/json.html)
- **DT:** [Python 3.12 datetime, aware and naive timestamps](https://docs.python.org/3.12/library/datetime.html)
- **HASH:** [Python 3.12 hashlib, digest interfaces](https://docs.python.org/3.12/library/hashlib.html)
- **HTTP:** [RFC 9110, HTTP semantics](https://www.rfc-editor.org/info/rfc9110/)
- **LEAK:** [scikit-learn common pitfalls, data leakage](https://scikit-learn.org/stable/common_pitfalls)
- **PACK:** [Python Packaging User Guide, packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/?highlight=pyproject.toml)
- **TIME:** [Python 3.12 time, performance counter](https://docs.python.org/3.12/library/time.html)
- **FED:** [Federal Reserve SR 26-2, April 17, 2026, scope and supersession](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm)
- **INTERNAL:** repository-specific design/navigation, no separate external source asserted.

## Section crosswalk

Each row states selected claims and limits. Existing detailed source tests and supplemental oracles remain separate.

### Chapter 14

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [14.01](../../chapter-14/14.01-why-probability-matters-in-finance.md) | Probability-weighted expectation and event risk; finance applications are synthetic. | D, P |
| [14.02](../../chapter-14/14.02-sample-spaces-and-events.md) | Union/intersection, disjoint events and complement by exhaustive finite partition. | P |
| [14.03](../../chapter-14/14.03-probability-rules.md) | Addition and multiplication, conditioning and Bayes; denominator must be positive. | P, B |
| [14.04](../../chapter-14/14.04-conditional-probability.md) | Conditional ratio and posterior via total probability; zero conditioning mass excluded. | P, B |
| [14.05](../../chapter-14/14.05-independence.md) | Product rule under independence; zero covariance does not establish independence. | P, K |
| [14.06](../../chapter-14/14.06-random-variables.md) | Discrete moments and continuous normal variable; variable versus realized outcome. | D, N |
| [14.07](../../chapter-14/14.07-discrete-random-variables.md) | Weighted mass and moments; binomial assumptions. | D |
| [14.08](../../chapter-14/14.08-continuous-random-variables.md) | Density versus interval mass; uniform and exponential laws, normal standardization. | C, N |
| [14.09](../../chapter-14/14.09-expected-value.md) | Probability-weighted sum; source examples derived from normalized weights. | D |
| [14.10](../../chapter-14/14.10-variance-and-standard-deviation.md) | Centered second moment and root; variance of weighted sum includes covariance. | D, K |
| [14.11](../../chapter-14/14.11-covariance-and-correlation.md) | Covariance bilinearity and correlation normalization; independent is stronger than uncorrelated. | K |
| [14.12](../../chapter-14/14.12-common-probability-distributions.md) | Bernoulli/binomial, uniform/exponential and normal parameter scopes. | D, C, N |
| [14.13](../../chapter-14/14.13-normal-distribution.md) | Standardize by positive SD; extreme-tail numerics separately F165. | N |
| [14.14](../../chapter-14/14.14-sampling-with-python.md) | Sampling bias, sample design and generator interface; no independent draw certification. | S, RNG |
| [14.15](../../chapter-14/14.15-random-number-generation-and-reproducibility.md) | Local seeded generators, version and state caveats. | RNG |
| [14.16](../../chapter-14/14.16-chapter-project-financial-probability-simulator.md) | Scenario moments and reproducible generator calls; project acceptance in earlier QA. | D, RNG |
| [14.17](../../chapter-14/14.17-exercises-and-applied-problems.md) | Selected probability rules and moments in exercises; earlier answer evidence. | P, D, K |

### Chapter 15

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [15.01](../../chapter-15/15.01-descriptive-statistics.md) | Location and dispersion; dataset description differs from model inference. | L, V |
| [15.02](../../chapter-15/15.02-mean-median-and-quantiles.md) | Mean/median and explicitly chosen quantile method, no universal sample percentile definition. | L, Q |
| [15.03](../../chapter-15/15.03-variance-and-standard-deviation.md) | Sample denominator n−1, population denominator n; volatility estimate assumptions. | V, STAT |
| [15.04](../../chapter-15/15.04-skewness-and-kurtosis.md) | Skewness and excess versus ordinary kurtosis; bias/denominator convention explicit. | SK |
| [15.05](../../chapter-15/15.05-covariance.md) | Covariance of paired variables; sample divisor is local policy. | K |
| [15.06](../../chapter-15/15.06-correlation.md) | Pearson normalization and zero-variance restriction; rank method has separate API reference. | K |
| [15.07](../../chapter-15/15.07-sampling-and-estimation.md) | Sampling design and iid mean SE; finite-population factor separately derived below. | S, CLT |
| [15.08](../../chapter-15/15.08-confidence-intervals.md) | Frequentist interval interpretation and Wilson proportions; assumptions matter. | CI, WI |
| [15.09](../../chapter-15/15.09-hypothesis-testing-foundations.md) | Type I/II error and decision framework; p-value is conditional on null, not its probability. | H |
| [15.10](../../chapter-15/15.10-linear-regression.md) | Least-squares residual criterion; fitted relationship does not establish causation. | R |
| [15.11](../../chapter-15/15.11-financial-return-statistics.md) | Return dispersion and sample denominator; scaling conditional on dependence assumptions. | V |
| [15.12](../../chapter-15/15.12-rolling-statistics.md) | Location and dispersion applied to a window; exact pandas behavior and window boundaries in earlier QA. | L, V |
| [15.13](../../chapter-15/15.13-statistical-pitfalls-in-financial-data.md) | Selection bias and separating future/held-out information; finance-specific examples local. | S, LEAK |
| [15.14](../../chapter-15/15.14-chapter-project-financial-statistical-analysis-toolkit.md) | Summary-statistics policy and API; project checks separate. | L, V, STAT |
| [15.15](../../chapter-15/15.15-exercises-and-applied-problems.md) | Selected inference, regression and correlation exercise assumptions. | CI, R, K |

### Chapter 16

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [16.01](../../chapter-16/16.01-portfolio-fundamentals.md) | Portfolio weights, expected return and covariance risk in a mean–variance framework. | PORT |
| [16.02](../../chapter-16/16.02-portfolio-weights.md) | Budget constraint; position-to-weight normalization is a local contract. | PORT |
| [16.03](../../chapter-16/16.03-portfolio-return.md) | Weighted one-period asset returns; external cash flows excluded by local model. | PORT |
| [16.04](../../chapter-16/16.04-expected-portfolio-return.md) | Linear weighted expected return; scenario probability moments. | PORT, D |
| [16.05](../../chapter-16/16.05-covariance-matrices.md) | Covariance matrix entries and symmetry; definiteness checked in prior numerical QA. | PORT, K |
| [16.06](../../chapter-16/16.06-portfolio-variance.md) | Quadratic portfolio variance includes cross terms. | PORT, K |
| [16.07](../../chapter-16/16.07-portfolio-volatility.md) | Volatility as square root of portfolio variance. | PORT |
| [16.08](../../chapter-16/16.08-diversification.md) | Imperfect correlation and diversification; no universal loss guarantee. | PORT, K |
| [16.09](../../chapter-16/16.09-two-asset-portfolios.md) | Two-asset variance expression and minimum-variance constrained example. | PORT |
| [16.10](../../chapter-16/16.10-multi-asset-portfolios.md) | Matrix-form risk for many assets; ordering is local contract. | PORT |
| [16.11](../../chapter-16/16.11-correlation-and-diversification.md) | Correlation effects holding weights and marginal volatilities fixed. | PORT, K |
| [16.12](../../chapter-16/16.12-efficient-portfolio-concepts.md) | Mean–variance efficient set and constraints; no arbitrary nonconvex global optimum guarantee. | PORT, CONV |
| [16.13](../../chapter-16/16.13-portfolio-constraints.md) | Budget/long-only constraints and feasible optimization. | PORT, CONV |
| [16.14](../../chapter-16/16.14-rebalancing-mathematics.md) | Weight arithmetic before/after rebalancing; fees and turnover conventions local. | PORT |
| [16.15](../../chapter-16/16.15-chapter-project-portfolio-risk-and-return-engine.md) | Weighted return and covariance-risk identities underpin project. | PORT, K |
| [16.16](../../chapter-16/16.16-exercises-and-applied-problems.md) | Selected weighted mean, variance and diversification applied answers. | PORT, K |

### Chapter 17

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [17.01](../../chapter-17/17.01-why-numerical-methods-are-needed.md) | Root and quadrature problems as separate numerical tasks. | ROOT, INT |
| [17.02](../../chapter-17/17.02-closed-form-vs-numerical-solutions.md) | Numerical solution versus explicit formula; approximation error must be assessed. | ROOT, INT |
| [17.03](../../chapter-17/17.03-numerical-root-finding.md) | Root equation and Newton local iteration; bracket assumptions separately enforced. | ROOT, NEW |
| [17.04](../../chapter-17/17.04-solving-yield-and-irr-problems.md) | Yield/IRR are selected roots, not guaranteed unique for arbitrary flows. | ROOT |
| [17.05](../../chapter-17/17.05-optimization-fundamentals.md) | Convex optimization assumptions; local optimum need not be global outside them. | CONV |
| [17.06](../../chapter-17/17.06-constrained-optimization.md) | Constrained feasible set and objective; solver success not feasibility proof. | CONV |
| [17.07](../../chapter-17/17.07-portfolio-optimization.md) | Convex quadratic portfolio risk under model and constraint assumptions. | CONV, PORT |
| [17.08](../../chapter-17/17.08-numerical-integration.md) | Quadrature approximation, normal density; direct F165 tail calculation separate. | INT, N |
| [17.09](../../chapter-17/17.09-interpolation.md) | Piecewise linear interpolation; extrapolation and monotone spline policies separate. | PL |
| [17.10](../../chapter-17/17.10-curve-construction-concepts.md) | Interpolation and bootstrapping root equations; curve convention local. | PL, ROOT |
| [17.11](../../chapter-17/17.11-numerical-stability.md) | Sensitivity and numerical stability distinct; finite arithmetic limitations. | STAB, FP |
| [17.12](../../chapter-17/17.12-convergence-and-error.md) | Convergence/error depend on method and assumptions, not a fixed iteration promise. | NEW, STAB, INT |
| [17.13](../../chapter-17/17.13-validation-of-numerical-results.md) | Residual versus conditioning; independent validation and tolerances local. | ROOT, STAB |
| [17.14](../../chapter-17/17.14-chapter-project-financial-numerical-solver.md) | Root/integration project scope, exact-source and supplemental verification separate. | ROOT, INT |
| [17.15](../../chapter-17/17.15-exercises-and-applied-problems.md) | Selected numerical method concepts and constraints in exercises. | ROOT, INT, CONV |

### Chapter 18

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [18.01](../../chapter-18/18.01-simulation-fundamentals.md) | Estimating an expectation via repeated model draws. | MC |
| [18.02](../../chapter-18/18.02-random-number-generators.md) | Pseudorandom generator state, seeded streams and security distinction. | RNG |
| [18.03](../../chapter-18/18.03-reproducible-simulation.md) | Replay and configuration digest; not proof of statistical independence. | RNG, HASH |
| [18.04](../../chapter-18/18.04-simulating-financial-outcomes.md) | Scenario expectation, sample-average estimator and sampling error. | D, MC |
| [18.05](../../chapter-18/18.05-return-simulations.md) | Normal-return assumptions, simulated moment estimates; signed-return support local. | N, MC |
| [18.06](../../chapter-18/18.06-price-path-simulation.md) | Log-price drift correction and Brownian increments, positivity model conditions. | GBM |
| [18.07](../../chapter-18/18.07-scenario-analysis.md) | Scenario/model distinction; deterministic stress is not an estimated probability. | MC |
| [18.08](../../chapter-18/18.08-monte-carlo-estimation.md) | Sample-mean estimator and standard-error scaling under iid finite variance. | MC, CLT |
| [18.09](../../chapter-18/18.09-convergence.md) | Asymptotic convergence, no monotone improvement guarantee. | MC, CLT |
| [18.10](../../chapter-18/18.10-confidence-and-simulation-error.md) | Mean/proportion uncertainty intervals and sampling assumptions. | CI, WI, MC |
| [18.11](../../chapter-18/18.11-portfolio-simulation.md) | Joint portfolio moments and simulated weighted return; sample replay distinct. | PORT, K, MC |
| [18.12](../../chapter-18/18.12-risk-simulation.md) | Quantile definition and estimator method; ES atom/tail allocation source already present, F185 scoped conversion. | Q |
| [18.13](../../chapter-18/18.13-computational-performance.md) | Monotonic performance counter and replay; timing is environment-specific. | TIME, RNG |
| [18.14](../../chapter-18/18.14-chapter-project-monte-carlo-financial-simulator.md) | Monte Carlo, portfolio mean–variance and model assumptions; project tests separately. | MC, PORT |
| [18.15](../../chapter-18/18.15-exercises-and-applied-problems.md) | Selected convergence and uncertainty exercises; no nominal coverage certification. | MC, CI |

### Chapter 19

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [19.01](../../chapter-19/19.01-financial-data-sources-and-formats.md) | Delimited data/date API definitions; source rights and vendor contracts distinct. | CSV, DT |
| [19.02](../../chapter-19/19.02-csv-and-text-data.md) | Dialect and explicit numerical parsing; no universal dialect or coercion policy. | CSV, DEC |
| [19.03](../../chapter-19/19.03-json-data.md) | Decode and digest interfaces; nonfinite and duplicate-key rejection local. | JSON, DEC, HASH |
| [19.04](../../chapter-19/19.04-excel-data.md) | Date/numeric normalization; existing openpyxl refs and serialized workbook QA cover workbook contract. | DT, DEC |
| [19.05](../../chapter-19/19.05-apis-and-financial-data.md) | HTTP method/status semantics, mocked response decoding; no live service verification. | HTTP, JSON |
| [19.06](../../chapter-19/19.06-parsing-and-validation.md) | Parse versus validate; exact schema and quarantine logic local. | DT, DEC, CSV |
| [19.07](../../chapter-19/19.07-schema-and-data-types.md) | Type and scale policies; schema enforcement local, not Parquet implementation certification. | DEC, DT |
| [19.08](../../chapter-19/19.08-missing-and-invalid-values.md) | Nonfinite values distinct from missing inputs; rejection/imputation design local. | DEC, MATH |
| [19.09](../../chapter-19/19.09-date-and-timestamp-normalization.md) | Aware/naive distinctions and UTC conversion; DST policy local. | DT |
| [19.10](../../chapter-19/19.10-currency-and-unit-normalization.md) | Decimal rounding and explicit unit/currency labels; rate source contract local. | DEC |
| [19.11](../../chapter-19/19.11-data-quality-checks.md) | Finite/temporal checks; quarantine and uniqueness policy local. | DEC, DT |
| [19.12](../../chapter-19/19.12-reproducible-data-pipelines.md) | Stable encoding/digest boundary; content hash is not authenticity. | HASH, JSON |
| [19.13](../../chapter-19/19.13-avoiding-look-ahead-and-data-leakage.md) | Future/held-out information exclusion; point-in-time join depends on availability date. | LEAK, DT |
| [19.14](../../chapter-19/19.14-chapter-project-financial-data-pipeline.md) | Deterministic synthetic pipeline and manifest; source interfaces local. | HASH, JSON, DT |
| [19.15](../../chapter-19/19.15-exercises-and-applied-problems.md) | Selected parsing and normalization exercises; synthetic fixtures only. | CSV, JSON, DT |

### Chapter 20

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [20.01](../../chapter-20/20.01-why-financial-code-must-be-tested.md) | Tests and binary floating-point limits; passing tests are evidence within scope. | TEST, FP |
| [20.02](../../chapter-20/20.02-assertions-and-known-value-tests.md) | Known values and tolerance checks; Python assert not a production input guard. | TEST, MATH |
| [20.03](../../chapter-20/20.03-unit-testing.md) | Test-case assertions and suite behavior. | TEST |
| [20.04](../../chapter-20/20.04-boundary-and-edge-cases.md) | Boundary and tolerance cases; meaningful source contracts local. | MATH, FP, TEST |
| [20.05](../../chapter-20/20.05-testing-floating-point-results.md) | Binary representation and relative/absolute tolerance. | FP, MATH |
| [20.06](../../chapter-20/20.06-testing-decimal-calculations.md) | Decimal arithmetic context, explicit rounding and comparison. | DEC, TEST |
| [20.07](../../chapter-20/20.07-financial-invariants.md) | Executable arithmetic invariants; financial identities local and earlier chapters. | TEST, MATH |
| [20.08](../../chapter-20/20.08-input-validation.md) | Finiteness and representation guards; exceptions/transactionality local. | MATH, DEC |
| [20.09](../../chapter-20/20.09-exception-handling.md) | Exception assertions; exception taxonomy existing Python source ref. | TEST |
| [20.10](../../chapter-20/20.10-logging.md) | assertLogs scope; existing Python logging docs identify logging API. | TEST |
| [20.11](../../chapter-20/20.11-type-hints.md) | Decimal arithmetic distinct from annotation; typing docs already listed, no runtime enforcement guarantee. | DEC |
| [20.12](../../chapter-20/20.12-documentation.md) | Docstring contracts versus test evidence; documentation convention local. | TEST |
| [20.13](../../chapter-20/20.13-reproducibility.md) | Reproducibility metadata and environment differences. | HASH, RNG, FP |
| [20.14](../../chapter-20/20.14-model-validation-vs-software-validation.md) | Current SR26-2 supersession and banking scope; model validation is distinct from software tests. | FED, TEST |
| [20.15](../../chapter-20/20.15-chapter-project-production-quality-financial-library.md) | Library test framework and numerical guards; production label educational. | TEST, FP, MATH |
| [20.16](../../chapter-20/20.16-exercises-and-applied-problems.md) | Selected unit-test and Decimal exercises; earlier recorded actual commands. | TEST, DEC |

### Chapter 21

| Section | Selected claim and scope | Source keys |
|---|---|---|
| [21.01](../../chapter-21/21.01-capstone-architecture.md) | Architecture uses numerical and software contracts; capstone design local. | TEST, FP |
| [21.02](../../chapter-21/21.02-requirements-and-assumptions.md) | Requirements/assumptions and model versus software scope; regulatory guidance background only. | TEST, FED |
| [21.03](../../chapter-21/21.03-project-structure.md) | Package structure/build and test discovery; actual installed-wheel evidence separate. | PACK, TEST |
| [21.04](../../chapter-21/21.04-numerical-and-decimal-policies.md) | Numerical representation, local context and tolerances. | DEC, FP, MATH |
| [21.05](../../chapter-21/21.05-time-value-of-money-module.md) | Stable elementary functions; TVM models in Ch. 9. | MATH, FP |
| [21.06](../../chapter-21/21.06-cash-flow-module.md) | Accurate sums and cancellation; discounted cash-flow models Ch. 10. | MATH, FP |
| [21.07](../../chapter-21/21.07-loan-module.md) | log1p/expm1 domain and precision; amortization models Ch. 11. | MATH |
| [21.08](../../chapter-21/21.08-bond-module.md) | Numerical yield solver conditions; fixed-income conventions Ch. 12. | MATH, ROOT |
| [21.09](../../chapter-21/21.09-return-and-performance-module.md) | Arithmetic representation and tolerance; return/reporting basis in Ch. 13. | MATH, FP |
| [21.10](../../chapter-21/21.10-portfolio-module.md) | Model return/variance and accurate summation; Ch. 16. | PORT, MATH |
| [21.11](../../chapter-21/21.11-statistical-module.md) | Sample dispersion and statistical API; Ch. 15. | STAT, V |
| [21.12](../../chapter-21/21.12-simulation-module.md) | Seeded model sampling and estimator scope; Ch. 18. | RNG, MC |
| [21.13](../../chapter-21/21.13-data-validation-layer.md) | Aware dates and finiteness checks; Ch. 19. | DT, MATH |
| [21.14](../../chapter-21/21.14-visualization-layer.md) | Timestamp normalization prior to charts; Matplotlib refs and F253 render QA separate. | DT |
| [21.15](../../chapter-21/21.15-testing-and-verification.md) | Unit-test scope and representation; model validation Ch. 20. | TEST, FP |
| [21.16](../../chapter-21/21.16-documentation-and-reproducibility.md) | Digest, encoding and generator metadata; not portable bitwise guarantee. | HASH, JSON, RNG |
| [21.17](../../chapter-21/21.17-final-integrated-case-study.md) | Integrated case is repository-defined; linked module contracts and F32/F185/F209 evidence, no external authority implied. | INTERNAL |
| [21.18](../../chapter-21/21.18-further-study-and-transition-to-book-2.md) | Transition/navigation is repository-defined; Book 2 link and Book 1 scope, no external approval implied. | INTERNAL |

## Independent finite-population derivation

For a population of N fixed values with variance S² defined using N−1, let Iᵢ indicate inclusion in a simple random sample of size n. E[Iᵢ]=n/N and E[IᵢIⱼ]=n(n−1)/(N(N−1)) for i≠j. Substitution into the variance of the sample mean gives (1−n/N)S²/n. The usual sample variance s² with denominator n−1 is unbiased for S² under this sampling design; substituting defines the estimated SE in 15.07. Enumerated verification in the attached checker uses all size-two, size-three and census samples from four fixed values (six, four and one combinations respectively). Exact variances are 59/12, 59/36 and 0. The unmodified exact-source sampling reference was extracted and run at each pin: 12 existing methods passed both times; the independently enumerated variance agrees with the mean squared corrected source SE in all three cases at each pin. The enumeration is supplemental; no new historical methods are counted.

## Draft status and evidence boundaries

Obsolete statements placing all QA after manuscript completion are replaced with references to the actual recorded scoped work; learner instructions remain instructions. No historical logs were rewritten. The chapter indexes provide direct navigation to this crosswalk. Existing chapter-specific runtime, mathematical and lab evidence is not recounted as new methods or workflows. F28 and independent review remain explicitly deferred per [release scope](../RELEASE-SCOPE.md); F32/F209 and source/model scope limits remain in the main tracker. External provider availability, every claim and rights/permissions, and the final publication artifact and acceptance are not certified.

## Actual results

- 127/127 baseline and candidate section blobs verified. 73 sections received 122 additional theory reference occurrences. 179 baseline obsolete postponement notices matched the explicit scan; zero remain on corrected numbered sections (separate header/body/learner wording changes are recorded in the manifest). Eight chapter indexes link to their exact section crosswalk.
- All 375 fenced blocks in the numbered sections were byte-identical. Only prose, references and navigation changed. No numerical listing defects were found within this selected claim review.
- Whole-book pinned GFM/HTML5 audit: 358 documents, 7,968 headings/IDs, 688 tables, 1,198 local links, 401 distinct external URLs inventoried; 1,159 standalone Python fences compiled and the two historical loop-body fragments compiled in context (1,161 total); zero findings and syntax candidates. URL inventory is not an assertion of external availability for every URL; the source register distinguishes the new directly inspected passages from earlier availability evidence. The full audit output is retained in [compressed JSON](static-full.json.gz).
- Baseline and candidate sampling runs are separate from prior whole-book runtime at the preceding commit. Because every manuscript code fence was unchanged and no other executable file changed except this new checker, the earlier 268 native suites/2,929 existing methods are carried as historical evidence rather than newly reported executions here.

Remaining: consolidate final publication-readiness decisions, including actual publication artifact rendering, F32/F209 external source/ordering scope, citation/rights and deferred-gate separation. User acceptance is separate from assistant checks.

## Reproduction

See [manifest](manifest.json), [checker](audit_claims.py), and [results](results.json). The checker verifies baseline and candidate file blobs, precise added references, whole-fence identity, and the independently enumerated finite-population formula. The full-book static audit is reported separately in [static summary](static-summary.json).
