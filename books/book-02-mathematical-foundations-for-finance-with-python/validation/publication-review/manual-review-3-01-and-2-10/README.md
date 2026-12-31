# Manual editorial review of Book 1 Section 3.1 and Book 2 Section 2.10

[Previous review](../manual-review-2-13-and-2-09/README.md) · This pass now covers 52 of 537 numbered sections, including 27 of 322 in Book 1 and 25 of 215 in Book 2.

## Editorial findings

- [Why Functions Matter in Financial Computing](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.01-why-functions-matter-in-financial-computing.html) now specifies the order in which to run the five examples. Blocks 2 and 4 reuse the function defined in block 1. The revised examples print comparable ten-year balances, show when a deposit starts earning interest and distinguish the discount factor from the value of the payment. The text explains the limits of type hints and how the active decimal context can affect results.
- [Exercises and Applied Problems](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.10-exercises-and-applied-problems.html) now gives intermediate steps for the 12 core problems, eight applications and seven-part case. The allocation example explains why an interest target of 7 exceeds the maximum of 6 without borrowing. In the case study, 150 items cover fixed costs, while 171 are needed to reach the profit threshold of 125. The original numerical answers were correct.
- Added references to the Python language and typing documentation, OpenStax break-even analysis and the Windows regression record. The ten distinct absolute URLs in these manuscripts returned HTTP 200. This tests availability only.

See [line edits](changes.csv), [Python changes](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout. The [Linux results](results.txt) cover all five Book 1 examples in sequence, 88 combinations of rate and term, eight annuity checks, the Book 2 problems and all 11 Chapter 2 check scripts. The tests used Python 3.12.16. The Section 2.10 checker and its four dependencies matched the [revision](https://github.com/sssamant21/python-financial-mathematics/commit/f86597175f2d29dfab9ca53bfe38cf08b5095f01) in the [Windows 11 regression](../windows11-2026-12-29/final/book2.csv). This pass did not rerun Windows or test a physical phone.

The local 602-page scan found 18,516 math elements and no broken targets among 15,000 internal references. Both pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/3a6b2cf86bdea697791f0017e236d2660f9f31fc) changed only the two reviewed pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52896632809), all 31 [public responses](publication.csv) returned HTTP 200 and matched the tested HTML. Run [verify_publication.py](verify_publication.py) from this checkout to compare the 29 previously reviewed pages and both revised pages.
