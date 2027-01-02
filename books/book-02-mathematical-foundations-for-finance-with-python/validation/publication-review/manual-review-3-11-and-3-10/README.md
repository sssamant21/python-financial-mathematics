# Manual editorial review of Book 1 Section 3.11 and Book 2 Section 3.10

[Previous review](../manual-review-3-10-and-3-09/README.md) · The sentence-by-sentence review covers 72 of 537 numbered sections, including 37 of 322 in Book 1 and 35 of 215 in Book 2.

## Editorial findings

- [Function Composition](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.11-function-composition.html) follows a payment of 101 due in one month through the conversion of a 12% nominal annual rate to a 1% monthly rate. The present value is 100. The revised lab tests which exception occurs first when two arguments are invalid. At three significant digits, multiplying 1234.56 by one gives 1230. The wrapper returns the original amount for a payment due today. The old script printed a pass message with zero doctests under -OO. The revised script stops when assertions are disabled or no doctests run.
- [Exercises and Applied Problems](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.10-exercises-and-applied-problems.html) now shows intermediate calculations for composition, inverse domains, fees, curvature and the two price schedules. All 16 answers were reviewed. The 100-point allocation and numerical results were consistent. The distinction between a decimal string and a binary float now appears beside the runnable example. The [assessment checker](../../../chapter-03/code/check_section_3_10.py) previously tested invalid capacities for Exercise 12. It now also checks quantities directly, including zero, four, five, six, −1 and one-half.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Earlier execution evidence remains historical. Independent approval is pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover the four doctests, both optimization settings, 216 valuations compared with exact fractions at a relative tolerance of 10⁻²³, strict type checking of 15 files, the Chapter 3 project and assessment, and the separate domain boundary suite. The checks also compared all 14 table rows with calculations from the stated cost and revenue rules.

The local scan covered 602 HTML pages, 18,516 math elements and 15,017 internal references. All internal targets resolved. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors on either revised page at 375 and 1,280 pixels. All seven distinct external manuscript URLs returned HTTP 200. Tests used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/37d9d40a66a9b4b4c1c418cdcd20d8acdddcf84a) changed both pages and the assessment checker. Run [verify_publication.py](verify_publication.py) and [verify_scripts.py](verify_scripts.py) to check the published files.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53226093005), all 51 [public pages](publication.csv) and 11 [Python scripts](scripts.csv) returned HTTP 200 and matched their expected Git blob IDs.
