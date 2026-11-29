# V334 — Section 12.9 twenty-answer and project report crosswalk

Pin `5475d1e194add572c72fc880ac8bcbe65a9969e2`. [Review](review.txt) imports exact source and derives reference/near-duplicate determinant, inverse, positions, exposures and condition by rational decimal algebra. [Initial](initial.txt), [result](results.txt), [repeat](repeat.txt), [native](native.txt). Both native assessment reports and label permutation pass twice; native check script passes including injected imperfect allocation rejection and exact threshold boundary. Decimal teaching values agree within explicit tolerance; represented binary input reports can differ slightly.

| Answers | Disposition |
|---|---|
| 1–3 | Shape and factor/instrument label interpretation. |
| 4–5 | Exact determinant -3, invertible. |
| 6–11 | Exact (2,1), exposure (5,1), signed residual convention and zero residual, condition 3; native report agrees. |
| 12 | Label permutation native check. |
| 13–14 | Pivoting policy and unique-solution conceptual review; actual singular rejection in native checker. |
| 15–16 | Near-duplicate determinant 1/10000, condition 40004.0001; native agrees within tolerance. |
| 17 | Guardrail rejects fragile case although factor checks pass. |
| 18 | Conceptual/design distinction from trading approval. |
| 19 | Native false certification flags; no independent sign-off. |
| 20 | Editorial/acceptance workflow; not executed security or production acceptance. |

Corrected escaped markup, inclusive pivot cutoff wording, floating-point pivoting motivation and candidate runtime status. Source unchanged. Next full pinned refresh (started on same executable pin), then 12.10. All38 COV partial, none closed; broader acceptance open.
