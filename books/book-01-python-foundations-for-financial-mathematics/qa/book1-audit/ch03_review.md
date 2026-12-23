# Chapter 3 review · 22 December 2026

**Publication hold.** Starting revision [604633e](https://github.com/sssamant21/python-financial-mathematics/commit/604633ebe159dcd13ce891e27401479a266b6ba6). The [tracker](sections.csv) pins the revised files for all 15 sections and the companion. The [source register](ch03_sources.tsv) maps 28 cited URLs to 22 retrieved pages. The final column below uses register IDs. Source review covers selected claims and page availability, with no claim of universal fragment resolution or rights clearance.

## Project findings

The original project produced finite zero for four nonzero cases. These probes used the project's own fixed precision of 40, half-even rounding and minimum normal exponent of −999999. The smallest subnormal exponent is −1000038. The earlier project warned about finite precision loss. The revised project makes selected failures explicit while preserving the arithmetic context.

| Section 3.14 call | Observed before | Revised outcome |
|---|---|---|
| Annualize 1e−45 at one period per year | 0E−39 | 1e−45 by applying the context directly |
| Divide nominal 1e−1000038 into twelve periods | 0E−1000038 | ArithmeticError |
| Accumulate 1e−1000038 for one period at −90% | 0E−1000038 | ArithmeticError |
| Discount 1e−1000038 for one period at 900% | 0E−1000038 | ArithmeticError |

At a positive horizon, a computed growth factor of one for a nonzero rate now raises ArithmeticError. This is a stricter project contract. Existing callers relying on a silent zero or unit factor may need to handle the exception. The one-period annual rate can be returned under the policy without adding and subtracting one. For other periods, insufficient precision can still distort a nonzero result. The code does not claim arbitrary precision, cent accuracy or detection of every form of cancellation. Earlier examples retain their own documented arithmetic behavior.

## Evidence by section

| Section | Selected findings | Pages |
|---|---|---|
| 3.1 | Recalculated ten-year FV, single-payment PV and the year-end deposit used in Chapter 2. Moving 100 to the beginning adds 5 at 5%. | 3, 14, 19, 20 |
| 3.2 | Tested positive, negative, signed zero and NaN flows. Two periods at 5% give 1,100 simple and 1,102.50 compounded on 1,000. | 3, 14, 19 |
| 3.3 | Distinguished outflow magnitudes from signed entries. Rechecked the contribution order. | 3, 14, 19, 20 |
| 3.4 | Tested period zero, first future hit, absent hit and a loss. Removed a duplicate import. | 3, 12, 14, 18 |
| 3.5 | Confirmed independent default lists, both deposit timings and invalid timing rejection. Removed a duplicate import. | 3, 9, 14, 20 |
| 3.6 | Repeated two closures in both orders and checked five-year amounts against rational powers. | 3, 9, 10, 12, 13, 18 |
| 3.7 | Verified Boolean horizon rejection and search results. The valid lab passed strict checking. The separate bad calls produced three expected argument errors. | 2, 3, 7, 16, 18, 20 |
| 3.8 | Compared the documented FV implementation at negative, zero and positive rates. Checked the Boolean boundary. | 3–5, 15, 18, 20, 22 |
| 3.9 | Replayed PV and FV under the active context. A positive horizon can introduce rounding even at zero rate. | 3, 4, 9, 17, 18 |
| 3.10 | Checked nominal conversion and annualization for five frequencies and three signed or zero quotations. | 3, 4, 21 |
| 3.11 | Compared staged PV with a direct rational reference over one full year for each quotation and frequency. | 3, 4, 11, 21 |
| 3.12 | Tested caller precision 3, 6, 28 and 60 with inexact trapping. Found no flag leakage in these probes. | 1, 3, 4, 6 |
| 3.13 | Verified three known answers. A temporary multiplication defect produced 156.25 in place of 100 for the first case. Added guidance on isolating temporary modules. | 3, 8 |
| 3.14 | Checked seven public functions, including periods 0 and 1,000. The demo matched all four lines. A second temporary defect produced 146.41 in place of 100. | 3, 8, 17, 21 |
| 3.15 | Checked identifiers 1–20 and clarified the evidence required for the deliberate defect. Numbering alone cannot establish answer correctness. | 3, 8, 14 |
| Companion | Corrected the contract for decimal scale and lost positive values. Recalculated selected answers including quarterly conversion, negative rates and monthly compounding. | 3, 8, 14 |

## Reproduction and limits

Run the [Chapter 2 sequence](ch02_review.md) through ch02_checks.py, then the following commands from the Book 1 root in a disposable trusted checkout.

```sh
python qa/book1-audit/ch03_suites.py
python qa/book1-audit/ch03_checks.py
python qa/book1-audit/editorial_queue.py
```

- [Independent checks](ch03_checks.csv) include 254 new cases, two of them structural. The earlier [foundation comparisons](foundation_checks.csv) contribute 84. Exact rational targets use the recorded absolute tolerances, including magnitude-scaled tolerances for very small and very large values. These tolerances are specific to selected fixtures.
- [Suite transcript](ch03_suites.log) records 12 testing methods, 12 project methods and seven companion methods. All 31 passed together and individually. Subtests and repeated runs do not increase the method count. Both temporary defects failed on expected values. Restored files passed. Six assembled modules passed strict mypy 2.5.0 for Python 3.10 and 3.12 targets. Runtime was Python 3.12.16 only.
- [Foundation inventory](foundation_blocks.csv) covers 123 Chapter 3 excerpts, 80 as printed, 41 using setup and two using lab imports. [Diagnostics](foundation.log) include intentional teaching errors in 3.2–3.7. The exercise sheet has no Python fences. No new embedded unit coverage is claimed for the thirteen unassembled entries. Platform portability, independent review, all possible inputs, interactive access and the final release decision remain open.
