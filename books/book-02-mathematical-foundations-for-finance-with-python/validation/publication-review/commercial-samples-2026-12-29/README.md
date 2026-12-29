# Commercial textbook comparison · 29 December 2026

The review found no substantiated copying of distinctive prose, exercises, worked examples, mathematical derivations, tables or Python implementations in the candidates examined. Four explanations received precautionary editorial revisions. No evidence reviewed warranted an adaptation credit or a license change.

## Scope

The [release examined](https://github.com/sssamant21/python-financial-mathematics/tree/78b86fdbf28a5dd60128bc433ad215a7fa3615ba) contains 602 HTML pages, 922 tables, 2,222 preformatted blocks, 656 Python files and 216 JSON files. The new comparison set excludes exact URL and available extracted digest matches against the [cited materials](../similarity-review-2026-12-29/README.md) and [earlier public sample](../extended-similarity-2026-12-29/README.md).

- [44 publisher PDFs](publisher.csv) include 24 Cambridge excerpts, 16 Wiley samples and four Pearson previews. Topics include compound interest, fixed income, probability, linear algebra, optimization, differential equations, Python and numerical methods.
- [1,785 companion files](companions.csv) from 13 repositories include 1,458 Python files, 309 notebooks and 18 Markdown files. They include Python for Finance, Python for Finance Cookbook, Python for Data Analysis, Effective Python, Think Stats, Think Bayes and Python Crash Course. Revision IDs appear in the URLs. External code was read without execution.
- The 1,829 entries are files. Several editions, chapters or examples can belong to the same work. Inventory digests cover extracted PDF text or serialized repository source segments. Counts describe potentially overlapping windows. Only metadata and review findings are included here.

## Editorial decisions

| Section | Lead | Decision |
|---|---|---|
| Book 1 §12.10 | Wiley 9780470479612, tangent at the initial yield | Explain how to trace the straight-line estimate and the repriced curve from the same starting point. |
| Book 1 §16.5 | Think Bayes, chapter 12 notebook, covariance terminology | Have the reader use row B to compare the B and C columns in the existing matrix. |
| Book 2 §4.4 | Several Wiley time-value samples, variables in the compounding formula | Describe frequency and elapsed time and illustrate eight quarterly periods in two years. |
| Book 2 §20.1 | Wiley 9781119014140, present value wording | Pose the validation problem as finding the deposit needed to fund one promised payment. |

## Checks and interpretation

[Direct comparison records](matches.csv) retain the longest observed run per method and file pair. Repeated sequences use the first indexed book location. A word run requires seven lowercase alphabetic tokens and at least 25 letters. Punctuation and digits are ignored. The initial scan found 20 seven-word and nine eight-word leads. After revision, 17 seven-word and four eight-word leads remained. Neither scan found a longer run. The remaining phrases include names of risk measures and conventional definitions. The sole four-line match was a countdown in Book 1 §2.8. There were no six-cell sequences shared with pipe-delimited text.

A separate code screen used consecutive lexical fragments, including punctuation. Of 16 matches at 24 or more fragments, 15 were repeated separator characters. The other was a typed parameter list and return annotation in Book 1 §17.12 and Data Science from Scratch. The book validates two coordinates and uses a central difference with measured spacing. The companion implementation uses a forward difference. The 46 matches at 42 or more fragments after identifier normalization included repeated dictionary fields, lists, formatted output and DataFrame construction. The screen collapses words inside strings too, which can exaggerate similarity.

[Leading ranked pairs](ranked.csv) show the first three retained comparisons per channel. Weighted cosine ranking used terms, adjacent terms, context, numeric and scenario features, table sequences, formula fragments, normalized mathematical steps, code tokens, renamed tokens and syntax. Selected leads were inspected in context.

- Book 2 §1.1 and a Wiley example both compound at 5% for two years. The book computes total interest on 1,000. The excerpt separates interest on interest on a principal of 100. The arithmetic follows the same familiar rule.
- The Book 1 §10.15 normalized expression resembles a currency futures calculation in Packt chapter 10. The book accumulates a payment over a time interval. The companion uses a domestic and foreign rate spread.
- Book 1 §13.13 return rows matched small integers in ordered pairs. The datasets differ. Book 2 §17.8 shares conventional constrained optimization notation with a Cambridge excerpt. The notation alone did not establish a shared derivation.

The revised site audit reported zero issues across 602 pages, 14,995 internal links and 5,572 fragment links. The four edits preserved code, tables, MathML, IDs and links. The direct text, line and cell checks were repeated after editing.

## Limits

This targeted review cannot certify originality or legal clearance. It covers selected public samples and companion files. It excludes paywalled chapters, private instructor materials, notebook outputs and image-only content. PDF extraction can scramble equations and columns. Numeric windows approximate PDF tables. The ranked analysis capped individual external Python inputs at 80,000 characters and syntax matching required parseable code. Screening may miss translated, rearranged or heavily paraphrased passages. Counts are review leads and do not measure plagiarism rates.
