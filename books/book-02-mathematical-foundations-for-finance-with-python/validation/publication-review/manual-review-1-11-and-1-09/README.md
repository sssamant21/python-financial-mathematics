# Manual editorial review of Book 1 Section 1.11 and Book 2 Section 1.9

I read both lessons sentence by sentence, including examples, tables, proofs, exercises, worked answers and source notes. Following the [previous review](../manual-review-1-10-and-1-08/README.md), this brings the total to 20 of 537 sections, with 517 remaining.

| Book | Sections reviewed | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.11 | 311 of 322 | 1.12 |
| Mathematical Foundations for Finance with Python | 1.1–1.9 | 206 of 215 | 1.10 |

## Corrections

[Book 1 Section 1.11](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.11-numerical-precision-rounding-and-tolerances.html) now opens with an invoice question and works through the one-cent difference between rounding each line and rounding the total. Three examples supply missing inputs or imports. The text explains why an absolute tolerance of one cent can still allow a larger difference when a relative tolerance also applies, and why truncating a calculated change of 25 basis points can produce 24.

[Book 2 Section 1.9](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.09-definitions-propositions-and-counterexamples.html) explains the fixed and proportional components of a fee, identifies the denominator of the effective rate, and shows why a zero fixed fee defeats strict decrease. The lab instructions now specify at least two strictly increasing positive amounts. The fifth worked answer gives an example of a pair outside the search.

The [editorial log](changes.csv) records 45 Book 1 and 29 Book 2 lines using original line numbers. The [code log](snippets.csv) records three Python changes separately. The [inventory](pages.csv) gives the source and page identifiers. Its edited line counts cover prose and table edits.

## Verification

- All 32 Book 1 examples ran independently under Python 3.12 on Linux. Additional decimal checks confirmed the invoice totals of 30.39 and 30.38 and the exact change of 25 basis points.
- The Book 2 listing and expected output matched the companion program and its output. The companion checks passed 54 exact pair cases, 22 iterator searches, 24 rejection cases and 18 search cases. Extra checks covered the second worked answer and six searches over amounts 1, 2 and 3 with three fixed fees and two inequalities.
- Local checks covered 602 pages, 14,996 internal links and 18,516 mathematical expressions. Both lessons passed [Chromium layout checks](layout.csv) at widths of 375 and 1,280 pixels.
- The [live responses](live.csv) for both lessons and both homepages matched the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/479375a1f7dc83397d802223709f4a089e2613dc) byte for byte.
- This pass did not repeat Windows testing or the external source audit. Independent editorial approval remains open.
