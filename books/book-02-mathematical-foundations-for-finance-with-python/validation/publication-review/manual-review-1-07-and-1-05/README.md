# Manual editorial review of Book 1 Section 1.7 and Book 2 Section 1.5

This review covered the full text of both sections, including their code, tables, exercises, source notes and the worked answers in Book 2. See the [previous review](../manual-review-1-06-and-1-04/README.md) for the first ten sections.

| Book | Sections read in full | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.7 | 315 of 322 | 1.8 |
| Mathematical Foundations for Finance with Python | 1.1–1.5 | 210 of 215 | 1.6 |

## Corrections

[Book 1 Section 1.7](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.07-python-variables-data-types-and-financial-data-representation.html) now defines the three input strings before conversion. A local decimal context limits the precision change to the division example. Other examples include their own imports and values so readers can run them independently. The text connects the Python types to the units, timing and meaning of each value. The Book 1 tracker now includes the current source identifiers for Sections 1.5 and 1.7. The earlier Section 1.5 entry had become stale.

[Book 2 Section 1.5](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.05-mathematical-notation-and-indexed-quantities.html) explains how a payment amount, record number, list position and payment date differ. The exercises now distinguish reversing complete records from reversing only their dates. The answers show how to combine payments on the same date and explain what a length mismatch can tell you about missing data.

The [prose log](changes.csv) identifies 62 Book 1 and 50 Book 2 source lines using the original line numbers. The [code log](snippets.csv) covers seven Book 1 examples separately. The [file inventory](pages.csv) identifies the old and new source blobs and the published HTML. Its edited line counts refer to the prose log. Earlier runtime records remain historical snapshots.

## Verification

- All 24 Book 1 snippets ran in separate namespaces under Python 3.12 on Linux. The source listings matched the HTML. The decimal precision was unchanged after each example. Checks included the unrounded tax of 1.3993, the 1.40 posted amount under the stated rounding rule, the 700 cash-flow total and the 500 annual coupon amount.
- The Book 2 program matched the source listing and printed output. Its checker passed 54 scenarios, 24 record permutations, 24 invalid input and range cases, 39 reference checks, two asset orderings and the strict iteration failure test. Additional checks confirmed the two present values against the exact fractions 23000/121 and 2300/11. Reordering complete records preserved present value. Reversing only the dates changed it.
- Local checks covered 602 HTML files and 14,996 internal link occurrences. Both lessons passed [browser checks](layout.csv) at 375 and 1,280 pixels. The [live responses](live.csv) cover the two lessons and both homepages, compared with [the Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/40fe13f32f14f27130776cc31b65500196a05901).
- This review did not repeat Windows testing or an external source audit. Independent editorial approval remains open.
