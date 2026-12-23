# Chapter 2 review · 22 December 2026

**Hold.** Based on [3c2272c](https://github.com/sssamant21/python-financial-mathematics/commit/3c2272c4b4a912b192af0d2fd1c8f5bdfb4f1b64). The [section tracker](sections.csv) pins all 13 sections and the companion. The [source register](ch02_sources.tsv) maps 16 cited URLs to 12 retrieved pages. Page numbers below refer to the register. Checks covered selected claims. Individual fragment navigation, all external claims and rights remain outside this pass.

## Reproduced failure and change

Run 2.12 with its default inputs, then rerun in the same Python namespace with maximum_years set to True. The previous code printed a validation error and left four old accepted results and an evaluated count of four. The ranking extension could read that stale report.

The listing now clears both lists and all report counters on entry. The ranking extension clears its output and refuses a run with shared errors. In a fresh invalid run the output lists now exist and are empty. The F32 regression requires empty lists and zero evaluated and rejected counts in addition to the diagnostic. The previous test required an absent results variable, which did not protect a reused namespace. Other scratch names can survive notebook execution. Use the report lists, counters and errors only.

## Findings by section

| Section | Selected evidence and interpretation | Pages |
|---|---|---|
| 2.1 | Verified the inclusive one-cent boundary and NaN rejection. Added an example where three distinct differences display identically. | 1, 3, 5 |
| 2.2 | Tested eight combinations of exposure and gap. Exposure alone can trigger review. A gap alone must also be material. | 1, 3, 5 |
| 2.3 | Tested both sides of the 5% and 10% return bands. First matching branch sets the label. | 4, 6, 11 |
| 2.4 | Recalculated 12% price appreciation and showed how an additional distribution of 400 changes the holding return to 14%. Thresholds remain instructional. | 1, 7, 12 |
| 2.5 | Reconciled 1,150 inflows and −1,000 outflows. Checked fee of 37.50. The total alone does not establish timing. | 1, 4, 6 |
| 2.6 | Confirmed the first crossing at year four and explained the zero-growth nontermination risk of the unbounded teaching fragment. | 1, 4, 6 |
| 2.7 | Reconciled each ledger transition and showed how dropping a zero period raises PV from 166.04 to 173.55. Corrected the perpetuities source label. | 1, 8, 9 |
| 2.8 | Verified three discounted receipts and five discount factors. Distinguished time zero from the first future payment. | 1–3, 6 |
| 2.9 | Verified monthly labels, nine terminal values and fifteen scenario balances. Explained the geometric series and valuation date. | 1, 6, 10 |
| 2.10 | Confirmed month 12 payoff, capped final payment, year 11 investment crossing, first cash breach in period four and one excluded rate pair. | 1, 6 |
| 2.11 | Tested valid spreads, equality, inversion and NaN. A smaller positive spread can still materially inflate valuation. | 1, 2, 10 |
| 2.12 | Added first-crossing table and an independent geometric-sum check. Verified default years 12, 10, 9 and 8. Tested final horizon, year zero, missing crossing, empty input and invalid reruns. | 1, 2, 6, 9 |
| 2.13 | Matched identifiers 1–60 and made the source data for Exercise 21 explicit. Matching numbers do not validate every written answer. | 1, 6 |
| Companion | Replayed 39, 40 and 59 using their actual inputs. Checked the eight multi-scenario rows, ties, negative returns, rejections, payment timing and discounted flows. Clarified the required namespace for ranking. | 1, 6 |

## Evidence and limits

The [197 additional checks](ch02_checks.csv) include two numbering checks. Exact rational formulas supply unrounded references. The recorded absolute tolerance is in the units of each case. Half a cent is allowed for selected formatted displays. The script uses named assignment substitutions for boundary inputs. [Six separate regression tests](ch02_tests.log) exercise report lifecycle and ranking. They supplement the review and do not change the embedded unit-suite counts.

The 28-digit model rounds a growth factor to 2 when the rate is 29 nines after the decimal point. On principal 1 with no deposits, the internal year-one balance meets target 2 while the exact amount falls short. The test preserves this documented difference. Exact threshold decisions outside the stated policy remain unsupported.

The [foundation run](foundation_blocks.csv) includes 292 Chapter 2 blocks, 100 as printed and 192 with setup. Strict mypy passed for the 14 documents under that harness. Companion fragments can need an explicit namespace. Setup-dependent checks cannot prove standalone execution. No independent financial endorsement, arbitrary precision guarantee, general input parser or production deployment is implied.

From the Book 1 root after the earlier evidence phases, run in order on a disposable copy of the trusted manuscript.

```sh
python qa/book1-audit/foundation_review.py
python qa/book1-audit/foundation_checks.py
python qa/book1-audit/input_checks.py
python qa/book1-audit/ch01_checks.py
python qa/book1-audit/ch02_checks.py
python qa/book1-audit/test_ch02_report.py
python qa/book1-audit/editorial_queue.py
```
