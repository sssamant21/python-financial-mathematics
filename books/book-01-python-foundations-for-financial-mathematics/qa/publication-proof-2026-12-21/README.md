# Book 1 — initial release assessment and HTML publication proof

Date: 2026-12-21. Pinned source: `2be8468e572801db2ea9bf166ffc7b8322a94531` (the current main revision before the evidence-only update). Scope: [initial release validation decision](../RELEASE-SCOPE.md). Reviewer: assistant scoped QA. **The educational HTML review proof passed its automated artifact and source checks. Final public release/canonical approval is still open under the agreed scope.** No public release, production operation, external provider call, or independent reviewer acceptance occurred.

## Actual publication artifact

A deterministic, self-contained, multipage HTML review bundle was assembled from every non-QA manuscript/index/companion Markdown blob, with a generated book contents page grouped and ordered against the immutable Master TOC. Each source SHA was checked against the exact Git tree before rendering. Pandoc 3.1.11.1 produced HTML5 and native MathML; external links are preserved, and otherwise excluded repository QA and cross-book links point to the exact pinned GitHub revision. No remote scripts, fonts, images, or math service are loaded by the included HTML. The review banner clearly identifies the source and approval status. This is an offline reading proof, not a verified print PDF or EPUB.

| Actual artifact check | Result |
|---|---:|
| Numbered sections / chapters | 322 / 21 |
| Solution companion documents | 8 |
| Markdown documents rendered / HTML pages, including generated contents | 358 / 359 |
| Preserved code blocks (all languages; compared to MathJax-mode reference render) | 1,905 |
| Native MathML expressions (matched prior math-node count) | 808 |
| Tables | 688 |
| Offline navigation, anchors, and stylesheet links checked after writing pages | 2,194 |
| Pinned GitHub repository evidence/cross-book links | 402 |
| Source external hyperlink occurrences | 1,383 |
| Renderer, markup integrity and offline link findings | 0 |
| ZIP entries (359 pages + stylesheet), all re-read and matched to member SHA-256 | 360 |

The actual ZIP is `book1-html-review-proof.zip`, 2,749,574 bytes, SHA-256 `131ca1959ee76b3218001d049fab9e372bfd22951399ef08b6308d48af55941d`. The generated copy was saved privately for author review. The archive itself is not added to main; the reproducible builder, checksum and every member's digest are retained here. Unzip it and open `index.html` in a MathML-capable browser. External references and QA evidence require a connection. Do not mistake historical manuscript/index labels for release acceptance.

**Visual inspection gap (F256):** [browser environment evidence](browser-environment.txt) records both the Playwright default and system Chromium launcher attempts failing before page load because the browser executables are absent. Browser visual equation/layout/keyboard/screen-reader checks were therefore not executed; automated document validation is not visual or accessibility sign-off. A print/ebook proof is not asserted and would need a separate format-specific render if those formats are chosen.

## Current pinned execution and editorial regression

[Summary](summary.json) and [complete retained result archive](evidence.tar.gz) contain separate exact-source test outputs, scope and pin for the native run, early-chapter harnesses, static audit, supplemental checks, 5 chart images, HTML manifest and archive hashes. None increases historical unique methods, exercises or workflows.

| Verification | Actual result |
|---|---|
| Exact-source whole-book native suites (Ch 3, 4, 6–21; 288 pinned manuscript blobs) | 268/268 suites, 2,929/2,929 existing methods, no skips |
| Ch 1 known-answer console/execution harness | 11 selected groups and 55 interactive cases passed |
| Ch 2 selected execution and independent Decimal scenario oracle | 12 groups and 12 project cases passed |
| Ch 3 separate standalone/doctest/native harness | 15 groups, 31 existing methods and 21 doctest examples passed; 31 overlap the native run |
| Ch 5 test/demo/offline workflow and regular installed packages | 88 existing method invocations (80 distinct, per prior mapping); both exact clean-installed verifiers 8/8 and 12/12 passed; exact installed build backend 84.2.1 |
| F251 invalid-rate preflight | 10/10 source predicates |
| F32/F209 bounded serialized local cash-flow handoff | 37/37 supplemental predicates and 26 actual consumer calls |
| F165/F185/F254 normal-tail/direct modeled-loss source interfaces | 95/95 predicates; three unsuitable prior terminal-composition cases retained as limitations |
| F185/F254 bounded synthetic metadata handoff | 44/44 supplemental predicates |
| F253 chart labels and resolution | 5 actual Agg chart outputs and 2 rejection controls passed |
| Whole-book static audit | 358 documents, 7,968 headings/IDs, 688 tables, 1,198 local links to 519 verified file targets, 1,383 external occurrences / 401 distinct URLs, 1,161 Python fences (1,159 standalone, two historical loop-body fragments in context); zero defined findings |

These are scoped reruns of established checkers, not a new comprehensive lab exercise, method-count increment, arbitrary-input coverage, or independent financial-model approval. All executable listings remained unchanged from the preceding attribution review. The previous Chapter 5 dependency and 18-version advisory evidence remains scoped to its earlier same-day run; no new advisory database claim is made.

## Citation and rights screening

The [reference and rights screen](rights-reference-screen.json) derives the current reference set from the exact-tree static results: previous 377 distinct URLs, 24 added, zero removed. Every added URL appears in the [Chapter 14–21 selected claim crosswalk](../ch14-ch21-attribution-2026-12-21/README.md); that review recorded the inspected source passages. Earlier reference availability evidence remains scoped to its recorded requests and alternate reader. All 322 sections have references or a reference-bearing companion, not proof that every claim is supported.

The written artifact contains zero embedded image/SVG/figure elements. All 59 rendered blockquote candidates were inspected: they are manuscript recovery notes, brief local model definitions or educational guidance (largest 33 words), not attributed third-party quotations. Three explicit reuse-wording markers are non-external: Ch 4 companion instructs learners to copy this book's Section 4.13 project internally; Ch 7 warns against using rounded report values; Ch 17 warns against transferring unscaled tolerances. The screen cannot detect unattributed or closely paraphrased source material and is not a license or rights clearance. No standalone LICENSE/COPYING/NOTICE file was identified in the pinned Git tree. Apply the [repository source and copyright policy](../../../../references/SOURCE-AND-COPYRIGHT-POLICY.md); the author/publisher must confirm original expression, any third-party permissions, and chosen distribution terms before public release.

## Reconciled release gates

The earlier per-chapter evidence and all findings remain intact. “Scoped pass” is applied only to actual checks in the specified environment; no coverage percentage or canonical certification is inferred.

| Gate | Disposition for this initial educational release assessment |
|---|---|
| V01 structure | Scoped pass: locked TOC, all 21 chapters/322 sections and 8 solution companions in proof. |
| V02 navigation/markup | Scoped pass on pinned source and generated artifact. |
| V03 references | Scoped availability and selected attribution evidence reconciled: 401 distinct current URLs, 24 new sources crosswalked, previous availability results remain dated; general claim/rights review not closed. |
| V04 syntax/dependencies | Scoped pass: 1,161 fences with documented contextual exceptions, current native regression, prior active dependency graph. |
| V05 reference runtime | Scoped pass for current native and early-chapter harnesses; arbitrary branches, user environments and independent acceptance not inferred. |
| V06 labs/answers | Chapter-level scope documented in [independent lab/answer tracker](../LAB-ANSWER-TRACKER.md); current reruns are supporting evidence, not new reviewed exercise counts; platform-specific execution deferred. |
| V07/V08 mathematics/numerics | Selected independent derivations, boundary fixes and source regression retained; no mathematical proof for every input, model or numerical range. |
| V09 integration/data contracts | **Open F32/F209:** bounded local source identity/format, chronology, units, rate and metadata consumer checks passed again. Actual external source/provider contract, authentication, unrestricted memory/deadline, and broader shared integration are not established. See [handoff evidence](../f209-ordered-handoff-2026-12-21/README.md) and [F32 review](../shared-input-f32-review/README.md). No named authorized provider/feed, manifest/trust policy or service-level resource requirement is supplied; further synthetic cases cannot certify an unspecified upstream. Required scope is not silently narrowed. |
| V10 statistical/simulation | Selected direct tail/loss and metadata checks passed; F165 uniform-tail/general quadrature and F185/F254 actual economic model/provenance limitations remain, including signed-model opt-in. See [model evidence](../f165-f185-model-boundaries-2026-12-21/README.md). |
| V11 visualization/accessibility | Scoped chart output pass; publication HTML structural links/math/tables checked; F256 browser visual proof and general screen-reader/accessibility acceptance remain open. |
| V12 packaging/platform | Scoped clean Linux-installed package verifiers and HTML archive passed; F28 notebook kernel/browser UI and Windows/macOS remain explicitly deferred. |
| V13 security/privacy | Prior bounded source/safety and advisory screen and current offline build; no general security, privacy or supply-chain certification. |
| V14 editorial/copyright | Chapter 1–21 selected claim review, current proof and rights screen recorded. Author confirmation of ownership/rights and distribution terms remains open. |
| V15 findings | Retained source corrections, initial failures and reruns; F28, F32, F209 and F256 remain open; F165/F185/F254 are scoped with explicit residual limits. |
| V16 final acceptance | **Open — review proof ready; public release decision pending.** Independent mathematical/editorial acceptance explicitly deferred at user's instruction, not waived or passed. F32/F209, F256 and author rights/release decisions remain distinct. |

### Concrete remaining actions

1. Open the completed HTML proof in the intended browser and inspect sections with equations, long code, tables, and chapter navigation at narrow and wide viewport sizes; record visual and keyboard checks. If publishing PDF/EPUB, select the format and perform that artifact's proof separately.
2. Reconcile the still-required F32/F209 external-data obligations: either provide an authorized non-production sample/feed and its approved provenance/resource contract for further testing, or expressly scope initial release to bounded educational/local inputs (without external/provider or production certification). The existing release scope retains these as required; the assistant has not made that decision.
3. Author/publisher confirms rights and distribution terms and makes the initial public-release decision. F28 platform-specific labs and external independent review stay deferred/open according to the user decision.

No further feasible source defect was identified in this batch. No public deployment is implied; this evidence is an initial-release candidate assessment, not a certificate.

## Reproduce

From the repository root at the pinned source revision with Python 3.12, lxml, Pandoc 3.1.11.1 and the existing validated Linux dependencies, make the two new scratch outputs (the evidence-only commit may be used to obtain the new QA scripts but the proof must read the recorded source pin in a separate worktree):

```sh
python PATH_TO_THIS_QA/build_html_proof.py /path/to/pinned/repo 2be8468e572801db2ea9bf166ffc7b8322a94531 /tmp/book1-proof-new
python PATH_TO_FINAL_READINESS/audit.py /path/to/pinned/repo 2be8468e572801db2ea9bf166ffc7b8322a94531 /tmp/book1-static-new.json
python PATH_TO_THIS_QA/reconcile_proof.py /path/to/pinned/repo/books/book-01-python-foundations-for-financial-mathematics /tmp/book1-proof-new /tmp/book1-static-new.json /tmp/book1-rights-new.json
python PATH_TO_FINAL_REFERENCE_REGRESSION/run_reference_regression.py /path/to/pinned/repo 2be8468e572801db2ea9bf166ffc7b8322a94531 /tmp/book1-native-new
```

For Ch 01, 02, 03 and 05 use each existing `qa/chNN-claim-review-2026-12-21/run_native.py chapter-NN NEW_OUTPUT_DIR` from book root. Re-run `qa/f209-ordered-handoff-2026-12-21/check_rate_first.py`, `check_handoff.py` within that directory, `qa/f165-f185-model-boundaries-2026-12-21/check_source.py` and its `check_handoff.py`, and `qa/v10-v11-final-review-2026-12-21/check_chart.py NEW_OUTPUT_DIR` using normal Python (not optimized). These checkers implement the actual bounded/rational oracles; full logs are retained rather than replacing past evidence.
