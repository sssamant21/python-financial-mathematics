# V300 — 11.8 shape/alignment answer and report crosswalk

Source pin `83a7e1f89d1c45cfab5b4ebb036c6210d8434c29`. Run `python -B review.txt`. [First](results.txt), [repeat](repeat.txt):712 supplemental predicates pass each; both exact Python files compile and CLI/checker pass. V299 range failures and corrected reruns separate. No numerical source change.

| Exercise | Independent disposition |
|---|---|
| 1–3 | scalar (), vector(3,), date-by-asset(4,3) shape conventions; finite shape oracle includes scalar/rank-one/rank-two. |
| 4–7 | trailing-dimension broadcast rules, incompatible(4,3)/(4,), outer(3,1)/(3,) ->(3,3); actual calls. |
| 8 | shape equality alone cannot imply asset identity (conceptual); permutations tested. |
| 9–11 | aligned valuation200+200+250=650; naive positional1000+100+100=1200, difference550; actual aligned and supplemental positional arithmetic. |
| 12–13 | .005−.006+.006=.005 and .010+.003−.002=.011; actual row returns. |
| 14 | square shapes do not distinguish date/asset axes; transposed date-label columns rejected on actual source, not authentication of labels. |

441 shape pairs with ranks0–2 and dimensions0–3 checked via independent left-padding/set oracle, including zero dimensions and incompatibility. All36 price/holding and matrix-column/weight permutations, both date-row orders, duplicate/nonfinite/shape/unit/axis mismatch rejections and actual six report fields checked. No general NumPy broadcasting implementation or financial data provenance claim. Next full pinned refresh due V299 source changes. All38 COV partial,none closed; broader model/platform/reviewer/release/canonical acceptance open.
