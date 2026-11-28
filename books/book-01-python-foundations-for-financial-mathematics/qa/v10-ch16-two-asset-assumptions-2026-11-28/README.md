# V10 — Section16.9 two-asset model assumptions

Source pin `0b00f197f6221b07ff814dcb9ace2472172793ba` (unchanged in later checkpoint). Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):263 supplemental predicates pass each run;12 existing native methods pass.

Four finite common/residual sign laws construct correlations 0,+.6,−.6,+1 with fixed .2/.3 marginal volatility. Exact rational enumeration gives risk at every one of 21 feasible grid points per regime; source frontier returns and variances agree, and native minimum variance is no greater than any enumerated grid value. Reversing expected-return ordering changes which endpoint is dominated by the minimum-risk allocation; tested under stated long-only constraints. Four target return weights reconstruct the requested expected returns. Finite laws are synthetic, not market calibration; the frontier is conditional on stated moments, financing/costs and feasible set, not forecast certainty or general optimality proof.

Prior [F150](../chapter-16-two-asset-review/README.md) retains16 baseline failures,85 corrected predicates,30 answers and twelve lab steps. No source changes/new historical method/workflow/answer/step totals. Next16.10 multi-asset portfolios. V10/Book1,F28/F32/F209/F165/F185 remain open.
