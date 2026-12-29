# Book 2 · Combined GitHub Pages review

[Published on 29 December 2026 and verified across both books](accessibility-release-2026-12-29/README.md). The staging record below describes the earlier review.

**Published on 28 December 2026** · [Read Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Release evidence](release.md). The earlier review and staging decisions below are historical.

28 December 2026 · Historical staging record before authorization

[Combined Pages candidate](https://github.com/sssamant21/python-financial-mathematics/commit/c2ac637f98325db9c1a3f4cd54fd7627b7ca0b4b) · [Book 1 baseline](https://github.com/sssamant21/python-financial-mathematics/commit/fb21fe28372158aee08045302285fca37a84a030) · [Route results](routes.csv) · [Integration checks](integration.json)

The branch `review/book2-pages-20261228` contains a fully assembled site. Its parent is the checked Book 1 Pages revision. Book 1 retains the project root. Book 2 occupies `book-2/` and has its own stylesheet and script. The preview ZIP opens at `index.html`. All internal reading links are relative, so the same files work under the GitHub project prefix or after extraction.

## Credits and use

The [Book 2 introduction](../../../README.md) carries Surendra Samant’s byline, biography, editorial acknowledgment, copyright notice, educational disclaimer and separate reporting links. It follows Book 1’s published name, credentials, 2026 notice and free educational distribution terms. The book credits OpenAI’s ChatGPT and Codex for assistance. The issue links open public drafts and do not submit them. Every Book 2 page provides author metadata, the copyright line, a return to Book 1 and four links to the reader notices.

The notices do not establish clearance of third-party rights. The owner’s distribution and release decision remains open. The HTML retains the draft labels and Book 2’s noindex directive. The live branch and Book 1 publication were left in place.

## Checks

- The live Book 1 homepage matched the baseline by SHA-256. Of the 362 existing files, 361 were byte-identical in staging. Removing the single added navigation link restored the homepage byte for byte. All existing paths and the root .nojekyll marker remain.
- All 14,086 local references resolved, including 5,026 fragments. Of 602 HTML pages, 599 were reachable by links from the root. Three pre-existing Book 1 support pages remain accessible by direct URL. They are listed in the integration results.
- Chromium loaded all 360 Book 1 and 242 Book 2 pages at the project prefix on a loopback server. Every route returned HTTP 200 at 320 CSS pixels with no page-wide overflow. The initial browser run stopped after a renderer crash. The successful run used fresh tabs in batches and repeated every route.
- At 320 and 1280 pixels, the test followed the new Book 1 link, opened the first Book 2 lesson, followed the disclaimer link, returned to Book 1 and opened its corrections page.
- The standalone Book 2 rebuild passed all 50 Python examples, 20 expected outputs and 202 shell syntax checks. Six staged Book 2 pages were rechecked at three widths. The 320-pixel axe scans reported no violations and flagged contrast for manual review on four pages. These spot checks supplement the [earlier full reader audit](../candidate/README.md). Physical devices, assistive technology, Windows and independent review remain outside this pass.

## Rebuild without deploying

Use the [candidate toolchain](../candidate/README.md) and a clean checkout of this source revision. The Pages baseline must exist in the local Git object database. Supply paths to the isolated Chromium executable and axe-core script. Run from the Book 2 directory.

```bash
set -eu
qa=validation/publication-review
work=$(mktemp -d)
site="$work/python-financial-mathematics"
git fetch origin gh-pages
git cat-file -e fb21fe28372158aee08045302285fca37a84a030^{commit}
python -B "$qa/candidate/build.py" "$work/reader"
python -B "$qa/candidate/verify.py" "$work/reader"
python -B "$qa/pages/stage.py" "$work/reader" "$site"
python -B "$qa/pages/smoke.py" "$site" "$CHROMIUM" > "$work/routes.jsonl"
python -B "$qa/candidate/browser.py" "$site/book-2" "$CHROMIUM" "$AXE_JS" "$work/browser.jsonl"
```

The candidate’s Git tree is `54c6e1beabac05d81fca13e7682a6ff0395e5495`. Before any authorized release, compare the current Pages head with the baseline. If it changed, preserve the intervening edits, rebuild and retest. No deployment is triggered by these scripts. A live post-deployment check is still required after approval.
