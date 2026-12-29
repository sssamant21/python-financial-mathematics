# Windows 11 regression for Books 1 and 2

29 December 2026 · [GitHub Actions run](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52570718418) · [Workflow commit](https://github.com/sssamant21/python-financial-mathematics/commit/8ad844d32c002579095557d37efb8937c57283a7)

**Passed on Windows 11 build 26200 with CPython 3.13.17 x64.** All [driver steps](final/status.json) succeeded in one uninterrupted run. See [installed versions](final/packages.txt).

- Book 1 passed [73 of 73 jobs](final/book1.json). The [verifier](final/book1-reconciled.json) reconciled 3,049 suite executions and 7,038 benchmark records [by chapter](final/chapters.csv).
- Book 2 matched [658 of 658 expected exits](final/book2.csv), including the intentional error case. The [compiler and type checks](final/types.json) covered 911 compiled files and 411 strict checks by file across 21 chapters.
- Both books agreed across [513 shared checks](final/crossbook.txt). The [bond tests](final/bonds.txt) passed 1,560 comparisons for 240 bonds and confirmed 120 expected rejections of zero interim payments.

## Test environment and scope

The GitHub-hosted windows-11-arm runner uses Windows 11 Enterprise on Arm hardware. The workflow checks for a Windows client OS and runs the x64 build of CPython under Windows compatibility support to use the pinned binary packages. This covers Windows 11 with x64 Python. Native Arm Python, physical x64 hardware, the author's workstation and legacy Windows encodings are outside this test. UTF-8 mode was enabled.

The runner used detached worktrees from [corrected Book 1](https://github.com/sssamant21/python-financial-mathematics/commit/d323df2e54abc6c93ac9c27b8f136c226df9be8b) and [Book 2](https://github.com/sssamant21/python-financial-mathematics/commit/f86597175f2d29dfab9ca53bfe38cf08b5095f01). The Book 1 changes are on a review branch. The published site has not been updated by this regression. [Accessibility and independent editorial status](../wcag22-2026-12-29/README.md) are tracked separately.

## Failures and corrections

1. [Preflight](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52564084579) stopped on the driver's incorrect UTF-8 flag name. The check now uses sys.flags.utf8_mode.
2. [First full attempt](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52564860816) passed [53 of 73 Book 1 jobs](baseline/book1.json). Missing Pandoc affected document generation and a downstream check. Section 6.1 exposed a difference in NumPy floating-point signaling. The capstone package check compared paths with different spellings. The workflow now provisions Pandoc. [Book 1 corrections](https://github.com/sssamant21/python-financial-mathematics/commit/c308c8bf5efd018c7781032c6b63bba7da971ef6) added explicit numerical checks in Chapter 6, resolved paths before comparison and extended subprocess time allowances.
3. [Second full attempt](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52567775079) passed [72 of 73 Book 1 jobs](retry/book1.json). The remaining chart job exposed silent overflow in percentage scaling and two malformed-input tests that assumed LF endings. Section 8.1 now rejects nonfinite scaled results for finite inputs while retaining allowed gaps. Section 8.13 checks that the test mutation occurred and preserves LF or CRLF. Book 2 and both cross-book checks passed on [both](baseline/status.json) [attempts](retry/status.json).

Supplementary Linux tests used [signals.py](signals.py) with and without NumPy error signaling on Python 3.12 and 3.13 ([results](signals.txt)), and [charts.py](charts.py) with both CSV line endings ([results](charts.txt)). Run these from the Book 1 root of the corrected checkout.

## Reproduction

Use the [workflow snapshot](workflow.yml) for exact fetch, dependency and Pandoc setup, then the [Windows driver](../python313-2026-12-29/windows.py) with an unused short output path. Run only against trusted checkouts. The workflow retains the windows11-books artifact for 14 days. With that archive unpacked, run `python extract.py PATH_TO_UNPACKED_DIRECTORY NEW_DIRECTORY` to regenerate the summaries. The extractor checks inventories and records failed runs too. Check the overall flag, individual step exits and both source IDs before accepting a result.
