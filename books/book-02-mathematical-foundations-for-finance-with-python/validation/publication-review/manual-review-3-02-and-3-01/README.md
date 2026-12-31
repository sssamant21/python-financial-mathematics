# Manual editorial review of Book 1 Section 3.2 and Book 2 Section 3.1

[Previous review](../manual-review-3-01-and-2-10/README.md) · The sentence-by-sentence pass now covers 54 of 537 numbered sections, including 28 of 322 in Book 1 and 26 of 215 in Book 2.

## Editorial findings

- [Defining and Calling Functions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.02-defining-and-calling-functions.html) used two undefined balances in Section 3.2.23. The condition now compares 12,500 with 12,000. Section 3.2.14 still deliberately raises NameError in a fresh interpreter. Other revisions trace the order of execution, distinguish function objects from returned amounts, and show how a caller uses the result of a discount calculation. Four direct links lead to the Python language reference.
- [Inputs, Outputs, Domain, and Range](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.01-inputs-outputs-domain-and-range.html) separates the unrestricted 12-unit example from the four-unit capacity example. The revised explanation shows why examining every permitted quantity establishes a finite range and how to find a rate for any negative present value when the cash flow is negative. All six exercise answers were mathematically consistent. A new capacity check shows why a whole-number solution may still be infeasible.

See [line edits](changes.csv), [Python changes](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout. The [Linux results](results.txt) cover 23 Book 1 blocks in sequence and the isolated failure, numerical checks, invalid calls, nonfinite inputs, the Book 2 example and both companion scripts. The reference checker compares 972 combinations of prices, costs and capacities and runs 55 discount cases. The additional checks include fractional quantities, inverse substitutions and a capacity of 24 units. This pass used Python 3.12.16 and did not rerun Windows or test a physical phone.

The local scan covered 602 pages and 18,516 math elements. All 15,000 internal references resolved. Both pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels. All ten distinct external manuscript URLs returned HTTP 200 and the linked fragments were present where specified. This checks availability only.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/66c4f6d7b684d859e56f54abf2355b34c585117a) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 31 previously checked pages and both revised pages with the expected HTML after [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52897709292).
All 33 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
