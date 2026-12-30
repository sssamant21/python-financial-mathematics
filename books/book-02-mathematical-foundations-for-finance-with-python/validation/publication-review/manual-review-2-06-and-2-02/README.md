# Manual editorial review of Book 1 Section 2.6 and Book 2 Section 2.2

Following the [previous review](../manual-review-2-05-and-2-01/README.md), 36 of 537 sections have received a manual reading.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 19 of 322 | 303 | 2.7 — Iterating Across Cash Flows and Periods |
| Mathematical Foundations for Finance with Python | 17 of 215 | 198 | 2.3 — Fractions and Rational Equations |

## Editorial findings

Book 1’s pre-test example originally printed a balance without updating it. With a starting balance below the target it would have continued indefinitely. The revised example makes a contribution on each pass. All sixteen examples now include their inputs. The text distinguishes a target reached on the last allowed update from a run that ends short of the target. It also shows how rounding can stall a calculation. The introductory uncapped loops assume the supplied inputs.

Book 2 now distinguishes the three real solution sets from the financial restrictions on principal and rate. The worked answers check the original equation and explain why a zero residual can accompany an inadmissible solution. The text also clarifies the nonzero coefficient requirement, the zero-time interest case and the meaning of a missing numerical candidate in the lab.

The [prose log](changes.csv) covers 70 lines in Book 1 and 64 in Book 2. The [code log](snippets.csv) separately records 16 Book 1 examples. The [file inventory](pages.csv) identifies the original and revised manuscripts and tested HTML.

## Verification

- [Reproducible checks](review_checks.py) ran on Linux with Python 3.12.16. The [results](results.txt) cover 16 isolated examples with timeouts, nine variations, and a separate check of the first growth period to cross the target.
- The Book 2 lab matched the manuscript and produced the five expected lines. Numerical checks covered all six worked answers. The reference suite passed 281 cases across six categories, including 17 expected rejections.
- The local site contained 602 HTML pages and 14,997 internal references with no broken targets. Both pages retained the original mathematical markup. [Chromium checks](layout.csv) at 375 and 1,280 pixels found no horizontal page overflow or MathML error elements. This pass did not include native Windows or physical mobile testing.

## Publication

The twelve pending URLs returned older versions before this pass. GitHub subsequently marked the [previous deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52846081367) cancelled. The [Pages revision](https://github.com/sssamant21/python-financial-mathematics/commit/e7fa2bbb3474519d0b93036eaab1c849ddd49261) includes all fourteen tested HTML files from the six reviews. Each matched the tested copy byte for byte on the branch.

The [new deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52847070090) was queued at the time of the [live check](publication.csv). All fourteen URLs returned HTTP 200 with earlier content. Run [verify_publication.py](verify_publication.py) from a source checkout after deployment to compare the public responses with the six inventories.
