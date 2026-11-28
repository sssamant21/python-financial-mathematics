# V10 — Section16.15 portfolio engine assumptions

Source pin `9192b15c24f57a0095f8184a26c282b5b07152ad` (unchanged by subsequent checkpoints). Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):114 supplemental predicates pass each run; exact listing compiles and12 existing native methods pass.

Independent rational dollar ledger checks two successive three-asset drift and frictionless rebalance periods, ending NAV, holdings, cash-neutral trades, turnover and cap decisions. Hypothetical transaction cost reduces NAV in a supplemental ledger; source does not implement cost-aware trade sizing. Actual historical covariance feeds a risk report across six aligned permutations and three common stress scales; independent portfolio-return sample moments and contribution totals agree, including undefined volatility contributions at zero variance. Historical moments are separate from forecast inputs; label/timestamp/currency and actual execution remain caller obligations.

Prior [F156](../chapter-16-engine-review/README.md) retains25 baseline failures,80 corrected predicates,30 answers/twelve lab steps/twelve checklist records. No source changes/new historical method/workflow/answer/step totals. Next16.16 chapter assessment. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.
