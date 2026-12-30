# Sentence-level proofreading of both books

29 December 2026 · [Starting text](https://github.com/sssamant21/python-financial-mathematics/tree/5a4e9224df9c78a12e540ff41423eed5e31ac0c7/books) · [Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/6c61f0f07907138718a8245cf4176bd7af790e4f)

| Book | Chapters edited | Files changed | Lines with wording or structural edits | Lines with introductory punctuation only |
| --- | ---: | ---: | ---: | ---: |
| Python Foundations for Financial Mathematics | 21 | 78 | 47 | 57 |
| Mathematical Foundations for Finance with Python | 21 | 125 | 33 | 160 |
| Total | 42 | 203 | 80 | 217 |

The [comparison register](changes.csv) gives the exact location and text of each edit. The [source inventory](pages.csv) pairs the 600 distinct Markdown files with reader pages and records their Git identifiers. The Book 1 section tracker reflects the revised manuscript identifiers. Earlier test outcomes remain associated with their original runs.

## What changed for readers

- **Book 1, Chapters 1–8.** Long checklists now separate validation, arithmetic and reporting. The examples explain what a duplicate record would conceal, how to preserve state after a failed command and why a read-only array can still share storage with its input.
- **Book 1, Chapters 9–15.** The objectives distinguish valuation dates from payment dates, cash costs from financed costs and standard errors from standard deviations. The fixed-coupon example introduces the annual yield before defining the periodic yield.
- **Book 1, Chapters 16–21.** The revised text identifies which operation rejects invalid data, which limits apply before calculation and what happens when rounding changes a nonzero result to zero. It also explains why an all-zero cash flow stream cannot determine a unique rate.
- **Book 2, Chapters 1–7.** The revised exercises distinguish infeasibility from a feasible decision to take no action. They explain why a sum of powers cannot be simplified using the product rule and how to check the timing of annuity payments.
- **Book 2, Chapters 8–14.** The text clarifies one-sided payoff slopes at zero, the role of asset labels in vector calculations, the rank test for consistency and the effect of scaling an eigenvector.
- **Book 2, Chapters 15–21.** The revised passages distinguish fixed inputs from decision variables, identifying roots from proving completeness and equal-date payments from cash flows on different dates.

## Scope of the sentence checks

The [page inventory](inventory.csv) covers 602 HTML files, including both books, shared material and alternate entry pages. Reader text was extracted from the main content, keeping sentence context within each paragraph, list entry, heading, table cell or caption. Preformatted code, navigation and scripts were excluded from prose checks. Inline code and mathematics were represented by placeholders during language analysis.

English sentence segmentation with Node.js Intl.Segmenter produced 127,974 units before editing. These include short labels, fragments and repeated material such as the two Book 1 entry routes. The count is not a count of unique complete sentences. Each page was checked locally with Harper CLI 3.5.0 in US English, supplemented by checks for repeated words, grammar, spacing and terminology. The five most frequent types of suggestions included specialist spelling, compound words, optional serial commas, capitalization and technical uses of negative prefixes. The 22,386 raw suggestions include false positives and optional stylistic choices. They are not confirmed errors. Examples include variable names, Python exceptions, the adjective nonnegative and the names of mathematical results.

The review combined automated checks across the text with contextual editing of selected passages. It did not include an independent professional editor reading every sentence. After revision, the same segmentation yielded 128,149 units. A second grammar pass covered 511 new or revised segments, including the shorter sentences produced by splitting long passages. Mathematical notation, technical terminology and intentional examples were retained where language suggestions would change their meaning.

## Verification

The source and HTML comparisons preserved code, mathematical markup, HTML tags, navigation and link destinations. The combined audit found no page issues across 925 tables, 2,222 preformatted blocks, 14,996 internal links and 5,572 fragment references. All 18,516 MathML expressions passed structural checks. The reference register matched all 2,228 external citation occurrences. No new execution of the labs, mathematical recertification or external citation review was performed.

The [browser checks](layout.csv) cover each of the 203 revised files at widths of 375 and 1,280 CSS pixels using the local release copy. All 406 checks found main text, no document-level horizontal overflow and no MathML error nodes. This test allows wide tables and code samples to scroll inside their own containers.

The [live response log](live.csv) records HTTP status codes and expected and received SHA-256 digests. The 602 HTML files, two directory URLs and five shared assets returned HTTP 200 and matched the release. Revision-specific queries were used for the full comparison.

A separate [chapter sample](direct.csv) fetched one revised page from each of the 42 chapters at the ordinary public URL without a query string. All 42 responses matched the release.
