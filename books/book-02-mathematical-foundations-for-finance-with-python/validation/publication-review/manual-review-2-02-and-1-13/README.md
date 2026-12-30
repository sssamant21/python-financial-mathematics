# Manual editorial review of Book 1 Section 2.2 and Book 2 Section 1.13

Following the [previous review](../manual-review-2-01-and-1-12/README.md), 28 of 537 sections have received a full manual reading. This pass covered the prose, tables, mathematical expressions, example code, practice problems, answers and reference notes in both lessons.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 15 of 322 | 307 | 2.3 |
| Mathematical Foundations for Finance with Python | 13 of 215 | 202 | 1.14 |

## Editorial changes

[Book 1 Section 2.2](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.02-comparison-and-logical-operators.html) supplies missing inputs and imports, displays the comparison results, and shows how short-circuit evaluation prevents division by zero. The scenario table now covers all eight combinations of the three Boolean flags. The explanation distinguishes the six combinations possible under the example thresholds from the two that can occur only when testing the logic separately.

[Book 2 Section 1.13](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.13-checking-mathematical-and-computational-results.html) distinguishes signed discrepancies from absolute errors, shows why doubling the principal can expose misplaced parentheses, and explains how to scale an absolute tolerance when changing units. The exercises and worked answers separate numerical closeness from a binding reserve requirement.

The [editorial log](changes.csv) contains 40 Book 1 entries, including one table replacement, and 52 Book 2 entries. The [code log](snippets.csv) records 15 revised Python blocks. The [inventory](pages.csv) gives the manuscript and HTML file identifiers. Its counts refer to editorial log entries.

## Checks and publication

- Under Python 3.12 on Linux, all 16 Book 1 examples ran independently. The [additional checks](review_checks.py) covered all eight review combinations, four threshold cases, 24 decimal NaN comparison cases, and worked examples from Book 2.
- Book 2 passed 173 companion checks, comprising 60 exact audits, 72 property checks, 19 invalid calls, 15 tolerance cases, five deliberately incorrect candidates and two diagnostic cases. The checks also compared the lab listing and output with the companion program.
- The local audit covered 602 HTML files, 14,997 internal references and 18,516 math elements. The two revised lessons passed [Chromium checks](layout.csv) at 375 and 1,280 pixels.
- The [previous deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52839080028) was still queued when checked and was subsequently cancelled. The [new deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52842022678) includes both sets of changes. All four files on the Pages branch matched the tested HTML.
- Both HTML files on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/58a19b559e32485aba95eef9e7dbcb957cfa3fc3) match the local files. Check the [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52842022678) for publication status.
- This pass did not repeat Windows testing, physical device testing or the external source audit. Independent editorial approval remains open.

## Live verification during the queue

On December 30, 2026, the [public comparison](publication.csv) returned HTTP 200 for all four lessons while the deployment was queued. None of the four responses matched the expected revision at that time. The two homepages matched the release. The [verification script](verify_publication.py) reads the expected HTML identifiers from both review inventories and returns a nonzero exit code if any public lesson differs.
