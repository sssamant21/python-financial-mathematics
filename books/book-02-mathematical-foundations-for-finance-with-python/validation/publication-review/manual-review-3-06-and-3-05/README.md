# Manual editorial review of Book 1 Section 3.6 and Book 2 Section 3.5

[Previous review](../manual-review-3-05-and-3-04/README.md) · This sentence-by-sentence review covers 62 of 537 numbered sections, including 32 of 322 in Book 1 and 30 of 215 in Book 2.

## Editorial findings

- [Variable Scope](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.06-variable-scope.html) explains why an unbound local stops name lookup, how loop closures can share a rate, and when a caller sees mutations. The running-total example now updates its state outside assertions. The standalone lab stops if optimization disables its checks. The revised examples identify prior definitions where needed and check a positive gain, a 1,000-period horizon and an invalid rate at zero periods. Added Python references for closures and optimization and a link to Section 3.7.
- [Piecewise Functions and Thresholds](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.05-piecewise-functions-and-thresholds.html) now tests the amounts immediately below and above 100 on a cent grid as well as 100 itself. The quantity tests distinguish a price change at 10 from a capacity expansion at 11. The first reduces revenue by 8 and the second reduces profit by 23 in a separate model. All six original exercise results were consistent with their formulas.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout. The [Linux results](results.txt) cover all 19 Book 1 blocks, the standalone lab under normal and optimized execution, 55 projections against exact fractions, six scenario orders and independent running totals. The Book 2 checks cover the inline example, both companion scripts, all 20,001 cent amounts from 0 through 200 under each fee policy, the five comparison rows and all six exercise calculations.

All 15,003 internal references resolved in a local scan of 602 pages containing 18,516 math elements. Both revised pages retained their original MathML. [Chromium checks](layout.csv) found no page overflow or MathML errors at 375 and 1,280 pixels. All 12 distinct external manuscript URLs returned HTTP 200 with the specified fragments present. This checks availability only. Both public companion scripts matched the tested source files. Testing used Linux with Python 3.12.16. Windows, physical devices and static type checking were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/1f87afdbc65025e7892493362f36bc5a00aa4d45) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 39 previously checked pages and both revised pages with the expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52985102583), all 41 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
