# Book 1 publication readiness — 23 December 2026

**Approved · Book 1 free educational edition.** See the [current release record](PUBLICATION.md) and [section publication manifest](public_edition.csv). These supersede the prior release flags for this specific edition. The original review tracker remains a record of pre-approval validation.

## Pre-approval history

**Earlier interim hold.** No merge, publication or final approval. The scope is Book 1 only. The 322 numbered sections and eight solution documents have individually recorded evidence in [sections.csv](sections.csv). No section has received comprehensive sign-off in this pass. The earlier 51 scoped reviews remain historical. See the current assessment below for coverage of entries without embedded suites.

## Phase 50 · Private candidate 03

The [author record](RIGHTS-AND-CANDIDATE.md) now includes an educational biography supplied by Surendra Samant. The release decision remains unchanged.

## Phase 49 · Private candidate 02

Surendra Samant confirmed the author credit and educational purpose. The [decision record](RIGHTS-AND-CANDIDATE.md) lists the remaining rights and release questions. No public release was authorized.

## Phase 48 · Historical candidate 01

[Provenance, reuse evidence and decision record](RIGHTS-AND-CANDIDATE.md). The candidate passed the recorded HTML checks. Keep distribution on hold until author credit, rights and intended use are established and release is explicitly approved.

## Phase 47 · Final reference and editorial assessment

**HOLD for public distribution.** The [publication assessment](PUBLICATION-ASSESSMENT.md) records the [citation register](citation_register.csv), [page review](editorial_register.csv), [prose comparison](prose_screen.csv) and revised [browser evidence](editorial_browser.log). The author-review proof preserves the manuscript and improves link text and review labels. Confirm authorship and reuse terms, including reconstructed material, before any release decision. Preserve the platform and independent review deferrals and all 330 holds.

## Phase 46 · Integration and interactive proof

[Current evidence](INTEGRATION.md) resolves F32, F185 and F209 for the bounded teaching examples. F256 browser execution passed for the recorded keyboard and layout checks. Automated scans covered 12 pages at two widths. Screen-reader speech, other browsers and final-format acceptance remain unverified. Keep the release on hold with the existing deferrals, reference and rights checks and explicit approval requirement.

## Phase 45 · Historical coverage and full regression

All 45 [unit assessments](unit_coverage_queue.csv) are resolved. The 44 external code checks and the 3.15 exercise mapping passed. All 73 automated jobs passed on the unchanged 3d5ff98 manuscript, matching 3,048 suite executions and 7,038 benchmark checks. The rebuilt proof passed static checks. See the [regression report](REGRESSION.md) for scope, reproduction and limitations.

**HOLD.** F32, F185 and F209 still require integration review. F256, platform deferrals, independent reviews, reference and rights checks and explicit approval remain open. Rerun regression after any candidate changes.

## Phase 44 · Historical Chapter 21 checkpoint

The [capstone review](ch21_review.md) covers all 18 sections. The toolkit now rejects impossible or falsely rounded total losses. The integrated example tests its simulation mean against its own scenario values. All 231 section tests, 18 strict checks, 168 benchmarks and 576 portfolio comparisons passed. The installed wheel passed the same 171-test subset in normal and optimized execution.

The [incremental proof](ch21_proof.json) for [a31586c](https://github.com/sssamant21/python-financial-mathematics/commit/a31586c892dbab9d2eaf7ee170531377ff38d44b) re-rendered Chapter 21 and rebuilt the index. Unchanged pages came from the verified 0d1f0a3 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. The two onward references from 21.18 use the existing repository index link. Interactive and accessibility checks remain open.

### Book-wide evidence and remaining work

All 21 chapters now have scoped review records. Across 322 numbered sections and eight solution documents, no explanation field remains pending. This records selected review, without certifying every exercise or source. The tracker records 3,048 test executions and 7,038 benchmark checks accumulated across phases. These are historical totals, not a fresh full-book run. Supplemental comparisons are separate.

| Gate | Evidence or outstanding action |
|---|---|
| Unit coverage | 281 entries have passing suites, four point to companions and 45 await assessment. The [coverage ledger](unit_coverage_queue.csv) now records the disposition of 14 in Chapter 1, 14 in Chapter 2, 13 in Chapter 3, one in Chapter 4 and three in Chapter 5. Phase 45 supersedes this count. |
| Type checking | 318 strict passes, seven expected teaching diagnostics and five entries without code. Reconfirm the expected diagnostics against the final candidate. |
| Integration and regression | Reconcile F32, F185 and F209 across consumers and run the full assembled regression on the final revision. Local module fixes alone cannot close these issues. |
| Rendering and accessibility | Complete F256 interactive navigation, keyboard, assistive technology and final layout checks. |
| Independent acceptance | Retain deferred platform checks, financial and technical review, reference and rights clearance, and explicit release approval. |

The release decision remains **HOLD** for all 330 entries. Book 2 is outside scope.

## Provenance and repeatability

- Starting tree at [2a56799](https://github.com/sssamant21/python-financial-mathematics/commit/2a567990d0ecdf9da5a94d263a312f49efc7b999). The 358 pinned Book 1 files in base.json include chapter indexes. The tracker identifies candidate manuscript blobs.
- [30da769](https://github.com/sssamant21/python-financial-mathematics/commit/30da769686a00f2240d40a84e667b6d3a12b166b) contains the first audit, Chapter 4 fixture repairs and representation checks. [75eaa48](https://github.com/sssamant21/python-financial-mathematics/commit/75eaa48d2f418f22f2c409695469ed64e6dca83b) preserves its logs. See [phase 1](README.md) for commands and [environment](environment.txt). The later edits in 21.3, 21.5 and 21.6 repair run-together execution notes. Their fenced listings are unchanged.
- From the Book 1 directory in a disposable checkout, run audit.py and typecheck.py as documented, then the commands below. The first two scripts regenerate the tracker, so always run refresh.py last. The optional baseline argument supplies before-and-after evidence.

```sh
python qa/book1-audit/holdings.py /path/to/pinned/book1
python qa/book1-audit/benchmarks.py
python qa/book1-audit/refresh.py
```

## Phase 43 · Chapter 20

**HOLD.** The [testing review](ch20_review.md) covers 20.1–20.16. Corrected cash-flow handling and digest tests in 20.13. All 209 tests passed in normal and optimized execution. All 16 strict checks, 178 benchmark checks and 26 additional input checks passed. The suites detected 25 deliberate faults, including 17 within the benchmarks. Only Chapter 20 tracker rows changed. Of 330 entries, 15 have pending explanation and 45 pending test status. Independent acceptance and release gates remain open.

The [incremental proof](ch20_proof.json) for [0d1f0a3](https://github.com/sssamant21/python-financial-mathematics/commit/0d1f0a3f1b6570e4b1d5d5fc03edaa7faffa7b8a) re-rendered Chapter 20 and rebuilt the index. Unchanged pages came from the verified 4729330 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 42 · Chapter 19

**HOLD.** The [financial data review](ch19_review.md) covers 19.1–19.15. Fixed Excel error handling, clarified cutoff equality and added seven tests. All 165 tests, 15 strict checks, 18 executable listings, 254 benchmarks and 217 additional checks passed. Only Chapter 19 tracker rows changed. Of 330 entries, 31 have pending explanation and 45 pending test status. Independent acceptance and release gates remain open.

The [incremental proof](ch19_proof.json) for [4729330](https://github.com/sssamant21/python-financial-mathematics/commit/4729330f6d477f94e21844acddbfcc37e2e01035) re-rendered Chapter 19 and rebuilt the index. Unchanged pages came from the verified 6a931c1 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 41 · Chapter 18

**HOLD.** The [simulation review](ch18_review.md) covers 18.1–18.15. Corrected the maximum-loss explanation and added six tests. All 164 tests, 15 strict checks, 24 standalone listings, 456 benchmarks and 1,584 paired tail comparisons passed. Only the 15 Chapter 18 rows changed. Of 330 tracker entries, 46 still have pending explanation and 46 pending test status. F185 and release gates remain open.

The [incremental proof](ch18_proof.json) for [6a931c1](https://github.com/sssamant21/python-financial-mathematics/commit/6a931c18355c793b24e3aa852714af1830a91223) re-rendered Chapter 18 and rebuilt the index. Unchanged pages came from the verified 6d11391 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 40 · Chapter 17

**HOLD.** The [numerical methods review](ch17_review.md) covers 17.1–17.15. Added eight exercise tests and explicit residual acceptance in 17.15. All 168 tests, 15 strict checks, 304 benchmarks and 568 independent checks passed. All 31 unmodified Python blocks ran successfully. Across 330 entries, 61 explanations and 47 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 18.

The [incremental proof](ch17_proof.json) for [6d11391](https://github.com/sssamant21/python-financial-mathematics/commit/6d11391c4ff7b8261bed7a1549b5daf833e0b712) re-rendered Chapter 17 and rebuilt the index. Unchanged pages came from the verified 40d5736 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 39 · Chapter 16

**HOLD.** The [portfolio review](ch16_review.md) covers 16.1–16.16. Corrected per-position tolerance and long-only eligibility in 16.13. All 192 tests, 16 strict checks, 267 benchmarks and 1,979 independent checks passed. All 17 unmodified Python blocks ran successfully. Across 330 entries, 76 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 17.

The [incremental proof](ch16_proof.json) for [40d5736](https://github.com/sssamant21/python-financial-mathematics/commit/40d57365c4d64d0e5d33dd31a9dcf70291268da8) re-rendered Chapter 16 and rebuilt the index. Unchanged pages came from the verified 006a11c archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 38 · Chapter 15

**HOLD.** The [statistics review](ch15_review.md) covers 15.1–15.15. Corrections address cumulative returns from original prices and malformed CSV price tokens. All 180 tests, 15 strict checks, 195 benchmarks and 2,748 independent checks passed. All 16 unmodified Python blocks ran successfully. Across 330 entries, 92 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 16.

The [incremental proof](ch15_proof.json) for [006a11c](https://github.com/sssamant21/python-financial-mathematics/commit/006a11c47797b8642b4a9c01849b91429eb8e31a) re-rendered Chapter 15 and rebuilt the index. Unchanged pages came from the verified 06c00ef archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 37 · Chapter 14

**HOLD.** The [probability review](ch14_review.md) covers 14.1–14.17. Corrections address normal quantiles near the median and decimal interpolation of sample percentiles. All 204 tests, 17 strict checks, three demo replays, 438 benchmarks and 2,057 independent checks passed. All 20 unmodified Python blocks ran successfully. Across 330 entries, 107 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 15.

The [incremental proof](ch14_proof.json) for [06c00ef](https://github.com/sssamant21/python-financial-mathematics/commit/06c00ef00f1a52715a7b87969332cea2e4920571) re-rendered Chapter 14 and rebuilt the index. Unchanged pages came from the verified 2c821b6 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 36 · Chapter 13

**HOLD.** The [investment performance review](ch13_review.md) covers 13.1–13.15. Same-day decimal netting now prevents a spurious XIRR on fully offsetting dates. All 180 tests, 15 strict checks, five demos, 330 benchmarks and 1,288 independent checks passed. Across 330 entries, 124 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 14.

The [incremental proof](ch13_proof.json) for [2c821b6](https://github.com/sssamant21/python-financial-mathematics/commit/2c821b66194010b446790336ae93db71993b836f) re-rendered Chapter 13 and rebuilt the index. Unchanged pages came from the verified 202e8fd archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 35 · Chapter 12

**HOLD.** The [fixed-income review](ch12_review.md) covers 12.1–12.17. Three spot pricing examples now skip zero-payment placeholders. All 204 tests, 17 strict checks, 1,299 benchmarks and 936 independent checks passed. Across 330 entries, 139 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 13.

The [incremental proof](ch12_proof.json) for [202e8fd](https://github.com/sssamant21/python-financial-mathematics/commit/202e8fdea389e03f40ed5a2a796bceec4fc26e1d) re-rendered Chapter 12 and rebuilt the index. Unchanged pages came from the verified b515dc1 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 34 · Chapter 11

**HOLD.** The [loan review](ch11_review.md) covers 11.1–11.14. The analyzer now rejects impossible extra-principal allocations. All 168 tests, 14 strict checks, two demos and 346 benchmarks passed. Independent checks covered 128 schedules and nine invalid allocations. Across 330 entries, 156 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 12.

The [incremental proof](ch11_proof.json) for [b515dc1](https://github.com/sssamant21/python-financial-mathematics/commit/b515dc1bad4396ddfb955d6cbdbc384ee888fd6a) re-rendered Chapter 11 and rebuilt the index. Unchanged pages came from the verified 80f9b68 archive with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 33 · Chapter 10

**HOLD.** The [cash-flow review](ch10_review.md) covers 10.1–10.15. Three IRR implementations now guard against a false endpoint root on tiny streams. All 174 tests, 15 strict checks, 630 benchmarks and 546 additional checks passed. Across 330 entries, 170 explanations and 48 unit coverage fields remain pending with possible overlap. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 11.

The [incremental proof](ch10_proof.json) for [80f9b68](https://github.com/sssamant21/python-financial-mathematics/commit/80f9b68e5982fc698fce9e09c0ccd3b2ebe44fd9) re-rendered Chapter 10 and rebuilt the index. Unchanged pages came from the verified 7b8e145 proof with updated revision links. All 330 tracker hashes matched. Static checks passed for 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 32 · Chapter 9

**HOLD.** [Time value of money](ch09_review.md) covers 9.1–9.17. Rate, summation and discount overflow handling was revised. All 152 tests, 17 strict checks, 659 benchmark checks and 1,600 additional comparisons passed. Across 330 entries, 185 explanations and 48 unit coverage fields remain pending with possible overlap. No historical opening labels remain flagged. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open. Continue with Chapter 10.

The [incremental proof](ch09_proof.json) for [7b8e145](https://github.com/sssamant21/python-financial-mathematics/commit/7b8e1457e07dfd95e7434a1abaf44a2b045b9945) re-rendered Chapter 9 and rebuilt the index. Unchanged pages came from the verified 16ff09b proof with revision links updated. All 330 tracker hashes matched. Static checks passed across 359 pages and 2,223 offline links. Interactive and accessibility checks remain open.

## Phase 31 · Chapter 8

**HOLD.** The [visualization review](ch08_review.md) covers 14 sections and the companion. The fixes address masked inputs, small price changes, original decimal bounds and crowded axes. All 132 tests, 14 strict type checks, 13 demos and 158 numerical comparisons passed.

Across 330 entries, 202 explanations and 48 embedded unit coverage fields remain pending. The categories overlap. All mathematical and source fields now have scoped evidence. These fields do not establish comprehensive acceptance. The editorial queue flags 17 historical opening labels. Continue with Chapter 9. Keep F32, F209, F256, cross-platform testing, independent review, rights clearance, full candidate regression and approval open.

The [incremental proof](ch08_proof.json) for [16ff09b](https://github.com/sssamant21/python-financial-mathematics/commit/16ff09b9754e866714735cc4f6eda79587ad3cfa) re-rendered Chapter 8 and rebuilt the index. Unchanged pages came from the verified 43e44ae proof with revision links updated. All 330 tracker hashes matched. Static checks passed across 359 pages and 2,223 offline links. The build counted 2,090 external links without validating every destination. Interactive and accessibility checks remain open.

## Phase 30 · Chapter 7

**HOLD.** The [Chapter 7 report](ch07_review.md) covers all 18 sections and the companion. Tiny price changes and decline/recovery paths now have regression coverage. All 156 methods, 17 demos and 18 strict type checks passed. Additional checks covered 400 intervals and all 31 nonempty five-date observation masks.

Of 330 entries, 2 have pending mathematical or financial review, 215 pending explanations and 48 pending embedded unit coverage. No source field remains marked pending. Source checks remain scoped. The categories overlap and the editorial queue flags 32 historical opening labels. Continue with Chapter 8. Keep F32, F209, F256, platform testing, independent review, rights clearance, whole-book regression and explicit approval open.

The [incremental proof](ch07_proof.json) for [43e44ae](https://github.com/sssamant21/python-financial-mathematics/commit/43e44ae3a236f99f5ebfddcfc2144086f0f01a6d) re-rendered Chapter 7 and rebuilt the index. Unchanged pages came from the verified f45d734 proof with revision links updated. All 330 tracker hashes matched. Static checks passed across 359 pages and 2,223 offline links. The build counted 2,083 external links without validating every destination. Interactive and accessibility checks remain open.

## Phase 29 · Chapter 6

**HOLD.** The [Chapter 6 report](ch06_review.md) covers 17 sections and the companion. The portfolio calculator now preserves a one-unit gain between offsetting changes of magnitude 10¹⁶ in all six asset orders. All 149 methods and 17 strict type checks passed. Another 250 synthetic portfolios matched independent valuations and returns.

Of 330 tracked entries, 4 have pending mathematical or financial review, 1 pending source review, 230 pending explanations and 48 pending embedded unit coverage. These categories overlap. The editorial queue has 51 historical opening labels. Continue with Chapter 7. Keep F32, F209, F256, platform testing, independent review, rights clearance, whole-book regression and final approval open.

The [incremental proof](ch06_proof.json) for [f45d734](https://github.com/sssamant21/python-financial-mathematics/commit/f45d734a82db85c8e5e1844d4d105834470c9a64) re-rendered Chapter 6 and rebuilt the index. Unchanged pages came from the verified 73efdba archive with revision links updated. All 330 tracker hashes matched the repository inventory. Static checks passed across 359 pages and 2,223 offline links. The build counted 2,076 external links without validating every destination. Interactive and accessibility checks remain open.

## Phase 28 · Chapter 5

**HOLD.** The [Chapter 5 review](ch05_review.md) covers all 13 sections and the solutions. The review fixed hidden-row validation and repeated configuration options, then strengthened half-even rounding tests. All 80 distinct test methods passed, including the installed project and companion. Three offline workflows and all 13 strict mypy runs passed.

Across 330 entries, 9 have pending mathematical or financial review, 2 pending source review, 245 pending explanations and 48 pending embedded unit coverage. The categories overlap. The editorial queue flags 69 historical opening labels. Continue with Chapter 6. Keep F32, F209, F256, platform testing, independent review, rights clearance, full candidate regression and explicit approval open.

The [private static proof](ch05_proof.json) for [73efdba](https://github.com/sssamant21/python-financial-mathematics/commit/73efdbacbe371aace3aede53f07e7491c8f69432) passed with all 330 tracker hashes matching and 2,223 offline links resolving across 359 pages. The build counted 2,071 external link occurrences without checking every destination. Browser interaction and accessibility remain open.

## Phase 27 · Chapter 4

**HOLD.** The [Chapter 4 review](ch04_review.md) covers all 14 sections and the solution companion. The 101 methods passed across 14 extracted suites, including strict mypy checks on those suites. Exercise 18 now detects an unsorted report. Exercise 17 checks a malformed row after a valid match. The existing test method total is unchanged.

Of 330 entries, 19 still have pending mathematical or financial review, 11 pending source review, 254 pending explanations and 48 pending embedded unit coverage. Categories overlap. Continue with Chapter 5. Keep F32, F209, F256, platform testing, independent review, rights clearance, full candidate regression and explicit approval open.

The [static proof](ch04_proof.json) for [e26592e](https://github.com/sssamant21/python-financial-mathematics/commit/e26592e1950039f9e7b03595a8cca88a0836b470) passed on 359 pages with all 330 tracker hashes matching and 2,223 offline links resolving. The first build omitted the existing Book 2 README path from the link inventory. Restoring that path resolved both Chapter 21 references without editing Book 2. The build counted 2,070 external link occurrences. Interactive and accessibility testing remain open.

## Phase 26 · Chapter 3

**HOLD.** [Findings and updated contract](ch03_review.md) · [Calculations](ch03_checks.csv) · [Suite results](ch03_suites.log) · [Source register](ch03_sources.tsv). Four nonzero numerical cases previously returned zero in the project. The revised code preserves the tiny one-period annual rate and rejects selected losses of precision. It retains the 40-digit context. All 31 Chapter 3 test methods passed together and separately. Both deliberate formula errors were detected. The 254 new checks bring Chapter 3 to 338 comparisons and Book 1 to 7,036, including structural checks. The 3,018 recorded embedded test methods include earlier work. Only the Chapter 3 suites were rerun in this phase.

Across 330 tracked entries, 34 have pending mathematical or financial review, 26 pending source review, 269 pending explanations and 48 pending embedded unit coverage. These categories overlap. The [editorial queue](editorial_queue.csv) flags 83 historical opening labels. Continue with Chapter 4. Keep F32, F209, F256, platform testing, independent review, rights clearance, full candidate regression and explicit approval open.

The [static proof checks](ch03_proof.json) passed for [8d10f9c](https://github.com/sssamant21/python-financial-mathematics/commit/8d10f9c2a5155d303b287b97c20cdd27469bca37) using the phase 23 procedure. All 330 tracker hashes matched and all 2,223 offline link occurrences resolved in 359 pages. The 2,069 external occurrences were counted only in this build. Interactive browser and accessibility checks remain open.

## Phase 25 · Chapter 2

**HOLD.** [Section evidence](ch02_review.md) · [197 new comparisons](ch02_checks.csv) · [Six report tests](ch02_tests.log) · [Sources](ch02_sources.tsv). A failed rerun of 2.12 could expose a stale scenario report. Corrected report initialization and guarded the companion ranking step. Retained the 28-digit policy and documented a rounding-sensitive crossing. The 252 Chapter 2 comparisons bring the cumulative count to 6,782. These include structural checks. The 3,018 previously recorded embedded test runs were not repeated as a full suite. The six new tests are separate.

Of 330 tracked entries, 44 have pending math or finance review, 42 pending source review, 285 pending explanations and 48 pending embedded unit coverage. The [screening queue](editorial_queue.csv) still has 86 historical opening labels. Continue with Chapter 3. Retain F32, F209, F256, independent review, rights, platform testing, final candidate regression and explicit release approval. Earlier proofs describe previous revisions.

The [static proof checks](ch02_proof.json) passed for [325b3b6](https://github.com/sssamant21/python-financial-mathematics/commit/325b3b6e022a7e200ece49e5050ff0059fd57bf9) using the phase 23 procedure. All 330 tracked blobs matched, and 2,223 offline link occurrences resolved across the 359-page build. The 2,054 external links were counted only. The archive digest is recorded with the checks. Interactive browser and accessibility review remain pending.

## Phase 24 · Chapter 1

**HOLD.** [Detailed findings and commands](ch01_review.md) · [Source register](ch01_sources.tsv) · [New comparisons](ch01_checks.csv). All 13 numbered sections and the companion received scoped review. There are 119 additional checks including structural checks, bringing the cumulative comparison count to 6,585. Across the foundation rerun 324 blocks ran as printed, 315 with fixtures and two with lab imports. Across the book 318 documents passed strict checking, seven have expected diagnostics and five have no code. Prior unit results are unchanged and were not rerun as a full suite.

Of 330 tracker entries, 57 still have pending mathematical or financial review, 56 pending source review, 299 pending explanation review and 48 pending unit coverage assessment. Categories overlap. The next detailed pass starts with Chapter 2. F32, F209, F256, platform checks, independent review, rights clearance, final regression and explicit approval remain open. Phase 23 describes an older proof.

The [revised static proof](ch01_proof.json) uses manuscript [e295313](https://github.com/sssamant21/python-financial-mathematics/commit/e2953130d3c815194d767437526465471ea79376). The phase 23 build procedure passed again on all 359 pages, 330 tracker matches and 2,223 offline links. External links were counted only in this render. Interactive access remains untested.

Run `python qa/book1-audit/editorial_queue.py` for the [editorial queue](editorial_queue.csv). The opening status scan found 100 historical “CANONICAL — COMPLETE” labels within the first 1,000 characters. These describe manuscript history. Clarify their scope during chapter edits while retaining the existing gates. Blank queue fields indicate no exact match to the screening rules. They do not establish acceptance.

## Phase 23 · Offline proof and release decision

**HOLD.** The private proof is pinned to [84b43fb](https://github.com/sssamant21/python-financial-mathematics/commit/84b43fbaf8f7ef1938e1914bc4324df7ab9298da). No publication, deployment, merge or Book 2 work took place. [Proof summary and archive digest](proof_summary.json) · [Additional static checks](proof_checks.py).

- The first render at [0815dd0](https://github.com/sssamant21/python-financial-mathematics/commit/0815dd0ef12e6ed2ca8ae6b929f2e665b2356ed2) passed the standard static checks but showed a damaged PowerShell activation path in 5.7 and two raw TeX matrices in 15.5. Code formatting now preserves the backslashes. Math fences produce two 2×2 matrices. Python listings were byte-identical before and after. Both strict runs, the virtual-environment lab and the 12 covariance tests passed again.
- The revised proof has 359 HTML pages from 358 Markdown documents. It contains all 21 chapters, 322 sections, eight companions, 791 MathML expressions, 1,936 code blocks and 689 tables. All 330 tracker blobs matched. The archive passed integrity checks. All 2,223 offline link occurrences resolved. The 2,022 external links include repository links. Their inclusion does not verify external availability or claim support.
- The static screen checks title, language, viewport, navigation, main content, heading presence, nonempty link text, table headers and selected math and path regressions. It cannot establish visual quality, screen-reader behavior or keyboard access. F256 stays open. The Chromium launcher pointed to a missing binary and Playwright had no installed browser. A local display server could not open a socket. No interactive page was loaded.
- To reproduce from a checkout of the pinned revision, run [the proof builder](../publication-proof-2026-12-21/build_html_proof.py) with repository root, full revision and a new output directory. Then from the Book 1 directory run `python qa/book1-audit/proof_checks.py /path/to/output`. Here, the GitHub tree and blob-verified Book 1 files supplied the revision, paths and IDs in place of local Git queries. The renderer and archive checks were unchanged.

### Open work at phase 23

Across 330 tracker rows, 69 have pending mathematical or financial review, 70 have pending source review, 313 have pending explanation review and 48 have no recorded unit suite. These sets overlap. Some entries are setup lessons or exercise sheets. Assess applicability individually. A scoped result elsewhere does not establish full sign-off. Start with Chapter 1 source, numerical and explanation evidence. Retain F32, F209, F256, platform and independent review limits. Final candidate regression, rights review and explicit release approval are outstanding.

## Phase 22 · Shared inputs and cash-flow order

Starting revision [bc3e579](https://github.com/sssamant21/python-financial-mathematics/commit/bc3e57927a49f777a27dd7e1095d593b5a0dd449). The decision remains **HOLD**. The 72 additional checks bring the total to 6,466 selected comparisons. Counts for strict checking and unit suites are unchanged.

Run the foundation and testing scripts first, then `python qa/book1-audit/input_checks.py` from the Book 1 root. The last command reattaches the input checks to both rows without double counting. See the [teaching adapter](input_boundary.py), [test cases](input_checks.py), [results](input_checks.csv), [foundation rerun](foundation.log) and [Chapter 20 rerun](testing.log).

- F32 in 2.12 has 46 additional checks. The adapter accepts only a bounded USD file with explicit annual fractions. The harness replaces only the five top-level inputs to exercise the actual scenario script. It checks three caller precision settings with inexact traps enabled, guards malformed shared values and compares the 5% year-ten balance with 125000 × (21/20)¹⁰ − 100000. The whole-file adapter rejects invalid data before projection. The native script still reports invalid individual rates separately.
- F209 in 20.8 has 26 additional checks. Both byte and double arrays containing 1 and 2 previously produced NPV 3 at zero rate despite the documented buffer exclusion. Direct buffer inputs are now rejected. Tests cover invalid rates before iteration, the 1,001-item probe, exception identity, explicit period continuity and mismatched units. Section 20.8 and the adapter passed strict mypy with Python 3.10 and 3.12 targets. Runtime was Python 3.12 only. See the [Buffer interface](https://docs.python.org/3.12/library/collections.abc.html#collections.abc.Buffer) and [memory views](https://docs.python.org/3.12/library/stdtypes.html#memory-views).
- These checks cover two illustrative file formats. They cannot establish source authenticity, hidden iterator order, transport timeouts or upstream resource controls. Broader integration, independent acceptance and F256 review of the refreshed proof remain open.

## Phase 21 · Foundations and outstanding strict checks

Starting point [2fc030d](https://github.com/sssamant21/python-financial-mathematics/commit/2fc030d44fc1d4ef5397e9079a54e379ac8b5aa9). **HOLD** remains in force. Of 330 documents, 318 have clean scoped strict results, seven contain expected diagnostics and five have no Python listings. No strict rows are pending. The previous denominator included the text-only 3.15 sheet. Phase 21 recorded 6,394 selected comparisons and 3,018 recorded unit-test executions. This phase did not rerun those unit suites.

From the Book 1 root run `python qa/book1-audit/foundation_review.py`, then `python qa/book1-audit/foundation_checks.py`. Run these on trusted source in a disposable checkout. The earlier baseline scripts rebuild the tracker and can discard later evidence. Use a separate checkout for baseline regeneration.

- [Listing inventory](foundation_blocks.csv) and [execution log](foundation.log) cover the remaining 42 rows. Of 641 Python blocks, 323 were run as printed, two imported companion labs and 316 used [explicit setup](foundation_context.json). Setup includes values, prior definitions, imports and loop surroundings for excerpts. It is a test fixture, not part of the manuscript. Standard input supplies lines containing 1 for smoke tests. Section 3.15 has no Python code. All 42 documents converted to HTML without Pandoc diagnostics.
- Strict mypy 2.5.0 returned success for 631 blocks. The remaining ten produced exactly 16 expected diagnostics in 1.6 and 3.2–3.7. Examples include XOR with a float, calling before definition, invalid binding, using a None result, incomplete returns, local scope and wrong argument types. The harness checks diagnostic codes per listing and does not count these as clean passes. Runtime produced 636 zero exits and five expected exceptions including division by zero in 1.8. The negative type-check file stops at its first uncaught exception. The individual static errors remain recorded.
- [133 comparisons](foundation_checks.csv) cover the calculator and companion menus, transaction fees, four investment scenarios against an ordinary annuity and Chapter 3 valuation, rate conversion and context isolation. An amount of 0.004999999999999999999999999999999 at a 100% fee previously displayed 0.01 fee and 0.02 total. Both now display 0.00. Bounded arithmetic uses a local 1,000-digit precision in the complete calculator, final companion menu and trading-fee example. This protects the illustrated products and sums. It does not establish correct rounding for every compound power or division. The application inherits other Decimal settings.
- Selected technical references are [Decimal contexts and rounding](https://docs.python.org/3.12/library/decimal.html), [runtime meaning of annotations](https://docs.python.org/3.12/library/typing.html) and [strict checker options](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-strict). This targeted review does not certify all references, explanations or rights. Earlier execution notes refer to earlier source versions. Smoke runs do not prove the numerical correctness of every listing.

Next reconcile F32 shared-input integration, F209 input order and resource limits, and F256 browser evidence against this candidate. The deferred platform, independent review and final approval gates are unchanged.

## Phase 20 · Chapter 21 capstone

Starting revision [26b8928](https://github.com/sssamant21/python-financial-mathematics/commit/26b892837af7772bbd0b5200422510d4fb8a127b). The release decision remains **HOLD**. The tracker covers 322 numbered sections and eight companions. Across these 330 documents, 284 pass strict checking, 42 still need it and four have no Python code. The tracker records 3,018 test executions and 6,261 selected checks. Historical comparisons replaced by current checks are counted once.

Run the following from the Book 1 root in a disposable checkout with the recorded dependencies. The first and last commands update Chapter 21 rows.

```sh
python qa/book1-audit/capstone_review.py
python qa/book1-audit/capstone_wheel.py
python qa/book1-audit/capstone_checks.py
```

- [Section evidence](capstone.log) covers all 18 sections, 57 Python blocks, 226 tests and strict mypy on each assembled section. The 21.9 exercise used the tracked 19.14 producer. Pandoc conversion and inline math counts passed. These checks do not assess final layout. Negative test fixtures use explicit casts to exercise invalid runtime inputs. Section 21.14 adapts an untyped plotting API and checks the plotted coordinates at runtime.
- [Offline wheel evidence](capstone_wheel.log) records versions and commands. The 21.3 scaffold configuration was used with the cumulative source through 21.14. The 166 package tests passed normally and with optimization from an isolated target directory. These are reruns of a subset of the 226. A separate run with site packages disabled verified the core import and valuation. No wheel was distributed. Scaffold metadata remains illustrative.
- [166 selected comparisons](capstone_checks.csv) include direct discounted cash flows for loans and bonds, return and weight boundaries, sample statistics, cutoff ordering, plot labels, serialization and integrated results. Sections 21.1 and 21.3 now agree with 21.5 on one-period rounding and reject a nonzero payment discounted to zero. The exact value for the smallest positive float divided by two lies halfway between zero and that float. Section 21.10 documents a tolerated weight excess that can produce a return below −1 and prevent chaining. Section 21.17 explains the float NPV residual and seeded sample mean.
- [19 cited URLs](capstone_sources.tsv) were retrieved. This includes multiple fragments of the same pages. The online Python documentation differs in version from Python 3.12.16 used here. Full claim verification, exercise-by-exercise editorial sign-off, other platforms, independent review and final visual proof remain open or deferred. Book 2 is outside this audit.

Next address the outstanding strict checks in Chapters 1–3 and 4.14, then reconcile remaining review gates before any publication decision.

## Phase 19 · Chapter 20 testing financial code

Based on [e9c31f4](https://github.com/sssamant21/python-financial-mathematics/commit/e9c31f43d07b26515f3843d55c05bd447f537c3a). From the Book 1 root run `python qa/book1-audit/testing_review.py` followed by `python qa/book1-audit/testing_checks.py`. Each script updates only Chapter 20 rows. The latter executes the trusted examples in memory and injects faults in disposable copies.

- All 16 section documents converted to HTML with inline math counts checked. All 22 Python blocks passed strict mypy in their section or package context. The [log](testing.log) records 205 passing unit tests including the assembled finlib project, its demo and compilation. Negative fixtures use casts only to send deliberately invalid inputs through the public typed APIs. Test reruns during mutation checks do not increase the count.
- Sections 20.1–5 and 20.7–13 previously formed a discount factor before scaling the payment. At period 1100, a payment of 2^1000 at 100% returned zero instead of 2^-100. A payment of 2^-1000 at −50% raised an exception instead of returning 2^100. Each example now includes equivalent period-550 regressions with bases 4 and 1/4. A decimal fallback preserves the scaled product. The examples reject terms that disappear entirely, even if the final sum would fit. Section 20.15 separately guards against losing a nonzero rate when forming the Horner denominator.
- The [178 checks](testing_checks.csv) include independent rational valuations, zero and negative rates, invalid inputs, decimal ties, agreement with 19.1 and 17 detected mutations. The original 20.5 suite missed use of the observed value in the relative tolerance. With observed 7, reference 6 and relative tolerance 0.15, a gap of 1 exceeds the correct allowance of 0.90. The added assertion catches that fault.
- [20 retrieved sources](testing_sources.tsv) include Python documentation and the Federal Reserve letters identified in 20.14. SR 11-7 is historical. Source retrieval does not verify every claim. Current online documentation may differ from the Python 3.12 runtime. Float cancellation, partial underflow, policy suitability, exhaustive exercise review, independent review and final visual proof remain open or limited. These tests do not establish production suitability.

At phase 19 the 330 documents recorded 266 strict passes, 18 requiring investigation, 42 pending and four without code. They record 3,018 test executions and 6,190 selected checks. All release decisions remain on hold. Next is 21.1 on capstone architecture.

## Phase 18 · Chapter 19 financial data engineering

All 16 original chapter files matched the [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/5f91dfdf25302135aba72bde190d0a06f46d4a35). From the Book 1 root after phase 17, use Python 3.12.16, openpyxl 3.1.5, types-openpyxl 3.1.5.20261220, mypy 2.5.0 and Pandoc.

```sh
python qa/book1-audit/financial_data_review.py
python qa/book1-audit/financial_data_checks.py
```

The [execution log](financial_data.log) records all 18 Python blocks running successfully and 15 strict mypy and HTML conversion passes. All 158 tests in 14 embedded suites passed. Section 19.15 has a demonstration and separate comparisons. It remains outside the embedded suite count. The CSV example uses the first supplied CSV block. The Excel demonstration uses the workbook generated by the chapter. The API tests use mock pages.

**Confirmed issues and changes**

- **19.1** accepted a final USD field with an unclosed quote. Strict CSV parsing now rejects the file. Tests include embedded commas, CRLF, duplicate dates and missing prices.
- **19.4** trusted the stored worksheet dimensions. A synthetic workbook with three data rows and a stale A1:D3 range returned only two. Resetting the dimensions restored the third record. The checks also reject a formula, a missing close and a Boolean price in that row. The text now distinguishes skipped blank rows from incomplete records.
- **19.10** previously converted 1e−1000026 percent to zero. Inexact underflow now raises decimal.Underflow. Intentional rounding of 0.001 to cents still returns 0.00.
- **19.12** previously returned 0.0253 or 0.02525252525252525252525252525 for a move from 99 to 101.50 depending on caller precision. A fixed reporting context now matches 19.14. The 19.12 example manifest advances to version 2 to record precision and rounding. Section 19.15 computes the difference before dividing to preserve small returns.

[254 checks](financial_data_checks.csv) replace three earlier comparisons. Exact assertions cover decimal results, parsed records, missing-value classes, invalid inputs, digest replay, offset normalization and revision cutoffs. Sections 19.1–19.8 agree with 13.2 on five price pairs. Sections 19.9 and 15.13 agree on availability before, at and after the cutoff. The project preserves a return of 1e−42 and rejects data arriving one microsecond late. In 19.6 and 19.8 an empty batch passes the no-rejections flag. The 19.11 quality gate also requires submitted records.

[16 reference URLs retrieved](financial_data_sources.tsv) and [four relative QA targets verified](financial_data_links.tsv). Selected checks covered decimal precision, read-only worksheet dimensions, formula handling and data leakage. The openpyxl reference identified 3.1.3 while the run used 3.1.5. Synthetic inputs do not establish market data authenticity, the truth of availability timestamps, exchange calendar accuracy or safe handling of arbitrary files. Full source mapping, exercise review, visual proof inspection, platform-specific execution and independent review remain open.

At phase 18 the tracker recorded 251 strict passes, 33 requiring investigation, 42 pending and four without code. It records 3,018 test executions and 6,016 selected comparisons. Publication remains on hold. Next is 20.1 on testing financial code.

## Phase 17 · Chapter 18 Monte Carlo simulation

All 16 original files matched the [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/ac7051c4a1bb9c2b64c40e0e798da1cee541c9ce). From the Book 1 root after phase 16, use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Pandoc and mypy 2.5.0.

```sh
python qa/book1-audit/simulation_review.py
python qa/book1-audit/simulation_checks.py
```

The [execution log](simulation.log) covers all 24 Python listings and 15 HTML conversions. All 15 sections passed strict typing. All 158 tests in 14 suites passed. Section 18.15 has a runnable example and separate comparisons. Its embedded suite status remains pending.

**Findings and corrections**

- In 18.1, 18.2 and 18.5, starting at 100 with a return of −10⁻¹⁸ previously produced 100.0. The terminal helpers now reject a reported amount that changes the direction of a move. Exact zero remains valid. For simple returns, 18.12 computes the strict loss of 10⁻¹⁶ directly. The sign check does not guarantee exact magnitudes.
- Section 18.13 rejects integers changed by float conversion and the first distinct observation when dispersion would remain zero. For [0, 10⁻¹⁸⁰] the old accumulator returned zero standard error. It now rejects the second update without mutating the first. The project in 18.14 reports 5 × 10⁻¹⁸¹. Welford accumulation still loses precision for large offsets. For [10¹⁶, 10¹⁶ + 2] it returned variance 4 versus 2. The teaching runner is limited to 100,000 paths. Timing output is illustrative.
- The example in 18.12 compares losses [−10, 0, 20, 40] with the corresponding returns in 15.11. At 75% confidence the loss quantile gives VaR 20 and the negated return quantile gives 40. At 62.5%, fractional-tail ES is 33⅓ versus 30 for the whole-observation convention. Section 18.15 now identifies the two population means in Exercise 3.

**Numerical evidence**

[456 checks](simulation_checks.csv) replace 20 earlier checks. They include seeded replay, model moments, geometric Brownian increments, covariance, Wilson intervals, sample sizes, ordered tail integrals, rejected inputs and comparisons with 15.11 and 16.9. Comparisons use exact equality where indicated and 2e−12 absolute and relative tolerances otherwise. The tests reuse Python’s generator for draw order. They do not certify independence, random generator quality, coverage across replications or cross-version reproducibility.

Seeds 0, 42 and 2026 each supplied 10,000 draws. The project with seed 42 produced mean 99.96, standard error 0.14060518, loss frequency 24.81%, 75% VaR 0 and ES 19.848. The population mean is 100 and ES is 20. The empirical upper quarter contains 2,481 losses of 20 plus 19 zeros. Section 18.11 can generate signed values. Section 18.12 requires explicit opt-in for losses on negative terminals. The 18.14 project rejects them. The existing signed-model boundary remains open.

[25 sources retrieved](simulation_sources.tsv) and [19 relative QA targets verified](simulation_links.tsv). Selected sources covered the empirical quantile convention, reproducible generators, confidence intervals and expected shortfall with discrete outcomes. Full source mapping, all worked solutions, visual proof inspection, platform-specific execution and independent review remain open.

Phase 17 recorded 236 strict passes, 47 requiring investigation, 43 pending and four without code. It records 3,018 test executions and 5,765 selected comparisons. Publication remains on hold.

## Phase 16 · Chapter 17 numerical methods

The 16 original chapter files matched the [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/f19dec8c51264dbee848cf06b16a90c5e4566f72). From the Book 1 root after phase 15, run the commands below in a disposable checkout. The environment used Python 3.12.16, Pandoc, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, mypy 2.5.0, scipy-stubs 1.17.0.0, optype 0.15.0 and numpy-typing-compat 20261209.2.6.

```sh
python qa/book1-audit/numerics_review.py
python qa/book1-audit/numerics_checks.py
```

[Execution log](numerics.log) covers 31 Python blocks in 15 numbered sections. All ran and passed strict mypy. All 160 tests passed in 14 embedded suites. Section 17.15 is a demonstration with no embedded suite. Its root of 13.0662386292% agrees with the positive gross-return solution of 100u² − 60u − 60 = 0. The NPV residual was about 8.53 × 10⁻¹⁴ currency units. All 15 sections converted to HTML with the source currency counts preserved.

- **17.7** now distinguishes a minimum return from an exact return and removes dominated solutions from the plotted frontier. With means 8% and 4%, a 40% cap on A limits the mean to 5.6%. Removing the cap makes the 7% floor feasible at 75% in A. The 1,001-point Sharpe search selected 0.871 versus the continuous optimum 27/31. Sections 17.5–17.7 now express the budget through a SciPy linear constraint.
- **17.11** now supplies both prices in the standalone log-return example. Previously, log-sum-exp discarded the correction for [0, −745.1] and rejected the result. It also returned zero for two copies of −0.6931471805599453. Shifting and accumulating at 400 decimal digits before conversion gives 5e−324 and 9.417232121458176e−18 respectively. Ten copies of −746 alongside zero produce 1e−323. All six reference cases match the float results of a 450-digit direct calculation. The educational implementation trades speed for precision and rejects unresolved multi-term cancellation.

[304 checks](numerics_checks.csv) replace 16 earlier checks. They cover bracketed and multiple roots, ACT/365 fixed dates, coupon pricing, basis-point changes, optimization, quadrature, tail probabilities, interpolation, bootstrapping and convergence. Cross-chapter cases use the tracked versions of 12.3, 13.4 and 16.9. General comparisons use 2e−12 absolute and relative tolerance. Normal tails use 1e−12 relative tolerance alone. Exact checks include small log-sum-exp values and rejection behavior.

[32 sources retrieved](numerics_sources.tsv). Selected comparisons covered SciPy bracketing requirements, SLSQP stopping criteria, log-sum-exp and the numerical stability discussion in Fundamentals of Numerical Computation. The online SciPy pages identify version 1.18.0 while the execution used 1.17.0. Full claim mapping, exercise-by-exercise review, rendered-page inspection, platform-specific labs and independent review remain open.

Phase 16 recorded 221 strict passes, 61 requiring investigation, 44 pending and four without code. It records 3,018 test executions and 5,329 selected comparisons. Publication remains on hold.

## Phase 15 · Chapter 16 portfolio mathematics

All 17 chapter files matched the [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/932a184f56d0f8ab6d4f4666019ae44e979d44bb). From the Book 1 root after phase 14, use Python 3.12.16, mypy 2.5.0, Pandoc, NumPy 2.3.5 and SciPy 1.17.0. The manuscript examples use the standard library.

```sh
python qa/book1-audit/portfolio_review.py
python qa/book1-audit/portfolio_checks.py
```

[Execution log](portfolio.log) records 192 passing tests, strict typing in 16 sections including the additional data listing in 16.5, and 16 HTML conversions. The examples now specify numeric input types and result fields. Rational sums have explicit starting values. The conversion retained 124 currency symbols in six sections after escaping dollar signs. Previously Pandoc treated parts of some examples as inline equations, including the purchase and turnover text in case C.

- **16.5 and 16.6** previously disagreed on equal weights, unit variances and covariance −1.0000000000005. The exact quadratic form is −2.5 × 10⁻¹³. The first listing returned zero after its tolerance check. Both now reject negative exact portfolio variance even if the matrix passed the initial tolerance screen. The exact hedge with covariance −1 still produces zero. The regression checks extend through 16.8. The screen alone cannot certify exact positive semidefiniteness.
- **16.16** case A now gives both variance and volatility contributions. The latter sum to 14.1124 percentage points before rounding to the displayed precision. The equity weight exceeds the cap by five percentage points. Case B gives a minimum-variance weight of 9/13 versus the 75% minimum for a 7% expected return. Case C trades are −2.50 and +2.50 dollars.

[267 checks](portfolio_checks.csv) replace four prior comparisons. They include vector lengths, error handling, NumPy matrix products, observation-major and asset-major covariance estimates, scenario probabilities, risk contributions and constraints. SciPy bounded minimization with explicit endpoints checks the long-only minimum variance for six correlations. A separate root solver checks self-financing trades at four cost rates. Exact assertions cover discrete results and the perfect hedge. Numerical comparisons use 2e-12 absolute and relative tolerances.

[15 sources retrieved](portfolio_sources.tsv). Selected checks included Zivot on weighted portfolio returns, NumPy on covariance orientation and denominators, and CFA Institute on allocation objectives. Retrieval alone does not establish claim coverage. Full source mapping, editorial review of every exercise, visual proof inspection, platform-specific execution and independent review remain open.

Phase 15 recorded 206 strict passes, 75 requiring investigation, 45 pending and four without code. It records 3,018 test executions and 5,041 selected comparisons. Publication remains on hold.

## Phase 14 · Chapter 15 descriptive statistics

All 16 chapter files matched the [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/6e1cc576b34ffe2e7898b378c2d7a8668853c29d) before changes. From the Book 1 root after phase 13, use Python 3.12.16, mypy 2.5.0 and Pandoc. The comparison script also uses NumPy 2.3.5 and SciPy 1.17.0.

```sh
python qa/book1-audit/stats_review.py
python qa/book1-audit/stats_checks.py
```

The [execution log](stats.log) records 180 passing tests, strict mypy success in 15 sections and identical output from two project runs. Pandoc converted all 15 documents without warnings. Added type annotations for results and test helpers and explicit rational starting values in arithmetic.

**15.14 CSV precision.** Both 100.000000000000001 and 100.000000000000002 previously became 100.0, hiding a price move. The parser preserves supported integer prices and rejects fractional values that change when converted to float and back through the shortest decimal representation. Trailing zeros are harmless. This convention does not guarantee exact binary arithmetic. The fixture returned 5% cumulative growth over four periods. Tests also cover duplicate dates, extra columns and nonfinite prices.

[195 comparisons](stats_checks.csv) replace 16 earlier checks. Exact checks include lengths and rejected inputs. Other comparisons use absolute and relative tolerances of 2e-12. NumPy and SciPy provide independent estimates for moments, quantiles, rank ties, confidence intervals, regression and rolling statistics. For 15.11 the empirical tail includes the worst ceiling of n times alpha observations with equal weights. The 15.15 examples give 10% VaR at a 25% tail and 7.5% ES at a 50% tail. These use different tail sizes. Comparisons with 13.11 and 14.11 check consistency of downside deviation, volatility, covariance and correlation.

[32 sources retrieved](stats_sources.tsv). Selected checks covered NumPy type 7 linear quantiles and variance denominators, SciPy bias adjustment for kurtosis, Pearson linear dependence versus Spearman monotonicity and pandas backward timestamp matching. Full source mapping, explanation and exercise review, rendered-page inspection, other runtimes and external review remain open.

Phase 14 recorded 190 strict passes, 91 requiring investigation, 45 pending and four without code. It records 3,018 test executions and 4,778 selected comparisons. All release gates remain on hold.

## Phase 13 · Chapter 14 probability

The [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/32d1c4c6411e22b5b04d1fb41ebbc49c27dc3c49) matched the review branch. All 20 files in the chapter directory matched their Git hashes before edits. From Book 1 root after phase 12, use Python 3.12.16, mypy 2.5.0, Pandoc and mpmath 1.3.0. Only the independent reference calculations require mpmath.

```sh
python qa/book1-audit/probability_review.py
python qa/book1-audit/probability_checks.py
```

[Execution log](probability.log) records 17 strict passes, 204 passing unit tests and three demonstrations replayed twice with identical output. The 14.14 harness prints the assigned samples. The 14.16 driver imports the simulator as a separate module. All 17 documents converted to HTML. Type annotations cover mappings, event labels, simulation results and numerical helpers. Rational sums use explicit fractional starting values.

- **14.13** previously returned zero for the standard normal probability from 0 to 10⁻¹⁸. The fix integrates a local quadratic approximation to the density over narrow standardized intervals. The corrected result is 3.9894228040143273 × 10⁻¹⁹. Regression tests compare probability divided by interval width to density, so a zero answer cannot pass by absolute tolerance alone.
- **14.11** retains the exact feasibility check. For the perfectly anticorrelated series [1,2,3] and [9,6,3], the population variances are 2/3 and 6 and covariance is −2. Replacing 2/3 with the decimal 0.6666666666666666 makes the determinant negative. The added example and test distinguish the rounded input from the exact matrix. A separate comparison uses the observed weighted series.

[438 comparisons](probability_checks.csv) replace 16 prior checks. References include all 16 events on a four-state space against a fixed conditioning event, direct enumeration of Bernoulli paths, second moments, covariance identities and 80-digit distribution calculations. General comparisons use relative and absolute tolerances of 2e-12. Tail and narrow-interval tests use relative tolerance alone. Exact checks include fixed-seed paths and printed rounding.

Seed 42 reproduces means of 5.475 and 5.07625 for 1,000 and 20,000 scenario draws. Reconstructing bootstrap samples from integer indices gives the displayed dispersion of 0.55370 for 2,000 resamples of 1,000 observations and 0.12228 for 500 resamples of 20,000. Seed 42 gives 6,960 zero-default years and 7,766 one-default years in the 20,000-year exercise. The project driver uses seed 44 for that simulation. These replay checks share the Python random generator and do not establish model validity or portability across runtimes.

[17 sources retrieved](probability_sources.tsv). Selected comparisons included OpenStax on independence, Pishro-Nik on Bayes and covariance, CFA Institute on conditional expectations, and Python documentation on weighted sampling. Full claim mapping, exercise-by-exercise editorial review, visual checks, older Python versions and independent model-owner acceptance remain open.

Phase 13 recorded 175 strict passes, 106 requiring investigation, 45 pending and four without code. There are 3,018 test executions and 4,599 selected comparisons. Publication remains on hold.

## Phase 12 · Chapter 13 investment returns

The [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/fb9a09f0a1dc6c2c4bfa2fc9139f4122cd8fb6bd) matched the review branch. All 16 Chapter 13 files matched their Git hashes before edits. Run from Book 1 root after phase 11 with Python 3.12.16, mypy 2.5.0 and Pandoc.

```sh
python qa/book1-audit/returns_review.py
python qa/book1-audit/returns_checks.py
```

[Execution log](returns.log) covers 15 strict passes, 180 passing tests and five additional examples. For the expression fragments the harness supplies math, a 10% simple return with its corresponding log return, or a +10% and −10% pair. The 13.11 data assignment is checked for length. All 15 sections converted to HTML. Type annotations cover cash flows, returns, event sequences, exact arithmetic and optional results. Runtime validation on older interpreter versions remains open.

Two 13.10 defects were reproduced and added to existing tests.

- With −100 on January 1, 2025 and 10¹⁶ plus −10¹⁶ + 120 on January 1, 2026, XNPV at 10% previously gave 8. Daily netting before discounting now gives 100/11, consistent with 10.11. XIRR is 20%. The initial valuation date is preserved.
- With −100 followed by 359 zeros and 200, the default lower rate bound caused division by zero. Backward valuation at 80-digit decimal precision preserves the sign for the bracket search. The periodic root matches 2^(1/360) − 1. Brackets and reported values still use floats. Extreme scales and ill-conditioned roots require separate review.

[330 comparisons](returns_checks.csv) replace four earlier checks. Relative and absolute tolerances are 2e-12 unless marked otherwise. Tests include compounded wealth, dividend reinvestment, annualization, flow timing, volatility, drawdowns, benchmark risk and all 18 displayed strategy-table entries in 13.15. Both IRRs of the nonconventional example agree with 10.13 when bracketed separately. The independent Newton calculation uses log growth and Actual/365 Fixed times of 0, 90, 243 and 365 days. Base and stressed XIRRs round to 10.594687% and −6.212551%. Both absolute repricing residuals are below 3e-9 currency units against the 1e-7 limit.

[14 references retrieved](returns_sources.tsv). Selected checks include the GIPS Handbook on flow weighting and Modified Dietz (13.9), Sharpe on differential returns (13.13) and the CFA Institute discussion of downside risk (13.13–15). Square-root scaling is an assumption of these exercises. Full claim mapping, external review, visual inspection and exhaustive editorial review remain open.

Phase 12 recorded 158 strict passes, 123 requiring investigation, 45 pending and four without code. There are 3,018 test executions and 4,177 selected comparisons. Continue with Chapter 14 probability. Release remains on hold.

## Phase 11 · Chapter 12 fixed income

The [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/5191be641ee1ada8b1c1d496c94bfa991ae32cce) matched the review branch. All 18 Chapter 12 files matched their Git hashes before editing. Run from the Book 1 root after phase 10 with Python 3.12.16, mypy 2.5.0 and Pandoc.

```sh
python qa/book1-audit/bonds_review.py
python qa/book1-audit/bonds_checks.py
```

[Execution log](bonds.log) covers 17 strict passes and 204 passing unit tests. All 17 documents converted to HTML. Added types for cash flows, curve nodes, bond analytics, scenario results and callable tests. Rational sums start at Fraction(0). Removed duplicate identical definitions of the Decimal evaluation helper in 12.14 and 12.15. Updated status text and added examples connecting 12.5–6 to the annuity, IRR and balloon loan models.

[1,299 comparisons](bonds_checks.csv) replace the previous 16. With 80-digit Decimal arithmetic, price each dated payment separately and estimate derivatives by central differences at a yield step of 1e-15. Compare against closed-form duration, convexity and DV01 with relative and absolute tolerances of 2e-12. The grid includes annual, semiannual and quarterly payment frequencies, coupon and zero-coupon bonds and yields from −1% to 9%. The introductory nonnegative-yield listings use only the applicable subset.

- 12.5–6 agree with 10.4, 10.13 and 11.4 in 21 cross-chapter comparisons. The borrowing and investing views reverse signs. The Chapter 10 IRR is per period and requires annualization before comparison with nominal YTM.
- 12.8 uses calendar-day fractions for two sample coupon periods, including a leap year. This does not validate a market settlement engine.
- 12.13–15 cover interpolation, annual, periodic and continuous compounding and forward reconstruction. For the 12.17 portfolio, a +100 bp shock gives −157.77 by repricing, −161.46 with duration alone and −157.71 with convexity. Position B contributes −83.08. The 12.12, 12.16 and 12.17 portfolio calculations agree with independent estimates at four shocks.

[24 reference pages retrieved](bonds_sources.tsv). Selected checks included FINRA 11620 day-count rules (12.8), CFA Institute public duration and convexity overviews (12.9–12), Treasury par curve methodology (12.13), and Bank of England spot and forward terminology (12.13–15). Complete source mapping, every exercise explanation, browser rendering, other Python versions and external review remain open.

Phase 11 recorded 143 strict passes, 138 requiring investigation, 45 pending and four without code. There are 3,018 test executions and 3,851 selected comparisons. Chapter 13 investment returns is next. Publication remains on hold.

## Phase 10 · Chapter 11 loan mathematics

The [starting commit](https://github.com/sssamant21/python-financial-mathematics/commit/856f800bf80aa88267c3ad33f6bcd1823c48e2ba) was verified against the review branch. All 15 Chapter 11 files matched their Git hashes before edits. From Book 1 root after phase 9, use the same Python 3.12.16 environment with mypy 2.5.0 and Pandoc.

```sh
python qa/book1-audit/loans_review.py
python qa/book1-audit/loans_checks.py
```

[Run log](loans.log) records 14 isolated strict checks covering 16 Python blocks, 168 passing tests, and two rounding demonstrations with verified output. All 14 numbered documents converted to HTML. Typed cent rows and refinance results describe the data available to callers. Some invalid arguments come from JSON decoding, so runtime checks cover these dynamically typed inputs. The older Python versions mentioned in the text were not executed.

Three false positives were reproduced on the original logic and added to the existing tests.

- 11.12 accepted True as row 1. Require an integer period and preserve the policy of zero rows after early payoff. A charge in a later row now fails reconciliation.
- 11.13 accepted a skipped payment followed by a double payment in a two-period zero-rate loan. A fully amortizing unrounded schedule must show positive scheduled payments and principal reductions.
- 11.14 accepted a one-row loan starting in period 9 with negative interest. Check the period sequence, nonnegative finite amounts, positive principal repayment, continuity and full repayment. These checks cannot establish the contract rate on their own.

[346 comparisons](loans_checks.csv) replace the previous 12. The independent calculation sums discounted unit payments with 80-digit Decimal arithmetic, then rolls the balance forward. The comparison tolerances are 2e-12 relative and absolute. Cent schedules use exact equality for interest, payment and closing balance at every period in six scenarios per implementation. Further checks cover a balloon, zero and tiny rates, a half-year term, one-time and recurring extra payments, the borrowing-cost equation, annualization and five common refinancing horizons including the residual debt. Selected printed amounts were checked in 11.14. No exhaustive exercise or narrative sign-off is implied.

For the 240,000 mortgage at 6% nominal compounded monthly, 200 extra per month reduces the term from 360 to 265 installments. Interest falls from 278,011.65 to 192,926.32. The difference computed before rounding is 85,085.34. This assumes no fees or penalties and no change to the regular installment.

[13 references retrieved](loans_sources.tsv). OpenStax 8.3 covers amortization. CFPB material supports the distinctions between principal and interest versus housing costs (11.8), scheduled balances versus payoff quotes (11.6–7), contractual prepayment penalties (11.9) and interest rate versus APR (11.11). The borrowing-cost example does not certify regulatory disclosures. Claim-level source mapping, visual inspection, and complete editorial review remain open.

Phase 10 recorded 126 strict passes, 155 requiring investigation, 45 pending and four without code. There are 3,018 test executions and 2,568 selected checks. Chapter 12 fixed income is next. Release remains on hold.

## Phase 9 · Chapter 10 cash flows and annuities

Based on [b859407](https://github.com/sssamant21/python-financial-mathematics/commit/b859407d03f0963e113d4d63c873e5d6efff6408). After phase 8 run these commands from Book 1 root.

```sh
python qa/book1-audit/streams_review.py
python qa/book1-audit/streams_checks.py
```

[Run log](streams.log) records 15 strict passes and 174 tests. All 15 documents converted to HTML. The examples now specify parameter, result and test types. Several invalid inputs enter tests through JSON decoding, whose result is dynamically typed. Runtime assertions check that rejection still occurs.

An initial payment of −100 and two year-one receipts of opposite signs, 10¹⁶ and −10¹⁶ + 110, imply a single IRR of 10%. The old 10.15 solver on [0, 1] returned 9.375% because it discounted the large values separately. Sections 10.1, 10.2, 10.10, 10.11, 10.14 and 10.15 now sum same-time amounts before discounting. This assumes one currency and representable totals. Extreme intermediate sums and cancellation across distinct dates still require care.

[630 comparisons](streams_checks.csv) replace 16 earlier checks. Direct sums at 80-digit decimal precision cover ordinary, due, deferred and growing cash flows, with zero, positive and negative discount rates. Perpetuity tests use convergent cases. Dated tests distinguish 360 and fixed 365 denominators. A factored quadratic supplies separate 10% and 20% IRR targets. Relative and absolute tolerances are 2e-10. The near-equal perpetuity test references exact binary inputs to distinguish spread sensitivity from implementation error.

[12 sources](streams_sources.tsv) were retrieved. OpenStax 16.3 illustrates multiple IRRs. Section 10.5 qualifies the timing comparison in OpenStax 8.2 by rate sign, since the due multiplier is 1+i. The 365-day example checks a mathematical convention only. Spreadsheet interoperability, comprehensive source mapping and full editorial acceptance remain open.

Phase 9 totals across 330 documents were 112 strict passes, 169 requiring investigation, 45 pending and four without code. There are 3,018 test executions and 2,234 selected checks. Continue with Chapter 11 loan mathematics. Publication remains on hold.

## Phase 8 · Chapter 9 time value of money

Based on [c6d8100](https://github.com/sssamant21/python-financial-mathematics/commit/c6d8100a47a8cec04c9ac1be4fb071bd96005082). After phase 7 run these commands from the Book 1 root in the same environment.

```sh
python qa/book1-audit/tvm_review.py
python qa/book1-audit/tvm_checks.py
```

[Execution log](tvm.log) covers 17 isolated strict mypy passes and 152 passing tests. All 17 documents converted with Pandoc. Typed function boundaries, flow amounts, convention inputs and audit structures now reflect the examples. Tests retain invalid inputs. Conversion alone does not establish visual quality.

- In 9.1 and 9.4–9.9, computing 1 plus the periodic rate first lost a rate of 1e-17. Over 10^16 periods the old 9.4 balance remained 1,000. Using log1p and exp gives 1,105.1709180756477. This is a stress case for arithmetic.
- Sections 9.13 and 9.14 reject nonzero rational inputs that would convert to zero.
- In 9.16 the original log and exponential round trip changed 1,000 to 999.9999999999998 with zero growth. The signed amounts 1e16, 1 and -1e16+2 at time zero produced 71 instead of 3. The identity now preserves inputs exactly. Ordinary nonzero growth uses direct scaling where safe. Strict CSV parsing also rejects an unterminated quoted 100 that previously passed.

[659 comparisons](tvm_checks.csv) replace the 32 earlier Chapter 9 checks in the current count. They include 80-digit Decimal calculations, rate and time inversions, sign and timing cases, rejection checks and printed answer checks across all 20 exercises. Floating comparisons use relative tolerance 2e-12 and absolute tolerance 1e-11. Answer matching checks selected values and transcriptions only. [14 sources](tvm_sources.tsv) were retrieved, including OpenStax on effective rates and NPV, California BOE on single-payment factors and Python documentation on math and CSV. Claim-level attribution and comprehensive explanation review remain open.

Phase 8 totals across 330 tracked documents are 97 strict passes, 184 requiring investigation, 45 pending and four without code. The tracker records 3,018 test executions and 1,620 selected checks. The next phase covers Chapter 10. All release gates remain in force.

## Phase 7 · Chapter 8 visualization review

Based on [a600060](https://github.com/sssamant21/python-financial-mathematics/commit/a600060b2f4309601ce051895ecc45a26406530a). From Book 1 root after phase 6 run python qa/book1-audit/charts_review.py with an optional fresh output folder, then python qa/book1-audit/chart_checks.py. Same Linux environment as phase 6 with Matplotlib 3.10.8 and the Agg backend.

[Run log](charts.log) records 14 isolated strict passes, 132 tests including 20 solution tests, and 13 successful demonstrations. The text-only 8.14 prompt set has 20 matching solution headings. All 15 tracked documents converted to HTML. Changes include type annotations, explicit plotting imports, input validation types, structured report fields and typed local signatures for Matplotlib date functions. These signatures describe the exercised API surface. They do not type-check the internals of external libraries. No strict checks were disabled.

[158 independent comparisons](chart_checks.csv) across 8.1–8.13 cover path coverage, annual balances, chart gaps, interval returns, histogram edge counts and area, matched-pair correlation, signed portfolio exposure, payoff and profit, growth curves on both scales, scenario orientation, zero versus missing values and dashboard reconciliation. Relative tolerance 2e-12 and absolute tolerance 1e-13 apply to the supplied examples. Selected plotted coordinates were checked against scalar option cash flows and 50-digit decimal accumulation calculations. With strike 100 and long premiums 6 and 4, the call and put profit lines cross zero at 106 and 96 respectively, excluding financing and fees.

The dashboard CSV supplies 11 of 12 prices. Three of five intervals have both returns. ALPHA has an 8% endpoint gain but no complete linked return. BETA links to 5%. Six dashboard files matched the generated digest manifest. Digest agreement checks file integrity only. Visual inspection used reduced PNG contact sheets for all 14 chart images, including the monochrome variant, and a separate view of the revised 8.2 balance annotation. The annotation previously crossed the line. Full-size print, browser, accessibility and external editorial acceptance remain open. Recreate exports with the commands above.

[48 reference pages](chart_sources.tsv) retrieved. Selected checks included NumPy histogram edge inclusion, Options Industry Council long call and put break-even rules and stated versus effective rates. Other claims, source rights and short fragments outside the extracted examples require separate review. No release or merge approval.

Phase 7 recorded 80 strict passes, 201 targets requiring investigation, 45 pending and four text exercise sheets. That phase recorded 3,018 test executions and 993 selected numerical and data checks. These are scoped results, not comprehensive section acceptance.

## Phase 6 · Chapter 7 pandas review

Based on [d49f216](https://github.com/sssamant21/python-financial-mathematics/commit/d49f2165c8aba881a927f610003f8285b27707e5). After phase 5 run python qa/book1-audit/pandas_review.py and then python qa/book1-audit/pandas_checks.py from Book 1. Optionally pass the baseline chapter-07 directory to the second script. Tested on Linux with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, mypy 2.5.0, pandas-stubs 2.2.3.250527 and types-pytz 2026.6.0.20261217. The earlier 250308 stubs rejected explicit fill_method=None. The later stubs support it. No type-check exclusions were added.

[Execution log](pandas.log) covers the extracted primary listings, CSV fixtures and tests. All 18 isolated strict runs, 156 tests including 20 solution tests and 17 demos passed. These reruns supersede earlier results without adding to the test count. All 19 documents converted to HTML. The exercise and companion headings match in number, order and title. Narrative completeness and short fragments outside these suites remain open.

- Section 7.2 originally treated True as 1, exposed a masked 500 and relabeled a reversed Series by position. The positional constructor rejects all three. Use a plain list, tuple or array after explicit alignment. It cannot recover lost type or mask information after upstream conversion.
- In 7.5 a quantity of 0.0000000000000000001 at price 100 yielded zero on the baseline. The corrected total is 1e-17. Sections 7.5, 7.6 and 7.17 convert validated decimal text with float. Section 7.5 also rejects positive quantities, prices or products that underflow to zero. This remains approximate arithmetic. Section 7.10 rejects unrepresentable thresholds consistently.
- [60 selected numerical and data checks](pandas_checks.csv) cover 7.1–7.17. They include all six asset orders, incomplete totals, duplicate UTC timestamps, screening ties, group attribution, one-to-one joins, half-hour bins, rolling sample deviation and endpoint returns. For the fixture, ALPHA links to −1%. BETA has a 10% endpoint change and no linked result because its middle observation is absent. The standalone panel and project agree. Numeric comparisons use relative tolerance 1e-12 and zero absolute tolerance. These checks include exact contract outcomes.
- [35 distinct pages retrieved](pandas_sources.tsv). Selected pandas 2.2.3 checks include read_csv missing-token handling, Series.sum min_count, one-to-one merge validation, resample interval closure, rolling minimum observations, explicit no-fill pct_change and duplicate pivot keys. The decimal conversion finding is experimental. Other claim-level checks remain open.

Phase 6 totals were 66 strict passes, 215 requiring investigation, 46 pending and three exercise sheets without Python listings. Across the book there are 3,018 test executions and 835 selected comparisons and data checks. Publication remains on hold.

## Phase 5 · Chapter 6 numerical review

Based on [c47225c](https://github.com/sssamant21/python-financial-mathematics/commit/c47225c00127d7d1c12a569a169dcd6c9ec104c0). After phase 4 run python qa/book1-audit/numpy_review.py then python qa/book1-audit/numpy_oracles.py from Book 1. Pass the original chapter-06 directory as the optional argument to the second script to reproduce the baseline. [Execution evidence](numpy.log) records 149 passing tests in 17 suites, 17 isolated strict passes and 16 demonstration runs. The 20 solution tests are included. Prompt 6.17 is a text-only exercise sheet. The chapter's 18 tracked files converted to HTML. Test annotations, validation boundaries, typed result dictionaries and benchmark callbacks were revised. No strict exclusions added.

In 6.16 the baseline returned a gain of 2 for one unchanged position at 10¹⁶ and a second moving from 1 to 2 with one unit each. Direct position-level price differences now preserve the unit gain. A new regression test checks both P&L and return. Totals may still round separately and offsetting gains and losses can cancel. [105 independent comparisons](numpy_checks.csv) across 13 sections use scalar or rational values, relative tolerance 2e-12 and case-specific absolute tolerances. They cover returns, price changes, shocks, variance scaling, cash movements, portfolio attribution, linear systems and tiny changes. The checks do not establish statistical calibration, universal accuracy or performance guarantees.

All 20 problem headings matched corresponding answers. [44 distinct reference pages](numpy_sources.tsv) were retrieved. The three stable NumPy links reported 2.5 while runtime tests used 2.3.5. Page availability does not establish claim-level support. Detailed source and editorial acceptance remain open. At this checkpoint 48 strict passes, 233 targets requiring investigation, 47 pending and two text prompts account for 330 documents. There are 3,018 test executions and 775 selected comparisons.

## Phase 4 · Chapter 5 project and exercises

Based on [e381458](https://github.com/sssamant21/python-financial-mathematics/commit/e381458c21199410548e64fd0c8c26adc0dc5bae). After the phase 3 scripts run python qa/book1-audit/package.py and then python qa/book1-audit/inflows.py from Book 1. Use the retained phase 1 logs as history. At phase 4 the tracker recorded 31 strict passes, 250 targets needing investigation, 48 pending documents and one exercise sheet with no Python listing. The 278 passing suites represent 3,017 test executions including eight repeated installed tests. Three separate offline labs also passed. In the table, unassembled means no extracted unittest suite, including the prompt sheet. See [package.log](package.log) and [inflows.csv](inflows.csv).

- 5.10 and 5.11 passed eight configuration and nine research tests respectively. Added annotations, explicit evidence fields, a runtime frozen assignment probe and separate invalid JSON fixtures. Tests retain their failure expectations. No strict exclusions were added.
- 5.12 and the 5.13 companion passed strict checking of the assembled projects. On Linux CPython 3.12.16 with pip 26.3 and setuptools 84.2.1, two local builds installed regular wheels in fresh environments. Eight base tests and the expanded twelve-test suite passed outside the source tree. Verifiers checked module and console agreement, import origin, dependency consistency and missing arguments. Temporary builds were removed. No distribution was uploaded.
- Matched all 20 exercise prompts to their numbered responses. Problems 3, 9, 11 and 15 correspond to the four added tests. Problem 20 combines them. Problems 1–2, 4–8, 10, 12 and 16–19 cover design, configuration, environment and evidence boundaries. Written responses do not demonstrate remote isolation, cross-platform installation or a recipient handoff.
- Problems 13–14 use USD 10.005 and 20.005. Rounding each to even cents gives USD 30.00 combined. Adding first gives USD 30.010 and reports USD 30.01. The upper bound is 1,000 times 1,000,000, at most 14 decimal digits including four fractional places, within precision 28. Integer divmod on units of 0.0001 USD independently checked both implementations on 208 schedules each, including ties of both parities and the maximum aggregate.
- Reference checks on 22 December 2026 used the section URLs in [sources.tsv](sources.tsv). For 5.10, checked Python os.environ, argparse abbreviations, JSON pair hooks and frozen dataclass errors. For 5.11, checked decimal contexts, SHA-256, JSON and platform identification. For 5.12–5.13, checked PyPA project metadata, pip no-index and build-isolation options, repeatable installs, disposable venvs and unittest outcomes. Advisory applicability, rights and full line-by-line source acceptance remain open.

## Phase 3 · Supplemental Chapter 5 checkpoint

[Phase 2](https://github.com/sssamant21/python-financial-mathematics/commit/bb215a64a706122090b94c72a38bd0e3a5306c66) records the numerical comparisons and editorial changes. After refresh.py, run python qa/book1-audit/labs.py and python qa/book1-audit/recheck.py. The [offline labs](labs.log) in 5.6–5.8 passed both runtime and strict checks, including broken dependency detection, environment isolation and rejection of a changed wheel. In 5.9 separate loop variables preserve the negative cases without conflating string and non-string types. [All eight tests and strict checking passed](layout.log). Those eight are reruns within the original total.

At phase 3, strict results were 27 passing, 252 requiring investigation and 51 pending across 330 documents. The table counts three standalone labs among strict passes but excludes them from unittest suite counts. Unassembled means no extracted unittest suite. The 51 remaining documents without either form of execution still require classification. Original logs below are historical.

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

1. Reconcile all unassembled examples, fixtures, projects, labs and solutions. Preserve the expected negative diagnostics in the final rerun. Resolve F32 shared inputs and outstanding findings in the [historical tracker](../VALIDATION-TRACKER.md).
2. Finish section-level derivations, assumptions, numerical boundaries, conventions, exercise answers, explanation quality, prerequisites and cross-chapter comparisons. Check attribution, source authority, rights and navigation. [URL inventory](sources.tsv) is discovery evidence only.
3. Refresh the full proof and run final regression on the exact candidate. Retain the [release scope](../RELEASE-SCOPE.md). F28 platform-specific notebook, browser, Windows and macOS execution and external independent review remain deferred and open. Obtain explicit final approval before publication.

## Coverage by chapter

Counts include solutions except in the numbered column. Benchmarks count comparisons. Expected diagnostics count documents with intentional negative examples. Unassembled counts documents without a recorded unit suite, including those covered by separate smoke checks.

| Chapter | Numbered | Companions | Suites | Tests | Strict pass | Expected diagnostics | Unassembled | Benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 13 | 1 | 0 | 0 | 13 | 1 | 14 | 159 |
| 2 | 13 | 1 | 0 | 0 | 14 | 0 | 14 | 252 |
| 3 | 15 | 1 | 3 | 31 | 9 | 6 | 13 | 338 |
| 4 | 14 | 1 | 14 | 101 | 15 | 0 | 1 | 0 |
| 5 | 13 | 1 | 10 | 88 | 13 | 0 | 4 | 416 |
| 6 | 17 | 1 | 17 | 149 | 17 | 0 | 1 | 105 |
| 7 | 18 | 1 | 18 | 156 | 18 | 0 | 1 | 60 |
| 8 | 14 | 1 | 14 | 132 | 14 | 0 | 1 | 158 |
| 9 | 17 | 0 | 17 | 152 | 17 | 0 | 0 | 659 |
| 10 | 15 | 0 | 15 | 174 | 15 | 0 | 0 | 630 |
| 11 | 14 | 0 | 14 | 168 | 14 | 0 | 0 | 346 |
| 12 | 17 | 0 | 17 | 204 | 17 | 0 | 0 | 1299 |
| 13 | 15 | 0 | 15 | 180 | 15 | 0 | 0 | 330 |
| 14 | 17 | 0 | 17 | 204 | 17 | 0 | 0 | 438 |
| 15 | 15 | 0 | 15 | 180 | 15 | 0 | 0 | 195 |
| 16 | 16 | 0 | 16 | 192 | 16 | 0 | 0 | 267 |
| 17 | 15 | 0 | 14 | 160 | 15 | 0 | 1 | 304 |
| 18 | 15 | 0 | 14 | 158 | 15 | 0 | 1 | 456 |
| 19 | 15 | 0 | 14 | 158 | 15 | 0 | 1 | 254 |
| 20 | 16 | 0 | 16 | 205 | 16 | 0 | 0 | 204 |
| 21 | 18 | 0 | 18 | 226 | 18 | 0 | 0 | 166 |
