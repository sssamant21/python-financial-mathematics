# Chapter 12 — selected fixed-income claim and reference review

Date: 2026-12-21. Source baseline: `3bfc41703b653f173bc9fa6f70f8212926359d87` (current main at start). All 17 numbered manuscript file Git blob hashes were compared with that pinned GitHub revision before edits; see [source manifest](source-manifest.tsv). This is scoped assistant editorial and numerical QA, not independent review, standards compliance, market data calibration, regulatory advice, or release acceptance.

## Selected claim crosswalk

The below author/publisher sources were inspected on 2026-12-21. Descriptions are paraphrases. The public CFA Institute overview pages were inspected, not the restricted complete readings. Broad background links are not treated as evidence of individual formulas.

| Section | Selected claim and source |
|---|---|
| 12.01 | Bond terms, coupon and price distinction, credit risk; [OpenStax 2e §10.1](https://openstax.org/books/principles-finance-2e/pages/10-1-characteristics-of-bonds) and [§10.2](https://openstax.org/books/principles-finance-2e/pages/10-2-bond-valuation). |
| 12.02 | Coupon/principal ledger, timing and discounted values; OpenStax §10.2 (including semiannual calculator example). |
| 12.03 | Coupon annuity, single terminal principal, premium/par/discount for matching conventions; OpenStax §10.2. The nonnegative-yield teaching scope of 12.01/12.03 is retained. |
| 12.04 | A zero coupon promises one payment; [TreasuryDirect STRIPS](https://www.treasurydirect.gov/marketable-securities/strips/) describes individual principal and coupon components. Book model yields are not Treasury-bill quotations. Negative-yield price and root checked independently. |
| 12.05 | PV sum and date-specific discount factors; OpenStax §10.2 and [Bank of England terminology](https://www.bankofengland.co.uk/statistics/yield-curves/terminology-and-concepts), nominal zero coupon yields. Clean/full distinction by [FINRA Rule 11620](https://www.finra.org/rules-guidance/rulebooks/finra-rules/11620), paragraph (a), within stated scope. |
| 12.06 | Nominal YTM and coupon-frequency conversion; OpenStax §10.2, semiannual calculator example. Reinvestment and price risk discussed in [CFA Institute duration overview](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/yield-based-bond-duration-measures-and-properties). Terminal-wealth example is independently derived. |
| 12.07 | Price-yield slope and curvature; OpenStax §10.2 and CFA Institute duration overview, [convexity overview](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/yield-based-bond-convexity-and-portfolio-properties). Independent central difference verifies normalized derivative formulas. |
| 12.08 | Accrued interest added for applicable settlement; FINRA Rule 11620 (a),(b), and [TreasuryDirect purchase/reopenings guidance](https://www.treasurydirect.gov/marketable-securities/buying-a-marketable-security/). Rule 11620's 30-day months/360-day year are not the classroom actual-day fraction. Neither the example nor code claims universal settlement compliance. |
| 12.09 | Macaulay versus modified duration; CFA duration and convexity overviews. PV weights derived and checked under nonnegative promised payments. |
| 12.10 | Modified duration, money duration and per-bp price estimate; CFA duration overview. Code uses negative normalized first derivative; positive DV01 for conventional long position. |
| 12.11 | Convexity improves local duration approximation; fixed-cash-flow versus rate-dependent cash-flow instruments; CFA convexity and [curve-based and empirical measures overview](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures). |
| 12.12 | Portfolio weighted risk and common parallel shock versus curve exposures; CFA duration, convexity and curve-based risk overviews. Position values summed independently. |
| 12.13 | Distinguish par, spot, forward and constant maturity rates; Bank of England terminology, [Treasury interest rates FAQ](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/interest-rates-frequently-asked-questions) (Are CMT rates the same as actual securities? Are CMT yields annual yields?), and [Fed yield curve models](https://www.federalreserve.gov/data/yield-curve-models.htm). |
| 12.14 | Individual cash-flow discounting and compounding; Bank of England terminology and [yield curve FAQ](https://www.bankofengland.co.uk/-/media/boe/files/statistics/yield-curves/frequently-asked-questions-yield-curves), compounding frequency; Treasury FAQ contrast. |
| 12.15 | Forward consistency and distinction from expected short rates; Bank of England terminology (nominal forward rates) and [Fed three-factor model](https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm), term premium discussion. |
| 12.16 | Project scope and input conventions, cash-flow price, yield risk and spot-price equivalence; OpenStax §10.2, CFA duration/convexity/curve-based public overviews, Bank of England terminology. |
| 12.17 | Formula sheet and selected applied checks; OpenStax §10.2, CFA duration and convexity overviews, Bank of England terminology. |

All 17 reference lists now contain a claim-specific source. Mathematical formulas and calculations are independently derived; source labels do not imply source authorship or approval. Not every ancillary statement, product-specific tax treatment, regulatory jurisdiction, curve-calibration algorithm, license, or cited background URL was reviewed here.

## Editorial improvements

Seven defined wording predicates failed initially and passed after changes; only the zero-weight wording was a direct mathematical precision correction. Others are explanatory scope/interpretation improvements, not seven observed numerical defects.

- 12.06: distinguish IRR on promised payments and actual reinvestment: for a two-year 10% annual coupon par bond, terminal wealth = 1000 + 100 + 100 × 1.10 = 1210 at 10% reinvestment; at zero, 1200. Terminal CAGR = sqrt(1.20) − 1 ≈ 9.5445%. The IRR does not change merely because coupons are held as cash.
- 12.08: the stated dates have 90 elapsed actual days in a 181-day coupon period; 30×90/181 ≈ 14.917127. An applicable 30/360 convention gives 30×90/180 = 15.00. The example is illustrative, not a comprehensive rule implementation.
- 12.09: zero interim payments have zero PV weights; use PV-weighted average time rather than cash-flow-weighted alone.
- 12.13–12.14: CMT yields are par-curve bond-equivalent quotes, not annual-effective zero rates. Compounding conversion cannot make a par rate into a zero rate. For an illustrative annual-coupon bond at par 100, annual coupon 4 with one-year spot 3%, the two-year DF is (100−4/1.03)/104. This differs from 1/1.04². This synthetic example is not the Treasury's actual calibration procedure.
- 12.15: federal reserve model-dependent term premiums distinguish forwards and expected short rates.
- 12.17: signed DV01 convention explicitly identifies P&L sign.

## Reproduction

From repository root:

```bash
python books/book-01-python-foundations-for-financial-mathematics/qa/ch12-claim-review-2026-12-21/check_ch12.py books/book-01-python-foundations-for-financial-mathematics
```

Python 3.12.16, standard library only, complete exact native listings in isolated temporary directories. [Initial output](initial.txt) retained seven wording failures. [Corrected rerun](rerun.txt) passed. All 17 exact listing SHA-256 hashes match between runs: no Python listing changed. 17 native suites/204 existing methods each passed; 33 supplementary comparisons against source functions (including property checks) and 3 separate illustrative contrasts passed. Seven textual presence checks passed on rerun; not automated verification of external source truth. Numerical oracles use an independent backwards-discounted rational payment ledger, two-sided numerical differentiation of that ledger, closed-form zero-coupon/forward rates, rational accrued interest and spot factors, and actual source portfolio repricing. No new historical unique methods, lab workflows or exercise counts. Earlier full-book regression remains the separately pinned previous snapshot.

Remaining: wider claim-level source review (Chapter 11 and other chapters), rendering/anchor/accessibility, attribution and resolved dependency review, final readiness and outstanding F32 scope. Platform-specific execution and external review remain deferred under RELEASE-SCOPE, not passed.
