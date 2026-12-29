# Editorial review of both books · 29 December 2026

This review covers the [Book 1](https://sssamant21.github.io/python-financial-mathematics/) and [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) reader sites. The [page inventory](pages.csv) identifies each edited manuscript and its SHA-256 digest. The [live results](live.csv) record the HTTP responses and content hashes for the [published edition](https://github.com/sssamant21/python-financial-mathematics/commit/82942f192f775de546a772110ece2a48014db65c).

| Coverage | Book 1 and shared pages | Book 2 | Total |
| --- | ---: | ---: | ---: |
| HTML pages screened | 359 | 243 | 602 |
| Matched Markdown and HTML revisions | 80 | 59 | 139 |

## Changes readers will see

- Book 1, Chapter 2. Shorter checklists explain how to order validation, choose loop behavior and distinguish internal precision from presentation.
- Book 1, §§6.5, 6.16 and 8.8. Repaired two table delimiters and the absolute-value notation in a third table header. The tables now have 7, 8 and 3 columns and 3, 3 and 5 data rows respectively. Position values, scenario prices and signed and absolute shares were retained.
- Book 1, §§7.18 and 8.3. Clarified time bins, adjacent returns, missing observations and the chart’s inclusive gap threshold.
- Book 1, Chapters 16–21. Separated run-together units, words and values. Added leading zeros in portfolio and numerical examples, clarified correlation notation and distinguished drifted weights from rebalancing targets. Separated local packaging checks from release approval.
- Book 2. Standardized references to the two books and broke up dense passages on functions, inverse domains, weighted least squares, quadratic forms, differential models and validation. Section 19.1 retains its independent review and runtime limitations.

## Method and checks

The baseline was source revision 9eaf759 and Pages revision 3d27c32. Automated screening covered main-content headings, paragraphs, lists and table cells. It flagged possible spelling, grammar, spacing, repetition, terminology and notation issues for contextual review. Code and mathematics were isolated from prose checks. Sentence-length flags use a heuristic threshold of 42 words and fell from 133 to 107. These counts include chapter lists and groups of short tasks. They do not measure grammatical errors.

All 18,516 MathML expressions had annotations and passed structural checks for error nodes, unbalanced TeX braces and selected unrendered commands. The absolute-value annotation in §8.8 uses equivalent delimiters. Comparisons preserved all other MathML, preformatted blocks, inline code, link destinations and HTML IDs in edited pages. Source checks preserved fenced code and inline code. The Book 1 section tracker updates manuscript hashes only. Test results remain those of their original runs.

The site audit counted 925 tables and 2,222 preformatted blocks. It found no page issues across 14,996 internal links and 5,572 fragment references. The external citation register still matched 2,228 occurrences. External destinations were outside this editorial retest.

Local Chromium checks at widths of 375 and 1,280 CSS pixels covered the three repaired tables and Book 2 §§3.3 and 14.4. The checks verified page width, table dimensions and horizontal scrolling where needed. Every HTML file, both book directory URLs and five shared assets returned HTTP 200 with the expected SHA-256 digest in cache-busted requests.

This was an automated review with targeted close reading and editing. Independent line editing, mathematical proof review, fresh lab execution and comprehensive visual testing remain outside this pass.
