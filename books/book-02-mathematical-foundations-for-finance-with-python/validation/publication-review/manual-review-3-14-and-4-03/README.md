# Manual editorial review of Book 1 Section 3.14 and Book 2 Section 4.3

[Previous review](../manual-review-3-13-and-4-02/README.md) · The sentence-by-sentence review covers 78 of 537 numbered sections, including 40 of 322 in Book 1 and 38 of 215 in Book 2.

## Editorial and technical findings

- [Financial Mathematics Function Library](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.14-chapter-project-financial-mathematics-function-library.html) now illustrates two different ways rounding can erase a rate. The original 12 tests passed even though the discount factor for a rate of −10⁻⁴⁰ over one period rounded to exactly one. The accumulation factor was still below one. The revised discount function checks the reciprocal and raises ArithmeticError when a nonzero rate disappears over a positive term. A regression test covers this case, zero periods and a nearby rate that remains distinguishable. Additional checks cover 366 periods per year, zero-term object identity, annual versus monthly growth, and the caller’s decimal context. The troubleshooting guidance now distinguishes positional rate arguments in factor functions from keyword-only rates in the valuation functions.
- [Logarithm Rules and Their Domains](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.03-logarithm-rules-and-their-domains.html) explains why a positive ratio can have two negative components. At x = −3, the original logarithm has argument 8, but expanding it into logarithms of −8 and −1 fails in the reals. The Python example tests that distinction. The price sequence 100, 110, 105 gives a cumulative log return of about 0.04879016 and a simple price return of 5%. All eight worked answers were reviewed.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Independent approval remains pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover all 12 test methods individually and together, the full suite under -O and -OO, silent imports, and all four demo lines. In temporary copies, multiplying instead of dividing failed five methods. Disabling the reciprocal check failed the factor test. Restoring the library restored the passing suite.

All seven functions were checked against rational calculations or expected exception behavior. The stress test for 366 periods of 50% losses expects an exception because the annual rate rounds to −1 at 40 digits. Strict checking passed on six files with the mypy cache disabled. The Book 2 reference suite compares four log calculations for each of 100 input pairs with 100-digit decimal references. Additional checks covered 201 integer inputs to the quotient domain, 200 nonzero inputs to the log-square identity, and the printed return values.

All 15,026 internal references resolved in a local scan of 602 HTML pages with 18,516 math elements. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All six external manuscript URLs returned HTTP 200. Both public Book 2 scripts matched the tested copies. Testing used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/9257206d11a48a998eba61f0b7dfb206d4e66413) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 55 previously checked pages and both revised pages with their expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53230265557), all 57 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
