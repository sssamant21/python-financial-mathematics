# Manual editorial review of Book 1 Section 2.13 and Book 2 Section 2.9

[Previous review](../manual-review-2-12-and-2-08/README.md) · This pass has covered 50 of 537 numbered sections. Book 1 has reached 26 of 322 and Book 2 has reached 24 of 215. The Book 1 answer companion is included with Section 2.13.

## Findings and corrections

- The [Book 1 exercises](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.13-exercises-and-applied-problems.html) and [solutions](https://sssamant21.github.io/python-financial-mathematics/chapter-02/solutions/2.13-solutions-and-reference-implementations.html) now link to each other. The prompts specify inputs, deposit timing, the inclusive horizon and a repeatable tie case. The references now credit the Python Software Foundation, OpenStax and Aswath Damodaran directly.
- The short-circuit example includes its imports and rate. The contribution and present value examples now print the amounts in the format described. The companion distinguishes runnable examples from the inputs and reporting extension used with the Section 2.12 analyzer. The final checklist pairs review questions with tests.
- The [Book 2 project](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.09-chapter-project-break-even-and-formula-rearrangement-analyzer.html) separates equality from the minimum whole-unit threshold. In the worked model, profit of exactly 255 requires 145.5 units. Selling 146 yields 260. The revised text also explains the negative-margin case and separates the Python model dictionary from the margin symbol. The analyzer and its reference tests were unchanged.

See the [line edits](changes.csv), [Python changes](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) from a trusted checkout with assertions enabled. The [Linux results](results.txt) cover the 60 prompt and answer identifiers, all 43 companion blocks, six analyzer regression tests and four discounted totals. The final reporting block ran with the Section 2.12 analyzer. The 15-year search missed the year-16 crossing and the duplicate 8% scenario produced a tie between positions 4 and 5. The integrated challenge reached the target in years 16, 14, 12 and 10 and rejected two inputs.

The Book 2 tests covered all six exercises, an independent whole-unit search over 30 cases, 288 reference models, 576 monetary rescalings and 864 price recoveries. The [Windows 11 log](../windows11-2026-12-29/final/book2.csv) records successful exits for both Section 2.9 scripts. Their contents matched [the tested revision](https://github.com/sssamant21/python-financial-mathematics/commit/f86597175f2d29dfab9ca53bfe38cf08b5095f01). This pass did not rerun Windows or test a physical phone.

The local scan found 18,516 math elements and no broken targets among 15,000 internal references across 602 HTML pages. The edited pages retained their MathML. [Chromium checks](layout.csv) found no page overflow or MathML error elements at 375 and 1,280 pixels. The twelve distinct external URLs written in the two section manuscripts returned HTTP 200. This checks availability only.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/b02b689fcf041af2e2a808f4fcb0cfc7c67ba0f2) changed three pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52895845214), all 29 [public responses](publication.csv) returned HTTP 200 and matched the tested HTML. Run [verify_publication.py](verify_publication.py) from this checkout to verify the previous 26 URLs and three revised pages.
