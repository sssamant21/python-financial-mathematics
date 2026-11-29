# V309 — Section12.1 worked answers and lab contract

Pin `44ca83eac223d841d4d37039982fcc7d2c6713b2`; executable source unchanged. Run `python -B review.txt`. [Initial runner failure](initial-runner-failure.txt) exposed escaped Markdown code fences; [normalized-fence first](normalized-fence-results.txt) and [repeat](normalized-fence-repeat.txt) passed after temporary delimiter normalization. Manuscript fences/inline code corrected, [final](results.txt) and [repeat](repeat.txt) execute the verbatim NumPy fence and exact companion CLI/checker,384 predicates each.

| Answers | Disposition |
|---|---|
| 1–4 | supplemental shape(2,3), index6, 20 entries, transpose(2,3) |
| 5–8 | supplemental dimension equality/inner dimension contracts: yes,no,yes (two outputs),no |
| 9–10 | actual named factor exposure .7 and2.2, independently rational dot products |
| 11–14 | conceptual label identity/duplicate ambiguity/ragged rows/axis semantics; actual guards and permutation checks |

72 independent row/weight/factor permutations confirm shape, factor labels, units and rational values; seven invalid-input guards. Native API accepts a matrix with just RATE because no expected factor schema is supplied; manuscript now correctly distinguishes asset mismatch guards from upstream factor completeness. Axis semantics still depend on supplied metadata. Report flags remain false, CLI matches assessment. Fourteen answers dispositioned, not fourteen new tests. No source code change after V308. Next full pinned runtime refresh then12.2. All38 COV partial,none closed; independent review and broader acceptance open.
