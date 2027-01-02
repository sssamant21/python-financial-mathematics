# Manual editorial review of Book 1 Section 4.1 and Book 2 Section 4.5

[Previous review](../manual-review-3-15-and-4-04/README.md) · The sentence-by-sentence review covers 82 of 537 numbered sections, including 42 of 322 in Book 1 and 40 of 215 in Book 2.

## Editorial and technical findings

- [Financial Data as Structured Information](https://sssamant21.github.io/python-financial-mathematics/chapter-04/4.01-financial-data-as-structured-information.html) now distinguishes currency units from a whole-number restriction. The validator accepts fractional values and preserves trailing zeros. The new tests check object identity, a blank identifier, and the difference between the string "Infinity" and a nonfinite Decimal. The list example shows that its first element refers to the original dictionary. The text uses P002 to explain why a valid negative payment falls outside the Chapter 3 valuation contract. All nine prompts were reviewed. Exercise 6 now asks readers to interpret the existing infinity checks. The historical review link identifies which run lacked strict type checking.
- [Solving for Time and Growth Rate](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.05-solving-for-time-and-growth-rate.html) explains when elapsed time is unique, how posting dates restrict equality, and how the search handles a target between two balances. At 3% per period, 10,000 reaches 10,609 exactly at period 2. The additional example requires period 3 for 10,609.01. The revised lab instructions clarify positive input requirements, zero-rate errors, and the search limit. All eight exercises and answers were reviewed. Separate links credit the Python documentation for log1p and expm1.

See [line edits](changes.csv), [Python revisions](snippets.csv), and [source and HTML identifiers](pages.csv). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) include all six payment tests normally and under -O and -OO, both introductory snippets in sequence, checks for each missing field, and preservation of scale under low precision. Book 2 passed the reference suite and 1,800 exact rational comparisons covering 100 positive rates, six period counts, and three targets around each boundary. Calculations at 100-digit precision confirmed the displayed doubling time, adjacent balances, nominal annual rate, and continuous rate. Strict type checking passed on eight files.

The local scan checked 15,029 internal references across 602 HTML pages and found no missing targets. No MathML errors appeared among 18,516 formulas. All 12 distinct external reference URLs returned HTTP 200 and the cited fragments resolved. The five published Book 2 Python files matched the tested copies. [Chromium checks](layout.csv) covered both revised pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/244fcfefdf3ac4ecae3d8abf75da013df8c2ce41) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53307544043) succeeded. All 62 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
