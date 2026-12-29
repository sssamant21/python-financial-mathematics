# Research papers and online learning materials · 29 December 2026

The clearest similarity was a small Python loop in Book 1 §2.10. It shared the same bounds, skipped value, branch and output as a [Programiz example](https://www.programiz.com/python-programming/for-loop). The loop variable differed. This is a common beginner exercise and the match does not establish its origin. The revised example uses signed cash flows to calculate total withdrawals. Four other passages now use more specific explanations or assumptions.

## Material reviewed

The [baseline release](https://github.com/sssamant21/python-financial-mathematics/tree/8f024a4a15ca835af3508559f4d9ac53e943f2c5) contained 602 HTML pages, 922 tables, 2,222 preformatted blocks, 656 Python files and 216 JSON files.

The [comparison inventory](sources.csv) covers 185 additional public URLs, including 72 PDFs and 113 HTML pages. Screening excluded URL matches with the three prior inventories after normalization, and checked extraction digests against earlier records. Two preliminary course overview pages were excluded from the reported inventory and contributed no recorded matches. Counts refer to files or pages. Related editions and overlapping course materials can contain the same work.

| Category | Count | Examples |
|---|---:|---|
| Research papers and preprints | 52 | Portfolio estimation, tail risk, derivatives, numerical differentiation and reproducibility on arXiv |
| Financial education | 61 | CFA Institute, FinanceTrain, Vanguard, AccountingCoach and Wall Street Prep |
| Course materials | 37 | Harvard CS50, MIT OpenCourseWare, Stanford CS229, Duke, Yale, Waterloo and QuantEcon |
| Python tutorials | 35 | Programiz, Python Course, Python Basics, SciPy Lecture Notes and Python Tutorial |

## Decisions

| Location | Comparison and action |
|---|---|
| Book 1 §2.10 | Replaced the loop described above. The new example skips receipts and zero entries and adds withdrawal magnitudes. It printed 120 on the example and passed four additional cases covering empty, nonnegative, all-negative and mixed inputs. |
| Book 1 §15.7 | A CFA Institute model validation discussion also described recomputing a statistic on bootstrap samples. The revision walks through a sample mean and states the sampling assumptions. |
| Book 2 §1.1 | A Vanguard article used familiar simple-interest terminology. The revision explains why the second year earns 50 and the first year's interest earns nothing. |
| Book 2 §6.10 | Duke's financial mathematics overview also asked for the value of three payments, with different amounts and rates. The new scholarship exercise specifies year-end payments and an effective annual rate. Independent recomputation gave 272.324802937, consistent with the solution. |
| Book 2 §13.2 | MIT linear algebra notes used the standard definition of dimension. The revision asks the reader to choose a basis and count vectors, then states why the choice does not affect the answer. |

The longest direct word sequence was a 14-token bibliography match for David Goldberg's floating-point paper in Book 2 §4.7. The title and attribution were retained. No additional attribution or licensing discrepancy was established in the other candidates examined.

## Evidence

[Direct records](matches.csv) retain the strongest observed run per method and file pair, using the first indexed book location for a repeated sequence. The word scan ignored punctuation and digits and required seven alphabetic tokens totaling at least 25 letters. It found 28 leads before revision and 24 afterward, including the bibliography. Four six-cell matches involved Boolean values or short labels and integers. Two matches of four or more consecutive nonblank lines were countdown sequences.

The initial lexical scan found four matches of 24 or more fragments, all separators. The 14 matches of 42 or more fragments after identifier normalization were repetitive structures such as lists and dictionaries or separators. A separate shorter-block check compared parseable Python loops, conditionals, functions, context managers and exception handlers of at least three lines with names normalized and literals retained. It found the Programiz loop. The revised comparison returned no matching blocks. External code was never executed.

[Ranked comparisons](ranked.csv) give three leading candidates per channel. Weighted cosine screening used words, pairs, context, numeric examples, table entries, formula fragments, normalized steps and code features. Review concentrated on high-ranked leads and direct matches. Shared expressions included a two-asset weighted return, the definition of covariance and a first-order expansion. The comparisons did not establish reuse of a distinctive derivation or dataset.

The updated site passed the 602-page structural audit including 14,995 internal links and 5,572 fragments. Tables, math markup, IDs and links were preserved. One code block changed.

## Limits

The inventory records SHA-256 digests of extracted material and overlapping feature counts. Dynamic or inaccessible pages, private course content and image-only material are outside the comparison. PDF extraction can distort columns, equations and code. Short-block syntax checks used parseable HTML listings and book scripts. PDF snippets received text and feature screening. The process can miss translated passages, substantially rewritten programs and rearranged examples. These results support editorial decisions and cannot certify originality or legal clearance.
