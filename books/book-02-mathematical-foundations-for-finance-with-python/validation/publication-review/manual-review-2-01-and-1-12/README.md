# Manual editorial review of Book 1 Section 2.1 and Book 2 Section 1.12

Following the [preceding review](../manual-review-1-13-and-1-11/README.md), 26 of 537 sections have received a full manual reading. The two lessons were read sentence by sentence, including examples, tables, exercises, answers and reference notes.

| Book | Completed | Remaining | Next |
|---|---:|---:|---|
| Python Foundations for Financial Mathematics | 14 of 322 | 308 | 2.2 |
| Mathematical Foundations for Finance with Python | 12 of 215 | 203 | 1.13 |

## What changed

[Book 1 Section 2.1](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.01-boolean-expressions-and-financial-conditions.html) includes the imports and inputs needed to run each example independently. The break-even example now assigns zero before testing its three conditions. The minimum balance example tests equality, and the truth-value examples show how a negative balance and the string "False" can both pass a truth test.

[Book 2 Section 1.12](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.12-translating-mathematical-expressions-into-python.html) explains how the supplied rate becomes a rational number in the lab. It distinguishes integer floor division from decimal truncation with an example and a new [Python decimal reference](https://docs.python.org/3/library/decimal.html). The worked answers explain how zero entries preserve payment dates.

The [editorial log](changes.csv) records 59 Book 1 lines and 50 Book 2 lines including the added reference. The [Python changes](snippets.csv) cover 16 Book 1 blocks. The [file inventory](pages.csv) lists source and HTML identifiers.

## Verification

- All 18 Book 1 Python blocks ran in separate namespaces on Linux with Python 3.12. The [additional checks](review_checks.py) cover balance thresholds, break-even classification, reconciliation and comparison with NaN.
- The Book 2 check script passed 60 compound growth cases, 360 schedules, 1,278 individual terms and 22 invalid calls. It also checked the published example source and output. Further checks verified the division examples and the effect of shifting the cash flows one period later. The discounted terms change even though the total stays zero.
- The local audit checked 602 HTML files, 14,997 internal links and asset references, and 18,516 math elements. The revised pages passed [Chromium checks](layout.csv) at 375 and 1,280 pixels with no document overflow or math errors.
- Both HTML files on the [Pages branch](https://github.com/sssamant21/python-financial-mathematics/commit/41da0c35f40e6981123da8a8a6a778582935f2af) match the local files. Check the [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52839080028) for publication status.
- Windows, physical devices and independent editorial approval remain outside this pass. The new decimal reference was checked. The wider external source audit was not repeated.
