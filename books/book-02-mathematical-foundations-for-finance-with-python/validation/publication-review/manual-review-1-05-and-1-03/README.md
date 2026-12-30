# Manual editorial review of Book 1 Section 1.5 and Book 2 Section 1.3

This pass covers the complete text of both sections, including tables, examples, exercises, answers and source notes. The [previous inventory](../manual-review-2026-12-29/inventory.csv) covers the first six sections.

| Book | Sections read in full to date | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.5 | 317 of 322 | 1.6 |
| Mathematical Foundations for Finance with Python | 1.1–1.3 | 212 of 215 | 1.4 |

## What changed

- [Book 1, Section 1.5](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.05-setting-up-the-python-environment.html) now distinguishes alternative shell commands from sequential steps. It explains how to compare the notebook kernel with the terminal interpreter, states the assumptions behind the compound growth example and distinguishes the previous edition’s status from the current review.
- [Book 2, Section 1.3](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.03-variables-constants-and-parameters.html) now shows both squares correctly in Problem 6. Previously, the web renderer raised part of the subtraction into the exponent. The answer remains 5.2125. The revised text explains why the order of the two changes affects the allocation of 21.10 between principal and rate.

The [change log](changes.csv) records 37 and 36 source lines respectively. The [file inventory](pages.csv) identifies the revised sources and corresponding HTML by Git blob ID. The original lab reports remain historical snapshots.

## Checks and limitations

- On Linux with Python 3.12.16, virtual environment creation, activation and interpreter identification passed. All five Book 1 Python snippets ran in the existing scientific environment. The balance matched 1157.625 within the stated tolerance and the array sum was 370.0. No fresh scientific package installation, JupyterLab session or Windows run was performed.
- The Book 2 listing matched the script and its printed output matched the lesson. The checker passed 36 exact change cases, 12 invalid inputs, 64 recurrence and scaling scenarios and 36 reference checks. A separate comparison used exact fractions across 84 input combinations. Both expressions in Problem 6 gave 5.2125 exactly.
- Local checks found no page issues in 602 HTML files. Both changed pages passed [browser checks](layout.csv) at widths of 375 and 1,280 pixels. The [live checks](live.csv) compare the two revised pages and both homepages with [the published release](https://github.com/sssamant21/python-financial-mathematics/commit/436e6df51e652dc9f9624107d2aac859e3463a8d).
- This pass did not revalidate all external sources or complete independent editorial approval.
