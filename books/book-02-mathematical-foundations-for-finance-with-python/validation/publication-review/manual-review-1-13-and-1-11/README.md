# Manual editorial review of Book 1 Section 1.13 and Book 2 Section 1.11

Following the [previous review](../manual-review-1-12-and-1-10/README.md), 24 of 537 sections have received a full manual reading. Book 1 Chapter 1 is complete for this pass. Its solution companion counts as part of Section 1.13. Book 1 has 309 sections left, starting at 2.1. Book 2 has 204 left, starting at 1.12.

## Editorial changes

- [Book 1 exercises](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.13-exercises-and-applied-problems.html) now include both rounding imports, a concrete two-period rounding comparison and a direct link to the solutions. The exercises distinguish prices, posted fees and unrounded returns.
- [Book 1 solutions](https://sssamant21.github.io/python-financial-mathematics/chapter-01/solutions/1.13-solutions-and-reference-implementations.html) supply missing inputs, explain negative percentage changes, and match the order of the reflection questions. The savings calculator checks the frequency input length and uses 1,000 significant digits for growth calculations. A deposit just below 1.005 at zero interest for one period now rounds to 1.00 under the example policy.
- [Book 2 transfer model](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.11-translating-financial-questions-into-mathematics.html) explains when the source debit equals the destination credit. The example shows how two balances can have the right combined total while missing the destination target. The exercise now specifies that the 250 limit applies to the destination credit.

The [prose log](changes.csv) records 65 exercise lines, 33 companion lines and 40 Book 2 lines against the original files. The reflection answer reordering and [six code changes](snippets.csv) are separate. The [inventory](pages.csv) records Git blob IDs.

## Verification

- Ran all four Book 1 exercise fragments and all 23 companion Python blocks on Linux with Python 3.12. The short examples used the shared setup. The numbering checks paired 48 exercises, four applied problems and three challenges. The [additional checks](review_checks.py) include the ten published capstone cases and six more covering all nine options. They do not grade open-ended student answers.
- The Book 2 companion checks passed 1,652 cases, comprising 1,296 proposals, 324 scenarios, 17 rejected calls, six boundaries, six thresholds and three cap examples. The listing and expected output matched the lab.
- The local audit checked 602 HTML files, 14,997 internal links and asset references, and 18,516 math elements. The three changed pages passed [Chromium checks](layout.csv) at 375 and 1,280 pixels.
- [Live responses](live.csv) for the three changed pages and both homepages matched the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/a87a23cd2c5eac76bd76d028ddf436fbe378d75d) byte for byte.
- Windows testing, physical device testing and independent editorial approval remain open. This pass did not repeat the external source audit.
