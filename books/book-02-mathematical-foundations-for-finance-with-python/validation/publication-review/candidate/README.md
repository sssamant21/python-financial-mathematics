# Book 2 · Review candidate 01

28 December 2026 · Private HTML build · Publication on hold

The reader covers all 21 chapters and 215 numbered lessons. Extract the ZIP and open `index.html`. The book, MathML, diagram, graph and code use local files. External references and additional repository records require connectivity. The build pins linked repository evidence to [67dbb76](https://github.com/sssamant21/python-financial-mathematics/commit/67dbb76f749f0dae4207effa014b264babad9892), the review baseline. Use the files in this candidate revision to rebuild the corrected pages.

**ZIP SHA-256** `7ff6cc119f516991d87d79e844b710aac34bd98a3fce093290dc8a9e2f5b2235`

[Page hashes and browser results](rendered.csv) · [Code, interaction and contrast results](checks.json) · [Previous Linux regression](../final/README.md)

## What passed

| Check | Result |
|---|---|
| Reader structure | All 242 HTML pages reachable from the index, including the book index, TOC, 21 chapter indexes, 215 lessons and four companion pages. |
| Links | 9,278 local link and resource occurrences resolved, including 3,690 fragment links. Verified 860 top and bottom previous/next controls against the ordered inventory. External availability belongs to the earlier reference audit. |
| Equations | 17,810 native MathML expressions with TeX annotations. All had nonzero rendered dimensions at three widths and none produced an merror element. |
| Tables and code | 232 tables matched the source count. Rows had consistent column counts and scoped headers. Checked 286 code, output and diagram blocks. |
| Execution | All 50 rendered Python examples ran in a temporary copy. All 20 displayed expected outputs matched after trimming outer whitespace. Compiled 656 packaged Python files and checked byte identity. Shell syntax passed on 202 command blocks. This did not execute every shell command or rerun the earlier 658-command suite. |
| Reflow | Headless Chromium at 1280, 390 and 320 CSS pixels produced 726 page views with no whole-page horizontal overflow, missing images or detected container clipping. Local scrolling remained necessary in 34, 874 and 1,605 regions respectively. |
| Interaction | At both 320 and 1280 pixels, the first lesson in each chapter passed skip-link, outline, next and previous keyboard tests. Arrow scrolling and Tab exit worked on sampled code, math and table regions. Seven pages passed a double root-font reflow check. Touch emulation at 390 pixels and 2× pixel density exercised the outline and next link in all 21 chapters. |
| Accessibility | axe-core 4.10.3 at 320 pixels reported zero violations across 242 pages with the selected A, AA and best-practice tags. Contrast required follow-up on 229 pages. A separate computed-style check over all pages found 14 visible text and solid background pairs with a minimum ratio of 6.78 to 1. |

## Findings and retests

- Fixed the opening delimiter in Section 4.3. The previously literal cumulative return now renders as math, increasing the count by one.
- Added descriptive words to six mathematical column headers in Sections 2.6, 7.1, 7.7 and 7.8. Accessible names alone did not clear the initial table warnings.
- Replaced 1,551 editable checklist controls with static status labels. Added focus and scroll hints for wide content, corrected one-pixel width cases and allowed more vertical room for arrows. The preliminary local-file axe run could not refetch the stylesheet. The complete scan used a loopback server, and offline navigation was checked separately.
- Inspected desktop and narrow screenshots, including the code in 1.1, sign analysis in 2.6, graph in 3.2, logarithms in 4.3, Cholesky factorization in 14.5, dependencies in 21.2 and the TOC. The last rebuild added a full-size graph link and visible import arrows. Only those two pages differed. Both were rescanned and their final results replace the initial records.
- The first keyboard harness attempted to reuse a closed tab after the two navigation passes. The corrected harness opens a fresh page for scroll and enlarged-text checks. Those checks passed on rerun.

## Reproduction

Use a clean checkout on Linux with Python 3.12.16, NumPy 2.3.5, lxml 6.1.1, Pandoc 3.1.11.1, Playwright 1.62.0 and Chromium 158.0.8127.0. Supply an isolated Chromium executable and a local copy of axe-core 4.10.3 in the two environment variables below. The axe file used here had SHA-256 `880970c081707360e64f34cea25ff91892f5bc95675b0776925b9709dd8a68bb`. Run from the book root. The verifier executes reviewed Python examples, so use a disposable environment.

```bash
set -eu
qa=validation/publication-review/candidate
work=$(mktemp -d)
python -B "$qa/build.py" "$work/site"
python -B "$qa/verify.py" "$work/site"
python -B "$qa/browser.py" "$work/site" "$CHROMIUM" "$AXE_JS" "$work/pages.jsonl"
python -B "$qa/interaction.py" "$work/site" "$CHROMIUM"
python -B "$qa/touch.py" "$work/site" "$CHROMIUM"
python -B "$qa/package_reader.py" "$work/site" "$work/Book-2-Review-Candidate-01.zip"
```

Inspect the JSONL findings before accepting a rebuild. A completed browser process alone does not establish a pass. Compare the generated page hashes with the manifest and investigate differences. Packaging checks ZIP integrity and all archived bytes.

## Remaining limits

The automated checks and selected visual inspections do not certify every glyph, screen-reader pronunciation, focus state, physical phone, browser or WCAG requirement. Print layout and a deployed website were outside this HTML review. The owner still needs to confirm the Book 2 byline, copyright holder, distribution terms and release decision. Windows execution and independent external review remain deferred under the [release scope](../../RELEASE-SCOPE.md). No deployment or canonical approval took place.
