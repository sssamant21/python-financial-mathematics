# Book 1 publication readiness — 22 December 2026

**HOLD · interim decision.** No merge, publication or final approval. The scope is Book 1 only. The 322 numbered sections and eight solution documents have individually recorded evidence in [sections.csv](sections.csv). No section has received comprehensive sign-off in this pass. The earlier 51 scoped reviews remain historical. An unassembled suite means coverage is unknown here, including sections with no tests intended.

## Provenance and repeatability

- Starting tree at [2a56799](https://github.com/sssamant21/python-financial-mathematics/commit/2a567990d0ecdf9da5a94d263a312f49efc7b999). The 358 pinned Book 1 files in base.json include chapter indexes. The tracker identifies candidate manuscript blobs.
- [30da769](https://github.com/sssamant21/python-financial-mathematics/commit/30da769686a00f2240d40a84e667b6d3a12b166b) contains the first audit, Chapter 4 fixture repairs and representation checks. [75eaa48](https://github.com/sssamant21/python-financial-mathematics/commit/75eaa48d2f418f22f2c409695469ed64e6dca83b) preserves its logs. See [phase 1](README.md) for commands and [environment](environment.txt). The later edits in 21.3, 21.5 and 21.6 repair run-together execution notes. Their fenced listings are unchanged.
- From the Book 1 directory in a disposable checkout, run audit.py and typecheck.py as documented, then the commands below. The first two scripts regenerate the tracker, so always run refresh.py last. The optional baseline argument supplies before-and-after evidence.

```sh
python qa/book1-audit/holdings.py /path/to/pinned/book1
python qa/book1-audit/benchmarks.py
python qa/book1-audit/refresh.py
```

## Supplemental Chapter 5 checkpoint

[Phase 2](https://github.com/sssamant21/python-financial-mathematics/commit/bb215a64a706122090b94c72a38bd0e3a5306c66) records the numerical comparisons and editorial changes. After refresh.py, run python qa/book1-audit/labs.py and python qa/book1-audit/recheck.py. The [offline labs](labs.log) in 5.6–5.8 passed both runtime and strict checks, including broken dependency detection, environment isolation and rejection of a changed wheel. In 5.9 separate loop variables preserve the negative cases without conflating string and non-string types. [All eight tests and strict checking passed](layout.log). Those eight are reruns within the original total.

Current strict results are 27 passing, 252 requiring investigation and 51 pending across 330 documents. The table counts three standalone labs among strict passes but excludes them from unittest suite counts. Unassembled means no extracted unittest suite. The 51 remaining documents without either form of execution still require classification. Original logs below are historical.

## Findings

All 2,997 extracted tests passed in 276 isolated targets. Of 1,192 recognized Python fences, 1,190 compiled in isolation. Two fragments in 2.10 require an enclosing loop. The [holdings comparison](holdings.tsv) covers 4.11–4.13 and the 4.14 companion. All four ordinary inputs remain accepted. The baseline accepted all 12 subclass substitutions and the candidate rejects all 12.

In phase 1, strict mypy passed in 23 targets. The 253 other targets generated 12,481 diagnostics. Of these, 7,472 concern calls to untyped functions, 4,714 concern definitions missing annotations, 57 concern untyped imports and 238 have other codes. Some negative tests deliberately supply invalid arguments. These counts include downstream effects and do not represent distinct defects. Resolve dependency typing, inspect the remaining diagnostics and repeat strict checks without suppressing failures.

All 330 documents produced HTML with a first-level heading and no diagnostics under Pandoc 3.1.11.1 using GFM, dollar math and MathJax. This does not establish browser appearance, equation rendering, navigation or final proof quality.

## Numerical and reference checks

[254 comparisons](benchmarks.csv) in 20 sections passed with relative tolerance 2e-12 and absolute tolerance 1e-13 in output units. Largest absolute discrepancy was one binary64 step at 909890.9546327202 in 10.12, rate −12.5%, 48 periods. These thresholds measure numerical agreement on these inputs only. Rates and amounts were chosen to be exactly representable. Decimal versus binary input policies, extreme values and arbitrary schedules still require separate review.

- 9.1, 10.12, 11.7, 12.6, 17.2 and 21.5–21.8 use a rational discount ladder. Loan payments recover principal via discounted unit payments. Bonds use annual frequency, coupons in arrears and principal at maturity, consistent with [OpenStax bond valuation](https://openstax.org/books/principles-finance-2e/pages/10-summary). NPV includes the initial flow at time zero. To compare with [Microsoft VBA NPV](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/npv-function), add that flow separately and pass only later flows.
- 13.3, 15.1, 16.1, 19.1, 21.9 and 21.10 cover chained gross returns, price ratios and terminal portfolio wealth. 14.1 checks a two-point distribution. 14.10, 15.1 and 21.11 use raw moments with population denominator n and sample denominator n−1, consistent with the [NIST sample variance definition](https://www.itl.nist.gov/div898/software/dataplot/refman2/ch2/variance.pdf).
- 18.1 and 20.14 check one-period discounting. Simulation tests use only deterministic endpoints. No distributional acceptance is implied.

## Remaining gates

1. Reconcile all unassembled examples, fixtures, projects, labs and solutions. Inspect strict diagnostics by section. Resolve F32 shared inputs and outstanding findings in the [historical tracker](../VALIDATION-TRACKER.md).
2. Finish section-level derivations, assumptions, numerical boundaries, conventions, exercise answers, explanation quality, prerequisites and cross-chapter comparisons. Check attribution, source authority, rights and navigation. [URL inventory](sources.tsv) is discovery evidence only.
3. Refresh the full proof and run final regression on the exact candidate. Retain the [release scope](../RELEASE-SCOPE.md). F28 platform-specific notebook, browser, Windows and macOS execution and external independent review remain deferred and open. Obtain explicit final approval before publication.

## Coverage by chapter

Counts include solutions except in the numbered column. Benchmarks count comparisons, not sections.

| Chapter | Numbered | Companions | Suites | Tests | Strict pass | Strict inspect | Unassembled | Benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 13 | 1 | 0 | 0 | 0 | 0 | 14 | 0 |
| 2 | 13 | 1 | 0 | 0 | 0 | 0 | 14 | 0 |
| 3 | 15 | 1 | 3 | 31 | 3 | 0 | 13 | 0 |
| 4 | 14 | 1 | 14 | 101 | 14 | 0 | 1 | 0 |
| 5 | 13 | 1 | 8 | 68 | 9 | 2 | 6 | 0 |
| 6 | 17 | 1 | 17 | 148 | 0 | 17 | 1 | 0 |
| 7 | 18 | 1 | 18 | 156 | 0 | 18 | 1 | 0 |
| 8 | 14 | 1 | 14 | 132 | 0 | 14 | 1 | 0 |
| 9 | 17 | 0 | 17 | 152 | 0 | 17 | 0 | 32 |
| 10 | 15 | 0 | 15 | 174 | 0 | 15 | 0 | 16 |
| 11 | 14 | 0 | 14 | 168 | 0 | 14 | 0 | 12 |
| 12 | 17 | 0 | 17 | 204 | 0 | 17 | 0 | 16 |
| 13 | 15 | 0 | 15 | 180 | 0 | 15 | 0 | 4 |
| 14 | 17 | 0 | 17 | 204 | 0 | 17 | 0 | 16 |
| 15 | 15 | 0 | 15 | 180 | 0 | 15 | 0 | 16 |
| 16 | 16 | 0 | 16 | 192 | 0 | 16 | 0 | 4 |
| 17 | 15 | 0 | 14 | 160 | 0 | 14 | 1 | 16 |
| 18 | 15 | 0 | 14 | 158 | 0 | 14 | 1 | 20 |
| 19 | 15 | 0 | 14 | 158 | 0 | 14 | 1 | 3 |
| 20 | 16 | 0 | 16 | 205 | 1 | 15 | 0 | 4 |
| 21 | 18 | 0 | 18 | 226 | 0 | 18 | 0 | 95 |
