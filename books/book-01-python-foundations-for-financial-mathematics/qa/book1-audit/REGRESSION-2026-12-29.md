# Book 1 regression on 29 December 2026

The [tested manuscript](https://github.com/sssamant21/python-financial-mathematics/commit/092653c7818d75ce2556479ebc9a5173648c2573) is the Book 1 source for the [Pass 10 site](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e). This checkpoint updates QA evidence only. The [previous checkpoint](https://github.com/sssamant21/python-financial-mathematics/tree/092653c7818d75ce2556479ebc9a5173648c2573/books/book-01-python-foundations-for-financial-mathematics/qa/book1-audit) retains the original logs and results. Hold fields record historical approval gates. They do not describe the availability of the live site.

## Results

All 73 jobs passed after recovery. The [chapter totals](regression_by_chapter.csv) reconcile 322 sections and eight solutions companions, 3,049 suite executions and 7,038 benchmark records. Repeated executions count toward the suite total. The 45 selected foundation checks, six Chapter 2 report tests and 254 cross-chapter comparisons were checked separately. Chapter 21 also passed 171 installed-wheel tests in each of normal and optimized modes. These overlap the main suite.

Strict checks passed in 318 entries. Seven teaching sections intentionally trigger diagnostics and five contain no code. The 641 foundation listings included 636 ordinary exits and five expected exceptions. The two loop fragments in §2.10 require their supplied context. See the [current section tracker](sections.csv), [coverage mapping](unit_coverage_queue.csv) and [versions and job exits](regression_results.json).

## Recovery and reproduction

- Before running the suite, I matched the checkout tree to GitHub and refreshed the [section](sections.csv) and foundation hashes in disposable copies. The section tracker had 126 changed source hashes since the last regression.
- Section 17.14 now contains 13 tests, including the two-root bracket regression. The former count was 12. The verifier now checks both the named regression and the revised total of 3,049.
- In Chapter 18 the former manifest stopped the tail-risk job before calculation. The refreshed manifest allowed 1,584 VaR and expected-shortfall comparisons against replicated samples. The Chapter 19 manifest was also synchronized.
- Chapters 7 and 8 hit type-check timeouts under concurrent load. An initial isolated retry omitted the user package path for mypy. The final isolated runs of the affected Chapter 7, 8 and 17 jobs restored that path and allowed up to 360 seconds for each subprocess. They preserved the test bodies and strict settings. The combined record uses the successful exits. Unrelated chapter copies were aligned on the new §17.14 count before reconciliation.

Use a trusted checkout, a fresh output directory, the versions recorded in the JSON file and Pandoc. From the Book 1 root run the following in a disposable copy. The verifier writes local QA evidence.

```sh
python -B qa/book1-audit/regress_book1.py /tmp/book1-new
python -B qa/book1-audit/verify_regression.py /tmp/book1-new
```

The main run used Linux and Python 3.12.16. This checkpoint does not certify Windows behavior, platform-independent output or independent editorial approval.
