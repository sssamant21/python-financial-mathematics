# Proofreading and publication checks for Books 1 and 2

29 December 2026 · [Published revision](https://github.com/sssamant21/python-financial-mathematics/commit/34ee948fa127356d59ebe3e6a19a8fc240e11ebe) · [Starting manuscripts](https://github.com/sssamant21/python-financial-mathematics/tree/1691509fe1c475aa16930f9fe7a4553d3b41d7ba/books)

| Manuscript | Source files screened | Source lines | Files corrected | Lines changed |
| --- | ---: | ---: | ---: | ---: |
| Book 1 | 358 | 136,799 | 110 | 1,049 |
| Book 2 | 242 | 54,731 | 25 | 27 |
| Total | 600 | 191,530 | 135 | 1,076 |

## What changed

Book 1 now distinguishes a zero sum of returns from a loss after compounding. A gain of 10% followed by a loss of 10% leaves 99% of the starting amount. The revised solution explains why the second percentage applies to a different balance. Other changes clarify the search interval for an internal rate of return, unit conventions, rebalancing and the difference between failing to reject a hypothesis and proving it true.

Book 2 now states the minimum whole-unit sales target in the singular, separates domain checks from arithmetic in worked examples and explains when a numerical solver stops before calling a function. The revised chapters distinguish an intermediate overflow from a final result outside the supported range.

The [line comparison](changes.csv) records the source path, line number and original and revised text. Of the 1,076 edited lines, 1,014 are confined to notation and spacing. The remaining 62 include wording changes. The [file inventory](pages.csv) records the starting and final Git object IDs. A single source can serve multiple reader routes. Book 1 §§16.15 and 16.16 already displayed the corrected decimals online, so 135 source changes required 133 HTML updates.

## Scope and method

The screening classified each source line and applied automated language and notation rules to text outside fenced examples. The inventory counts 50,620 blank lines, 63,195 lines in or delimiting code fences and 77,715 other lines, including headings, prose, tables, links and equations. Checks looked for repeated words, possible agreement and article errors, fused words, punctuation, inconsistent terminology, numerical notation and dense sentences. Technical terms, identifiers and deliberately malformed examples can trigger false positives. Selected passages were read in context and edited. This is not a claim that an independent editor personally read every line.

Comparisons preserved Markdown code fences and inline code, link destinations, HTML tags and MathML. The notation-only changes were checked after normalizing decimal prefixes, list spacing and hypothesis subscripts. The 18,516 MathML expressions passed structural checks for error nodes, annotations and balanced TeX braces. This pass did not rederive every formula, rerun laboratory exercises or change independent approval decisions. The Book 1 section tracker updates file identifiers only.

## Reader verification

The combined site audit found no page issues across 602 HTML files, 925 tables, 2,222 preformatted blocks, 14,996 internal links and 5,572 fragment references. The register matched all 2,228 external citation occurrences. External sites were not recrawled during proofreading.

The [Chromium layout checks](layout.csv) opened all 135 corresponding pages in a local copy of the release at 375 and 1,280 CSS pixels. All 270 checks found main text, no document-level horizontal overflow and no MathML error nodes. Individual wide tables and code samples can scroll within their containers.

The [live verification log](live.csv) compares the SHA-256 digest of each public response with the release. All 602 HTML files, both directory URLs and five assets returned HTTP 200 and matched. Requests used a revision-specific query to check the deployed edition.
