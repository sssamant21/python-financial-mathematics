# Manual editorial review of Book 1 Section 1.9 and Book 2 Section 1.7

I read both sections in full, including the tables, examples, exercises, references and Book 2 worked answers. The [previous review](../manual-review-1-08-and-1-06/README.md) covered progress through the first fourteen sections.

| Book | Sections read in full | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.9 | 313 of 322 | 1.10 |
| Mathematical Foundations for Finance with Python | 1.1–1.7 | 208 of 215 | 1.8 |

## Corrections

[Book 1 Section 1.9](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.09-expressions-precedence-and-mathematical-translation.html) now supplies example inputs for 25 previously incomplete snippets. The final three blocks share the initial and final investment values so readers can change both amounts and repeat the experiment. The revised explanations distinguish operand evaluation from grouping, show how a minus sign interacts with a power, and give numerical checks for the growth, fee, mean and portfolio examples.

[Book 2 Section 1.7](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.07-inequalities-and-financial-constraints.html) distinguishes an inclusive fee ceiling from a strict one and shows how minimum transaction increments affect the largest permissible amount. The lab now specifies exact decimal strings for fractional inputs and explains how to distinguish a zero maximum from an empty feasible set.

The [editorial log](changes.csv) records 63 Book 1 and 67 Book 2 prose and table lines by original line number. The [code log](snippets.csv) covers the 25 revised examples separately. The [file inventory](pages.csv) identifies source and HTML blobs. Its edited line counts refer to the editorial log.

## Verification

- All 35 Book 1 blocks ran under Python 3.12 on Linux. Blocks 1–33 used separate namespaces. Blocks 33–35 also formed the final example in a shared session. The correct return remained 15% in dollars and cents. The deliberately incorrect expression gave 574 and 57,499 respectively. Independent decimal arithmetic confirmed the five-period balance of 24,333.058048.
- The Book 2 listing matched its script and expected output. The checker passed 180 policies, 1,080 proposals, 150 band cases, 225 non-strict and 225 strict sign cases, 20 invalid inputs and 42 reference checks. Additional exact-fraction checks covered fee boundaries, zero capacity, infeasibility, and individual and joint weight constraints.
- Local validation covered 602 HTML files and 14,996 internal link occurrences. The [browser checks](layout.csv) covered the revised pages at 375 and 1,280 pixels. The [live checks](live.csv) compared both lessons and both homepages with the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/fc0a0a8bb354a3bb945a44ec37922cb532aa9f84).
- This pass did not repeat Windows testing or the external source audit. Independent editorial approval remains open.
