# Manual editorial review of Book 1 Section 3.13 and Book 2 Section 4.2

[Previous review](../manual-review-3-12-and-4-01/README.md) · The sentence-by-sentence review covers 76 of 537 numbered sections, including 39 of 322 in Book 1 and 37 of 215 in Book 2.

## Editorial findings

- [Testing Financial Functions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.13-testing-financial-functions.html) explains how to calculate known values independently and justify the absolute tolerance for 100/3. The tests use the unchanged valuation function from Section 3.12. They verify identity at zero periods and check decimal settings, traps and flags on success, validation errors and overflow. Leaving Inexact clear while setting DivisionByZero makes a new Inexact flag detectable.
- [Natural Exponential and Logarithm](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.02-natural-exponential-and-logarithm.html) explains the change from periodic to continuous rates, the domain of the inverse function, and the conditions for a unique nonnegative time. The lab exercises all six public financial functions and shows how adding a tiny rate to one can lose the increment in binary64. All seven worked answers were reviewed. The payment in Exercise 4 rounds to 443.46.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Independent approval remains pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover all 12 test methods individually and together, plus the full suite under -O and -OO. In temporary files, changing division to multiplication caused three methods to fail. Adding an extra period caused two to fail. Both changes failed all three known-value subtests. Restoring the original implementation restored the passing suite.

Strict type checking passed for five files. The review ran the Book 2 reference checks and compared growth, discounting, rate and time with 80-digit decimal references in 320 comparisons at relative tolerance 10⁻¹². Both published companion scripts matched the tested copies.

All 15,024 internal references resolved in a local scan of 602 HTML pages with 18,516 math elements. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All five distinct external manuscript URLs returned HTTP 200. Testing used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/8f137911d4316c7e34a63492ea5f604a94ef9255) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 53 previously checked pages and both revised pages with their expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53229285946), all 55 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
