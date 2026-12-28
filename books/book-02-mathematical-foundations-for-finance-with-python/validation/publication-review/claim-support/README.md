# Citation support review for Books 1 and 2

28 December 2026 · [Published changes](https://github.com/sssamant21/python-financial-mathematics/commit/5a139cb5b973d258d1e229c1421d3f47b643ed68) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/90a9cd28b013f5065ce923e3b7107e29e3877c32)

**Partial review.** The [register](register.csv) indexes 2,218 third-party citations on 543 pages, including eight solution pages. Repository evidence, issue links and internal cross-references are outside these counts. Book 1 sections 21.17 and 21.18 use internal or repository references. An entry represents a citation occurrence, not an entire section or all claims associated with it.

## How to read the evidence

- [Scoped comparisons](scoped.csv) record 212 source-to-section comparisons across 173 pages. Each note names the particular proposition or narrower background point supported by the source. A repeated note applies the same source finding to several sections. Statements beyond that point still need review.
- [Python checks](runtime.csv) map 14 focused behavior probes on Python 3.12.16 to 873 page and citation combinations. A probe was reused when a page used the same construct and its cited documentation contained the relevant contract. These are not 873 distinct tests or executions of the books' examples. The register classifies 403 occurrences under runtime checks after giving scoped comparisons priority.
- 55 more occurrences have a matching API name only. Another 40 are background and eight are bibliographic. 1,500 remain in further review. Neither retrieval nor a name match establishes substantive support. Check remaining claims against source passages and independently derive examples before sign-off.
- [Corrections](corrections.csv) cover 23 citations on 22 pages. OpenStax’s glossary already defined the z-score. Section 6.1 adds worked examples. The drawdown citation now identifies Kaplan and coauthors and printed page 161. The Expected Shortfall link opens the full article at the proposition. MIT’s notes replace a course index for critical points. The Northwestern page identifies the book and errata, without providing full proofs.
- [Post-deployment log](live.csv) shows HTTP status and SHA-256 comparisons for 602 pages, two directory URLs and four shared assets. All matched. All nine destinations associated with the edits returned HTTP 200 and all seven fragments passed. Code blocks, mathematical markup text, page identifiers, local links and image paths were checked for preservation on the edited pages.

For the next pass, filter the register by page and scope. Prioritize the remaining quantitative claims, proofs and software version assumptions. General reading and author pages should be supplemented with precise passages when a claim depends on them.
