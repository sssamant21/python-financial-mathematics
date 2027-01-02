# Manual editorial review of Book 1 Section 4.2 and Book 2 Section 4.6

[Previous review](../manual-review-4-01-and-4-05/README.md) · The sentence-by-sentence review covers 84 of 537 numbered sections, including 43 of 322 in Book 1 and 41 of 215 in Book 2.

## Editorial and technical findings

- [Lists](https://sssamant21.github.io/python-financial-mathematics/chapter-04/4.02-lists.html) uses the same three receipts to show how a slice can change the index of the first payment. The new enumeration example starts at period 1. The lab now checks negative zero and verifies that the returned amounts are the original objects in order. The text distinguishes equal amounts from identical transactions and shows where an alias or a shallow copy shares data. All nine prompts were reviewed. Exercise 5 now extends the existing empty-list test to an invalid index in a nonempty list.
- [Products and Additive Log Changes](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.06-products-and-additive-log-changes.html) corrects the units in the addition example in both the manuscript and MathML. Adding 10%, −5%, and 8% gives 13%. Compounding gives 12.86%. The portfolio example starts with 50 in each asset and finishes with 60 and 45. The log return of the portfolio is about 0.04879. The weighted mean of the two individual log returns is about 0.03848. The new code checks the difference. The text distinguishes a price change from total return and a 52% balance increase from the 4.5% time-weighted return around a deposit. All eight prompts and answers were reviewed.

See [line edits](changes.csv), [Python revisions](snippets.csv), and [source and HTML identifiers](pages.csv). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover seven introductory snippets in sequence, all six unit tests normally and under -O and -OO, the new exercise cases, and 3,906 list selections. The Book 2 lab and reference checks passed. Additional checks compared 1,296 four-period sequences with rational products and tested inequality and equality for 612 portfolio cases. Strict type checking passed on seven files.

The local scan checked 15,031 internal references across 602 HTML pages and found no missing targets. No MathML errors appeared among 18,516 formulas. Twelve external reference URLs returned HTTP 200 and the cited fragments resolved. The direct checker received HTTP 403 from the CFA Institute handbook. The public [handbook](https://www.gipsstandards.org/standards/gips-standards-for-firms/gips-standards-handbook-for-firms/) was readable via web search. The citation now names Provisions 2.A.8 and 2.A.24 for total returns and the treatment of external flows, avoiding reliance on an unconfirmed bookmark. The four published Book 2 Python files matched the tested copies.

[Chromium checks](layout.csv) covered both revised pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/2308027d876e0ca9877f9104dba0134929a09a8b) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53308123728) succeeded. All 64 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
