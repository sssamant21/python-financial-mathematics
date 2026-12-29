# Python 3.13 and reader checks · 29 December 2026

This review covers [Book 1](https://github.com/sssamant21/python-financial-mathematics/commit/d3262c1370ac16e51bdba8d8d0026e7968822a85), [Book 2](https://github.com/sssamant21/python-financial-mathematics/commit/f86597175f2d29dfab9ca53bfe38cf08b5095f01) and the matching [static site](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e). Tests ran on disposable GitHub archives with local staging commits. [Prior combined results](../combined-regression-2026-12-29/README.md) provide the Python 3.12 comparison. No pages were deployed.

## Python 3.13.5 on Linux

**Both Linux regressions passed after recovery.** Run python verify.py here to reconcile the saved records. Keep the published edition in place. See the [subsequent Windows runs](../windows11-2026-12-29/README.md) for the revised Book 1 pin and outcomes. Independent review remains open.

- Book 1 passed [73 jobs](jobs.csv). The repository verifier reconciled [330 entries](regression_by_chapter.csv), including eight solutions companions, 1,192 listings, 3,049 suite executions including repetitions, and 7,038 benchmark records. [Detailed results](regression_results.json) include tool versions and script hashes.
- Six jobs initially failed. The system interpreter lacked ensurepip for Chapter 5. A full CPython 3.13.5 installation restored the labs, package checks and dependent inflow checks. Restoring the recorded pandas and SciPy stubs resolved Chapter 7, 8 and 17 type checks. The first Chapter 7 and 8 retries hit timeouts under concurrent load. Isolated runs allowed up to 480 seconds for subprocesses. A retry wrapper initially passed the script filename as an optional chart output directory. The corrected invocation passed. The final reconciliation used the successful chapter logs and exits without changing lesson code or assertions.
- Book 2 compiled 911 Python files including QA tools. [All 658 jobs](replay.csv) met their expected exits, including the deliberate error example in §1.14. [386 benchmark comparisons](benchmarks.json) passed. [Strict mypy targeting 3.13](types.json) checked 411 files, with [15 additional distinct checkers](chapter1.txt) in the separate 30-file Chapter 1 check.
- The original discovery rule also invoked two review utilities without their required arguments. The [replay runner](../final/replay.py) now excludes those two specific paths, makes log names portable, and supports BOOK2_MYPY_TARGET=3.13. Both utilities passed separately with their arguments, covering [271 tests](sample.csv) in 23 Book 1 sections and [215 numbered Book 2 checkers](sections.csv). These repeat checks overlap the main totals.
- Section 10.5 exceeded 300 seconds under load. The resumed run preserved 657 successful exits, restaged the same sources, reran the remaining check with a 1,200-second ceiling and ran all chapter type checks. The complete set matched the corrected runner inventory. The runner changes were tested in stages. A fresh uninterrupted replay with the revised runner is still useful on Windows.

## Bond sensitivity across the books

[Reproduction script](bonds.py) and [results](bonds.txt) cover Book 1 §12.11 and Book 2 §8.7. Book 1 differentiates with respect to nominal annual yield. Book 2 uses per-period yield. For m periods per year, substitute y/m in the latter and divide the first derivative by m. The second derivative scales by 1/m². Each section states its convention.

A separate 90-digit decimal calculation used an annuity formula and central differences at a step of 10⁻²⁰. All 1,560 numerical comparisons passed for 240 combinations of maturity, coupon, frequency and yield, including zero and negative yields. The checks compare prices, slopes, curvature, modified duration and convexity within absolute tolerance 1e-10 or relative tolerance 2e-12. Book 2 requires strictly positive payments each period. Both Book 2 functions correctly rejected all 60 multi-period zero-coupon schedules (120 expected exceptions). Book 1 prices them. Keep this distinction explicit when adapting exercises.

## Editorial and accessibility findings

- The [602-page scan](editorial.csv) found no empty headings, skipped heading levels, empty link labels under the text and attribute check, replacement characters or searched editorial markers in prose. The [script](editorial.py) defines the limited checks. It cannot assess the clarity of each label or argument.
- All 922 tables had header cells. None had a caption or a direct table name via aria-label or aria-labelledby. There were 690 focusable wrappers and 232 tables with explicit header scope. In a screen reader, check how nearby prose identifies each table, whether headers are announced and whether wide tables scroll by keyboard. Add concise captions where the surrounding context is insufficient. These counts alone do not establish a standards violation.
- [Automated checks](access.jsonl) in Chromium 158 with axe-core 4.10.3 found no violations on the two homepages and the largest HTML file by bytes in each chapter, 44 pages in total. On 29 pages, axe left some color contrast checks incomplete. A [separate measurement](colors.jsonl) examined 29,807 text-bearing elements with layout boxes across all 44 pages. The lowest computed ratio for the sampled solid colors was 6.78 to 1. This measurement excludes images, interaction states and actual screen perception. The original incomplete results remain recorded.
- To repeat, run editorial.py with the Pages root, access.py with the Pages root, Chromium executable and local axe.min.js, then colors.py with the Pages root and Chromium executable. The latter reads access.jsonl alongside the script. Use lxml for the first script and Playwright for the browser scripts. Redirect output into a disposable copy.

## Native Windows 11 replay

Use a fresh clone with both review branches fetched and Pandoc on PATH. See the [tested workflow](../windows11-2026-12-29/workflow.yml) for the exact fetch and setup steps. The [Windows driver](windows.py) requires 64-bit Python 3.13, a Windows client build of at least 22000 and a local Git clone containing both source pins. From the directory containing this file on the review branch, use a fresh short writable output path. These commands run trusted book code and create two detached worktrees. The driver preserves logs and status.json for review. The Book 1 verifier writes into its disposable worktree.

~~~powershell
$env:PYTHONUTF8 = "1"
py -3.13 -m venv C:\fm313
C:\fm313\Scripts\python.exe -m pip install -r requirements.txt
C:\fm313\Scripts\python.exe windows.py C:\fmrun
~~~

The [dependency list](requirements.txt) records selected Linux package versions. Retain a separate assessment for independent mathematical and editorial review, keyboard and assistive technology use, and rights approval. This work is an automated and targeted self-review.
