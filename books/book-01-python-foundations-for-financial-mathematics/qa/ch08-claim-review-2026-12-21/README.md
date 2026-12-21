# Chapter 8 selected visualization claim, numerical contract and static render review — 2026-12-21

**Status:** scoped assistant validation passed after corrections; not release acceptance. Baseline main `b03e1cb9decb20c95f7688aa553ec29d3b47c772`. [Baseline manifest](baseline-manifest.tsv) identifies 21 Git blobs (16 chapter/index files, two trackers, the prior renderer, release scope and linked runtime evidence). Re-fetched baseline content was verified by Git blob hash. [Candidate manifest](candidate-manifest.tsv) identifies all 16 reviewed chapter/index files and the linked runtime README after corrections. The per-fence SHA-256 values in the native logs distinguish the eight modified source/test fences (8.1, 8.2, 8.8, 8.11) from the 40 unchanged Python fences, including the companion listing. The only other manuscript edits are 8.10 reference attribution and 8.14 worked answer detail.

Runtime: Linux x86_64, Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8 with Agg, Pandoc 3.1.11.1 and lxml. Synthetic fixtures only; no production data, network from labs, supported-platform or notebook acceptance.

## Reproducible evidence

From the Book 1 directory, with the pinned version dependencies installed, choose new local output directories. The native runner extracts the full implementation and test fences per section, compiles all Python fences (including context-dependent fragments, not asserted independently runnable), executes each exact test listing in its own directory, executes all 13 saved demonstration scripts, and runs the exact 8.13 digest-verification helper. It emits commands, status, output, listing hashes and output-artifact hashes. No generated binary is needed in Git; use a new output path for each replay.

```bash
python qa/ch08-claim-review-2026-12-21/run_native.py . /tmp/book1-ch08-replay-new
python qa/ch08-claim-review-2026-12-21/check_oracles.py /tmp/book1-ch08-replay-new
python qa/ch08-claim-review-2026-12-21/check_answers.py .
python qa/ch08-claim-review-2026-12-21/check_render.py . qa/ch08-claim-review-2026-12-21/candidate-manifest.tsv
```

| Evidence | Initial | Final |
|---|---|---|
| Exact native execution | [before](native-before.log): 48 Python fences compiled, 14 suites/132 methods, 13 demonstrations and one digest helper pass | [final](native-after.log): same counts and all 28 commands pass |
| Independent source comparisons | [before](oracle-before.log): 330 pass, six fail | [final](oracle-after.log): 336 pass, zero fail |
| Supplemental answer displays | [before](answers-before.log): two pass, four omissions | [final](answers-after.log): six pass |
| Static GFM rendering | [inherited checker](initial-render.log) expected math fences, misclassified ordinary dollar math; [refined baseline](refined-baseline-render.log) zero defined findings | [final](final-render.log): 16 files, 306 headings/IDs, 42 tables, 40 display and 62 inline math nodes, 91 nonmath fences, 83 links (18 local occurrences, 16 distinct targets), zero defined findings |

[Triage native rerun](native-first-correction.log) retained: F39's old percent-overflow fixture first triggered the newly correct rejection of a return rounded to −100%; the test expected the later percentage-specific message. Replaced that fixture with 1, 1e-15, 1e292, preserving a representable strictly greater than −100% decline, a finite ratio and index, and overflowing percentage conversion. Final exact native run passes, including F39. [First corrected oracle](oracle-first-correction.log) already passed. [Initial answer harness error](answers-harness-initial.log) was a Python syntax error in the supplemental checker; the corrected checker was run against both baseline and candidate. These are retained separately from actual source failures.

## Findings and scope

- F222 (8.1): a strictly positive gross price ratio could appear as an exact −100% return, and an underflowed normalized index could falsely display zero. Independent Fraction expectations demonstrate positive theoretical ratios for 1 to 1e-17 and 1e308 to 1e-308. Reject these unrepresentable outputs while preserving genuine NaN gaps and the distinct F39 percentage overflow guard. Not a guarantee of arbitrary precision or recovery of all tiny nonzero returns.
- F223 (8.2 and 8.11): accepted positive min-subnormal principal produced a zero computed balance under negative rates. Decimal.from_float gives a strictly positive theoretical balance for the tested 0.25 multiplier; reject computed nonpositive/nonfinite paths or grids. The ordinary fixture continues to agree with exact decimal compounding. Not a general arbitrary-precision or cent-rounding model.
- F224 (8.8): nullable string currency equality followed by all() skipped missing labels, including an all-missing column. Use exact membership in allowed USD labels, maintain valid nullable string controls and reject single/all missing values. No change to financial units or exposure basis.
- F225 (8.14): the prompt required two indexed paths, density heights, terminal payoff arrays, and the numerical comparison of nominal-monthly and annual growth. The original explanations were substantially correct but omitted the explicit requested outputs; supply all four and check the values independently. Companion Python listing unchanged.

## Selected claim crosswalk and reference review

The numerical checker uses scalar Fraction/Decimal arithmetic, explicit counting, timestamp labels and centered cross-products against actual extracted functions. No code copied from references. The following link/claim matches were reviewed, with selected external sources checked directly or through indexed documentation. Other existing URLs are structurally checked, not all independently fetched or link-rot certified. These are educational claims, not validated investment analytics.

| Section | Selected claim and evidence | Relevant reference |
|---|---|---|
| 8.1 | Baseline indexing versus adjacency; exact +20% endpoints; gap marker absent; reject false zero/loss | [Matplotlib masked/NaN example](https://matplotlib.org/3.10.8/gallery/lines_bars_and_markers/masked_demo.html); ratio definition explicitly derived |
| 8.2 | Fixed annual growth and cumulative gain, zero and negative rates; no intermediate cent rounding; Figure/Axes and PNG/SVG checks | [OpenStax 7.2](https://openstax.org/books/principles-finance/pages/7-2-time-value-of-money-tvm-basics), section's Matplotlib references |
| 8.3 | Day spacing, explicit gap separator, position states rather than linear interpolation | [Axes.step](https://matplotlib.org/3.10.8/api/_as_gen/matplotlib.axes.Axes.step.html), masked/NaN example |
| 8.4 | Align by instant, distinguish absent row from missing cell, repeated clock label with different offsets | [zoneinfo](https://docs.python.org/3.12/library/zoneinfo.html), [DataFrame.reindex](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.DataFrame.reindex.html) |
| 8.5 | Distinguish simple, log, strict linked, and endpoint-only; unknown path never restarts | Existing NumPy cumprod/log references; independent scalar price-ratio/log algebra |
| 8.6 | Half-open bins except final right edge; all 11 known values included; unequal widths require density-area accounting | [numpy.histogram](https://numpy.org/doc/2.3/reference/generated/numpy.histogram.html) |
| 8.7 | Complete timestamp-matched pairs, centered Pearson coefficient, no slope or causal inference | [numpy.corrcoef](https://numpy.org/doc/2.3/reference/generated/numpy.corrcoef.html), existing Series.reindex link |
| 8.8 | Net 1000, absolute 1400, signed negative weight and risky gross/net 120%; exact USD labels | [Series.isin](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.isin.html), [Series.all](https://pandas.pydata.org/pandas-docs/version/2.2.3/reference/api/pandas.Series.all.html); original denominator definitions |
| 8.9 | Terminal payoff versus premium-adjusted no-carry profit; signed contract scaling and break-even | [OIC long call](https://www.optionseducation.org/strategies/all-strategies/long-call), [OIC long put](https://www.optionseducation.org/strategies/all-strategies/long-put); not margin or live pricing |
| 8.10 | Simple, periodic and continuous compound curves; rate equivalence, log-axis not log return | [OpenStax 8.4](https://openstax.org/books/principles-finance/pages/8-4-stated-versus-effective-rates) for nominal/effective rates; model exponentials, not real product terms |
| 8.11 | Rate rows/horizon columns, positive-domain compound balances, baseline/subtracted scenario; cell edges not uncertainty bands | OpenStax 7.2 compound model; [pcolormesh](https://matplotlib.org/3.10.8/api/_as_gen/matplotlib.axes.Axes.pcolormesh.html); independently derived deterministic cases |
| 8.12 | Direct signs, labels, explicit missing category versus known zero, retained order; color/monochrome exports | Section's Matplotlib colormap, hatch, label and savefig documentation |
| 8.13 | Exact CSV bytes, 11/12 observations, 3/5 complete pairs, one of two full paths; six recorded output file digests | [hashlib](https://docs.python.org/3.12/library/hashlib.html), existing csv/reindex references; digests do not authenticate external provenance |
| 8.14 | Twenty prompts and corresponding answers inspected; twenty existing companion methods; supplemental display checks separate | Linked sections and companion references; nothing here constitutes independent instructor acceptance |

## Rendering and reporting limits

Generated PNGs: 14 including 8.12 monochrome; three SVG files; all artifact hashes retained. Selected final-shape native PNG visual review (8.1, 8.8, 8.11, 8.13): indexed gap and marker distinctions; signed/absolute denominator labels and negative position; scenario axes, numeric grid labels and reference case; dashboard four panels, 11/12 coverage, ALPHA path break and strict termination, 3 paired points and disclosed sample counts. This visual inspection is scoped to four fixtures; native object/format checks and generated exports in other sections do not establish legibility at arbitrary sizes. No browser, print layout, assistive-technology, or accessibility certification. The refined static check recognizes both GFM dollar display/inline math and fenced code; no typesetting engine or financial-publication approval is implied.

No new historical unique native method names, formal workflows or exercise records. F28 platform/notebook and external review remain deferred per RELEASE-SCOPE; broader F32 shared-input integration remains open. V14 remains in progress. Next: Chapter 7 selected claims, numerical contracts, source attribution and static rendering; then remaining chapters, attribution/render accessibility, resolved dependency review and readiness reconciliation.
