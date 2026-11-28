# V285 — 11.3 valuation answer/report crosswalk

Source pin `e08ff2142f17d886cb1f8014657faf8de05c17e8`. Run `python -B review.py`. [First execution](results.txt) and [repeat](repeat.txt): both Python files compiled, exact CLI and checker passed, 25 supplemental predicates passed each time. Earlier V283/V284 initial failures and corrected reruns remain separate.

| Exercise | Independent disposition |
|---|---|
| 1–5 | 10−3+8=15; scalar output (conceptual); 3+8=11; 4+9=13; 0+0=0. Numeric cases executed in both operand orders. |
| 6–9 | 200+200=400; 200+200+250=650; 200−200+250=250; absolute contributions 200+200+250=650. Executed with reordered holdings. |
| 10 | 0.01−0.003+0.008=0.015, executed with reordered returns. |
| 11 | Same-period and return methodology prerequisite is conceptual; vector records do not encode dates or methodology. Caller must ensure coherent period/currency/convention. |
| 12 | 100+100=200 USD, executed with reordered factors. |
| 13 | Orthogonality alone does not imply absence of risk (conceptual). |
| 14 | Identity alignment and missing-label rejection executed; no positional assumption. |

Applied assessment: signed/gross values, weighted return, factor shock, symmetry and distributivity tested separately; units, missing labels and invalid weight sum rejected. CLI JSON matched all five independently calculated numerical fields within tolerance; both acceptance flags remained false. Generic dot is mathematical and requires matching axes/labels; financial wrappers enforce their specific units. Metadata and model assumptions beyond these checks remain caller responsibilities. No numerical source change needed in this batch.

Updated scoped runtime status and navigation. Next full pinned runtime refresh because V283/V284 changed the numerical contracts; V282 counts are historical at its pin, not a fresh full-book result. All 38 COV categories remain partial, none closed. Independent review, platform and release/canonical acceptance remain open.
