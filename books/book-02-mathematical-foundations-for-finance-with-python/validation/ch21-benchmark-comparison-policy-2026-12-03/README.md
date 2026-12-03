# V-380 — Section 21.9 benchmark comparison policy

Baseline revision `a1600f73948720731ecf83b19ed5cdfe24661959`. The retained baseline passes 2/12 predicates and fails ten missing-policy predicates; only unchanged numerical results and pending execution/review/approval states pass.

The corrected report distinguishes exact represented-value comparisons from the one binary64 absolute-tolerance comparison. It records componentwise exact zero for the selected integer replication residual, exact equality for the selected dyadic allocation weights, absolute tolerance `1e-15` against exact `1/200` for the allocation objective, and no embedded acceptance gate for the sensitivity finite-difference diagnostic. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. Computed results and pending statuses remain unchanged.

This scoped candidate-Linux evidence is newer than V-379 and does not replace its full-runtime counts. The policy applies only to the selected fixed teaching examples; it does not establish general tolerances, supported-platform behavior, independent review, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: another substantive report/manuscript contract, with a full-runtime refresh after further executable accumulation.
