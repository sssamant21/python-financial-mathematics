# Manual editorial review of Book 1 Section 1.6 and Book 2 Section 1.4

I read both sections in full, including their examples, exercises, tables and source notes. The [previous review](../manual-review-1-05-and-1-03/README.md) covers progress through the first eight sections.

| Book | Sections read in full | Remaining | Next section |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.6 | 316 of 322 | 1.7 |
| Mathematical Foundations for Finance with Python | 1.1–1.4 | 211 of 215 | 1.5 |

## What changed

[Book 1 Section 1.6](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.06-your-first-python-program-for-financial-mathematics.html) explains why cubing the rate alone gives the wrong growth factor, when to divide a nominal annual rate by 12 and how rounding a binary approximation can differ from rounding the exact balance. The scenario exercise now specifies two horizons and a comparison readers can calculate.

[Book 2 Section 1.4](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.04-sets-intervals-and-financial-domains.html) distinguishes the integer period check from the finite-float range checks. The revised problems use consistent inequality signs, subscripts and endpoint notation. The worked answers explain why a complete loss is a valid simple return and why the corresponding zero growth factor cannot be used as a divisor.

The [change log](changes.csv) covers 52 source lines in Book 1 and 47 in Book 2. The [file inventory](pages.csv) gives the Git blob identifiers for this pass. The executable examples, MathML and link targets stayed unchanged. Earlier runtime records describe their original snapshots.

## Checks

- On Linux with Python 3.12, all 23 Book 1 Python snippets ran in sequence. The deliberate exclusive-OR example raised TypeError as expected. All five displayed output blocks matched. Independent decimal calculations checked the exercises, including the difference between the 3% and 7% scenarios on 10,000. The gap grows from 1,323.16 after three periods to 6,232.35 after ten, rounded for display.
- The Book 2 program matched the printed listing and expected output. Its checker passed 225 weight cases, 60 growth cases, 40 interval cases, 12 invalid configurations and 55 reference checks. Additional tests covered integer precision above 2⁵³, the period count exception, adjacent floats, a negative weight and the stated budget tolerances.
- Local validation covered 602 HTML files and 14,996 internal link occurrences. The [browser checks](layout.csv) tested the two revised pages at 375 and 1,280 pixels. The [live results](live.csv) compare both lessons and both homepages with the [published files](https://github.com/sssamant21/python-financial-mathematics/commit/ab5982fdbe9059880890653513f597009c7691ed).
- This pass did not repeat Windows tests, audit external sources or establish independent editorial approval.
