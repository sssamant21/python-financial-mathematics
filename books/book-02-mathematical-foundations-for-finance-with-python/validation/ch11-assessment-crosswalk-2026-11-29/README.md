# V306 — Chapter 11.10 final assessment answer/rubric/report crosswalk

Pin `42cec39594eb09b71a303284972a488e85424738`. Run `python -B review.txt`. [Results](results.txt), [repeat](repeat.txt): 2833 supplemental predicates each; 216 independent price/holding/return order triples. Exact CLI and existing checker pass. All 30 answers reviewed; no executable source change.

| Answer | Disposition and independent expectation |
|---|---|
| 1–6 | Sum (-2,4,4), scale (-4,2,-6), dot -10, norms 6, sqrt(14), 3; scale/dot supplemental, sum/norm native |
| 7–12 | squared distance76, zero dot, angle45°, projection (3,3), residual (1,-1), identity20=18+2; projection native, remaining derivations supplemental |
| 13–20 | position values50000,-10000,20000; weights .5,-.1,.2; net .6,gross .8,long .7,short .1; gap40000; P&L1900, contribution .019. Native portfolio |
| 21–23 | name cap .4 fails on .5, gross cap .75 fails on .8; signed60000 versus naive100000; caps supplemental decision based on native outputs |
| 24 | exact matrix-row dot products .005,.011; supplemental |
| 25–30 | conceptual: covariance/horizon needed for volatility; geometric orthogonality not statistical independence; zero denominator invalid; broadcasting shape is not label alignment; external positive NAV denominator; feasibility not optimality/suitability |

Rubric: arithmetic/norms, geometric projection/orthogonality, valuation/exposures, scenario/constraint interpretation, and label/shape/unit/numerical rejection all dispositioned; mandatory misaligned labels, zero NAV, nonfinite input, zero-direction projection each actually rejected. No examination score assigned. Both draft report flags false; CLI JSON matches assessment. External NAV verification, assumptions, reviewer/model/platform/release/canonical acceptance remain open. V305 baseline failures retained. Next full pinned runtime refresh then Chapter12. All38 COV partial, none closed.
