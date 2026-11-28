# V288 — 11.4 norm/distance answer and report crosswalk

Source pin `2859cc27445fca360b3d6058533ba6f9f53f6a36`. Run `python -B review.txt`. [First](results.txt), [repeat](repeat.txt):237 supplemental predicates pass each run; exact CLI/checker pass and both files compile. Prior V287 baseline/range corrections retained separately.

| Exercise | Independent disposition |
|---|---|
| 1–6 | 3+4+12=19; sqrt(9+16+144)=13; max=12; zero=0; sqrt(36+64)=10; 3+4=7. Source executed. |
| 7–9 | Difference (−3,−4): L2=5,L1=7,Linf=4. Source executed. |
| 10–12 | Difference (10000,−10000,−10000) gives L1=30000,L2=10000sqrt(3),Linf=10000 USD. Threshold is inclusive; source executed across all36 order pairs. |
| 13 | Signed sum −10000 disguises absolute mismatch 30000. Conceptual distinction; aligned differences tested. |
| 14 | Euclidean norm of an exposure vector is not the sample SD of aligned active returns; conceptual, no statistical tracking-error model executed. |

Applied: all 36 permutations of both three-label feeds preserve exact label mapping, each norm, inclusive limit and dimensionless relative ratio sqrt(3/107). Naive original-versus-GAMMA-first subtraction would produce (50000,−110000,50000), not label-safe differences. Duplicate/nonfinite inputs, mismatched units and zero benchmark reject. Eight CLI report fields match independent expectations and acceptance flags remain false. No new numerical source change. Next full pinned runtime refresh after V287; all38 COV partial, none closed, no reviewer/platform/release/canonical approval.
