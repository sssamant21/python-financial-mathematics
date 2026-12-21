# Chapter 13 — selected claim-level reference and reporting review

Date: 2026-12-21. Baseline: `3dc41c605bdcea2e9f762a737a7629c767c58cef` (current main before work).
Scope: selected return/performance definitions and conventions across 13.01–13.15. This is assistant editorial and mathematical QA, not external review, standards compliance, or release acceptance. The earlier reference-availability audit is a distinct record.

## Source crosswalk (reviewed 2026-12-21)

The following public publisher/author passages were checked against the indicated claims; references are added or made more specific in the manuscript. Descriptions below are paraphrases, not copied source text.

| Section | Claim checked | Source / location and scope |
|---|---|---|
| 13.01 | Price and income returns, real purchasing power; equivalent annual mathematics versus reporting | [Zivot, Return Calculations](https://bookdown.org/compfinezbook/introFinRbook/Return-Calculations.html), §1.2.2 (real return via deflated prices); [GIPS handbook](https://www.gipsstandards.org/standards/gips-standards-for-firms/gips-standards-handbook-for-firms/), 2.A.12 discussion. |
| 13.02 | Price ratio minus one, compounding, FX conversion | Zivot §1.2.2; FX check independently uses terminal domestic wealth. |
| 13.03 | Gross factor versus gross-of-fees terminology | Zivot §1.2.2; GIPS handbook §2 bundled-fee discussion distinguishes transaction-cost deduction, management fees and pure gross measures. |
| 13.04 | Log of price ratio, telescoping across time, stable elementary functions | Zivot §1.2.3; [Python 3.12 math](https://docs.python.org/3.12/library/math.html#power-and-logarithmic-functions), log1p/expm1 accuracy guidance. |
| 13.05 | Gross factor chaining | Zivot §1.2.2; terminal wealth reconciliation. |
| 13.06 | Exponent-based annual-equivalent conversion; short-horizon presentation | Zivot §1.2; GIPS handbook 2.A.12 and discussion, including sub-year XIRR. |
| 13.07 | Single-period price plus dividend return | Zivot §1.2.2 dividend example; costs in this book's example are separately assumed. |
| 13.08 | Arithmetic mean versus compound mean | Zivot §1.2.2.7; independent terminal-wealth root. |
| 13.09 | Every-flow valuation, geometric link; Modified Dietz is estimation | GIPS handbook §2 time-weighted methodology discussion; compare full segmentation with large-flow and weighted-flow estimates. Exact source uses an explicit pre-flow convention and is not a complete standards implementation. |
| 13.10 | MWR reflects amount and timing of flows; IRR equation and annual-effective XIRR reporting scope | GIPS handbook 2.A.29 and 2.A.12; terminal cash-flow convention and Actual/365 Fixed used here. Independent closed-form two-flow check. |
| 13.11 | Volatility as return dispersion; downside convention | [OpenStax Principles of Finance §12.4](https://openstax.org/books/principles-finance/pages/12-4-historical-picture-of-returns-to-stocks); [Kidd, The Sortino Ratio](https://rpc.cfainstitute.org/-/media/documents/code/gips/the-sortino-ratio.pdf), 2012, pp. 1–2. Sample denominator independently checked. |
| 13.12 | Peak-to-trough percentage loss | [Morningstar maximum drawdown definition](https://www.morningstar.com/investing-terms/maximum-drawdown); negative sign and tie/recovery policies are book conventions. |
| 13.13 | Mean and variability of differential returns; time dependence; downside deviation | [Sharpe, The Sharpe Ratio](https://web.stanford.edu/~wfsharpe/art/sr/SR.htm), 1994, Time Dependence and Related Measures; Kidd pp. 1–2; Morningstar definition for drawdown denominator. Scaling distinction derived below. |
| 13.14 | Project return and cash-flow contracts | Zivot §1.2, GIPS §2, Sharpe differential-return discussion; fixture-level TWR independently reconciled. Project outputs are educational; scope is not a compliant performance engine. |
| 13.15 | Formula sheet links to source conventions; IRR versus TWR | Zivot §1.2, GIPS 2.A.12 and §2, Sharpe differential-return discussion; independent TWR and quadratic root. |

None of the sources is represented as approval or authorship of the manuscript. Background links are retained as background. Selected claim support reviewed, not every sentence, all Calmar/information-ratio variants, FX/data-vendor standards, or copyright/licensing of every external asset. The mathematics and example calculations are expressed independently.

## Findings and fixes

Six editorial acceptance predicates failed against baseline (see [initial.txt](initial.txt)); corrected text and links cover six loci. The actual mathematical results were valid.

- 13.01, 13.06 and 13.15: distinguish a mechanical annual equivalent from sub-year historical performance reports within GIPS scope. A 5% six-month gain corresponds mathematically to 10.25% annual-equivalent, but the actual period performance is 5%. 90 actual days at 2% produce 8.3623648654% on Actual/365 Fixed.
- 13.03: clarify which costs are reflected in the GIPS gross-of-fees and net-of-fees terminology.
- 13.10: retain annual-effective XIRR for the model, state conversion to period rate under the sub-year reporting rule. The two-cash-flow example -100 on Jan 1 and +110 July 2 (182 days) has annual equivalent `1.1**(365/182)-1` ≈ 21.0633821537%; reverse to 10% for the elapsed period.
- 13.13: normality is not needed for additive moment scaling. For common mean and variance with zero serial covariances, sum mean is k times mean and variance k times variance. Hence ratio scales by sqrt(k) for additive differential returns. This is not a general result for compounded returns or risk interpretation. A skewed finite-support distribution with independent draws verifies the variance identity by enumerating the nine equally weighted pairs.

## Reproduction and evidence

From repository root, run:

```bash
python books/book-01-python-foundations-for-financial-mathematics/qa/ch13-claim-review-2026-12-21/check_ch13.py books/book-01-python-foundations-for-financial-mathematics
```

Python 3.12.16, isolated temporary directories for the exact extracted listings, standard library only. [initial.txt](initial.txt) retained baseline with 6 editorial failures; [rerun.txt](rerun.txt) gives corrected results. Listing hashes for all fifteen sections match between both runs, source code unchanged. 15 standalone native suites / 180 methods passed each run; 21 extra method comparisons and one supplemental nonnormal moment identity passed; six editorial wording predicates passed after correction. No new historical unique native method, lab workflow or exercise counts. These supplemental comparisons and wording predicates are not independent reviewer sign-off. The check script verifies wording presence, not truth or external source availability.

Independent expectations include rational wealth factors and flow weighting, Decimal root/powers, sample variance from three observations, drawdown from peak 120 to 90, and quadratic IRR from multiplication by the square of the discount factor. Full-book regression remains the separately recorded previous snapshot; no new full-book pass claimed. No platform, notebook UI or external reviewer execution; F28/platform and external review remain deferred under release scope, and broader F32 remains open.

Next: continue selected claim-level references through Chapter 12 fixed income and other remaining chapters; separately complete rendering/anchor/accessibility, attribution and resolved dependency review before readiness reconciliation.
