# Manual editorial review of Book 1 Section 3.15 and Book 2 Section 4.4

[Previous review](../manual-review-3-14-and-4-03/README.md) · The sentence-by-sentence review covers 80 of 537 numbered sections, including 41 of 322 in Book 1 and 39 of 215 in Book 2. The companion solutions count toward Section 3.15.

## Editorial and technical findings

- [Exercises and Applied Problems](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.15-exercises-and-applied-problems.html) closes Chapter 3. The 20 prompts now specify valuation dates, rate units, object ownership, error conditions and the point at which to round for reporting. The closing link leads directly to Section 4.1.
- [Solutions and Reference Implementations](https://sssamant21.github.io/python-financial-mathematics/chapter-03/solutions/3.15-solutions-and-reference-implementations.html) gives the imports for the example calls, separates the parts of the valuation contract and explains the tolerance for the rounded reciprocal. The four invalid-input tests now use the same amounts and rates as Answer 16. The context test also checks the identity of the active context. Answer 18 supplies the test command and explains the failure.
- [Discrete and Continuous Compounding](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.04-discrete-and-continuous-compounding.html) distinguishes a fixed nominal quote from a fixed effective annual rate. At a 12% EAR, monthly compounding requires a nominal annual rate of about 11.3866%. The lab explains the two counts of 12. All eight questions and answers were reviewed. The last answer explains how frequency affects both the multiplier and the posting count and identifies the zero-rate exception.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) record the deliberate multiplication error in a temporary copy, which returned 146.41 where 100 was expected. After restoration, the targeted test and all 19 combined tests passed. The checks also cover demo output, rational valuations, subnormal rounding, the Section 4.4 lab and reference suite, and a 70-digit check of the five balances and equivalent nominal rate. Strict type checking passed on eight files.

The local scan found no missing internal targets among 15,027 references across 602 HTML pages and no MathML error elements among 18,516 formulas. All six distinct external references returned HTTP 200 and the cited fragments resolved. The three published Book 2 Python files matched the tested copies. [Chromium checks](layout.csv) covered all three revised pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. These were simulated viewports. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/c380f3f90ff6248d9ac121271d5681dcaf2d90ec) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53235004593) succeeded. All 60 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
