# Accessibility and editorial update · 29 December 2026

[Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Published commit](https://github.com/sssamant21/python-financial-mathematics/commit/60a426100cbf4163812ac16d946a22b7ff93ecbf) · [Successful GitHub Pages deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52562702465)

The authorized update fast-forwarded gh-pages from [the previous release](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e) to the exact [reviewed reader](../../reader-accessibility-2026-12-29/README.md). All 1,479 former paths remain. The one new file, scroll.js, manages keyboard access in Book 1. Both book URLs are unchanged. The published Git tree is 01148e3b1ecfdd94dcb2be451924224ffc7d4d66.

## What readers received

The 922 tables now have visible captions and 2,813 explicitly scoped column headers. The release adds Book 1 skip links, adjusts scroll stops and equation spacing, and corrects outdated publication notes, heading levels and the §1.15 solutions title. A comparison with the prior release confirmed preservation of all 18,516 MathML expressions, 8,031 code elements and 16,548 existing links. The new [caption inventory](../../reader-accessibility-2026-12-29/tables.csv) matched the deployed tree.

## Live verification

The [response log](live.csv) covers the 360 Book 1 HTML files, 242 Book 2 HTML files, two directory homepages, two stylesheets, two scripts and one graph. The verifier compared each HTTP response body with its published file by byte count and SHA-256. All 609 unique URLs returned HTTP 200 and matched on the first attempt, without cache-busting queries. No responses were missing or different.

The [link audit](links.txt) of the matching files resolved 14,806 internal references including 5,386 fragments. All 2,219 external citation occurrences matched the previously reviewed register. This deployment check did not refetch external publishers or every downloadable Python file.

The [reader checks](../../reader-accessibility-2026-12-29/README.md) describe Chromium layout, accessible names and keyboard tests on the candidate. Live verification establishes content parity from this test location. It does not establish uniform cache state worldwide, screen-reader behavior, formal accessibility conformance, independent editorial acceptance or Windows compatibility.

## Reproduce

Use a clean checkout of the published commit or an export of its site files. Run from this directory with Python, curl and lxml. The first command checks the saved evidence offline. The second makes fresh requests to the current live site using a new output file. The third resolves links and reconciles the citation register.

~~~sh
python verify.py "$SITE"
python live.py "$SITE" /tmp/reader-live-new.csv
python ../../combined-regression-2026-12-29/site_audit.py "$SITE" ../../claim-support/register.csv
~~~
