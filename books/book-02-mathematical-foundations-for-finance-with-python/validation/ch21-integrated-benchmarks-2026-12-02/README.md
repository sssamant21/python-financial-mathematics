# V-378 — Section 21.9 independent benchmark registry

Baseline revision `ed7d14a8832ff84711fa4b8fdd167abdfaf10160`. The retained baseline passes 2/12 predicates and fails ten missing-benchmark predicates. Existing computed results and pending execution/review/approval states already pass.

The corrected report records analytic derivations and expected results separately from the computed payload for cash flow, sensitivity, replication, allocation and account examples. The allocation objective is represented exactly as `1/200`; the checker derives it with `Fraction` before comparing it with the computed binary64 result. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. Computed results and pending statuses remain unchanged.

This scoped candidate-Linux evidence is newer than V-371 and does not replace its full-runtime counts. Embedded expected values do not prove the implementation, derivations, suitability or acceptance; the external checker performs the comparison. COV-90 and all 38 selected categories remain partial; none closed. Next substantive report/manuscript obligation; refresh the full runtime after further executable accumulation.
