# Manual editorial review of Book 1 Section 2.10 and Book 2 Section 2.6

[Previous review](../manual-review-2-09-and-2-05/README.md) · 44 of 537 sections reviewed in this pass, including 23 of 322 in Book 1 and 21 of 215 in Book 2.

## Editorial findings

- [Loop control](https://sssamant21.github.io/python-financial-mathematics/chapter-02/2.10-break-continue-and-loop-control.html) now gives each example its own inputs. Two fragments previously used break outside a loop. The revised examples show the difference between skipping an observation and ending a search. The investment loop has a finite time limit. The repayment schedule displays all twelve payments, including the last payment of approximately $754.00. The search examples distinguish a match in the first qualifying scenario from the earliest match across scenarios.
- [Inequalities and absolute values](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-02/2.06-inequalities-and-absolute-values.html) now explains how a negative divisor reverses a comparison and how zero coefficients, strict bounds and denominator exclusions affect the solution. The weight example converts a relative tolerance to the absolute half-width required by Section 1.7. The six worked answers now show more of the reasoning behind each endpoint. Their mathematical results were unchanged.

The [line edits](changes.csv) cover 43 Book 1 lines and 52 Book 2 lines. The [Python changes](snippets.csv) cover 14 Book 1 examples. The [file inventory](pages.csv) records original and revised source identifiers and the corresponding HTML identifiers.

## Checks

Run [review_checks.py](review_checks.py) from a trusted checkout with assertions enabled. The [results](results.txt) cover 25 isolated Python examples, all 12 payments, threshold equality, horizon limits, retries, the Book 2 lab and its output, six practice problems and the section reference tests. The additional grid uses tenths from −4 to 130 and excludes 5 when evaluating the rational expression. These sample checks complement the algebraic derivations.

The local 602-page scan found 18,516 math elements, no MathML error elements and no broken targets among 14,997 internal references. Both edited pages retained their MathML. [Chromium checks](layout.csv) found no horizontal page overflow at 375 and 1,280 pixels. These checks used Linux and simulated viewport sizes. Native Windows and physical phone testing remain pending.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/33e4a8ee37a4fde4c56548323646a93bcf456e3b) changed only these two pages. After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52890462941), all 22 [public responses](publication.csv) returned HTTP 200 and matched the reviewed HTML. Run [verify_publication.py](verify_publication.py) from this checkout to compare the previous 20 pages and the two new pages again.
