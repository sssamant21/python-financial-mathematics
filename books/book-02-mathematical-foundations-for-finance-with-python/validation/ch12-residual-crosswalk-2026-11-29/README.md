# V331 — Section 12.8 twenty-answer and report crosswalk

Pin `627d54ad6660980f76d0bd9a6f6363af5a7116ff`. [Runnable review](review.txt) imports actual source; [initial](initial.txt), [result](results.txt), [repeat](repeat.txt), [native](native.txt). Exact rational decimal arithmetic independently derived from the manuscript, compared with native represented-input assessment within 1e-12 absolute tolerance. Both example reports, label permutation and zero-target behavior pass twice; native checker passes.

| Answers | Disposition |
|---|---|
| 1–2 | Definition/sign: target minus achieved; positive means underexposed. |
| 3–4 | Exact matrix product (5,1), zero residual; native exact case. |
| 5–9 | Exact imperfect product (4.9,.8); residual (.1,.2); norm .2, target norm 5, ratio .04. |
| 10–13 | Matrix row norm 3, allocation norm 1.9, normalized indicator 2/107, forward error (-.1,.1). |
| 14 | Conceptual: conditioning limits inference from small residual; not separate runtime proof. |
| 15 | Zero factor denominator undefined, native aggregate zero-target None when residual nonzero. |
| 16–18 | RATE passes, CREDIT fails, overall rejected; native factor decisions agree. |
| 19–20 | Unit and operational design review; no real portfolio or production operation. |

Corrected escaped command markup, clarified inclusive tolerance and reconciled draft status with prior scoped runtime. Source unchanged. V329 arithmetic evidence retained; V330 full runtime predates that correction. Next 12.9 exposure-matching solver project numerical contracts, then crosswalk and runtime refresh. All38 COV partial, none closed; no independent/platform/release/canonical acceptance.
