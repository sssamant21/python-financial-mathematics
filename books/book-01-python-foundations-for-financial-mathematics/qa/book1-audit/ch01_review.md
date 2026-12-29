# Chapter 1 review · 22 December 2026

**Hold for further review.** Starting point [2e63130](https://github.com/sssamant21/python-financial-mathematics/commit/2e63130c8ef47222130a7abc4427bbb92e63f517). The [tracker](sections.csv) identifies revised manuscript blobs. All 13 sections and the companion received a focused pass. Prior completion language is historical.

The [source register](ch01_sources.tsv) maps 67 distinct cited URLs to 51 retrieved pages and the sections citing them. Numbers below identify pages. Retrieval establishes access at review time. Fragment navigation, every individual claim, rights and future availability remain outside that result. The unversioned Python pages can change. Runtime checks used Python 3.12.

| Section | Review and revision | Source evidence and limits |
|---|---|---|
| 1.1 | Put the initial outflow at time zero. Discounting 300, 400 and 500 gives NPV 80.44 after subtracting 1,000. A final payment of 105 includes both redemption and coupon. The two-period bond prices at 100 with a 5% yield. Distinguished expectation from present value. | OpenStax 28–30 and 32–38 for uncertainty, cash flows and yield. UT Austin 45 for terminal option payoff. Payoff alone omits premium and financing. |
| 1.2 | Checked five-period balances at 3%, 5% and 7%, plus zero and a decline. Parameter changes hold principal and horizon fixed. | 2, 12 for Python. Project pages 0, 19, 24, 26, 42 describe tool roles. No comparative performance inference. |
| 1.3 | Repeated the growth function and clarified price adjustment history, data provenance and the connection to 19.14. | 4 and 18 for decimal and binary arithmetic, 42 for data handling. No vendor feed was certified. |
| 1.4 | Reconciled the vector product to a net gain of 245 on 10,000. Weights and returns must use the same asset order and horizon. | 27 for vector multiplication. Program descriptions 20, 25, 46–49 illustrate overlapping disciplines. |
| 1.5 | Put version cautions ahead of installation. Replayed the Python and NumPy smoke calculations. | 11, 23, 41, 44, 50 for setup. Advisories 21 and 22 support the cited fixes for specific issues. No current environment-wide security or installation certification. |
| 1.6 | Explained why the float above 1157.625 prints 1,157.63 while the exact half-even tie gives 1,157.62. Traced the intentionally wrong whole-number rate. | 10, 14 and 18 for formatting, precedence and representation. Expected typing diagnostic retained. |
| 1.7 | Verified 19.99 × 0.07 = 1.3993 before posting. Distinguished line and invoice rounding. | 4, 9 and 18 for representation and types. Tax policy is illustrative. |
| 1.8 | Added 125 basis points to 4% and checked the difference from multiplying by 1.0125. Opposite 10% changes leave 99 from 100. | 8, 14, 16 for operators. Rate units follow from division by 10,000. |
| 1.9 | Changing dollars to cents preserves the correct 15% return. The missing parentheses give 574 and 57,499 respectively. | 14–16 for expression grouping and assignment. |
| 1.10 | Rejected a zero computed result for a strictly positive model. With principal 1e300 at −75% over 550 years, the intermediate factor is 2 raised to −1100. It rounds to zero in binary64 before multiplication. | 5, 6, 17 for conversion, finite checks and exceptions. The teaching program rejects this case without recovering the value. |
| 1.11 | Recomputed monthly interest of 43.75. Relative tolerance can accept a 50-cent gap at one million even when the absolute argument is one cent. | 4, 6, 18 for quantization and closeness. Enforce a contractual cent limit on the absolute difference. |
| 1.12 | Clarified nominal rate input and bounded integer text. Compared five compounding frequencies using exact rational powers and integer cent rounding. | 4, 5, 10 for arithmetic, input and formatting. |
| 1.13 | Checked the sequence of 48 exercises, four applied problems and three challenges. Clarified nominal versus effective rates and prerequisites. | 4, 5, 10. Heading alignment is structural. Numerical claims have separate evidence. |
| Companion | Fixed the double percentage conversion in Solution 14. Clarified midpoint and posting policies, trade signs and validation. Added input handling, challenge answers and console options 7–9. | 4, 5, 10. The console uses its own stated decimal envelope and horizon. The [earlier challenge supplement](../chapter-01-integrated-challenges/README.md) uses different input limits. |

## Reproduction and residual risk

From the Book 1 root in a disposable checkout, run the four scripts in order after the earlier tracker phases. Each updates evidence for its own scope.

```sh
python qa/book1-audit/foundation_review.py
python qa/book1-audit/foundation_checks.py
python qa/book1-audit/input_checks.py
python qa/book1-audit/ch01_checks.py
```

[119 new checks](ch01_checks.csv) include six numbering checks, selected printed figures, independent rational comparisons, error paths and the ten published console cases. The console comparisons check normalized output suffixes. The 40 earlier Chapter 1 checks are in [foundation_checks.csv](foundation_checks.csv). No new unit suite is claimed. The [block inventory](foundation_blocks.csv) distinguishes setup-dependent snippets from standalone runs. Outputs for all inputs, extremes near rounding boundaries, all prose assertions, individual platform installations and independent editorial review remain unverified. No release gate has been waived.
