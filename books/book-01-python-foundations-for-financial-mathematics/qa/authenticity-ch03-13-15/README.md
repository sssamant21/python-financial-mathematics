# Book 1 — Detailed authenticity: Sections 3.13–3.15 and remaining Chapter 3 answers

Date: 2026-12-22. Baseline main `bc488505cc2eba3ec52674b5cfcc5b6de927c912`. Scope: complete numbered sections 3.13–3.15, nine Section 3.13 short prompts, six project extension-task review notes, and chapter-wide answers 18 and 20. Previous evidence remains pinned to its own revision.

| Finding | Resolution |
|---|---|
| F303 — Reference arithmetic | The three existing suites passed normally but each failed under restrictive caller Decimal settings. Explicit complete 60-digit comparison policies now isolate test arithmetic in Section 3.13, project round-trip, and solution integration. No public financial calculation changed. |
| F304 — Reporting | Original demo under ROUND_DOWN displayed a different future amount (1126.82 rather than 1126.83). Define complete half-even reporting context separately from valuation. Four displayed lines now match under ordinary and restrictive caller policies; active caller flags, traps, settings and identity preserved. |
| F305 — Exercise mapping and mutation | Answer 18 now uses the actual project known-value test (121 due after two periods at 10%, PV 100; mutated 146.41). Answer 20 maps all four calls to independent exact arithmetic and explicit reporting/edge checks. Clarify mathematically positive growth can compute as zero and must be rejected. |
| F306 — Source, review and status | Update versioned official references and link model support; qualify historical execution and release/rights claims. Chapter and companion navigation now distinguish scope completion from publication. F295 strict checker remains open. |

## Mathematical and technical basis

For an effective periodic rate r > −1 and matching integer n, multiplying a unit by 1+r for each period gives G=(1+r)^n; PV=A/G and FV=P×G. Nominal annual j convertible m times/year gives r=j/m; annual effective rate=(1+r)^m−1. The exact Fraction oracle iterates multiplication rather than reusing the tested growth helper. For selected amounts and rates, tolerance is max(1, |target|) × 10^-36; this is a scoped check, not a general error bound. 144/(6/5)^2=100; 125/(5/4)=100; 900/(9/10)=1000. With r=−.999 and one period, 100/.001=100000, not an invalid rate. A mathematically positive factor based on rate −0.[1001 nines] and 1000 periods equals 10^-1001000, below the smallest positive representable value in the 40-digit policy (Etiny −1000038); the computed zero is rejected. The finite factor guard is not proof of adequate accuracy. For j=.12, m=12, r=.01; (101/100)^12−1=.126825030131969720661201; FV=1126.825030131969720661201, and dividing by that same rational growth factor recovers 1000. Report half-even to the requested decimal positions only.

Sources rechecked: Python 3.12 [unittest](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.subTest) and [exception assertions](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises) support isolation, subtests and exception checks; [Decimal context](https://docs.python.org/3.12/library/decimal.html#decimal.localcontext) and [Context](https://docs.python.org/3.12/library/decimal.html#decimal.Context) support the controlled precision, rounding, flags and traps; [function definitions](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) support argument binding. [OpenStax 7.2](https://openstax.org/books/principles-finance/pages/7-2-time-value-of-money-tvm-basics) and [8.4](https://openstax.org/books/principles-finance/pages/8-4-stated-versus-effective-rates) support periodic accumulation and effective-rate conversion. No financial product suitability is inferred.

## Remaining short prompts

| Prompt | Scoped resolution |
|---|---|
| 3.13 E1 | Exact fixed function: 144 ÷ 1.2² = 100, independently rational-checked. |
| 3.13 E2 | Exact fixed/project PV NaN at zero horizon rejects ValueError; verify caller identity, settings, flags and traps under restrictive context. |
| 3.13 E3 | Exact fixed function: −.999, one period, future amount 100 yields 100000 at period 0; rate just above −1 is supported but numerical limits still apply. |
| 3.13 E4 | Temporary wrong-horizon wrapper forces one period: known two-period 121 at 10% yields 110 rather than 100; native known-value assertion detects it. Restore original. |
| 3.13 E5 | At r=0 growth=1; multiplying/dividing both return original amount, so independent nonzero-rate examples necessary. |
| 3.13 E6 | Exact known-value suite asserts Decimal instance; supplemental oracle additionally checks exact Decimal type, not only equality with int. |
| 3.13 E7 | All 31 methods run separately and in three suites; selected independence is demonstrated, not proof against every environment/order. |
| 3.13 E8 | Conceptual: compare absolute error against max(abs floor, relative tolerance × magnitude of reference); set separate tolerances per quantity/units and precision with documented scale, near-zero and sensitivity requirements. Do not reuse the selected 1e-36 tolerance universally. |
| 3.13 E9 | Numerical data alone cannot establish rate appropriateness, currency compatibility, or timeline. |

Project extension tasks (design-oriented unless noted; no new public API or formal exercises): (1) separate signed cash-flow contract with sign/timing and no weakening of original amount guards; (2) exact existing factor rejects computed zero under extreme negative-rate horizon; (3) explicit currency scale and rounding at reporting/settlement boundary, not every arithmetic step; (4) reverse annual-to-periodic conversion requires annual rate > −1, m positive, r=(1+annual)^(1/m)−1 and separately documented fractional exponent accuracy/limits; (5) retain nominal versus effective rate, conversion frequency and horizon in the report; (6) preserve public import/function contracts when packaging and add clean-install and backward-compatibility checks. These are scoped review notes, not completed extension implementations.

Chapter-wide 18: actual project known-value assertion fails on temporary multiplication defect and passes after restoration. Chapter-wide 20: independently verified exact integration, zero-horizon identity, invalid frequency even at zero horizon, controlled display and context preservation. Remaining chapter-wide answers are now covered with earlier evidence.

## Reproduction

From Book 1:

    python qa/authenticity-ch03-13-15/check_review.py chapter-03
    python qa/ch03-claim-review-2026-12-21/check_fences.py chapter-03
    python qa/ch03-claim-review-2026-12-21/run_native.py chapter-03 /tmp/ch03-final-native
    python qa/authenticity-ch03-01-03/check_render.py . qa/authenticity-ch03-13-15/render-blobs.tsv
    python qa/authenticity-ch03-13-15/check_static.py chapter-03

CPython 3.12.16 Linux. [Original baseline](baseline.log) 131/135, four failed predicates: reference Rounded, project comparison Clamped, solution Clamped and altered report. [Corrected](final.log) 135/135, with all 31 exact methods separately, three suites in normal and restrictive caller settings, six exact full Python listings, mutation detection/restoration and rational comparisons. Mutants run only in temporary in-memory module state, not in the canonical library. [Native baseline](native-baseline.log), [final summary](native-final.log), [results](native-results.json) and [full log](native-all.log): 31 existing test methods, 21 doctests, nine standalone labs, one demo, 15 compilations passed. [Baseline fences](fences-baseline.json) and [final fences](fences-final.json): 128 compiled, 124 unchanged, four changed, none added/removed. The financial implementation fence is unchanged. [Static checker](check_static.py) [blocked output](static-blocked.log): mypy module unavailable; no strict diagnostics executed (F295).

[Source identities](source-blobs.tsv), [render manifest](render-blobs.tsv), [static render output](render.log): 18 documents, 139 links (69 local), zero defined findings. [Expression sample](overlap.jsonl): seven retrieved excerpts, 28 comparisons to non-fenced section/answer prose before references; no common eight-word sequences in this sample. External excerpts are not retained. This is not a comprehensive originality, authorship, rights or independent acceptance determination.

Inventory: 41/322 numbered sections, 3/8 fully scoped companions, 20/20 Chapter 3 chapter-wide answers and 88/88 short prompts. Six project extension task design notes are separate. Counts reflect detailed scoped review, not quality completion or publication acceptance. F28/external deferrals, F32/F209/F256, F295 strict static checking, provenance/rights, renewed whole-book proof and final release acceptance remain open. Next Chapter 4, beginning with 4.1, and retry the checker when available.
