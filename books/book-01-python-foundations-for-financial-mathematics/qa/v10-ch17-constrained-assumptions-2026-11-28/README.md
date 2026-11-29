# V10 — Section17.6 constrained optimization assumptions

Source pin `cd4b8e94f484ede53d827059ec995f18bef6a8fe`. Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):138 supplemental predicates pass each run; exact standard-library listing compiles and12 existing methods pass. Exact SciPy SLSQP snippet executes, returns .4/.6 and .0388.

Five rational convex risk fixtures cover interior, active upper/lower bounds, singleton and flat optimum; independent reduced variance and feasible directional derivative signs check actual analytic results and all21 sampled positions per interval. The finite penalty counterexample uses actual source grid solver on an independently supplied objective with .01 penalty factor: it selects a weight above the hard .4 cap, so penalty minimization does not establish feasibility. This is a finite synthetic model comparison, not an arbitrary nonconvex or solver certification. Market estimation, costs, practical constraints and solver tolerances remain external.

Prior [F163](../chapter-17-constrained-review/README.md) retains16 baseline failures,52 corrected predicates,40 answers and12 steps. No source changes/new historical method/workflow/answer/step totals. Next17.7 portfolio optimization. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.
