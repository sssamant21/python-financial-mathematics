# Manual editorial review of Book 1 Section 1.10 and Book 2 Section 1.8

I read both lessons in full, including examples, exercises, tables, references and the Book 2 worked answers. The [preceding review](../manual-review-1-09-and-1-07/README.md) covered the first sixteen sections.

| Book | Sections read in full | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.10 | 312 of 322 | 1.11 |
| Mathematical Foundations for Finance with Python | 1.1–1.8 | 207 of 215 | 1.9 |

## Corrections

[Book 1 Section 1.10](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.10-working-with-financial-inputs-and-outputs.html) now supplies missing inputs in five examples. Prompts distinguish an effective annual rate entered in percent from the decimal used in calculations. The calculator identifies the principal as USD and reports the rate alongside the balance. The text explains why a tiny positive amount that displays as zero differs from a calculation that underflows to zero.

[Book 2 Section 1.8](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.08-logic-assumptions-and-implications.html) explains why a rule that guarantees acceptance when every check passes leaves the outcome unspecified when a check fails. Revised examples distinguish a missing observation from a negative balance and show why a validator must establish that every required result is present before combining the results.

The [editorial log](changes.csv) identifies 66 Book 1 and 37 Book 2 source lines by their original line numbers. The [code log](snippets.csv) records ten Book 1 snippets separately. The [file inventory](pages.csv) includes the source and HTML identifiers. Its edited line counts refer to the editorial log.

## Verification

- All 25 runnable Book 1 examples ran independently using Python 3.12 on Linux with simulated keyboard input. The remaining Python block was a commented warning about eval. I confirmed it contained no executable statements and left it unexecuted.
- The calculator displayed $11,576.25 for a $10,000 deposit at 5% for three years. Additional cases covered zero years, negative and fractional horizons, the 10,000-year limit, invalid text, incomplete input, nonfinite values, the −100% boundary, overflow, underflow and a positive amount below half a cent.
- The Book 2 lab listing and output matched the source and demonstration. Its 611 checks comprised four Boolean rows, eight checklist rows, 25 exact sign cases, 432 input cases, 121 quantifier cases and 21 rejected calls. Additional checks covered duplicate and missing evidence, non-Boolean results, contraposition and both failed conditions in the sixth practice problem.
- Local checks covered 602 HTML files and 14,996 internal link occurrences. Both revised pages passed [browser checks](layout.csv) at 375 and 1,280 pixels. The [live checks](live.csv) compared both lessons and both homepages with the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/1b2906dd537f27bc1c1b67a3bc5bfb285ea23b1c).
- This pass did not repeat Windows testing or the external source audit. Independent editorial approval remains open.
