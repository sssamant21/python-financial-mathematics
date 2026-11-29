# V328 — Section 12.7 twenty-answer and report crosswalk

Pin `360d9ad29cc908b1642f39a66779b7f53838477a`. [Runnable review](review.txt), [initial](initial.txt), [repeat](repeat.txt). Exact decimal rational algebra derived independently from the two stated matrices; actual assessment source executes and agrees within explicit tolerance with decimal teaching examples. Exact represented binary64 ratios differ slightly from decimal examples (V327). Native identity and singular cases checked; no executable coefficient-perturbation solver claimed.

| Answers | Disposition |
|---|---|
| 1–2 | Definition review: max absolute component and maximum absolute row sum. |
| 3–4 | Native identity=1 and singular rejection; infinity is mathematical convention, not a finite runtime report. |
| 5 | Conceptual: conditioning is potential sensitivity. |
| 6–8 | Rational row sums 3 and 1, product 3. |
| 9–10 | Exact decimal shift (0.01,-0.02), updated (2.01,0.98); native report agrees. |
| 11–13 | Symbolic determinant epsilon; positive epsilon gives (2+epsilon)^2/epsilon; rational substitution 40004.0001. |
| 14–16 | Exact decimal shift (-10,10), updated (-9,11), gross 20; native report agrees within tolerance. |
| 17 | Residual/forward-error counterexample: diagonal (1,1e-10), target (1,1e-10), estimate (1,0). |
| 18–19 | Conceptual distinction and scaling dependence; no separate executable proof. |
| 20 | Design review: monitoring recommendations, no production execution. |

Corrected escaped command-fence markup, clarified sufficient coefficient-perturbation condition (stronger than the invertibility condition), and reconciled stale runtime text. Twenty answer dispositions are not twenty runtime methods. Existing V326/V327 checks retain malformed input and arithmetic boundary evidence. Next pinned full refresh; all38 COV partial, none closed. No independent/platform/release/canonical acceptance.
