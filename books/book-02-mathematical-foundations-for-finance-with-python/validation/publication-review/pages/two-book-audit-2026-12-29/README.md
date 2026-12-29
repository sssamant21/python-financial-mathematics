# Two-book reader audit · 29 December 2026

[Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Source fix](https://github.com/sssamant21/python-financial-mathematics/commit/8e827539a67e9a57a0e7434d768074ab992e872e) · [Published revision](https://github.com/sssamant21/python-financial-mathematics/commit/02eaa64850b9edac0a950a161184a52beded3cbd) · [Deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/52607715297)

## Navigation

The [first traversal](original-nav.log) found three valid pages with no path from the homepages. The Chapter 1 index now links its companion solutions and historical recovery report. The Chapter 3 index now links its companion solutions. These two indexes were the only HTML files changed. No routes were added or removed.

- [Final traversal](final-nav.log) reached all 602 pages from each homepage and found a route back from every page. For 322 and 215 numbered lessons respectively, all 642 and 428 expected transitions between consecutive lessons led to the correct neighbor. [Navigation checks](extra.log) covered empty links, missing link names, empty navigation regions and self-referential previous or next controls.
- [Local target audit](links.log) resolved 14,995 internal references including 5,572 fragments. Page titles were unique. The 2,219 external citation occurrences matched the existing reference register.
- The reader text, titles, alternative text, tooltips and accessibility labels contained no references to retired series Books 3 through 8. The original Book 2 section 21.8 URL and heading identifiers retain the book-03 string for existing links and bookmarks. Ten href values use those identifiers. They lead to the retained lesson on uncertain cash flows. Archived Git revisions, historical review files and content on other websites are outside the reader text scan.

## Live evidence

[HTML and shared responses](live.csv) cover 360 Book 1 pages, 242 Book 2 pages, both directory homepages, two stylesheets, two scripts and one SVG. The initial deployment (48824e08b4ddda10095de4e33f72ae2afd01c64e) was checked before the fix. The 609 responses recorded here were fetched again after the fix. [Downloads](assets.csv) cover 656 Python and 216 JSON files. They were checked during the audit and their bytes are unchanged between the two revisions. All 1,481 target URLs returned HTTP 200 and matched the final tree by size and SHA-256.

[Chromium 158 results](layout.jsonl) cover the matching local HTML at 320 and 1,280 CSS pixels. Skip links, main focus, page overflow, keyboard scroll access, equation layout and table markup passed the automated checks. Both edited pages were retested. [Keyboard activation checks](click.log) also followed the three new links and switched between the books in both directions using Enter and browser history at both widths. Independent editing, manual assistive technology testing and a WCAG conformance determination remain open.

## External destinations

The [inventory](destinations.csv) accounts for 3,310 uses of 1,265 unique URLs including fragment variants. For 581 repository URLs the file existed in the Git archive of the exact linked commit, including nine verified anchors. The other 684 URLs included 681 HTTP 200 results, with four expected GitHub sign-in pages for issue creation. HTML fragments were matched to IDs or named anchors and PDF page numbers checked against page counts. Three HTTP 403 responses were checked separately on the intended publisher pages at [Johns Hopkins](https://engineering.jhu.edu/ams/research/financial-mathematics/), [Oracle](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) and [SIAM](https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/). Access can vary by client. This check covers navigation and availability.

## Verification

Use Python with lxml and a clean export of the published revision. From this directory run the following commands. The first two read the recorded evidence and site files. The third makes fresh network requests to the live site and requires an unused output filename.

~~~sh
python reconcile.py "$SITE"
python ../../combined-regression-2026-12-29/site_audit.py "$SITE" ../../claim-support/register.csv
python live.py "$SITE" /tmp/reader-check.csv
~~~
