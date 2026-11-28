# V294 — 11.6 projection answer/report crosswalk

Source pin `9192b15c24f57a0095f8184a26c282b5b07152ad`. Run `python -B review.txt`. [First](results.txt), [repeat](repeat.txt):615 supplemental predicates pass per run; both exact Python files compile and CLI/checker pass. V293 initial and corrected range evidence remains separate.

| Exercise | Independent disposition |
|---|---|
| 1–3 | Horizontal projection (3,0), residual (0,4), coefficient3; actual source. |
| 4–6 | Dot7/denominator2=3.5, residual (−.5,.5), residual dot zero; actual source. |
| 7–9 | Perpendicular projection zero; reversed axis projects (2,0) with signed scalar −2; direction (0,2) gives scalar4; actual source. |
| 10 | Zero direction denominator zero; actual rejection. |
| 11–13 | Projection (75,75,0), residual (25,−25,−20), residual squared norm1650; all36 feed-order pairs and two signed scales executed. |
| 14 | Coordinate residual orthogonality is not independence; conceptual, no statistical model. |

The applied report's coefficient75, signed scalar150/sqrt(2), residual norm sqrt(1650), relative norm sqrt(1650/12900), six component values, orthogonality and squared-energy diagnostics agree; flags remain false. Axis/units/label/zero-direction validation executed. No numerical source changes. Next full pinned refresh; all38 COV partial,none closed; no reviewer/platform/model/release/canonical approval.
