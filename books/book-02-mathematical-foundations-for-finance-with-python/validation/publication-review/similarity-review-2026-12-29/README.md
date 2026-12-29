# Similarity review of Books 1 and 2

29 December 2026 · [Reader assessed](https://github.com/sssamant21/python-financial-mathematics/commit/a31d197fc497bc0e5caab8d07191dd196e205669) · [Previous attribution review](../attribution-followup-2026-12-29.md)

**Decision.** Rewrite seven paragraphs and retain their existing citations. The clearest wording overlap was Book 1 §1.2.14, where the description followed the [Matplotlib introduction](https://matplotlib.org/stable/) closely. The other six changes improve independent explanation of standard ideas. No examined example, exercise, derivation, table or implementation showed a distinctive copied sequence requiring replacement.

## Editorial decisions

| Location | Assessment and revision |
| --- | --- |
| Book 1 §1.2.14 | Replaced the library's feature description with a comparison of portfolios that end the year at the same value. |
| Book 1 §1.11 | Replaced a sequence of facts similar to the Python tutorial with an explanation of the factor of five in the denominator of 1/10. |
| Book 1 §2.3 | Explained a suite by following execution of the selected branch. Preserved the language reference and indentation rules. |
| Book 1 §12.8 | Reframed the TreasuryDirect discussion around how to interpret the first coupon when accrual begins before issue. |
| Book 1 §13.11 | Illustrated the symmetry of variance with two deviations of opposite sign. |
| Book 2 §3.4 | Replaced the conventional wording of the horizontal-line test with a question about units sold at a given profit level. |
| Book 2 §8.4 | Made the input to each derivative explicit, retaining the differentiability conditions and chain rule. |

## Examples of matches examined

- **Exercises and examples.** The Book 2 §18.10 duration exercise and the financial mathematics study guide share zero-coupon terminology. The guide passage uses a different horizon, yield and asset/liability context. The Book 1 §8.9 options example uses standard strike and premium notation. Book 1 §10.4 derives the annuity factors and reconciles three payments of 100 at 10%. OpenStax §8.2 uses different scenarios and amounts. The 25,000 amount also seen in Book 1 §2.12 is an initial investment in a different task. Six exploratory public searches for selected exercise phrases did not establish a new source.
- **Derivations.** The convexity inequality in Book 2 §16.4 and the Runge–Kutta weights in §§19.6 and 19.10 match standard mathematical statements. Checked the surrounding explanations and applications separately. A high formula score alone gives no evidence about authorship of the exposition.
- **Tables.** The Book 2 §7.1 limit table approaches 2 from both sides. The OpenStax exercise uses some of the same offsets but a different function and task. No exact run of six normalized nonempty HTML table cells matched in the direct comparison. Operator tables shared conventional vocabulary.
- **Code.** Book 1 §15.6 and a Matplotlib example both use the first four positive integers and their squares. The lesson tests rank correlation. The source plots the points. The closest structural matches included decimal context options, grouping with setdefault and writing CSV rows. Direct comparison of four consecutive nonempty lines after trimming and stripping prompts found only counting output 1 through 4 in §2.8 against two versions of the Python tutorial.

## Scope and method

[Source inventory](sources.csv) · [Comparison counts](channels.csv) · [Revised passages](revisions.csv)

The input covered 602 HTML pages, 656 Python files and 216 JSON downloads. The [571 cited base URLs](sources.csv) exclude links to this project and combine URL fragments. The comparison used 525 HTML extracts, 43 PDF extracts, two reader text extracts and one publisher catalog record. The SIAM report link supplied the GAIMME PDF. The OpenStax record covers the catalog, with separately cited sections checked individually. Two markup-light sources used additional plain-text extraction. Hashes identify transient extracts. External texts are not included.

1. Extract paragraphs, adjacent passages, exercise text, headings within prompts, numeric series, displayed mathematics, tables and listing text. Overlapping windows are counted separately. Navigation and some other page elements are excluded. Table and code checks used all 922 reader tables and 2,222 preformatted blocks, plus downloaded Python files.
2. Rank candidates with weighted overlap of normalized word sets, word pairs, adjacent context, combined words and values, number pairs, cell sequences, formula tokens, variable-normalized math, Python syntax trees and literal or renamed code tokens. Frequent features were downweighted or excluded. Retain the strongest retrieved book window for each source window in each channel, then group by source and book page. Review selected high matches in context. Syntax comparisons require parseable Python. Listing comparisons cover fragments too.
3. Check repeated seven-word phrases and distinctive combinations separately. A cross-book screen for 24 consecutive alphabetic words in unlinked prose paragraphs found no match. This is separate from the external review.
4. Compare each revised paragraph to the extracted source paragraphs again. No seven-word sequence remained in common. The reported Jaccard values use sets of longer words after basic suffix and stop-word filtering. They are diagnostic scores, not plagiarism percentages.
5. Verify the changed pages preserved code blocks, math, tables, IDs and link targets. The local site scan resolved all 14,995 internal references, including 5,572 fragments. The reference register reconciled all 2,219 citation occurrences.

**Limits.** This is a targeted automated and contextual editorial review. It cannot exclude extensive reorganization, idea reuse without lexical overlap, coincidental similarity, source material absent from the inventory, or content lost during extraction. Numeric and formula matches can be common across unrelated tasks. PDF order, images and formula markup can affect results. No proprietary similarity database, independent human sign-off or legal clearance was obtained.
