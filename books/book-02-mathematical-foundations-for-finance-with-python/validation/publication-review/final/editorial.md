# Book 2 editorial, attribution and coverage review

28 December 2026 · Review draft · Publication on hold

All 90 historical categories have an assessment. This pass found no further reproducible defect in the financial implementations under the tested contracts. Several requests call for a named reviewer or an owner decision. Those remain open under the [release scope](../../RELEASE-SCOPE.md). No chapter has canonical approval.

## Reading the evidence

The [current register](coverage.csv) preserves the five historical fields from the [original inventory](https://github.com/sssamant21/python-financial-mathematics/blob/47c98e966bceb6d0ba79b26ffd0e450210b214d6/books/book-02-mathematical-foundations-for-finance-with-python/validation/publication-review/final/coverage.csv). The 38 partial entries and 52 map referrals describe earlier work. Each assessment names the relevant sections. Look up a section in the [review log](../README.md) for the derivation, corrections and evidence, and in the [inventory](sections.csv) for the manuscript and checker paths. The [Linux results](runtime.csv) record the checker outcomes.

| Primary evidence | Categories | Interpretation |
|---|---:|---|
| test | 43 | Existing section and supplemental checks exercise the stated cases. |
| new | 12 | Added a focused numerical, interface or artwork check. One test can address several questions. |
| scope | 33 | The answer depends on a mathematical argument, interpretation or explicit input responsibility. Numerical examples alone cannot establish it. |
| gate | 2 | COV-86 and COV-88 explicitly require real review and approval records. The examples and manifests cannot supply them. |

These counts classify the principal evidence for each question. They do not count defects or certify every variant in a broad request. In particular, the analysis for COV-06, COV-09 and COV-29 is AI-assisted. Named human review remains outstanding. The register directly cites 170 sections. The book-wide inventory and original Linux checks cover all 215.

## Additional regression

From the book root run the following command with Python 3.12.

    python -B -O validation/publication-review/final/coverage_checks.py -v

All 13 [supplemental tests](coverage_checks.py) passed under optimization. The 12 numerical, contract and artwork tests also passed before the inventory test was added. Two initial test-fixture mistakes were corrected. The SVG legend contains an extra symbol of each kind, and the invalid growth case lacks a rate, while its representation is already present. The manuscript data and teaching code were unchanged. The [658-command run](README.md) remains tied to its original revision.

| Question | Evidence added or reconciled |
|---|---|
| Can a numerically tiny answer pass as zero? | Compare 32 near-unit inversions to 100-digit Decimal calculations with a four-ulp allowance. A separate simultaneous shock to principal, proceeds and maturity tests the first differential. |
| Can a report pass when two implementations share an error? | Inject a PV error, an FV error, then mutually consistent method outputs that violate time conversion. All three trigger the intended failure. |
| Does the observed convergence support the exercise? | Integrate the fourth power on the unit interval, with exact value 1/5. Check halving ratios near 4 and 16, including when an estimate must be omitted. Compare payment timing with 1 − exp(−1) and integrated moments with a separate series. |
| What does the Chapter 10 report promise? | The finite portfolio includes all supplied dated payments even at zero continuous horizon. The affine difference divided by 15 is a heuristic. Repeated serialization was identical in this runtime. A tail report or global error certificate would require additional assumptions. |
| What happens as ridge strength tends to zero? | In the redundant hedge example each position is 15/(10+λ), tending to 1.5. For positive λ moving either way from the solution increases the objective by half the squared exposure change plus λ/2 times the squared position change. At zero, any pair summing to 3 fits. The limiting choice has minimum norm. Section 13.8 tests 513 positive strengths. |

## Manuscript and bibliography

The [section record](../sections.md) retains the prior reviews of explanations, mathematical conventions, exercises and labs. This pass corrected the book index and the chapter navigation labels that described completed reviews as future work. No numbered lesson contained an unresolved TODO, FIXME, TBD or lorem ipsum marker. Equations and adjacent section links have separate [conversion and navigation evidence](README.md). A fresh Pandoc link scan of 246 pages, including both final reports, found no missing local targets among 4,666 authored links. It excluded 2,802 generated code links and checked fragments when the destination was in the rendered set.

The pinned [reference inventory](references.csv) includes 285 URLs. Removing fragments yields 249 resources including a link to this repository. For three bulk extraction exceptions, the attribution check used the following evidence.

- Section 1.11 cites the [SIAM GAIMME report](https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/) for modeling education. The publisher page was identifiable in a separate retrieval.
- Section 4.7 names David Goldberg and links the [Oracle reprint](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) for cancellation and rounding. The reprint credits ACM. No permission to reproduce the article is assumed.
- Sections 8.10 and 9.6–9.8 cite the OpenStax volume landing page. It returned only a short shell. The relevant readable material includes [differentiation rules](https://openstax.org/books/calculus-volume-1/pages/3-3-differentiation-rules), [the derivative as a function](https://openstax.org/books/calculus-volume-1/pages/3-2-the-derivative-as-a-function) and [exponential derivatives](https://openstax.org/books/calculus-volume-1/pages/3-9-derivatives-of-exponential-and-logarithmic-functions). Scenario attribution and report design are applications developed in the book.

## Attribution and copyright screening

The [source screen](source-screen.csv) records each extraction separately. It compares 240 chapter Markdown pages and 656 chapter Python files with 246 extracted resources. HTML extraction removed scripts, style, navigation, headers and footers. PDFs used text extraction. After lowercasing and removing HTTP URLs, the comparison used exact sequences of twelve consecutive ASCII letter-or-digit tokens within each file. Blank counts indicate missing comparison text. Source pages can change. No source bodies are redistributed here.

Of the 246 comparisons, 239 had no matching sequence. The seven matches comprised one earlier commit of this book, two Python decimal documentation pages containing the same standard context settings, three MIT resources with repeated numeric sequences, and one OpenStax title already credited in Section 2.7. No matched passage required rewriting. This method misses short quotations, close paraphrase, structural copying and material outside the comparison set. It cannot establish ownership or verify every citation against every claim.

| Material reviewed | Finding |
|---|---|
| Three Markdown block quotations | Sections 1.1 and 1.11 pose illustrative questions. Section 1.9 states the proposition analyzed in the lesson. None is presented as a quotation from a third party. |
| [Break-even graphic](../../../chapter-03/graph-3-02.svg) | All 21 markers agree with revenue 25q, cost 40+15q and profit 10q−40 for q from 0 to 6. The SVG has a title, description and no linked resource. |
| [Chapter 1 case data](../../../chapter-01/data/section-1.14-cases.json) | Eight illustrative growth, accrual and transfer records. The walkthrough test checks the status changes through full repair. No identifiable customer or market feed appears in the fixture. |
| [Account helper](../../../chapter-20/code/_continuous_account.py) | The module identifies the internal adaptation from Section 19.8. Retain that provenance when moving the code. |

OpenAI ChatGPT (Codex) assisted with the editorial review, implementation checks and preparation of this record. This is not independent human sign-off. The [source policy](../../../../../references/SOURCE-AND-COPYRIGHT-POLICY.md) and [editorial workflow](../../../../../docs/EDITORIAL-WORKFLOW.md) apply.

## Before distribution

1. The owner should confirm the Book 2 byline, copyright holder, intended distribution terms and any third-party material or permissions absent from the repository. No license grant or clearance is inferred from a citation or this screen.
2. Inspect the actual publication build for long equations, tables, code wrapping, figure descriptions, contrast, link destinations and keyboard access. Retest changes against the release candidate.
3. Keep Windows execution and independent review recorded as deferred. An authorized release decision must identify the version and limitations. No publication was performed.
