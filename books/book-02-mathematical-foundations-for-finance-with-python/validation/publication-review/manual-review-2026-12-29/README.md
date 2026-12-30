# Manual editorial review across both books

This is a partial review. The [chapter inventory](inventory.csv) identifies the guide, selected problem and answer, and any lesson read in full for each chapter. Only lessons listed in the complete lesson column count toward the sentence-by-sentence total.

| Book | Chapter guides and exercise samples | Complete lessons | Full readings still due |
|---|---:|---|---:|
| Python Foundations for Financial Mathematics | 21 | 1.1 through 1.4 | 318 of 322 |
| Mathematical Foundations for Finance with Python | 21 | 1.1 and 1.2 | 213 of 215 |

I read the guide narratives, treating repeated status language together, and checked a question with its answer in each chapter. The Book 1 capstone sample was a worked question in Section 21.1. I did not read every guide table, link label, companion solution or exercise. The section counts exclude separate solution companions. Resume with Book 1 Section 1.5 and Book 2 Section 1.3. Independent editorial approval remains open.

## Corrections

The [change log](changes.csv) records 269 changed source lines in 80 manuscript files, including 202 lines in Book 1 and 67 in Book 2. These are line counts. One repeated status correction can affect many lines. The [file inventory](pages.csv) includes all 600 source and page pairs with Git blob identifiers. Some guides already had current publication language on the website.

- Book 1 now directs readers from Chapter 16 to numerical methods with SciPy. Guide text distinguishes online availability from pending independent approval.
- The opening lessons distinguish the rate used to accumulate a balance from the factor used to discount a payment. The examples identify payment dates and rate periods.
- The Book 1 probability question specifies independent flips. The bond question specifies twice-yearly coupons and excludes principal from the payment requested.
- Book 2 specifies the normalization scale of 1,000 in the optimization question so readers can reproduce the worked answer.

## Verification

The comparison against the prior release preserved fenced code, inline code, mathematical markup, HTML tags and link targets. Local checks covered 602 HTML files, 14,996 internal link occurrences, 5,572 fragments, 18,516 math elements and 2,222 preformatted blocks. The external reference register matched. This check did not retest external sites.

The [browser results](layout.csv) cover all 80 updated pages at 375 and 1,280 pixels. Main text was present, document width matched the viewport and no MathML error elements appeared. These automated checks cannot establish the correctness of every formula or visual detail. The Book 1 opening Python example and Book 2 Section 1.1 demonstration and checkers for Sections 1.1 and 1.2 ran locally. This pass did not rerun every lab.

The [live responses](live.csv) match the bytes of Pages commit [2cc4320](https://github.com/sssamant21/python-financial-mathematics/commit/2cc4320b6bb0cca90ff501b3fa5ea98911534d03) for 602 HTML files, two home directory URLs and five shared resources using release queries. The four pages changed in the second deployment were fetched again. Every response digest was compared with the final tree. The [ordinary URL checks](direct.csv) cover one changed page per chapter without a query string.
