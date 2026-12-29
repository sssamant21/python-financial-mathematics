# External reference audit for Books 1 and 2

28 December 2026 · [Published revision](https://github.com/sssamant21/python-financial-mathematics/commit/6c6b9797da171559aa0d9f73a04d621e7a6aa7cf) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/4f95a068bd59149e0980a496c458c4716d42391e)

| Scope | HTML pages | External link uses | Distinct URLs | Pages edited |
| --- | ---: | ---: | ---: | ---: |
| Book 1 | 360 | 2,118 | 669 | 37 |
| Book 2 | 242 | 1,188 | 642 | 18 |
| Combined | 602 | 3,306 | 1,255 | 55 |

Both books use 56 of the same URLs. Counts include external href and src attributes, with fragment variants counted separately.

## Corrections

The [change log](changes.csv) lists 60 destination updates and nine additional title-only corrections. Identical old and new URLs indicate title edits. The edits include direct Python documentation and CFA Institute destinations, topic-specific OpenStax sections, Stanford and MIT optimization lectures, and the LibreTexts HTML section in place of its rate-limited PDF. An automated refusal alone does not establish that a resource has disappeared.

## Checks

The [destination inventory](destinations.csv) records the method or HTTP status for each URL and its occurrence count in each book.

- For 580 GitHub file links, the path existed in the Git tree at the exact linked commit. Nine anchors matched Markdown heading IDs generated with Pandoc GFM or explicit IDs. These were repository checks, without requesting the GitHub viewer for each file.
- For 675 other URLs, the checker fetched each base URL with redirects enabled and tested HTML IDs, named anchors and PDF page ranges where specified. All 136 fragments passed. Of 672 HTTP 200 results, four GitHub issue links reached the expected sign-in screen. No issues were submitted.
- Johns Hopkins, Oracle and SIAM returned HTTP 403 to the batch client. Separate web checks opened the intended publisher content. Automated access may still be restricted.
- After publication, all 38 distinct targets associated with edits returned HTTP 200, including 17 successful fragment checks. The [live response log](live-pages.csv) compares SHA-256 hashes of all 602 HTML pages, two directory URLs and four shared assets against the published tree. All 608 matched.

This audit checks link availability and destination identity. It does not establish that every cited claim is supported or that every external site works in all browsers or regions.
