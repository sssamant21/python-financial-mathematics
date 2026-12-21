# Chapter 6 selected NumPy contracts, numerical precision, answers and static rendering — 2026-12-21

**Status:** scoped assistant validation passed after corrections; baseline main `93576bd84f15963ac53fa35610efb209a63b7707`. [Baseline manifest](baseline-manifest.tsv) identifies 25 verified Git blobs: 19 chapter files, three linked out-of-chapter targets, release scope and two trackers. [Candidate manifest](candidate-manifest.tsv) records the 19 chapter files, three existing linked out-of-chapter targets and this review README. Exact Python-fence SHA-256 identifiers are in the native-run logs. Six of 33 fences changed (6.1, 6.9, 6.16 implementation and test listings); the companion listing is byte-identical. All inputs synthetic. Environment Linux x86_64, Python 3.12.16, NumPy 2.3.5, Pandoc 3.1.11.1 and lxml. Windows/macOS, notebook platform and external independent review remain deferred under RELEASE-SCOPE.

## Reproduction and evidence

From the Book 1 directory use the pinned NumPy version. Select a fresh output directory for extracted source. The runner compiles all Python fences; extracts implementation and native test listings verbatim; runs the suites with FutureWarning treated as error, standalone demos and directory compilation. Scalar Fraction calculations operate on exact represented binary floats where relevant, with relative tolerance 2e-15 and zero absolute tolerance for the selected nearby-price cases. The checker also uses explicit row/column arithmetic, Cramer's rule for two-by-two systems, integer timing, and exact rejection/state/shape checks. The random protocol tests compare observed replay within this environment and inspect state; they are not an independent statistical oracle.

```bash
python qa/ch06-claim-review-2026-12-21/run_native.py . /tmp/book1-ch06-replay-new
python qa/ch06-claim-review-2026-12-21/check_oracles.py /tmp/book1-ch06-replay-new
python qa/ch06-claim-review-2026-12-21/check_answers.py .
python qa/ch06-claim-review-2026-12-21/check_render.py . qa/ch06-claim-review-2026-12-21/candidate-manifest.tsv
```

| Check | Baseline | Corrected |
|---|---|---|
| [Native execution](native-before.log) / [final rerun](native-after.log) | 33 compiled Python fences, 17 suites/148 methods, 16 demos and 17 compile commands passed | Same counts; 50 commands passed; no skips, failures or errors |
| [Independent source comparisons](oracle-before.log) / [corrected rerun](oracle-after.log) | 116 pass, 31 fail | 147 pass, zero fail |
| [Supplemental answer-detail groups](answers-before.log) / [corrected rerun](answers-after.log) | Five groups missed selected explicit details | Five pass |
| [Pinned static baseline](baseline-render.log) / [final static render](final-render.log) | 19 files, zero defined findings | 19 files, 363 headings/IDs, 54 tables, 15 display math nodes, 85 nonmath fences, 99 links including 42 internal occurrences and 22 distinct targets; zero defined findings |

The exploratory [initial static scan](initial-render.log) lacked two linked target files in the scratch checkout; both exact linked blobs were retrieved and verified before the pinned baseline run (no repository broken link was established). The [first corrected native run](native-after-first.log) and [first corrected oracle run](oracle-after-first.log) passed before additional nearby-price native regression subcases were added; the final runs include those subcases. No new historical unique test methods, workflows or exercise records.

## Findings

- **F229 (6.1, 6.9 and 6.16):** computing a simple price return by dividing first and subtracting one can noticeably distort tiny returns even when both prices are representable and positive. Eight pairs of adjacent binary64 prices around 0.1, 3, 100 and 1e20, tested in each of three listings, failed the explicitly selected relative-precision comparisons (24 failures). For example, from 100 to the next representable larger price, the exact represented-price return is 2^-46/100 ≈ 1.4210854715202004e-16; the initial ratio-minus-one was approximately 2.220446049250313e-16. Calculate the relative price difference in 6.1 and 6.9; preserve the gross ratio and linked-growth calculation in 6.9. In 6.16 retain the existing gross division/range policy and use the price-difference formulation for gross factors near one. All 24 corrected cases pass, with original normal and range tests passing. This is a restricted numerical improvement, not a general error bound. Tiny positive terminal prices may still give a displayed -1 and aggregate P&L can lose precision by subtraction of rounded totals; the 6.16 extension identifies that separate question.
- **F230 (6.16):** four masked-array cases (quantity, opening price, closing matrix, nested closing row) were accepted using underlying finite payloads despite masked observations. Three mixed Python/NumPy Boolean cases were accepted after dtype inference erased their type. Original prose assigned mixed Boolean avoidance to the caller; strengthen the local input boundary to check exact plain ndarray or bounded built-in list/tuple representations before conversion. Masked arrays and mixed Booleans now fail; ordinary arrays, numeric sequence scalars and exact ndarray rows still pass. Exact shape, finite checks and output ownership remain. The traversal rejects out-of-contract representations and counts cells before inference; it is not assurance of external provenance, exact conversion or arbitrary resource safety. Already erased masks/types cannot be recovered. Broader F32 integration remains OPEN.
- **F231 (6.17):** answers 3, 5, 7, 11 and 19 now explicitly show the source after mutation, output shape, vector versus scalar discount calculation, both residual rows, and opening-weight reconciliation. Original fixture results were correct; supplemental display detail was incomplete. Five selected groups passed after wording improvements. The 20-method companion code remains unchanged. This is not independent grading of all twenty answers.

## Selected claim/reference crosswalk

The following includes selected versioned primary references already present or added to the manuscript, with local fixture checks. Selected official pages were opened for NumPy conversion, masks, broadcasting, storage, standard deviation, solve, reproducibility and precision; the remaining URLs were structurally checked, not all independently accessed. All financial results are derived from the supplied synthetic inputs.

| Section | Selected claim / independent check | Primary reference |
|---|---|---|
| 6.1 | Aligned known returns, zero end and small difference | [Broadcasting](https://numpy.org/doc/2.3/user/basics.broadcasting.html), independent Fraction ratio |
| 6.2 | Axis lengths/identity and copied numeric storage | [Copies and views](https://numpy.org/doc/2.3/user/basics.copies.html) |
| 6.3 | Decimal text bounds, explicit grids and incomplete results | NumPy arange/linspace and array creation references; scalar rational grid |
| 6.4 | Ordered selection, empty columns, reject unknown ID | [Indexing](https://numpy.org/doc/2.3/user/basics.indexing.html), ordinary Python label mapping |
| 6.5 | Signed fixed quantity marks and P&L | [Ufuncs](https://numpy.org/doc/2.3/reference/ufuncs.html), scalar products |
| 6.6 | Non-square scenario/position result and cell budget | [Broadcasting](https://numpy.org/doc/2.3/user/basics.broadcasting.html), nested scalar loops |
| 6.7 | Scenario totals, means, ddof 0 and 1 | [std](https://numpy.org/doc/2.3/reference/generated/numpy.std.html), explicit squared-deviation sum |
| 6.8 | Cumulative nominal movement, strict event ordering | [cumsum](https://numpy.org/doc/2.3/reference/generated/numpy.cumsum.html), scalar prefix sums |
| 6.9 | Endpoint ratio and separately retained gross factors, near-balance precision | [cumprod](https://numpy.org/doc/2.3/reference/generated/numpy.cumprod.html), scalar adjacent and endpoint fractions |
| 6.10 | Opening-value weights and contributions, identity guard | [isclose](https://numpy.org/doc/2.3/reference/generated/numpy.isclose.html), Fraction sums |
| 6.11 | Non-square alternative-scenario/portfolio matrix and input/output budgets | [matmul](https://numpy.org/doc/2.3/reference/generated/numpy.matmul.html), nested dot products |
| 6.12 | Two-by-two solutions, residual and diagonal condition cases | [solve](https://numpy.org/doc/2.3/reference/generated/numpy.linalg.solve.html), exact determinant arithmetic; singular and condition policy |
| 6.13 | Fresh explicit stream replay, state advances and rejection preserves state | [Compatibility policy](https://numpy.org/doc/2.3/reference/random/compatibility.html); no distribution acceptance claim |
| 6.14 | Small linked changes and reference-oriented tolerance | [log1p](https://numpy.org/doc/2.3/reference/generated/numpy.log1p.html), [expm1](https://numpy.org/doc/2.3/reference/generated/numpy.expm1.html), [isclose](https://numpy.org/doc/2.3/reference/generated/numpy.isclose.html), exact Fraction product |
| 6.15 | Three calculation boundaries, scalar equality and payload size | Existing Python timeit and NumPy ufunc references; no speed or peak-memory threshold |
| 6.16 | Direct holding valuation, contributions, near-balance return, reject erased representations | [asarray](https://numpy.org/doc/2.3/reference/generated/numpy.asarray.html), [masked arrays](https://numpy.org/doc/2.3/reference/maskedarray.html), scalar Fraction holdings ledger |
| 6.17 | Twenty prompt/answer pairs inspected; twenty native methods, five additional display-detail groups | Companion's source references and scalar arithmetic; supplemental checks separate |

## Limits and continuation

Static GFM inspection covers heading hierarchy/IDs, table structure, code fence text, math AST, link structure and pinned local targets. It is not browser/print/assistive-technology validation or copyright clearance. No live market feeds, production operations, independent acceptance, platform claims or external reviewer sign-off. F28 notebook/platform and external review deferred per RELEASE-SCOPE, broader F32 remains open. V14 in progress: next Chapter 5 selected source/claims and remaining chapters, editorial/render/attribution, resolved dependency and final pinned regression/release reconciliation.
