# Manual editorial review of Book 1 Section 2.12 and Book 2 Section 2.8

[Previous review](../manual-review-2-11-and-2-07/README.md) · This pass has covered 48 of 537 sections, including 25 of 322 in Book 1 and 23 of 215 in Book 2.

## Findings and corrections

- [Investment Scenario Analyzer](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.12-chapter-project-investment-scenario-analyzer.html) now distinguishes shared validation failures from individual return rejections. The decimal value 5 represents 500%, while an integer 5 fails the type check. Updated messages identify the limits more clearly. The default projection and stopping rules are unchanged.
- The new first-year example compares end-of-year and beginning-of-year deposits. At 5%, these produce $31,250 and $31,500 respectively. The chapter explains why balances recorded in different years cannot be ranked as wealth on a common date. It distinguishes rounding for display from rounding during arithmetic.
- [Scaling and Algebraic Validation](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.08-scaling-and-algebraic-validation.html) now explains how to change monetary units while keeping the quantity and unit price consistent. The nearly parallel lines example shows how reducing the second right-hand side by one ten-billionth moves the solution from (1, 1) to (2, 0). The six worked answers include explicit checks of units, roots and residuals. The original results and Python lab were correct.

See [line edits](changes.csv), [analyzer changes](snippets.csv) and [file identifiers](pages.csv).

## Verification

Run [review_checks.py](review_checks.py) from a trusted checkout with assertions enabled. The [Linux results](results.txt) include six existing analyzer tests. An independent geometric sum with exact fractions confirmed every earlier balance was below the target and verified the four crossing years (12, 10, 9 and 8) and displayed amounts. Additional tests covered reordered inputs, time limits, invalid returns, the scenario count limit and rounding. The Book 2 checks covered the printed lab output, six exercises, 1,215 scaling cases, 162 currency cases, 30 malformed rows and eight rejected calls.

The local scan found 18,516 math elements and no broken targets among 14,997 internal references across 602 HTML pages. Both edited pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow or MathML error elements at 375 and 1,280 pixels. Windows and physical mobile testing remain pending.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/03ff256759aeb60d7e036cc743c6c62908dd831e) changed only the two reviewed pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52894335206), all 26 [public responses](publication.csv) returned HTTP 200 and matched the tested HTML. Run [verify_publication.py](verify_publication.py) from this checkout to verify the previous 24 URLs and both revised pages again.
