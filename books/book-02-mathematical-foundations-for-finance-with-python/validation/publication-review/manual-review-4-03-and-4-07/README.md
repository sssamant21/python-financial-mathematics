# Manual editorial review of Book 1 Section 4.3 and Book 2 Section 4.7

[Previous review](../manual-review-4-02-and-4-06/README.md) · The sentence-by-sentence review covers 86 of 537 numbered sections, including 44 of 322 in Book 1 and 42 of 215 in Book 2.

## Editorial and numerical findings

- [Tuples](https://sssamant21.github.io/python-financial-mathematics/chapter-04/4.03-tuples.html) distinguishes a tuple position from a payment period, demonstrates starred unpacking and explains how a tuple can still share a mutable list. The gain example separates the change in currency units from the percentage return. All nine exercises were reviewed. Exercise 5 now checks order and repeated payments at the upper period boundary. The lab verifies that each new pair retains the original amount and that both signs of zero are excluded.
- [Stable Evaluation Near Zero](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.07-stable-numerical-evaluation.html) traces the rounding of 1 + 1e-16, shows the benefit of passing the original increment to log1p and compares absolute and relative time sensitivity. The eight exercises and answers now use consistent units and assumptions.
- **Numerical correction.** For two opposite simple returns x and −x, the growth factor is 1 − x². Before the change, the shared [Section 4.6 implementation](../../../chapter-04/code/section_4_06.py) returned zero for x = 1e-210 because even the 400-digit calculation rounded the product to one. The loss is approximately 1e-420 in magnitude, below the smallest positive binary64 value. Both cumulative functions now raise OverflowError in this case. Genuine recoveries such as a doubling followed by a halving still return zero.
- The check uses the exact integer ratios of the supplied floats. Each factor has a denominator that is a power of two. Any odd divisor greater than one in a numerator rules out a product of one. Otherwise the sum of the binary exponents determines whether the product equals one. This check distinguishes a rounded zero from exact recovery for the supplied floats. It cannot reconstruct precision lost before input.

See [line edits](changes.csv), [Python example revisions](snippets.csv), [source and HTML identifiers](pages.csv), and the [Section 4.7 regression tests](../../../chapter-04/code/check_section_4_07.py). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) include the five introductory examples in sequence, six tuple methods normally and under -O and -OO, 3,375 selections, both numerical reference suites, 10,000 checks against exact rational products and 646 signed pairs from 1e-1 to 1e-323 in both orders. Strict checking passed on ten files.

The local scan checked 15,033 internal references across 602 HTML pages and found no missing targets. All 18,516 formulas were free of MathML error elements. Twelve external references returned HTTP 200 and cited fragments resolved. The direct checker received HTTP 403 from Oracle. The linked reprint of David Goldberg’s article was readable via web search, including its discussion of cancellation. [Chromium checks](layout.csv) covered both pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/f22e5faa43e6c5fe9329e51f6ee3a2f85030bdd1) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53308976766) succeeded. All 66 [public HTML responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs. All six [Python downloads](downloads.csv) matched the tested files byte for byte.
