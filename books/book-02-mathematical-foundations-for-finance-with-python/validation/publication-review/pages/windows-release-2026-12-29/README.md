# Books 1 and 2 · Windows corrections and reader release

29 December 2026 · [Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/)

[Source merge](https://github.com/sssamant21/python-financial-mathematics/commit/c0f6591888344244628116f5a313cade4b466807) incorporates both review branches. The book directories have the same Git trees as the reviewed revisions. The [Pages release](https://github.com/sssamant21/python-financial-mathematics/commit/860c7c37afcf56b0dfd820e909956282fa96aedc) uses tree 8fc446ce82a2eeb62eb53e602f58009076f14bf5. [Deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52585392931).

## Changes

- Book 1 sections 6.1, 6.5–6.7, 6.9, 6.10, 6.14, 8.1 and 8.13 include the corrected Python examples. Their Python blocks were compared to the tested Markdown. The overview and contents have distinct browser titles and headings.
- Both homepages explain the [Windows 11 regression](../../windows11-2026-12-29/README.md) and remaining limitations. In Book 2, 186 pages link historical Windows review notes to the current status. Earlier checklists retain their original decisions.
- [Comparison](preserved.txt) with the previous reader confirmed 1,480 paths, 602 unique titles, 922 unchanged tables, 18,516 unchanged MathML expressions and all existing link destinations. Non-HTML files are identical. [Link checks](links.txt) resolved 14,992 internal links including 5,572 fragments. The 2,219 external citation occurrences matched the register. Third-party sites were outside this deployment check.
- [Chromium 158 checks](layout.jsonl) covered every [changed page](paths) at 320 and 1,280 CSS pixels. The script tested keyboard entry into the main content, scroll access, table markup and math layout. All 398 observations passed.

## Live verification

The [live log](live.csv) covers 360 Book 1 pages, 242 Book 2 pages, both directory homepages, two stylesheets, two scripts and one SVG. All 609 distinct URLs returned HTTP 200 on the first request. Byte lengths and SHA-256 hashes matched the published tree without query parameters or retries. The 656 Python and 216 JSON files were compared between trees but were outside the live HTTP sample.

## Scope

The Windows run used x64 CPython 3.13.17 on Windows 11 Arm. Independent editorial review and manual accessibility checks including screen-reader testing are deferred. The title finding in the [assessment](../../wcag22-2026-12-29/README.md) is corrected in this release. WCAG 2.2 AA conformance remains undetermined.

## Recheck

From this folder with the published tree in SITE, run the following commands. Use a fresh output file for any new live capture.

~~~sh
python verify.py "$SITE"
python check_layout.py
python ../../combined-regression-2026-12-29/site_audit.py "$SITE" ../../claim-support/register.csv
python live.py "$SITE" /tmp/books-live-new.csv
~~~

For the incremental build, use the previous Pages tree (60a426100cbf4163812ac16d946a22b7ff93ecbf) as site, and the Book 1 directories from d3262c1370ac16e51bdba8d8d0026e7968822a85 and d323df2e54abc6c93ac9c27b8f136c226df9be8b as O and A. Run the [title correction](../../wcag22-2026-12-29/titles.py) with site and new, then render.py and compare.py in the same working directory. The layout test uses [layout.py](../../reader-accessibility-2026-12-29/layout.py) with the new directory, Chromium executable and paths listed here.
