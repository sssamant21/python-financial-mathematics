# Book 1 publication assessment · 23 December 2026

**Decision — HOLD for public distribution.** The HTML proof is ready for author review. No merge, release or license grant is authorized. This assessment covers [Book 1 at 2f6a715](https://github.com/sssamant21/python-financial-mathematics/commit/2f6a7156ce97ba7d04960482c70679f822bc066a) with the proof generator in this checkpoint. The manuscript itself did not change. The [initial scope](../RELEASE-SCOPE.md) keeps platform-specific labs and independent acceptance deferred.

## Evidence by gate

| Gate | Finding | Disposition |
|---|---|---|
| Structure | All 322 titles match the locked TOC after accounting for inline code formatting. Eight companion files are tracked. All 229 explicit numbered Next labels tested point to the next locked section. | Pass for these checks |
| References | All 1,469 distinct section and source-page pairs match the chapter ledgers in both directions. Each of the 330 entries has a reference or source heading. | Inventory reconciled |
| Attribution | The [register](citation_register.csv) identifies the section, printed link, full URL, destination title or format, retrieval method and anchor evidence. | Page-level evidence, no blanket claim verification |
| Editorial consistency | The proof expands 79 URL-only or terse labels. It explains that draft, completion and copyright ratings are historical. All 359 HTML pages retain prior main text outside links, the same destinations after revision normalization, and identical code, table and math text. | Proof corrections verified |
| Rights | Seventeen pages carry historical copyright ratings. Four record reconstruction. A repository license or author authorization for this edition was not located. | Owner evidence outstanding |
| Technical | The [regression](REGRESSION.md) recorded 3,048 suite executions and 7,038 benchmark checks. [Integration](INTEGRATION.md) closed F32, F185 and F209 for the teaching contracts. All manuscript hashes still match. | Prior evidence retained, no new numerical regression claimed |
| Rendering | [Static checks](editorial_proof.json) passed for 2,223 offline links. [Browser checks](editorial_browser.log) covered 359 pages at 320 pixels, keyboard paths and 12 pages at two widths. No reported axe violations. Eight scans left contrast incomplete. Separate solid-color palette checks passed. | HTML review only. Speech, other browsers and production formats unverified |

### References and attribution

The [page register](editorial_register.csv) covers the 358 source documents and generated index. Section 2.13's companion uses **Source Basis**, which the earlier heading count missed. Sections 21.17 and 21.18 synthesize earlier material and point to internal references. Neither is counted as independently sourced. Review the two onward links in 21.18 as repository links. Book 2 received no assessment.

The 1,499 external citation occurrences resolve to 442 distinct URLs across 379 base pages on 53 hosts. Direct requests returned HTTP 200 for 263 pages. The other 116 returned HTTP 403 to the checker. A separate web lookup retrieved page titles for those URLs. The [fallback record](reference_fallback.json) also supplies a more descriptive title for one generic OpenStax page. A lookup establishes discoverability, without guaranteeing that a reader can access the full text. Of 86 unique fragment targets, 85 matched an HTML ID or name. Section 19.4's [openpyxl Security heading](https://openpyxl.readthedocs.io/en/stable/index.html#security) was found through the alternative lookup. Its exact DOM anchor remains unverified.

Citation currency matters. Section 20.14 distinguishes the historical SR 11-7 attachment from [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm). Rolling Python and package documentation can change after review. Use the recorded environment when interpreting version-dependent examples. This assessment does not certify that every external sentence, example or exercise was derived independently.

### Rights and reuse

- **Authorship.** The Chapter 1 index and Sections 1.1–1.3 disclose reconstructed material. Retain those notices and obtain confirmation of authorship and the right to publish the reconstructed prose and code. Establish the credited author, rights holder and intended distribution terms. A missing repository license does not determine ownership.
- **Source use.** The proof contains 59 blockquotes, 690 tables and 1,936 code blocks. Quotation markup includes teaching callouts and recovery notices. It is not by itself evidence of third-party copying. No embedded images, SVGs, audio, video, frames or objects appeared in the main content. No separate rights grant was inferred from a reference link.
- **OpenStax.** There are 137 links to 34 OpenStax pages. The prefaces for [Principles of Finance](https://openstax.org/books/principles-finance/pages/preface), [Principles of Finance 2e](https://openstax.org/books/principles-finance-2e/pages/preface), [Introductory Statistics 2e](https://openstax.org/books/introductory-statistics-2e/pages/preface) and [Intermediate Algebra 2e](https://openstax.org/books/intermediate-algebra-2e/pages/preface) identify CC BY-NC-SA terms. Determine whether any wording, exercises or tables were adapted. For reuse outside applicable terms, secure appropriate permission or replace the material. Citation alone does not establish an adaptation.
- **Examples and documentation.** For any borrowed code, record the exact upstream version, applicable license and notices. Check the [Python documentation license](https://docs.python.org/3/license.html) for Python examples. Use separate terms for other publishers. See the U.S. Copyright Office on [ideas and expression](https://www.copyright.gov/help/faq/faq-protect.html) and [permissions](https://www.copyright.gov/help/faq/faq-fairuse.html).

The [prose comparison](prose_screen.csv) screened 259 sources, including six text-extracted PDFs and 33 OpenStax pages. Across 463,482 distinct 15-word sequences counted per source, none matched the selected manuscript prose. Four direct responses had no qualifying text. The 116 web-only pages were outside this screen. The [method](compare_prose.py) lowercases and tokenizes ASCII letters and digits in paragraph, list and callout text, excluding code and formulas. It cannot detect paraphrases, shorter matches, copied structure, code reuse or material from unexamined sources. The threshold is a search heuristic, never a legal test.

### Release actions

1. The author or publisher should confirm ownership, reconstructed content, distribution intent and any third-party reuse. For each reused item, identify section, original work, creator, edition, material used, modifications, permission or license, required credit and supporting record. Document an explicit no-reuse determination where appropriate.
2. Resolve remaining access and final-format checks for the intended edition. Retain the author-review proof and internal history separately from any future release copy. The printed historical PASS labels cannot authorize distribution.
3. Revalidate any edits against the release candidate, keep documented deferrals visible and obtain explicit final approval. All 330 release flags remain on hold.

### Reproduction

Run from Book 1 with Python 3.12, lxml, pdftotext and the [prior proof procedure](INTEGRATION.md). Build the new proof with this checkpoint's builder and the pinned source above. OLD_HTML and NEW_HTML are the extracted prior and current HTML roots. The build here used verified GitHub tree metadata in place of local Git queries and checked all source hashes. Network responses and documentation titles can change. Investigate new failures before accepting a rerun.

```sh
python qa/book1-audit/check_citations.py "$NEW_HTML" /tmp/book1-ref-checks
python qa/book1-audit/editorial_review.py "$OLD_HTML" "$NEW_HTML" /tmp/book1-ref-checks
python qa/book1-audit/compare_prose.py "$NEW_HTML"
```
