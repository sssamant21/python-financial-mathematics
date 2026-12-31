# Manual editorial review of Book 1 Section 3.4 and Book 2 Section 3.3

[Previous review](../manual-review-3-03-and-3-02/README.md) · The sentence-by-sentence pass now covers 58 of 537 numbered sections, including 30 of 322 in Book 1 and 28 of 215 in Book 2.

## Editorial findings

- [Return Values](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.04-return-values.html) now identifies the definitions needed for each dependent example and shows signed gain, zero and loss side by side. The first exercise explains how to observe a printed amount without attempting to format None. The lab previously allowed a success message when optimization had removed its assertions. It now stops before that can happen. Added links to the mypy error list, Python documentation for typing.cast and optimization, and the next section.
- [Composition of Functions](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.03-composition-of-functions.html) now traces the inner and outer functions, explains the original domain after reciprocal cancellation and shows why regrouping preserves order. All seven exercise answers were mathematically consistent. For a receipt of 220 at an effective rate of 10%, deferring a fee of 20 by one period increases present value by exactly 20/11 currency units. The revised answers show the calculation.

See [line edits](changes.csv), [Python changes](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) in a trusted checkout with assertions enabled. The [Linux results](results.txt) cover all 15 Book 1 blocks, the standalone lab in normal mode and under both optimization levels, 33 accumulation checks and invalid values at time zero. Book 2 checks include the inline example, both companion scripts, 605 combinations of gross amount, fee and growth factor, and supplementary boundary and exercise checks. Testing used Python 3.12.16. Windows, physical devices and static type checking were outside this pass.

The local scan covered 602 pages and 18,516 math elements. All 15,001 internal references resolved and the two revised pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All 11 distinct external manuscript URLs returned HTTP 200 with the specified fragments present. This checks availability only. Both public companion scripts matched the tested files.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/d3c0ab1f8f188792b09917f78d261a3f76b2ed28) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 35 previously checked pages and the two revised pages with the expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52899277973), all 37 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
