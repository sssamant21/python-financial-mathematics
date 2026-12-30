# Manual editorial review of Book 1 Section 2.5 and Book 2 Section 2.1

Following the [previous review](../manual-review-2-04-and-1-15/README.md), 34 of 537 sections have received this manual proofreading pass.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 18 of 322 | 304 | 2.6 — while Loops |
| Mathematical Foundations for Finance with Python | 16 of 215 | 199 | 2.2 — Linear Equations and Rearrangement |

## Editorial findings

Book 1 now gives each Python example its own inputs and imports. The text traces a running total, distinguishes a missing data feed from a genuine zero total, and shows why rounding two half-cent fees separately can change the sum. The examples also show which statements belong inside the loop and how reassigning the loop variable affects the source list.

Book 2 clarifies which terms a coefficient multiplies, when two expressions are equivalent, and why an excluded input stays excluded after cancellation. The worked answers explain the change in net return when the fee applies to the gross ending value. The exact arithmetic implementation and original mathematical markup are unchanged.

See the [line edits](changes.csv), [Python examples](snippets.csv), and [source and HTML inventory](pages.csv). The 71 and 59 line counts refer to prose edits in the respective manuscripts. The example changes are recorded separately.

## Checks

- The [repeatable checks](review_checks.py) ran on Linux with Python 3.12.16. The [output](results.txt) records 18 independently executed examples, three accumulator cases, six threshold cases, and both rounding orders.
- Book 2’s embedded lab matched the Python source and reproduced all five output lines. Numerical checks covered the six worked answers. The reference suite reported 233 cases across nine categories, including 18 expected rejections. Symbolic reasoning was reviewed separately.
- The local site contained 602 HTML pages and 14,997 internal references with no broken targets. Both edited pages preserved their MathML. [Chromium checks](layout.csv) at 375 and 1,280 pixels found no page overflow or MathML error elements. Native Windows and physical device testing were outside this pass.

## Publication

The ten previously pending URLs still returned earlier versions before this pass. GitHub subsequently marked the [previous deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52844498372) cancelled. All twelve HTML files from the five reviews matched the tested copies on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/37abfb9082537f6dfd4689511b31839d60e7e993).

The [latest deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52846081367) was pending during the [public check](publication.csv). All twelve URLs returned HTTP 200 with earlier content. Run [verify_publication.py](verify_publication.py) from a source checkout to repeat the comparison against the five review inventories.
