# Book 2 · Educational edition published on 28 December 2026

[Read Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Read Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Published commit](https://github.com/sssamant21/python-financial-mathematics/commit/ce9ff28d4b982a393d4f38d4ddbdcba41ecbae67) · [Live response checks](live.csv)

The owner authorized publication of the educational edition with the documented limitations. This supersedes the earlier publication hold. The decision covers 21 chapters and 215 numbered sections. It does not certify the work as independently reviewed, establish third-party rights clearance or convert the chapters to a canonical edition.

## Deployment and preservation

The existing Pages branch at [fb21fe2](https://github.com/sssamant21/python-financial-mathematics/commit/fb21fe28372158aee08045302285fca37a84a030) was fast-forwarded through the [staged site](https://github.com/sssamant21/python-financial-mathematics/commit/c2ac637f98325db9c1a3f4cd54fd7627b7ca0b4b) to the published commit. The release tree is `5ddca8ba40fa8baf562cf1a6b44cd7f3b909a44a`. Book 1 remains at the project root. Its only change was an added Book 2 link on the homepage. All 361 other files were retained byte for byte, including styles and the Pages configuration marker. Book 2 has its own directory, stylesheet and script.

The [edition preparation script](edition.py) removed the preview robots directive, updated Book 2’s edition banner and publication notice and explained historical draft labels. Mathematical content, exercises and Python files were unchanged. The final local Chromium pass checked all 602 routes at 320 pixels and navigated between books at 320 and 1280 pixels. Two earlier runs stopped on browser failures. The successful pass used [fresh tabs](smoke.py) and completed without a retry.

## Live verification

The first Book 2 probe returned 404 while Pages was building. Once the published homepage matched, the [live verifier](live.py) retrieved each HTML path and compared its entire response body with the corresponding file in the release. The results below cover the completed deployment.

| Scope | HTML files | HTTP 200 and matching SHA-256 |
|---|---:|---:|
| Book 1, including support pages | 360 | 360 |
| Book 2, including contents and solutions | 242 | 242 |
| Combined | 602 | 602 |

The CSV also covers the two directory URLs, both stylesheets, Book 2’s reader script and the break-even graphic. They are excluded from the HTML totals. Four additional spot checks matched the first teaching script, the Chapter 1 JSON fixture, the Section 21.10 checker and its validation record.

Chromium followed the live homepage link into Book 2 at 390 and 1280 pixels, checked the 71 formulas in Section 1.1 for presence and a displayed formula for size, followed Next to Section 1.2, opened the disclaimer, returned to Book 1 and opened its corrections page. These interactions sampled the live site. The all-page comparison used HTTPS retrieval. Three pre-existing Book 1 support pages without incoming links were verified directly.

## Recheck

Run the command below with an exported copy of the published commit in a new directory. The script records UTC times, HTTP status, byte counts and both hashes. It fails on remaining mismatches. Compare against the matching revision when testing a later deployment.

```bash
python -B validation/publication-review/pages/live.py "$PUBLISHED_SITE" "$NEW_CSV"
```

The [earlier release scope](../../RELEASE-SCOPE.md) still applies. Windows execution and independent review remain deferred. Physical-device, cross-browser and screen-reader testing remain incomplete. External reference availability and third-party licensing were outside this deployment check.
