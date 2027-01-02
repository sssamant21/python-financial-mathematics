# Manual editorial review of Book 1 Section 3.9 and Book 2 Section 3.8

[Previous review](../manual-review-3-08-and-3-07/README.md) · The sentence-by-sentence review covers 68 of 537 numbered sections, including 35 of 322 in Book 1 and 33 of 215 in Book 2.

## Editorial findings

- [Designing Present- and Future-Value Functions](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.09-designing-present-and-future-value-functions.html) distinguishes investing 1000 now from needing 1000 in two years. The revised examples explain Python exponentiation, keyword-only calls, and what happens when a tiny positive amount rounds to zero. The lab checks the 1000-period boundary and stops when optimization disables assertions. An example shows how using simple interest in both functions can yield a successful round trip and the wrong compound value.
- [Function Specifications and Validation](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/3.08-function-specifications-and-validation.html) explains why the one-period lab accepts rational strings and rejects floats and Decimal objects. The revised table names the expected exceptions. The lab checks a fractional sale, a floating-point rate, a loss and a break-even quantity. The seven answers were reviewed against the specification. The quantity exercise now gives concrete inputs and outcomes.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Neither section’s formal approval status changed.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) cover the script output, four doctests, strict checking of four files, the Book 2 companion suite, rejection cases, optimized execution and decimal context limits. Across seven rates and eleven period counts, all 77 future values equaled the exact rational results. All 77 present values had relative error below 10⁻²⁶. Seven one-period cases also checked the Book 2 implementation.

The local scan covered 602 HTML pages, 18,516 math elements and 15,007 internal references. All internal targets resolved. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors on either revised page at 375 and 1,280 pixels. All nine distinct external manuscript URLs returned HTTP 200 and the specified fragments were present. The two public Book 2 scripts matched the copies tested on Linux with Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/e5ff7db6c8de3440f3fe6438bdc89c4d970cf00c) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 45 previously checked pages and both revised pages with the expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53223313853), all 47 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
