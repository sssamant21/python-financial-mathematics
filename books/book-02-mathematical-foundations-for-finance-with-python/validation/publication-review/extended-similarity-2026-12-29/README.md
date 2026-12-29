# Extended similarity review of both books · 29 December 2026

The review found short definitions and familiar teaching phrases in common with external materials. Six sections now explain the concepts through a timeline, calculation or reasoning step. The comparisons reviewed did not establish copying of a distinctive worked example, exercise, derivation, table or Python implementation. No basis for adding an adaptation credit or changing a license emerged from these comparisons.

## Materials

The [published baseline](https://github.com/sssamant21/python-financial-mathematics/tree/89c238612908a105b86d696305981cf2d1ca41cf) included 602 HTML pages, 922 tables, 2,222 preformatted blocks, 656 Python files and 216 JSON files. The [source inventory](sources.csv) adds 978 distinct file URLs beyond the [previous review](../similarity-review-2026-12-29/README.md). The selection excluded exact matches to the prior URL list and recorded extraction digests. A work can span many files or appear in another edition.

- 105 PDFs included two eCampusOntario textbooks, 87 MIT OpenCourseWare files, three Society of Actuaries exam resources and 13 other university documents, including Toronto MAT133 notes and Portland State exercises.
- 873 files from 16 public GitHub repositories included 576 Python files, 205 notebooks and 92 Markdown or reStructuredText files. Examples include Think Python, QuantEcon, FinancePy, NumPy Financial and PyPortfolioOpt. GitHub URLs identify revisions. The review read external code without running it.
- The inventory records SHA-256 digests of extracted content and counts of extracted windows by type. Overlapping windows are possible. PDF text extraction can miss diagrams, mathematical notation and column order.

## Editorial changes

| Section | Comparison | Revision |
|---|---|---|
| Book 1 §2.10 | Whirlwind Tour of Python, control flow | Trace what happens next in each loop type and flag a skipped counter update. |
| Book 1 §10.4 | Business Math, rate terminology | Start with the payment period and contrast two annual rate conventions. |
| Book 1 §12.4 | FinancePy zero-coupon example, identical short definition | Mark the promised payment on a timeline and explain issuer performance. |
| Book 1 §16.12 | QuantEcon probability lecture, standard deviation units | Convert 0.0009 monthly variance to 3% volatility. |
| Book 2 §6.4 | Purdue duration notes, annuity timing | Move every payment one period earlier and retain both time indices. |
| Book 2 §12.4 | Toronto MAT133, elementary row operations | Explain reversibility and the role of the augmented column. |

## Evidence and interpretation

[Direct matches](matches.csv) records the strongest observed run per type and file pair. The index retains the first book location for a repeated sequence. Counts are screening leads, not totals of occurrences. The word scan uses lowercase alphabetic runs, ignores numbers and punctuation, and requires seven words with at least 25 letters. A normalized match may hide different input amounts.

| Test | Before | After |
|---|---:|---:|
| Seven words | 46 | 46 |
| Eight words | 8 | 9 |
| Nine or more words | 4 | 0 |
| Four or more consecutive trimmed nonblank lines | 5 | 5 |
| Six consecutive nonempty HTML cells against pipe-delimited rows | 0 | 0 |

All five line matches were integer sequences in Book 1 §2.8. Remaining phrases included standard rate conventions, linear algebra terminology and routine directions to subtract equations.

The broader screen ranked overlapping passages by weighted cosine similarity of normalized terms, word pairs, context, scenarios, numeric sequences, table entries, formula fragments, variable-independent steps, code tokens, renamed tokens and syntax patterns. Review concentrated on high-ranked candidates. For example:

- Book 2 §18.10 and the 2018 actuarial sample question 376 both address duration. Their maturities differ (two versus ten years). Book 1 §12.17 and question 449 use different principals and problem setups.
- Book 1 §13.13 return rows matched short sequences in an MIT numerical grid. The labels and economic meaning differed. PDF table detection used number-rich text windows, so it cannot establish identical layouts.
- Book 2 §9.3 shares first-order notation with Toronto notes. Normalizing symbols also paired Book 1 §1.9 portfolio weights with a basis expansion. Neither comparison identified a repeated distinctive derivation.
- Book 1 §8.9 plotting calls share common keyword arguments. Book 2 §12.9 and a Gauss-Seidel implementation share numerical programming patterns. The matching syntax alone did not show a shared implementation.

The repeat direct scan used the revised pages. The site audit found zero issues across 602 pages, 14,995 internal links and 5,572 fragment links. Checks preserved links, IDs, code, tables and MathML on all six revised pages.

This is a targeted editorial screen. Repository selection was partial. Notebook outputs and image-only text were outside the comparison. Ranked analysis capped individual Python inputs at 80,000 characters and syntax comparison required parseable code. It can miss extensive paraphrase, translations, changed examples and material absent from the sample. It cannot certify originality or establish legal clearance.
