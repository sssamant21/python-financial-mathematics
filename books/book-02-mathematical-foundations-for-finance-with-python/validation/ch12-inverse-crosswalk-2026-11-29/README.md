# V324 — Section12.6 inverse/determinant worked-answer crosswalk

Pin `0b206b7e0cbf7d1aa381eebbcb3f2e978ad4026e`; executable source unchanged. Run `python -B review.txt`. [Initial runner failure](initial-runner-failure.txt) retained: supplemental Fraction matrix passed to strict float/int API; fixture converted to representable float. [Results](results.txt), [repeat](repeat.txt):14695 predicates pass twice;625 small integer matrices and4464 known-solution RHS fixtures (all9 solutions for each of496 nonsingular matrices), independent determinant permutation formula and both inverse-product residual identities. Exact CLI/checker pass.

| Answers | Disposition |
|---|---|
| 1–5 | Native determinant−3, singular0, inverse adjugate and both products, singular rejection |
| 6–12 | Supplemental determinant I3=1, native transpose/product/row-swap identities, triangular24, 3D scale8, rectangular input rejected |
| 13–16 | Near-singular perturbation witness, direct solve and exact financial allocation2/1 across eight labeled permutations |
| 17–18 | Proportional hedge limitation, determinant scale not condition: scalar identity matrices have condition1 but determinants1e−200,1,1e200 |

Eighteen answers reviewed, no arithmetic correction necessary. Escaped command markup and scoped evidence link corrected. All report fields/flags checked, selected invalid references/shape, unit and tolerance policies exercised in checker/crosswalk. V323 failures retained. Exact integer and small fixture scope; no production rank/conditioning or external acceptance. Next full pinned refresh then12.7. All38 COV partial,none closed.
