# V315 — Section12.3 worked-answer and report crosswalk

Pin `6642da70004d1098f0abdb5491d8a383bb1fb452`; executable source unchanged. Run `python -B review.txt`. [Results](results.txt), [repeat](repeat.txt):1649 supplemental predicates pass twice,72 independent asset/weight/factor order triples,343 integer-vector PSD witnesses. Exact CLI and checker pass.

| Answers | Disposition |
|---|---|
| 1–5 | Native transpose(1,4;2,5;3,6), shape(2,4), involution and identity |
| 6–9 | Native left scaling (2,8;6,15), right scaling (2,12;4,15); row/column distinction |
| 10 | Native product-transpose reversal, exact integer fixture |
| 11–14 | Native named weighted rows ALPHA(1,.5), BETA(−.3,.9), totals .7,2.2 against independent rational derivation |
| 15–16 | PSD algebra xᵀAᵀAx=||Ax||² plus 343 selected exact witnesses; identity labels preserve coordinates, independent order triples and rejection checks |

All six report fields/flags checked; shuffled identity can reorder rows while named values remain identical. Four invalid input guards; scope does not claim calibrated exposure or general floating Gram PSD certification. Sixteen manuscript answers reviewed, no new answer correction required; escaped command/inline fences corrected and scoped runtime linked. V314 baseline failures retained. Next full pinned runtime refresh then12.4. All38 COV partial,none closed; broader acceptance open.
