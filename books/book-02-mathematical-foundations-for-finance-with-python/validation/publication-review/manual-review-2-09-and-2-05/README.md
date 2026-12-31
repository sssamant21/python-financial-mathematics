# Manual editorial review of Book 1 Section 2.9 and Book 2 Section 2.5

[Previous review](../manual-review-2-08-and-2-04/README.md) · 42 of 537 sections reviewed in this pass. Book 1 has reached 22 of 322 and Book 2 has reached 20 of 215.

## Editorial findings

- [Nested Control Flow](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.09-nested-control-flow.html) now defines inputs within each example. The terminal value grid prints seven values and explains why two pairs fail the growth condition. The worked example distinguishes the first payment in year 6 from the valuation at year 5 and its present value. The examples also make zero cash flows, inactive records, subtotal resets and eligibility boundaries explicit.
- [Quadratic Equations](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.05-quadratic-equations.html) distinguishes the unknown rate from the unknown principal. At a rate of −1 the final amount is zero for any principal. The revised explanations distinguish repeated roots, numerical accuracy and admissibility. The capacity limit excludes the second break-even quantity, and the rate restriction rules out −210%.

See the [line edits](changes.csv), [Python edits](snippets.csv) and [source and HTML identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) with Python from a trusted checkout. The [results](results.txt) cover 25 isolated examples, 12 eligibility combinations, lab code and output parity, seven quadratic examples, 119 reference cases and three cancellation tests.

The local 602-page scan found 18,516 math elements, no MathML error elements and no broken targets among 14,997 internal references. Both edited pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow at 375 and 1,280 pixels. These checks used Linux and simulated viewport sizes. Native Windows and physical phone testing remain outside this pass.

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/bc709f465fac535d35ae8d61ec22cb16a887587c) changed only these two pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52889821349), all 20 [public responses](publication.csv) returned HTTP 200 and matched the reviewed HTML. Run [verify_publication.py](verify_publication.py) to compare the previous 18 pages and the two new pages again.
