# Manual editorial review of Book 1 Section 1.12 and Book 2 Section 1.10

Following the [previous review](../manual-review-1-11-and-1-09/README.md), 22 of 537 sections have received a full manual reading. Book 1 has 310 sections left, starting with 1.13. Book 2 has 205 left, starting with 1.11.

## Corrections

[Book 1 Section 1.12](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.12-chapter-project-basic-financial-calculator.html) distinguishes the first 14 cumulative Python examples from the standalone calculator. Entering a different simple interest rate now updates the displayed balance. The monthly compounding example rounds the final balance as described. The calculator identifies a future value too large to round to cents. Each menu item now has a worked test in the checklist.

[Book 2 Section 1.10](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.10-units-dimensions-and-financial-conventions.html) gives a concrete example of how the denominator affects a fee rate. It clarifies percent and decimal inputs, rate periods, leap days and the assumptions behind the lab and practice questions.

The [editorial log](changes.csv) records changes to 66 original Book 1 lines and 45 Book 2 lines. The [code log](snippets.csv) covers three Python changes separately.

## Verification

- On Linux with Python 3.12, the first 14 blocks ran in sequence at 5% and 6%. The standalone calculator passed 18 existing project cases and 15 additional cases covering all six operations, invalid inputs, subcent fees, a zero investment, large results and reconciliation boundaries.
- For 10,000 at 5% nominal compounded monthly for one year, rounding each monthly credit gave 10,511.64. Rounding only the final balance gave 10,511.62. The ten-year balance rounded at the end was 16,470.09.
- The Book 2 listing and demonstration output matched the companion program. All 238 checks passed, including 162 accrual cases, 2 additivity cases, 18 calendar cases, 6 exercise accruals, 15 rate conversions, 23 rejected calls and 12 split accruals. Separate arithmetic checks covered all six worked answers.
- Local checks covered 602 pages, 14,996 internal link occurrences and 18,516 mathematical expressions. Both revised pages passed Chromium checks at 375 and 1,280 pixels with no page overflow or math errors.
- The [live responses](live.csv) for the two lessons and both homepages matched the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/f32796fbc8e1e70a627227a13fa78e1a3384797f).
- After a workspace interruption, the source edits and logs were reconstructed from the published diff. Both manuscript Git blob IDs matched the pre-publication test records exactly, 4a5e605acf8642175a5d8f5bb0a600ef128df42f and e77b96c8637fc1dc8c028ca85e3dd038d0882e1f. The live log records the repeat check.
- Windows testing and the external source audit were outside this pass. Independent editorial approval remains open.
