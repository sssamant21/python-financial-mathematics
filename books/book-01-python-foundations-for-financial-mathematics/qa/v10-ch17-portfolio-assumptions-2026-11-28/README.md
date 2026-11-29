# V10 — Section17.7 portfolio optimization assumptions

Source pin `29435703efc76b36a6b95a321815dfa06be056e4`. Run `python -B review.py`. [First](results.txt), [repeat](repeat.txt):63 supplemental predicates pass each run, exact formal listing compiles and12 existing methods pass. Exact SciPy demonstration runs and yields .4/.6, expected .056, variance .0388.

Three risk/mean models and three grid resolutions independently enumerate exact rational expected excess and variance. Rank signed Sharpe by sign then squared ratio (reverse magnitude for negative excess); actual grid winner, score, evaluation and zero-risk-skip counts agree. This covers positive and entirely negative excess and a perfect hedge with zero variance. Two opposite mean slopes impose lower/upper active return bounds and attain .07 at .75/.25 respectively. Finite-grid maxima do not establish continuous or general optimizer global acceptance. Rates/funding and target horizon, estimation and transaction costs remain model assumptions.

Prior [F164](../chapter-17-portfolio-review/README.md) retains11 initial failures,55 corrected predicates,40 answers/twelve steps/twelve control records. No source changes/new historical method/workflow/answer/step totals. Next17.8 integration. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.
