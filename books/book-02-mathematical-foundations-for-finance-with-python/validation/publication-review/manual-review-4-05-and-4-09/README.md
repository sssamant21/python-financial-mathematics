# Manual editorial review of Book 1 Section 4.5 and Book 2 Section 4.9

[Previous review](../manual-review-4-04-and-4-08/README.md) · The sentence-by-sentence review covers 90 of 537 numbered sections, including 46 of 322 in Book 1 and 44 of 215 in Book 2.

## Editorial and technical findings

- [Sets](https://sssamant21.github.io/python-financial-mathematics/chapter-04/4.05-sets.html) distinguishes membership, repeated identifiers, and the number of occurrences. The examples now test inclusion, disjointness, and frozen membership. The lab rejects string subclasses on either side of the comparison. The report prints all four groups in a consistent order. The nine exercises include a case in which a matched ID and an unexpected ID each occur three times.
- [Growth and Rate Conversion Explorer](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.09-growth-and-rate-conversion-explorer.html) distinguishes an equivalent annual quote from a change in compounding convention at a fixed quote. The 36-month comparison gives a difference of 5.3683829839 currency units before rounding, or 5.37. Subtracting the rounded balances gives 5.36. The project now explains the discrepancy, links the required modules, includes the recovery test command and clarifies the two sensitivity fields. All six extensions and six review questions and answers were reviewed.
- **Corrected input handling.** The [command-line parser](../../../chapter-04/code/section_4_09.py) previously accepted --principal=-1e-999 as negative zero and --ear=1e-999 as a zero return. For inputs that convert to zero, the parser now checks for nonzero digits in the coefficient. It rejects silent underflow with exit status 2 and no JSON. The [regression suite](../../../chapter-04/code/check_section_4_09.py) covers the six floating-point argument positions and accepts genuine zero and a representable negative rate. This check applies to text inputs. It cannot recover information already lost before a Python caller supplies a float.

See [line edits](changes.csv), [example and command revisions](snippets.csv), and [source and HTML identifiers](pages.csv). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) include six set tests normally and under -O and -OO, four hash seeds, and 21,840 membership comparisons against independently counted IDs. The explorer passed all nine documented commands, including the reference suite and five recovery tests. Independent 100-digit calculations checked the worked example and 630 combinations of frequency, rate, and term. Strict type checking passed on eight files.

The local scan checked 15,040 internal references across 602 HTML pages and found no missing targets. No MathML errors appeared among 18,516 formulas. All ten external references returned HTTP 200 and the cited fragments resolved. [Chromium checks](layout.csv) covered both revised pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/9f3c2ae8a779231cb56cbb7976791147fcb0d8b2) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53311633412) succeeded. All 70 [public HTML responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs. All five [Python downloads](downloads.csv) matched the tested files byte for byte.
