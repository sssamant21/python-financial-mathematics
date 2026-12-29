# Citation support review for Books 1 and 2

## Third pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/e890441dbc5725033a0040f1d7ede744fdcbfa0c) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/ddd5786efa5f15e1d224f7fab2effe47de6dfa2a) · [Current register](register.csv) · [Pass 3 comparisons](pass3.csv)

This pass compared 140 more citation occurrences with 90 distinct source URLs on 114 pages. Book 1 accounts for 49 occurrences and Book 2 for 91. One row covers the specific finding recorded, not every statement on a page.

### Changes for readers

| Section | Clarification |
| --- | --- |
| Book 1, 12.5 | FINRA Rule 11620 distinguishes cash and other trade cutoffs. Its 30-day monthly convention is separate from the actual-day teaching example. |
| Book 1, 17.9 | PCHIP preserves monotonicity and a continuous first derivative. The second derivative can jump at a knot. CubicSpline has a continuous second derivative. |
| Book 2, 18.4 | An exponential with no real root produces a Newton step small enough to trigger SciPy’s stopping test. The independent residual check gives about 0.368. |
| Book 2, 18.7 | For the square function at 0, 1 and 3, two default gradient calls give 1 at the middle point. Direct quadratic differentiation gives 2. |

### Evidence and limits

The comparison table records section identifiers, page excerpts, source URLs, search text and a narrow finding. A and B denote Books 1 and 2. The register row includes the header. An automated search located matching passages in the published pages and cited sources. Source offsets refer to whitespace-normalized extracted text. PDF offsets and mathematical typography can change with extraction. Use the search text and original document to inspect a match. The source index is local to this pass.

[Recalculation script](pass3_checks.py) · [67 passing checks](pass3_results.txt) · [Section regression results](pass3_sections.txt) · [Live deployment log](deployment3.csv)

Run the script with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 to reproduce the tested environment. Checks include exact fractions, symbolic derivatives and limits, numerical counterexamples and library behavior. The 78 rows with a related probe can reuse the same test. Each test covers only its example. Documentation at a moving URL may describe a later release.

Both edited Book 1 listings passed 12 unit tests each. The SciPy interpolation snippet and the Book 2 checks for 18.4 and 18.7 also passed. All 602 HTML pages, two directory URLs and four assets matched the deployed revision by SHA-256. Only the four explanatory paragraphs changed in the published edition.

**The review remains open.** The further-review queue decreased from 1,024 to 884 occurrences. Other categories still include 403 focused runtime checks, 349 lab contracts, 55 API-name matches, 40 background sources and eight bibliographic entries. The 212 earlier scoped comparisons, 127 second-pass source comparisons and 140 third-pass comparisons remain limited to their recorded claims.

## Second pass on 28 December 2026

[Published changes](https://github.com/sssamant21/python-financial-mathematics/commit/8e74c720763df3dc4a023b77c1cfef9cace4a8ac) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/9d02611697edc3468863065db0ae91bc06bbc750) · [Current register](register.csv)

The second pass examined 476 additional citation occurrences across 302 pages. A citation can support one claim while other statements on that page remain unchecked. This is an interim audit.

| Evidence in this pass | Book 1 | Book 2 | Total |
| --- | ---: | ---: | ---: |
| Mathematical or financial source comparisons | 98 | 29 | 127 |
| Python usage compared with documented behavior | 173 | 176 | 349 |
| Total | 271 | 205 | 476 |

[Pass 2 evidence](pass2.csv) records a book excerpt or code location, the cited URL, a source search phrase and the narrow finding. The register line is the data row number including the header. The automated comparison used topic and call patterns to select excerpts and checked that the associated passage appeared in the extracted source. Character offsets refer to whitespace-normalized NFKC text from that snapshot. Use the search phrase if a publisher changes layout. Formula formatting may be flattened. Repeated findings apply the same rule in more than one place. A match does not verify every precondition, implementation or exercise. The 164 companion-code locations refer to the [Book 2 files checked](https://github.com/sssamant21/python-financial-mathematics/tree/3ab18470bcebae4f114eebe559faf379fb0de040/books/book-02-mathematical-foundations-for-finance-with-python).

### Findings and corrections

- [Eight handbook references](provisions.csv) now open the applicable GIPS provision. The annualization discussion distinguishes a calculated annual equivalent from a report for less than a year. The fee discussion keeps transaction costs separate from management fees. The time-weighted examples split the return path at investor flows. Applicability of the standards depends on the portfolio and reporting context.
- The Bank of England FAQ supports annual quotation with continuous compounding. The US Treasury FAQ supports the semiannual bond-equivalent convention. Matching frequencies alone cannot turn a par quote into a zero-coupon rate.
- Decimal construction from a float preserves the float value. A decimal string can encode a different number. The local context governs arithmetic. Fraction inputs, integer square roots and stable logarithmic and exponential increments were checked against their respective documentation.
- [Nineteen worked values](examples.csv) matched at the displayed precision. The [independent calculations](recalculate.py) use rational arithmetic and round only at comparison. A denotes Book 1 and B denotes Book 2. In A13.09 and B4.06, the same initial valuation and deposit lead to different returns because ending wealth is 144 and 152 respectively. Both are consistent.
- [271 Book 2 section check scripts](book2-checks.csv) exited successfully with Python 3.12.16 on Linux in the complete book checkout. An initial code-only run lacked Chapter 1 manuscript and data fixtures. The recorded rerun included them. This check count includes supplemental scripts. It is separate from the number of numbered sections or independent tests.
- [Deployment verification](deployment2.csv) matched all 602 HTML pages, two directory URLs and four assets. One initially stale page was fetched again at the clean URL and matched. All four named GIPS anchors were checked against the provision text.

### Remaining review

Of 2,218 occurrences, 1,024 still carry **Further review**. Another 55 have API name matches only, 40 are background sources and eight are bibliographic. The first pass’s 403 runtime-only entries and the 349 new usage comparisons do not establish all associated prose claims. Review the remaining cases by exact statement and assumptions, especially methodology claims linked only to general references.

## First pass snapshot


28 December 2026 · [Published changes](https://github.com/sssamant21/python-financial-mathematics/commit/5a139cb5b973d258d1e229c1421d3f47b643ed68) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/90a9cd28b013f5065ce923e3b7107e29e3877c32)

**Partial review.** The [register](https://github.com/sssamant21/python-financial-mathematics/blob/3ab18470bcebae4f114eebe559faf379fb0de040/books/book-02-mathematical-foundations-for-finance-with-python/validation/publication-review/claim-support/register.csv) indexes 2,218 third-party citations on 543 pages, including eight solution pages. Repository evidence, issue links and internal cross-references are outside these counts. Book 1 sections 21.17 and 21.18 use internal or repository references. An entry represents a citation occurrence, not an entire section or all claims associated with it.

## How to read the evidence

- [Scoped comparisons](scoped.csv) record 212 source-to-section comparisons across 173 pages. Each note names the particular proposition or narrower background point supported by the source. A repeated note applies the same source finding to several sections. Statements beyond that point still need review.
- [Python checks](runtime.csv) map 14 focused behavior probes on Python 3.12.16 to 873 page and citation combinations. A probe was reused when a page used the same construct and its cited documentation contained the relevant contract. These are not 873 distinct tests or executions of the books' examples. The register classifies 403 occurrences under runtime checks after giving scoped comparisons priority.
- 55 more occurrences have a matching API name only. Another 40 are background and eight are bibliographic. 1,500 remain in further review. Neither retrieval nor a name match establishes substantive support. Check remaining claims against source passages and independently derive examples before sign-off.
- [Corrections](corrections.csv) cover 23 citations on 22 pages. OpenStax’s glossary already defined the z-score. Section 6.1 adds worked examples. The drawdown citation now identifies Kaplan and coauthors and printed page 161. The Expected Shortfall link opens the full article at the proposition. MIT’s notes replace a course index for critical points. The Northwestern page identifies the book and errata, without providing full proofs.
- [Post-deployment log](live.csv) shows HTTP status and SHA-256 comparisons for 602 pages, two directory URLs and four shared assets. All matched. All nine destinations associated with the edits returned HTTP 200 and all seven fragments passed. Code blocks, mathematical markup text, page identifiers, local links and image paths were checked for preservation on the edited pages.

For the next pass, filter the register by page and scope. Prioritize the remaining quantitative claims, proofs and software version assumptions. General reading and author pages should be supplemented with precise passages when a claim depends on them.
