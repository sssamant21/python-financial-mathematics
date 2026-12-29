# Accessibility evaluation of the combined financial mathematics reader

29 December 2026 · [Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Audited revision](https://github.com/sssamant21/python-financial-mathematics/commit/60a426100cbf4163812ac16d946a22b7ff93ecbf)

**Decision — conformance undetermined.** The target for this assessment is [WCAG 2.2 at Level AA](https://www.w3.org/TR/WCAG22/). The [criterion register](wcag22.csv) maps all 55 Level A and AA criteria to the evidence and outstanding checks. Nine have supporting evidence within the reviewed scope, 20 concern features absent from this reader, 25 require further judgment, and one has a title-quality finding. The categories are not a compliance percentage. There is no certification, independent accessibility sign-off or representation that every success criterion is satisfied.

## Scope and method

The scope is the 602 published HTML documents and their shared rendering assets. A clean static copy of the [verified deployment](../pages/accessibility-release-2026-12-29/README.md) was examined using Playwright with Chromium 158.0.8127.0 on Linux. This assessment includes keyboard reading, switching books, browsing chapters, following links, opening the outline, scrolling mathematics, tables and code, and toggling checklists. It excludes external publisher pages, the GitHub interface, third-party software and running downloaded code. The pages have no account or purchase flow.

- [Feature inventory](features.json) covers all 602 documents. There are 574 disclosures and 73 checklist inputs. The one SVG graph has a descriptive alternative, distinct marker shapes, and a numeric table. All documents declare English. Title presence alone did not uncover the duplicate described below.
- [axe-core 4.14.1](axe.jsonl) ran on every page at 1280 × 900 using WCAG A and AA tags through 2.2. No automated violations were reported. The color-contrast rule was incomplete on 284 pages. Each incomplete record includes its node count and first example. The default scan excludes collapsed content.
- [Separate contrast check](contrast.jsonl) opened disclosures and measured computed foreground and solid ancestor background colors for 263,869 text-bearing elements with layout boxes. The lowest ratio was 6.78 to 1. The §5.12 code block flagged for potential overlap had a dark text color on a light background and a horizontal scroll region. A visual spot check showed readable text at the start. This calculation does not test every glyph, graphic, background overlap, hover or focus state.
- [Keyboard and spacing checks](controls.jsonl) operated all 73 checkboxes with Space, checked visible focus and nonempty associated label text and restored their original state. At 320 CSS pixels, 50 pages received spacing overrides for line height, paragraph spacing, words and letters. The sample included both homepages, the largest HTML document by size in each chapter and all pages containing checklist inputs. The spacing override excluded MathML. No document overflow or hidden clipping was detected by the probe.
- [Resize sample](resize.jsonl) doubled computed font sizes in 44 documents drawn from the same homepages and chapters at 1280 pixels. No page overflow or hidden clipping was detected. This does not substitute for human reading and interaction with browser zoom.
- [Prior keyboard and layout evidence](../reader-accessibility-2026-12-29/README.md) for this revision covers 922 accessible table names, 18,516 formula boxes, 86 navigation round trips and 859 scrolling samples. These checks do not establish how a screen reader announces an equation.

## Finding and remediation

Book 1 uses the same title and primary heading for README.html and MASTER-TOC.html. A reader switching tabs cannot distinguish their purposes from their titles. Duplicated wording warrants remediation under the review of 2.4.2 and 2.4.6. It does not by itself establish a normative failure.

The [title change](titles.py) assigns separate overview and contents titles in a new output directory while preserving anchor IDs. That copy has 602 distinct titles. Both corrected pages passed [mobile and desktop layout checks](title-checks.jsonl). The existing reference and content checks passed, retaining 14,806 internal references and 2,219 citation occurrences. No live files were changed by this assessment.

## Remaining acceptance work

Follow the [W3C evaluation guidance](https://www.w3.org/WAI/test-evaluate/). On Windows 11 with an actual screen reader, navigate the chapter contents, disclosures, table captions and header associations. Read the §7.1 limit and §14.5 matrix in Book 2, compare speech against notation and verify keyboard access to both ends of wide expressions. Check the graph in §3.2 against its numeric table. Use an additional browser and assistive technology pairing. Inspect high zoom, forced colors, target size and spacing, obscured focus and interaction states. Record exact versions, page, task, expected result, observation, criterion, severity, fix and retest. Reassess all open criteria before any claim of conformance.

Independent editorial acceptance is separately tracked in the [editorial review record](editorial.md).

## Reproduction

Use Python 3.12, lxml, Playwright, a Chromium binary and the axe-core 4.14.1 JavaScript distribution. The following commands run from this directory. Reconcile the recorded files first. Write fresh evidence to a separate location.

~~~sh
python reconcile.py "$SITE"
python inventory.py "$SITE" > /tmp/features.json
python scan.py "$SITE" "$CHROMIUM" "$AXE" > /tmp/axe.jsonl
python contrast.py "$SITE" "$CHROMIUM" > /tmp/contrast.jsonl
python controls.py "$SITE" "$CHROMIUM" > /tmp/controls.jsonl
python resize.py "$SITE" "$CHROMIUM" > /tmp/resize.jsonl
python titles.py "$SITE" "$NEW_DIRECTORY"
~~~
