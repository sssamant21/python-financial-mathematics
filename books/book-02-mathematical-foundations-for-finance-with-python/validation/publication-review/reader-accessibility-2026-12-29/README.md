# Reading both books with a keyboard · 29 December 2026

[Published on 29 December 2026 and verified across both books](../pages/accessibility-release-2026-12-29/README.md). The staging record below describes the earlier review.

[Review candidate](https://github.com/sssamant21/python-financial-mathematics/commit/60a426100cbf4163812ac16d946a22b7ff93ecbf) built from [published Pages snapshot](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e). This candidate is on review/books-accessibility-20261229. The live site was left unchanged.

## What changed

- All [922 tables](tables.csv) have unique visible captions grounded in their page titles and nearby headings. Column scope is explicit for 2,813 header cells. All 5,680 body rows match the header widths. The site retains 690 tables in Book 1 and 232 in Book 2.
- Skip links now reach the main text on all 602 pages. With scripts enabled, only horizontally overflowing tables, formulas and code blocks receive a scroll stop. The accessible group label explains the arrow keys. Focus indicators work in both books. The scroll state updates on resize, disclosure changes and font loading.
- The first browser pass flagged 38 layout or tab-state observations on 17 pages. Extra space around inline notation protects lower limits. Removing generated text from inline formulas prevents a scroll hint from changing their measured width. The final pass found no remaining flags.
- Book 1’s contents now has a single top-level heading. Chapter headings and the structural policy retain their original anchors. Book 2’s §1.15 solutions identify the exercise number. Earlier hold notices on Book 1 chapter pages and two Book 2 review notes now distinguish public availability from independent acceptance. The worked publication decision in §20.10 remains an exercise answer.
- All [18,516 MathML expressions, 8,031 code elements and 16,548 existing links](content.txt) matched the original HTML byte for byte within those elements. The [link check](links.txt) resolved 14,806 internal references, including 5,386 fragments. All 2,219 citation occurrences matched the existing register. External destinations were not fetched again.

## Reader checks

Chromium 158.0.8127.0 used a local static copy at CSS viewport widths of 320 and 1280 pixels. The [layout run](layout.jsonl) opened disclosures, followed the skip link from the keyboard and checked the rendered boxes, MathML annotations, focus eligibility and horizontal travel. At 320 pixels, 609 tables, 1,376 formulas and 1,671 code blocks needed horizontal travel. At 1280 pixels the respective counts were 3, 10 and 150. No page overflowed horizontally. The two title and heading edits were rechecked individually and supersede those pages’ initial records.

[Navigation tests](navigation.jsonl) followed a header link by keyboard and returned on all 42 chapter landing pages plus the Book 1 contents at each width. All 86 round trips passed. Book 2 outline controls also opened and closed with Space and Enter in 42 cases.

The [keyboard run](keyboard.jsonl) compared every table name in the Chromium accessibility tree with its caption on all 461 table pages. All 922 matched. At 320 pixels it sampled the first scrollable item of each kind with more than six pixels of horizontal travel per table page. Shift+Tab and Tab returned visible focus, ArrowRight moved the content and Tab left the item. All 859 samples passed, covering 379 tables, 150 formulas and 330 code blocks.

[Structural checks](editorial.csv) found no missing link labels under the text and attribute test, empty headings, heading jumps, missing table captions, replacement characters or searched draft markers. The [title and word scan](prose.py) checked 549 numbered pages including companions. All matched their section number and no searched adjacent duplicate function words remained in the sampled prose nodes.

## Scope

These results support the reviewed build. They do not establish how every expression sounds in a screen reader, the correctness of every derivation, independent copyediting, complete rights clearance or formal accessibility conformance. Visual inspection sampled mobile layouts in both books, including fractions, limits, matrix notation and table captions. Independent review and testing on other browsers and assistive technologies remain open.

## Reproduce

Use a clean export of the pinned Pages source, UTF-8, Python 3.12, lxml and Playwright with Chromium. Run from this directory. Choose a fresh destination outside the source and keep original evidence intact. The build is a final transformation of the combined export. Run it after generating future editions and reconcile deliberate inventory changes.

~~~sh
python build.py "$SOURCE" "$OUTPUT"
python compare.py "$SOURCE" "$OUTPUT" > /tmp/reader-tables.csv
python prose.py "$OUTPUT"
python ../python313-2026-12-29/editorial.py "$OUTPUT" > /tmp/reader-editorial.csv
python ../combined-regression-2026-12-29/site_audit.py "$OUTPUT" ../claim-support/register.csv
python layout.py "$OUTPUT" "$CHROMIUM" > /tmp/reader-layout.jsonl
python keyboard.py "$OUTPUT" "$CHROMIUM" > /tmp/reader-keyboard.jsonl
python navigation.py "$OUTPUT" "$CHROMIUM" > /tmp/reader-navigation.jsonl
python verify.py
~~~

The final command reconciles the saved files in this directory. The preceding commands write new results separately.
