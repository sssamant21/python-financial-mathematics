# Manual editorial review of Book 1 Section 3.7 and Book 2 Section 3.6

[Previous review](../manual-review-3-06-and-3-05/README.md) · The sentence-by-sentence review covers 64 of 537 numbered sections, including 33 of 322 in Book 1 and 31 of 215 in Book 2.

## Editorial findings

- [Type Hints for Financial Functions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.07-type-hints-for-financial-functions.html) now supplies missing imports, identifies the example that depends on the earlier future-value definition, and explains why the checker accepts Boolean periods while the lab rejects them. The display call now runs outside its assertion. The lab stops when optimization disables assertions. New checks cover an empty sequence, an unmet target, end-of-period timing and the upper term limit. The references include Python documentation for TypedDict, NewType, cast and optimization. The mypy link points to the project's versioned guide after the documentation host rejected an automated request.
- [Monotonicity and Bounds](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.06-monotonicity-and-bounds.html) explains ties, singleton domains, unattained bounds and the difference between an algebraic root and a feasible sales target. For profit of 8 per item less 41 in fixed costs, the first quantity covering costs is six if every whole quantity up to six is available. With packs of five and capacity ten it is ten. The revised Python example checks tied extrema and the revenue drop of 8 at the all-units discount. All seven worked solutions were mathematically consistent.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover ten runtime examples in Book 1, 55 projections checked with fractions, standalone output and both optimization levels. Strict checking passed on nine valid Book 1 files and the two Book 2 companion scripts. The intentional runtime misuse produced one argument diagnostic and the separate static exercise produced three. The latter file was checked without executing it.

Book 2 checks include both inline examples, both companion scripts, 3,279 short sequences, 825 combinations of price, costs and capacity, and 360 threshold and price combinations. Additional checks enumerate the finite endpoint examples and three sales constraints.

All 15,004 internal references resolved in a local scan of 602 HTML pages with 18,516 math elements. Both revised pages retained their original MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All 14 distinct external manuscript URLs returned HTTP 200 and the specified fragments were present. This checks availability only. The two public Book 2 scripts matched the tested copies. Testing used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/13e1e35bfaaf45e9cf79fbe5f03cfabaec464557) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 41 previously checked pages and both revised pages with the expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52986626454), all 43 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
