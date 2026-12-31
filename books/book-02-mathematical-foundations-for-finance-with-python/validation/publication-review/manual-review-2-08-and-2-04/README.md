# Manual editorial review of Book 1 Section 2.8 and Book 2 Section 2.4

Following the [previous review](../manual-review-2-07-and-2-03/README.md), 40 of 537 sections have received this manual proofreading pass.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 21 of 322 | 301 | 2.9 — Nested Control Flow |
| Mathematical Foundations for Finance with Python | 19 of 215 | 196 | 2.5 — Quadratic Equations |

## Editorial findings

Book 1 now distinguishes five growth periods from the six valuation points in a schedule that includes the opening balance. Examples include their inputs and print their results. Four output lists previously labeled as Python are now plain text. The discounting example shows how moving receipts from periods 1–3 to periods 0–2 changes the present value from 894.50 to 939.23.

Book 2 clarifies which base an exponent acts on and how a principal root differs from the solutions to a power equation. The revised answers show why a 21% total gain over two periods implies a 10% equivalent period rate and why equal balances over zero periods cannot determine a unique rate. The numerical discussion explains how a small nonzero rate can survive even when the growth factor rounds to one.

The [prose log](changes.csv) covers 104 lines in Book 1 and 66 in Book 2. The [code log](snippets.csv) identifies revised examples by their original Python block numbers. The [inventory](pages.csv) identifies each manuscript and HTML revision.

## Verification

- The [reproducible checks](review_checks.py) ran on Linux with Python 3.12.16. The [results](results.txt) cover 41 independently executed examples, six period-count inputs, and the two discounting schedules.
- The Book 2 lab matched the manuscript and reproduced all seven output lines. Checks covered all six worked answers, the tiny positive rate over 120 periods, and 221 reference cases across seven categories, including 30 expected rejections.
- The local site contained 602 HTML pages and 14,997 internal references with no broken targets. Both pages retained the original MathML. [Chromium checks](layout.csv) at 375 and 1,280 pixels found no horizontal page overflow or MathML error elements. This pass did not include native Windows or physical mobile testing.

## Publication

The [previous deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52850893235) succeeded. All sixteen [previously pending public files](before.csv) matched the tested revisions before editing. Both new files matched the tested copies on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/fa8c10c3434eb2b8845ed7f55cd2f62612e84ad4).

After the [new deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52880333916), all eighteen [public URLs](publication.csv) returned HTTP 200 and matched their tested HTML byte for byte. Run [verify_publication.py](verify_publication.py) from this source revision to compare the eight review inventories again.
