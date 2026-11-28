# V10 — Section16.12 efficient portfolio assumptions

Source pin `9192b15c24f57a0095f8184a26c282b5b07152ad`. Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):281 supplemental predicates pass per run; exact listing compiles and12 existing native methods pass.

Two diagonal covariance regimes (with risk rankings reversed), two dyadic three-asset grid resolutions, and two target-return thresholds: independently enumerate rational integer-grid allocations, return/variance pairs, nondominated sets and minimum-risk candidates; actual source agrees. Nested two-asset grids monotonically approach the analytic continuous minimum variance .008 for diag(.01,.04) but even the 32-step grid does not attain it. This distinguishes finite-grid search from continuous optimality. Stress changes the frontier because inputs are assumed, not forecasts. Costs/constraints/calibrated model/continuous optimizer remain outside the lab.

Prior [F153](../chapter-16-efficiency-review/README.md) retains15 original failures,77 corrected predicates,30 answers and12 lab steps. No source changes/new historical method/workflow/answer/step totals. Next16.15 chapter project. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.
