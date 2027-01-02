# Manual editorial review of Book 1 Section 4.4 and Book 2 Section 4.8

[Previous review](../manual-review-4-03-and-4-07/README.md) · The sentence-by-sentence review covers 88 of 537 numbered sections, including 45 of 322 in Book 1 and 43 of 215 in Book 2.

## Editorial and technical findings

- [Dictionaries](https://sssamant21.github.io/python-financial-mathematics/chapter-04/4.04-dictionaries.html) distinguishes payment fields from payment identifiers. The examples now show how to distinguish an absent key from a stored None, how a live view differs from a saved list of keys, and why relabeling a currency leaves the numeric amount unchanged. The lab checks copy isolation in both directions and rejects empty and whitespace-only identifiers. Exercise 5 builds on the existing case-sensitive test by asking which keys collide after normalization. All nine prompts were reviewed.
- [Growth Assumptions and Model Limits](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.08-numerical-conditioning-and-model-limits.html) separates the derivative of log future value from the relative condition number. It contrasts a change of ten basis points with a 1% relative rate increase. The new example compares two continuously compounded rate paths starting at 100. With no cash flows, both end at about 110.52. With a withdrawal of 10 after year one, the balances round to 99.68 for 2% followed by 8% and 100.00 for two years at 5%. The withdrawal reduces the amount exposed to the second year’s rate. All eight exercises and answers were reviewed.

See [line edits](changes.csv), [Python example revisions](snippets.csv), and [source and HTML identifiers](pages.csv). Independent review and canonical acceptance remain pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) include the five introductory examples, all six dictionary tests normally and under -O and -OO, 648 valid payment sequences and 1,080 sequences with duplicate identifiers. The Book 2 reference suite passed. Independent 100-digit decimal calculations checked the withdrawal scenarios, the implied-rate range, and 606 rate changes across six horizons. The ten-step experiment reproduced all three published derivative errors on this platform. The smallest error occurred at a step of 0.001 in this run. Strict type checking passed on seven Python files.

The local scan checked 15,035 internal references across 602 HTML pages and found no missing targets. The 18,516 formulas contained no MathML error elements. All 12 external reference URLs returned HTTP 200 and cited fragments resolved. The four published Python files for Book 2 matched the tested files. [Chromium checks](layout.csv) covered both pages at widths of 375 and 1,280 pixels without page overflow or MathML errors. Native Windows and physical mobile testing were outside this pass.

[Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/06cc41028dd9a92ac79a7966bf5ef3e3da66cb84) · [Live verification script](verify_publication.py)

The [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53310943493) succeeded. All 68 [public HTML responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
