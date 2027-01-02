# Manual editorial review of Book 1 Section 3.10 and Book 2 Section 3.9

[Previous review](../manual-review-3-09-and-3-08/README.md) · The sentence-by-sentence review covers 70 of 537 numbered sections, including 36 of 322 in Book 1 and 34 of 215 in Book 2.

## Editorial findings

- [Reusable Rate and Discounting Functions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.10-reusable-rate-and-discounting-functions.html) compares monthly rates implied by two annual quotations. A nominal rate of 12% compounded monthly gives 1% per month. An effective annual rate of 12% gives about 0.948879% per month. The revised exercise specifies a positive horizon for a discount factor above one at a negative rate. The previous script reported success under Python’s -OO option even with zero doctests. The revised script stops when optimization disables assertions and also checks for missing doctests.
- [Financial Function Explorer](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.09-chapter-project-financial-function-explorer.html) explains the charge on item six, the two feasible break-even quantities and the tied maxima. A line between five and six items crosses zero at 5.5, an infeasible sales quantity. The revised lab links all required modules and checks the boundary where capacity equals the threshold. The expected tuples use Fraction objects to match the report types. All seven worked solutions were reviewed.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Independent approval remains pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) record six doctests, output checks, both optimization guards, strict checking of eight files, and the project reference suite. The review covered 104 pairs of accumulation and discount factors and 96 pairs of rate conversions. At three significant digits, direct division gave 7.55 and multiplication by a rounded reciprocal gave 7.54. Both gave 7.54077 at six digits.

The project checker compares 1,512 combinations of prices, costs, capacities and thresholds with earlier functions. The additional checks verified all eight rows printed in the manuscript and all 18 modeled profits across both scenarios.

The local scan covered 602 HTML pages, 18,516 math elements and 15,013 internal references. All internal targets resolved. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors on either revised page at 375 and 1,280 pixels. All seven distinct external manuscript URLs returned HTTP 200. The five public Book 2 scripts matched the copies tested on Linux with Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/cc02f2bc51a28ef4ce83c648f406fc09ddc952f1) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 47 previously checked pages and both revised pages with their expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53223927133), all 49 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
