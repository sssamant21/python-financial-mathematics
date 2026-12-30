# Manual editorial review of Book 1 Section 2.4 and Book 2 Section 1.15

This pass follows the [previous review](../manual-review-2-03-and-1-14/README.md). The count includes 32 of 537 sections. The companion answers count as part of Section 1.15.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 17 of 322 | 305 | 2.5 — for Loops |
| Mathematical Foundations for Finance with Python | 15 of 215 | 200 | 2.1 — Algebraic Expressions and Equivalent Forms |

## Editorial findings

Book 1 now identifies the inputs, units and boundary conditions for the decisions. The examples demonstrate how a reviewer can trace a result to individual conditions, why rounding can change the outcome, and when a stored Boolean becomes stale. Three sequences explicitly share a Python session. The final example deliberately misses the target at equality so the reader can fix and retest it.

Book 2 now explains how to set up the chapter checks. In a copy of the published HTML tree, twelve checks failed because they read Markdown lessons. With the source lessons present, all fifteen checks passed. The revised questions and worked solutions clarify the fee at zero, the direction of an inequality after division, cash-flow timing, reserve feasibility, and the expected command results for the mixed and repaired batches.

The [line edits](changes.csv) cover 101 lines in Book 1, 34 in the exercises and 33 in the solutions. The [example changes](snippets.csv) record the revised Python blocks. The [inventory](pages.csv) records source and HTML Git blob identifiers.

## Verification

- [Repeatable tests](review_checks.py) passed on Linux with Python 3.12.16. Run this script in a source checkout with assertions enabled. The [captured output](results.txt) includes the 20 reference results and 15 section checks.
- All 33 Book 1 blocks gave the expected outputs in the documented order. Additional tests covered six rates around the thresholds, all eight review scenarios and the corrected equality test.
- The worked solution for Problems 18 and 19 produced the expected JSON reports and exit codes of 1 and 0. The exercise checker also tested all six input orders and rejection of duplicate identifiers.
- Local inspection found no broken targets among 14,997 internal references across 602 HTML pages. Mathematical markup in the changed pages was preserved. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels. This pass did not include native Windows or physical mobile testing.

## Publication

All seven previously pending URLs returned earlier content before the edits. GitHub marked the [preceding deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52843463289) cancelled. The [new branch revision](https://github.com/sssamant21/python-financial-mathematics/commit/15e70ace851ee85e7c21f56c7cbd8c8ade081cf1) includes all seven earlier pages and the three new pages. All ten matched the tested HTML byte for byte on the branch.

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52844498372) was pending at the time of the [public check](publication.csv). All ten URLs returned HTTP 200 with earlier content. Run [verify_publication.py](verify_publication.py) after deployment to compare the public files with the four review inventories.
