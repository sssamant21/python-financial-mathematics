# Manual editorial review of Book 1 Section 1.8 and Book 2 Section 1.6

I read the full text of both lessons, including the tables, examples, exercises, source notes and Book 2 worked answers. The [preceding review](../manual-review-1-07-and-1-05/README.md) records the first twelve sections.

| Book | Sections read in full | Remaining | Next |
|---|---|---:|---|
| Python Foundations for Financial Mathematics | 1.1–1.8 | 314 of 322 | 1.9 |
| Mathematical Foundations for Finance with Python | 1.1–1.6 | 209 of 215 | 1.7 |

## Editorial findings

[Book 1 Section 1.8](https://sssamant21.github.io/python-financial-mathematics/chapter-01/1.08-operators-and-financial-calculations.html) now distinguishes the first year’s interest from total compound growth. It shows the present value of a payment due in three years and the five-year investment results. Two examples now define the inputs needed to run them independently. A 15% increase on 100 gives exactly 115 mathematically. The tested floating-point calculation gives 114.99999999999999.

[Book 2 Section 1.6](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-01/1.06-expressions-equations-and-identities.html) clarifies when dividing by a variable loses a solution, why squaring can introduce an extra candidate, and how to check the original domain. The last worked answer explains why the absolute tolerance must also be divided by 100 when the equation is scaled down by 100.

The [prose log](changes.csv) identifies 54 Book 1 and 63 Book 2 source lines by their original line numbers. The [code log](snippets.csv) covers the two Book 1 examples separately. The [file inventory](pages.csv) records source and HTML identifiers. Its edited line counts cover the prose log.

## Verification

- All 31 Book 1 snippets ran in separate namespaces on Linux with Python 3.12. The deliberate division by zero raised ZeroDivisionError. The HTML listings matched the source. Independent calculations checked the three-year present value, portfolio weights and return, percentage changes, and the five-year example. A principal of 25,000 at 6% compounded annually grows to 33,455.63944. The gain is 8,455.63944, or about 33.82% over five years.
- The Book 2 listing matched its script and expected output. The checker classified 625 coefficient cases into 500 unique solutions, 100 inconsistent equations and 25 identities. It also passed 36 fraction cases, 28 growth cases, 55 identity samples, 19 invalid inputs, 35 reference checks and five restricted quotient samples. Independent checks covered the zero-principal cases, a coefficient of 10⁻³⁰, the radical equation and the two scaled residuals.
- Local validation checked 602 HTML files and 14,996 internal link occurrences. The two lessons passed [browser checks](layout.csv) at 375 and 1,280 pixels. The [live checks](live.csv) compare the two revised lessons and both homepages against the [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/5ca864d225e21abe1fddd656aeca297e51c46dbd).
- This pass did not repeat Windows testing or the external source audit. Independent editorial approval remains open.
