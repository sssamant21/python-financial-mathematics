# V291 — 11.5 answer/report crosswalk

Baseline pin `0b00f197f6221b07ff814dcb9ace2472172793ba`. [Baseline](baseline.txt):65 pass/1 fail (missing tolerance report field). [Corrected](results.txt), [repeat](repeat.txt):66/66 pass each run. Run `python -B review.txt`. Both exact Python files compile, checker/CLI pass; [report](report.json) includes the declared 1e-12 tolerance used by the predicate. Existing report values unchanged. V290 range failures/reruns retained.

| Exercise | Independent disposition |
|---|---|
| 1–4 | Dot zero (algebra), angles 90,0,180; source angle calls executed. |
| 5–8 | Dot/(norm product)=1/sqrt(2), angle45; exact two-dimensional dot cancellations 12−12 and 2−2; source calls executed. |
| 9 | Zero vector has undefined angle; rejects. |
| 10–11 | Coordinate orthogonality is not independence or zero covariance under arbitrary return covariance; conceptual. |
| 12–14 | Label alignment, scale-invariant tolerance, and common coordinate units; exact calls check label/axis/unit rejection and positive rescaling. |

All four two-label order pairs and four positive common scales tested with exact orthogonality, angle and cosine. CLI fields and flags checked. Manuscript explicitly requires tolerance recording; added only that field and checker assertion. The [superseded runtime log](superseded-runtime.log) records an interrupted old-source run; no full pass claimed. Next full pinned refresh on new source, then11.6. All38 COV partial,none closed; independent model/platform/reviewer/release/canonical approval remains open.
