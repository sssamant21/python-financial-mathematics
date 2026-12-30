# Manual editorial review of Book 1 Section 2.7 and Book 2 Section 2.3

Following the [previous review](../manual-review-2-06-and-2-02/README.md), 38 of 537 sections have received this manual proofreading pass.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 20 of 322 | 302 | 2.8 — range() and Financial Time Periods |
| Mathematical Foundations for Finance with Python | 18 of 215 | 197 | 2.4 — Powers, Roots, and Fractional Exponents |

## Editorial findings

Book 1 now gives each example its own inputs. It distinguishes a running total from an account balance, identifies when a period starts, and shows how a missing row can escape a row-by-row reconciliation. The worked check compares two schedules with equal totals and different present values. It also quantifies the value omitted when a perpetuity calculation stops after 30 payments.

Book 2 explains why an excluded input stays excluded after cancellation. The revised proof of the removable hole explicitly assumes a nonempty domain. The fee examples distinguish a negative solution that satisfies the ratio equation from a zero candidate where the ratio is undefined.

The [line edits](changes.csv) cover 66 prose lines in Book 1 and 71 in Book 2. The [code changes](snippets.csv) record 16 Book 1 examples separately. The [inventory](pages.csv) identifies the original manuscripts, revised manuscripts, and tested HTML.

## Checks

- [Reproducible checks](review_checks.py) passed on Linux with Python 3.12.16. The [results](results.txt) include all 16 examples in separate processes and additional checks for inserted zeros, changed and missing trace rows, compounding, deposit timing, and discounting.
- The Book 2 lab matched the manuscript and printed the expected six lines. The checks covered all six worked answers and five fee cases. The reference script reported 1,545 cases across eight categories, including 12 expected rejections.
- The local site contained 602 HTML pages and 14,997 internal references with no broken targets. The two edited pages retained the original MathML. [Chromium checks](layout.csv) found no page overflow or MathML error elements at 375 and 1,280 pixels. Native Windows and physical device testing were outside this pass.

## Publication

Before this pass, all fourteen pending URLs returned older content. GitHub subsequently marked the [previous deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52847070090) cancelled. All sixteen updated HTML files across seven reviews matched their tested copies on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/dad8ee6d5c1bfcf2161d7d208d933a29c9f1c8b2).

The [new deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52850893235) was queued during the [public check](publication.csv). All sixteen URLs returned HTTP 200 with earlier content. Run [verify_publication.py](verify_publication.py) after deployment to compare the live files with the seven review inventories.
