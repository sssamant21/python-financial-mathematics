# Book 1 — Detailed authenticity review: Chapter 2.11–2.13 and answers 33–60

Date: 2026-12-21. Source baseline main: `ace9baed4fafabc5540498e826cb03e8abe259cf`. Reviewed the three remaining numbered sections and 28 existing exercise/answer records. [Source and historical-runner blob identities](source-blobs.tsv), [prompt/primary-answer digests](exercise-digests.tsv), [authenticity tracker](../AUTHENTICITY-TRACKER.md).

| Finding | Evidence and disposition |
|---|---|
| F279 — Validation dependencies, interactive reuse, text conversion | Prior 2.11.34/.35 retained successful balance/terminal value after a subsequent rejected run in the same namespace. Reset result slots before validation; output remains unavailable on rejection. 2.11.37 standalone known-text example lacked Decimal import (three NameErrors); include it and distinguish trapped malformed conversion from untrapped NaN. Make finite-value prerequisite, signaling NaN, FloatOperation trap, presence-only loop and active-context limits explicit. Bounds on data types and period count do not establish arbitrary-magnitude arithmetic feasibility. |
| F280 — Scenario identity and report precision | Prior 2.12 accepted records lacked original positions and the report used only a percentage rounded to one decimal. For .0501 and .0502 both showed 5.0%; a supported -.9999 showed -100.0%. Mixed order with rejection and duplicate inputs made the distinction materially ambiguous. Record one-based position and display exact decimal rate alongside rounded percentage. Independent Fraction balance and crossing checks matched baseline and correction; no recurrence change. |
| F281 — Prompt-aligned primary answers | Nine appended fences preserve all prior companion ordinals, provide direct guards, shared scenario input substitutions into exact 2.12 source, cash-flow quality and PV grids, timing, internal/cent/display precision, corrected horizon/reset, and tie-aware reporting using actual accepted results. Existing numerical tables match independent calculations. Expanded prose for zero/truthiness, validation prerequisites, probabilistic assumptions, economic plausibility and all seven review categories' failure consequences. Prior supplemental runner remains separate. |
| F282 — Reference and internal manuscript status | Specific annuity timing and terminal-value citations; historical internal status labels qualified; unsubstantiated broad originality wording replaced by separate provenance/rights review. No rights or release acceptance claimed. |

## Prompt alignment

| Exercises | Primary solution and verification |
|---|---|
| 33–37 | Guard listing, actual positive/zero/non-Boolean/finite/cross-field inputs and boundaries; zero is not missing, individually valid assumptions need not be mutually valid. |
| 38 | Conceptual dependency order and why relationship checks depend on valid operands; not an independently counted runtime case. |
| 39–40 | Exact 2.12 listing with five fixture assignments from answers; first crossing and balances independently derived, both reconciliation levels. |
| 41–42 | Exact companion listings classify missing/rejected/processed and signs; sum individual discounted year-end payments at time zero for each rate; mixed data, rejected rates and zero-rate cases. |
| 43–44 | Two recurrences and cent/display distinction; exact annuity formula and Decimal comparisons. |
| 45–47 | Tie extension over actual and constructed result rows (including empty/no reached and period 0), inclusive range and scenario reset; duplicate accepted rates on either side of a rejection keep positions. |
| 48–52 | Exact guard, precision, observation accounting, and timing listings also solve code-review prompts. |
| 53–58 | Conceptual review: beginning/end decision time, defaulting and clamping change assumptions, scenarios lack probabilities without a justified distribution, perpetual high growth/plausibility, material rejection reasons and auditability. Prior supplemental reasoning probes separately rerun. |
| 59 | Exact original input fence plus 2.12 project code; all four accepted inputs reach at years 16, 14, 12, 10; NaN and -110% rejected; no accepted failures; earliest year 10 at original position 4 (no tie). Tie extension plus actual duplicate-rate fixture. |
| 60 | Seven review categories and explicit failure consequences; design review, not production audit or sign-off. |

## References and oracle policy

- [Python 3.12 Decimal](https://docs.python.org/3.12/library/decimal.html), construction, FloatOperation, malformed string, local contexts, finite checks and special values; [built-in types](https://docs.python.org/3.12/library/stdtypes.html#numeric-types-int-float-complex), Boolean subtype; [assert statement](https://docs.python.org/3.12/reference/simple_stmts.html#the-assert-statement), optimization; prior control-flow sources remain applicable.
- [OpenStax Principles of Finance §8.2](https://openstax.org/books/principles-finance/pages/8-2-annuities), eq. 8.23 and timing; [§16.2](https://openstax.org/books/principles-finance/pages/16-2-net-present-value-npv-method), individual PV aggregation; [Damodaran DCF Valuation printed p.128](https://pages.stern.nyu.edu/adamodar/pdfiles/eqnotes/dcfval.pdf#page=128), next-period cash flow divided by r−g, stable growth economics. Rate per payment period must match timing. These references support financial principles, not the book's specific numerical fixtures.
- Exact Fraction oracle for `P(1+r)^n + C((1+r)^n−1)/r` (zero rate: P+nC), evaluate every year including 0 for first crossing; beginning-of-period contribution component multiplied by 1+r. PV is sum of exact rational discounted terms. Terminal-value fixture uses 103000/.05 = 2060000. Use bound max(1,|oracle|) × 10^-26 for these finite fixtures only; display values tested separately. No universal error bound or arbitrary context guarantee.

## Runnable evidence

From the Book 1 directory:

```sh
python qa/authenticity-ch02-11-13/check_validation.py chapter-02 --answers
python qa/ch02-claim-review-2026-12-21/check_fences.py chapter-02
python qa/ch02-claim-review-2026-12-21/run_native.py chapter-02 /tmp/ch02-new-native-output
python qa/ch02-claim-review-2026-12-21/check_render.py . qa/authenticity-ch02-11-13/render-blobs.tsv
```

CPython 3.12.16 Linux. [Baseline](baseline.log): 171/210 predicates, 39 failed (two stale output slots, three expected standalone import failures, remaining accepted ID/report expectations). [Common corrected](corrected-common.log): 210/210, 65 executions, all 18 original 2.11/2.12 listings. [First added-answer attempt](answers-first-harness.log) stopped at the fixture override assertion `AssertionError: ('answers', 35, set(), {'discount_rate': "Decimal('NaN')"})` because the original candidate tuple assignment was not supported by the single-name override harness; separate the two literal input assignments. No source arithmetic failure implied. [Before strengthening tie fixture](answers-before-tie-strengthening.log) 335/335; [final](final.log) 350/350 (210 common + 140 added primary-answer checks), 101 executions, 28 distinct listings. Code, fixture transformations, outputs, exceptions and listing hashes are printed. These are finite scoped predicates, not 350 distinct bugs, exercises, native methods or workflows. All 17 Section 2.11 Python fences and Section 2.12's full source run; context-dependent snippets use declared prerequisites, and source fixture overrides replace only specified assignments. Exercise 59 input fence is unchanged and executed separately; exact project is reused, not a new independent analyzer.

Historical [applied runner](applied-rerun.log) / [result](applied-rerun.json) 133/133 on 28 records, separately [F32 adapted project runner](project-rerun.log) / [result](project-rerun.json) 34/34 cases, 256/256 predicates. Run in disposable book copy, retaining historical runner revision fields and source/fence hashes (current blob identities above); no old evidence overwritten. [Native groups and project runs](native-summary.log), [results](native-results.json), [full output](native-all.log): 12 example groups, 12 project cases, 24 compile operations passed. Earlier scoped records remain; these reruns overlap and are not new historical unique methods.

[Compiled fences](fences-final.json), [fence identity](fence-identity.log): 283→292, 278 old byte-identical, five changed, nine appended; 290 standalone and two preexisting loop-body fragments compiled in context. [Static render](render.log), [pinned manifest](render-blobs.tsv): 15 documents, 594 headings/IDs, 25 tables, 17 display math, 391 nonmath code blocks, 72 links (24 local), zero defined findings. This is not browser proof or supported-platform validation.

[Expression screen](overlap.jsonl) uses [prior runnable screen](../authenticity-ch02-01-04/screen_overlap.py): eight retrieved excerpts and 21 comparisons, zero shared eight-word n-grams in normalized sampled prose. The screen excludes code, tables, inline code, headings and reference tails; companion sampling includes unchanged prose outside this batch. Only excerpt hashes, counts, locators and URLs persisted. No comprehensive similarity search, copyright clearance, ownership determination, or independent acceptance. Reviewed teaching examples have no identified embedded third-party figure or dataset; rights review remains separate.

Chapter 2 detailed scope: 13/13 numbered sections, 60/60 existing exercise records covered in four batches. Book-wide detailed scope: 26/322 numbered sections and 2/8 companions. Counts describe inventories, not certification or a completion percentage. Next: Chapter 3 detailed authenticity, beginning with 3.1 onward and corresponding primary companion/lab scope from trackers. F28 and external reviewer deferrals, F32/F209 broader integration, F256 publication browser gap, author rights and final acceptance retained; full publication proof must be refreshed after cumulative substantive edits.
