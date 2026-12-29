# Book 1 integration and browser review · 23 December 2026

**Release remains on hold.** This review closes the three integration findings for the documented teaching inputs. The [initial release scope](../RELEASE-SCOPE.md) preserves external and platform deferrals. The reviewed [source revision](https://github.com/sssamant21/python-financial-mathematics/commit/178dc1c142d41bcecc2a3d7fe8e7bf643dc428ef) contains the unchanged manuscript from Phase 45. Only QA and the proof generator changed here.

## Integration evidence

The [replay](integration_replay.py) produced identical [output](integration_replay.log) twice. It verifies six section hashes and runs the printed functions. For 2.12 only the five input assignments are substituted. The historical input script writes a partial phase tracker, so the replay redirects its writes to a temporary copy. These checks overlap prior suites and do not increase the [regression](REGRESSION.md) totals.

| Finding | Evidence and decision |
|---|---|
| F32 · shared inputs | 46 scenario checks passed. The [adapter](input_boundary.py) requires explicit USD and annual fractions, bounded decimal text and an integer horizon of 1–100 years. A 1,000-scenario file ran through year 100. Invalid shared inputs produced no partial results. Restrictive caller precision, rounding and traps did not leak into the model. |
| F185 · signed losses | 44 [handoff checks](../f165-f185-model-boundaries-2026-12-21/check_handoff.py) passed, including a 128-path run from 18.11 through 18.12. An additional 95 model checks span 17.8 and 18.11–12. Ordinary terminal values reject negatives. Only an explicitly signed model allows losses greater than initial capital. Three legacy probes confirmed that subtracting rounded terminal wealth can erase small losses. Use the direct return-to-loss function on the original scenarios. |
| F209 · order and limits | 26 input checks and 37 [serialized fixture cases](../f209-ordered-handoff-2026-12-21/check_handoff.py) passed. The annual adapter requires consecutive periods starting at zero and a single currency. It caps input at 131,072 bytes and 1,000 payments including time zero. The pinned JSON example separately limits bytes to 4,096 and periods to 0–11, checks digest, dates, availability and units, and calls 20.8 and 21.6. The narrower 1,000-entry limit applies across both consumers even though 21.6 alone allows 1,001. |

**New joint test.** For each combination of four annual rates (−25%, 0%, 5%, 25%) and four horizons (1, 2, 5, 10 years), invest USD 100 and contribute USD 7 at each year-end. An exact geometric sum matched the 2.12 balance in all 16 cases. Liquidate after the last contribution, net USD 7 from the final receipt, and discount at the same rate. Both NPV implementations returned zero within an absolute USD 1e-10 tolerance for these examples. Two maximum-size examples passed. Four excess-size, excess-count and order probes were rejected.

These contracts cover trusted local files and synthetic scenarios. They cannot authenticate provider data, infer order after labels are lost, enforce a deadline on an arbitrary iterator, or establish that a signed market model fits a real portfolio. External inputs need separate provenance, resource and model review.

## F256 · HTML proof

The earlier browser startup gap is resolved. Chromium 143 and Playwright exercised actual local files. [Static evidence](interactive_proof.json) pins the archive hash. The builder used GitHub's verified tree and commit in place of its two local Git queries. All 358 document hashes and 330 tracked entries matched. The 2,223 offline link occurrences passed. External links were inventoried only.

- In the original proof, wide formulas caused page overflow and axe flagged unfocusable code regions. The [renderer](../publication-proof-2026-12-21/accessible_proof.py) now gives code, tables and formulas visible keyboard focus and local scrolling. A final 1-pixel footer overflow was corrected by wrapping the revision identifier.
- Inspection of 11.14 exposed currency interpreted as inline math. Across [33 hash-pinned sources](../publication-proof-2026-12-21/currency_prose.json) in Chapters 11–15, 88 false math spans were removed. The builder requires reclassification on edits. The proof retains 706 MathML expressions, both covariance matrices, 690 tables and all 1,936 code blocks. The code block text matched the prior archive.
- [Browser results](browser_review.log) cover all 359 pages at 320 CSS pixels with no document overflow. Tab, Shift+Tab and Enter traversed index, lesson and chapter. Arrow keys scrolled code, a formula and a table. Focus could leave and return. Chromium exposed landmarks, headings, links and MathML. Visual samples included the corrected dollar amounts in 11.14 and table headers in 7.13.
- axe-core 4.11 checked 12 representative pages at 320 and 1,280 pixels. Zero violations were reported across 24 scans. Eight scans returned incomplete contrast results. A [separate calculation](proof_palette.py) found minimum ratios of 7.536 to 1 for text and 3.485 to 1 for focus outlines against the solid CSS background palette. This calculation does not emulate assistive technology or every rendered state.

**Still open.** Actual screen-reader speech and math pronunciation, additional browsers and final-format acceptance require further review. No WCAG conformance claim is made. Preserve the platform and external review deferrals, reference and rights checks, release holds and explicit publication approval.

## Reproduction

Use Python 3.12, mpmath, Pandoc 3.1.11.1, lxml, Playwright, Chromium and axe-core. Run from the Book 1 directory of the QA checkpoint. Set REPO to a separate clean checkout of the reviewed revision, CHROMIUM to the browser executable and AXE to axe.min.js.

```sh
python qa/book1-audit/integration_replay.py
python qa/publication-proof-2026-12-21/build_html_proof.py "$REPO" 178dc1c142d41bcecc2a3d7fe8e7bf643dc428ef /tmp/book1-proof46
python qa/book1-audit/proof_checks.py /tmp/book1-proof46
python qa/book1-audit/browser_review.py /tmp/book1-proof46/html "$CHROMIUM" "$AXE" --reflow
python qa/book1-audit/proof_palette.py /tmp/book1-proof46/html/proof.css
```

The recorded reflow run split the sorted pages into four disjoint groups of 90, 90, 90 and 89. The command above checks the same pages sequentially.
