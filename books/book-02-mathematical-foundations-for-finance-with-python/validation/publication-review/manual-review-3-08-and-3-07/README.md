# Manual editorial review of Book 1 Section 3.8 and Book 2 Section 3.7

[Previous review](../manual-review-3-07-and-3-06/README.md) · The sentence-by-sentence review covers 66 of 537 numbered sections, including 34 of 322 in Book 1 and 32 of 215 in Book 2.

## Editorial findings

- [Docstrings and Financial Assumptions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.08-docstrings-and-financial-assumptions.html) restores the underscores in `__doc__` and `__main__` on the published page. The revised examples distinguish deposit timing, rate units, decimal precision and currency rounding. The lab stops if optimization disables assertions or if no doctests run. The cash flow example includes its own import.
- [Convexity and Concavity Intuition](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.07-convexity-and-concavity-intuition.html) explains when the chord gap vanishes, why equal input spacing matters in Exercise 3 and how capacity limits the optimum. All seven worked answers were mathematically consistent. For equally likely sales of four and six units, expected profit is 8 while profit at mean sales is 10. The revised example checks this difference and the corresponding cost difference. The Stanford reference identifies the slide on Jensen’s inequality and credits the revisers.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover six doctests across two examples, 55 projections checked with fractions, overflow behavior, optimized execution, the Book 2 example and reference suite, and all five table rows. Strict type checking passed on five files. In temporary copies, changing an expected output broke one test. Adding an unsupported claim about contributions left all five lab doctests passing. This illustrates why readers should compare the assumptions with the signature and formula.

All 15,005 internal references resolved in a local scan of 602 HTML pages with 18,516 math elements. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors on either revised page at 375 and 1,280 pixels. All 11 external manuscript URLs responded successfully and the specified fragments were present. The two published companion scripts matched the tested copies. Testing used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/08c686900ba80db00cd2ad017a5da2e63d10510d) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 43 previously checked pages and both revised pages with their expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52987698813), all 45 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
