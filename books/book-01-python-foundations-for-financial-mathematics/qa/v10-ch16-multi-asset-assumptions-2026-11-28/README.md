# V10 — Section16.10 multi-asset model assumptions

Source pin `0b00f197f6221b07ff814dcb9ace2472172793ba` (unchanged by later checkpoint). Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):114 supplemental predicates pass each run; exact listing compiles and12 existing methods pass.

Nonuniform finite probabilities with three assets (one constant cash-like return) independently derive means, covariance and component contributions from rational scenario payoffs. Actual scenario and covariance routes reconcile for long-only and signed exposure across all six aligned permutations. This does not establish positional inputs are automatically label safe. Exact multi-period wealth ledger distinguishes buy-and-hold drift from resetting target weights; actual source drift agrees with ending holdings/NAV, and exhausted NAV rejects. Rebalanced wealth is supplemental arithmetic, not source trade/cost implementation. Funding, currency, timestamp/asset identity and model calibration remain external assumptions.

Prior [F151](../chapter-16-multi-asset-review/README.md) retains19 initial failures,62 corrected predicates,30 answers and twelve lab steps. No source changes/new historical method/workflow/answer/step totals. Next16.11 correlation and diversification. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.
