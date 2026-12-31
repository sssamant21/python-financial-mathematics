# Manual editorial review of Book 1 Section 3.3 and Book 2 Section 3.2

[Previous review](../manual-review-3-02-and-3-01/README.md) · The sentence-by-sentence review now covers 56 of 537 numbered sections, including 29 of 322 in Book 1 and 27 of 215 in Book 2.

## Editorial findings

- [Parameters and Arguments](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.03-parameters-and-arguments.html) displayed a principal of 10,000 after a call that added 10,000 and 2,500. The binding example now shows 12,500. The examples distinguish literals from constructor calls and demonstrate what the caller sees after local reassignment and list mutation. The timing comparison shows why a deposit at the start earns 5 more than the same deposit at the end. Six direct links lead to the Python documentation.
- [Graphs and Financial Interpretation](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.02-graphs-and-financial-interpretation.html) distinguishes the intersection of revenue and total cost at (4, 100) from the profit intercept at (4, 0). The six exercise answers were mathematically consistent. The revisions explain the difference between a root at 7.5 and the first whole quantity that avoids a loss at 8. They also clarify how changing the vertical scale affects the apparent slope.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) in a trusted checkout with assertions enabled. The [Linux results](results.txt) cover 21 sequential examples, the isolated duplicate-argument error, the corrected local bindings, cash-flow signs, timing, the inline graph lab and both companion scripts. The reference checker tests 1,512 combinations of selling price, unit cost, fixed cost and capacity. All seven table rows and 21 SVG markers matched the formulas. This pass used Python 3.12.16 and did not rerun Windows or use a physical phone.

The local scan covered 602 pages and 18,516 math elements. All 15,000 internal references resolved. The two pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels. All 13 distinct external manuscript URLs returned HTTP 200 and the linked fragments were present where specified. This checks availability only.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/5a042a25754a5c4f9a4a9b8049bccec1fb7d5ef0) changed only the two reviewed pages. Run [verify_publication.py](verify_publication.py) to compare the 33 previously checked pages and both revised pages with the expected HTML after [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52898393272).
All 35 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs. The live SVG and both companion Python files also matched the tested source bytes.
