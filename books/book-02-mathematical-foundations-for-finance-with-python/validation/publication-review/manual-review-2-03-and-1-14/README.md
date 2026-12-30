# Manual editorial review of Book 1 Section 2.3 and Book 2 Section 1.14

Following the [previous review](../manual-review-2-02-and-1-13/README.md), 30 of 537 sections have received a manual reading. The project walkthrough counts as part of Section 1.14.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 16 of 322 | 306 | 2.4 Modeling Financial Decision Rules |
| Mathematical Foundations for Finance with Python | 14 of 215 | 201 | 1.15 Exercises and Applied Problems |

## Changes

Book 1 now supplies the inputs needed to run each example independently. The revised examples show how a chain selects one label, how separate tests can set both flags, and why a missing rate differs from zero. The balance example uses the same labels as its decision table.

Book 2 now explains the [Python 3.11 requirement](https://docs.python.org/3/library/typing.html#typing.Never), the sample data location, and the exit codes. The walkthrough distinguishes a calculation error from a reserve breach and shows how changing the accrual convention alone affects the result. The deliberately incorrect sample records remain intact.

The [editorial log](changes.csv) covers 44 Book 1 lines, 54 project lines and 18 walkthrough lines. The [code log](snippets.csv) covers 17 revised examples. The [inventory](pages.csv) records Git blob identifiers for each manuscript and HTML page.

## Validation

- [Reproducible checks](review_checks.py) passed on Linux with Python 3.12. They cover all 18 examples in fresh namespaces, threshold and missing-value tests, all six challenges, the exact sample output and 131 toolkit acceptance checks. The mixed batch intentionally exits with code 1 after four passes, two failures and two invalid cases.
- The local site contained 602 HTML pages, 18,516 math elements and 14,997 internal references. No broken internal targets were found. The three edited pages retained their mathematical markup. [Chromium results](layout.csv) showed no page overflow or MathML error elements at 375 and 1,280 pixels. Native Windows and physical mobile testing were outside this pass.

## Publication

Before this pass, four pending URLs returned HTTP 200 with earlier content. All seven HTML files across the three reviews matched the tested copies on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/7ee677b9e9413739ae35bf3efeeb13856d4e9fe4). The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52843463289) was queued at the time of the [public check](publication.csv). All seven URLs still returned earlier content. Run [verify_publication.py](verify_publication.py) from this checkout to repeat the comparison after deployment.
