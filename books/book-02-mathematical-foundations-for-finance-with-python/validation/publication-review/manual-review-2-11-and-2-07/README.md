# Manual editorial review of Book 1 Section 2.11 and Book 2 Section 2.7

[Previous review](../manual-review-2-10-and-2-06/README.md) · This pass covers 46 of 537 sections to date, including 24 of 322 in Book 1 and 22 of 215 in Book 2.

## Editorial findings

- [Defensive Input Validation](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.11-defensive-input-validation.html) had 12 examples that raised NameError when run independently. All 17 now include the inputs and imports they need. The terminal-value example checks each rate independently before comparing them. The rate parser keeps a candidate separate from the accepted value and rejects malformed text with either setting of the decimal InvalidOperation trap. The worked check holds the next cash flow constant while the spread falls from five to four percentage points.
- [Simultaneous Equations](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.07-simultaneous-equations.html) now distinguishes a unique solution from one permitted by a policy. Exercise 2 requires 12.5 units of the first instrument and nine of the second. Requiring whole units only for the second instrument leaves the solution feasible. The published answer to Exercise 3 now includes the missing part (a) label. The lab links to the Python reference for typing.NotRequired.

See the [line edits](changes.csv), [Python edits](snippets.csv) and [file identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) from a trusted checkout with assertions enabled. The [results](results.txt) cover all 17 isolated examples, invalid inputs, horizon limits, missing observations, special decimal values, the exact lab listing and its output, six exercises, 111 interest targets and the existing reference suite. The latter includes 729 systems compared with independent row reduction. The checks ran on Linux with Python 3.12.16.

The local 602-page scan found 18,516 math elements and no broken targets among 14,997 internal references. Both edited pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels. Native Windows and physical mobile tests remain pending.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/df433190b275ac4baf15c0ba769040fa7e8a7d80) changed only these two pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52892731511), all 24 [public responses](publication.csv) returned HTTP 200 and matched the reviewed HTML. Run [verify_publication.py](verify_publication.py) from this checkout to compare the previous 22 pages and the two new pages again.
