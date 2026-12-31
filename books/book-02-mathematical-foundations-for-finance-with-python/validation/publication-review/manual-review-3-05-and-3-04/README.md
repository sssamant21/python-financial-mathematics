# Manual editorial review of Book 1 Section 3.5 and Book 2 Section 3.4

[Previous review](../manual-review-3-04-and-3-03/README.md) · The sentence-by-sentence pass covers 60 of 537 numbered sections, including 31 of 322 in Book 1 and 29 of 215 in Book 2.

## Editorial findings

- [Default and Keyword Arguments](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.05-default-and-keyword-arguments.html) now identifies dependencies between examples, distinguishes omitted values from explicit zero and None, and explains how a negative rate reverses the deposit timing comparison. The lab stops if optimization disables assertions. Exercise 4 prevents a missing timing argument from masking other errors, and Exercise 6 now asks readers to test checks already present in the implementation. Added links to Python documentation on compile and optimization, and a direct link to Section 3.6.
- [Inverse Functions](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.04-inverse-functions.html) now traces both inverse identities, explains the distinction between a real square root and an exact rational result, and shows how to interpret the Python result fields. With a contribution margin of 10 and fixed costs of 100, a profit of 85 requires 18.5 items. The expanded Python example tests this target under both quantity rules. The seven worked answers were mathematically consistent.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout. The [Linux results](results.txt) cover all 14 Book 1 blocks, standalone output, both optimization levels, 90 balance comparisons against fractions, invalid inputs and the required-timing exercise. Book 2 checks include the inline example, the two companion scripts, 2,125 combinations of price, unit cost, fixed cost and target under both quantity rules, 20 cash-flow and rate cases, and 210 rational square round trips. Testing used Python 3.12.16. Windows, physical devices and static type checking were outside this pass.

All 15,002 internal references resolved in a local scan of 602 HTML pages containing 18,516 math elements. Both revised pages retained the original MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All 12 external manuscript URLs returned HTTP 200 with the specified fragments present. This checks availability only.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/6ec6df82b6f30414769009ebada61a0e18375216) changed only the two reviewed pages. Run [verify_publication.py](verify_publication.py) to compare the 37 previously checked pages and the two revised pages with the expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52904411646), all 39 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs. Both public companion scripts matched the tested files.
