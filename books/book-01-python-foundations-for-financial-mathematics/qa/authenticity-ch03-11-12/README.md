# Book 1 — Detailed authenticity: Sections 3.11–3.12 and chapter-wide answers 14, 17, 19

Date: 2026-12-22. Baseline main `1dbe02da2b3afdbef521b8fda8c77b49a572665d`. [Source blob identities](source-blobs.tsv), [exercise digests](exercise-digests.tsv), [authenticity tracker](../AUTHENTICITY-TRACKER.md). Scope: both entire numbered sections, 18 existing short prompts and three existing primary answers. Historical evidence remains intact.

| Finding | Scoped resolution |
|---|---|
| F299 — Composition prerequisites and contract | Fee snippet initially failed when copied alone (NameError); import Decimal explicitly. Label earlier definition prerequisites; clarify exact fee-timing difference, nested evaluation order and zero-horizon identity. Update the existing nested exercise to compare the actual contracts. |
| F300 — Ambient precision example | Initial demonstration raised Inexact under a restrictive caller although its two selected precision values should be the experiment's only difference. Specify complete starting policy, retain ambient function itself, and restore caller. Clarify currency versus dimensionless rate/period, finite underflow and reproducibility evidence. |
| F301 — Primary worked answer 14 / numerical policy | Existing reference method overflowed under hostile caller exponent limits despite setting precision = 40. Specify all context fields for the staged multiplication and comparison; complete actual project calls and controlled tolerance. Answers 17 and 19 expanded with full-state and reproduction evidence. |
| F302 — References and review status | Recheck versioned official Python and finance sources. Qualify historical checks, authorship/rights and acceptance. Current strict mypy still unavailable (F295). |

## Independent mathematics and source support

For nominal rate j convertible m times per year, define r=j/m. Iterating the one-period growth multiplier gives F=P(1+r)^n, so P=F/(1+r)^n=F times the reciprocal factor. For .08 quarterly, r=.02; 104.04/(51/50)^2=100 exactly. For nominal .12 monthly, the effective monthly rate is .01; 1000 × (101/100)^12=1126.825030131969720661201. Discounting that future amount with the correct rate recovers 1000; incorrectly applying .12 per month gives 1126.825030131969720661201/(28/25)^12≈289.2279193423143142477667439. A negative nominal -.12 convertible monthly implies -.01, one-period discount of 100 is 100/.99 >100. Before-growth fee B of 10 in 1000 at 5% gives 990×1.05=1039.50; after-growth gives 1050−10=1040. Difference fee × r = .50. These are educational same-currency equivalents excluding cash-flow streams and product suitability.

The oracle uses exact Fraction arithmetic, ordinary-context tolerance max(1, |expected|) × 10^-24 for the composition cases, and × 10^-36 for selected 40-digit fixed-policy cases. The native project answer-14 tolerance is absolute 1e-30, justified for this small selected case with a separately rounded factor. No universal bound inferred. Exact Section 3.11 uses active context: finite last-stage underflow to zero and tiny-rate loss are allowed, whereas unusable factors and nonfinite results are rejected. At zero horizon, validation and conversion still occur before returning the original amount; a naive nested chain can reorder failures and multiply by one, rounding a long amount. Section 3.12 uses an explicit fixed 40-digit policy; caller state and input types are guarded. With restrictive caller fields and every trap enabled, selected fixed valuations preserve flags, settings, traps and active context identity, including validation failure, trapped internal overflow, unusable near-minus-one growth and permitted finite final zero. The harness also temporarily altered DefaultContext, checked fixed output and restored the object in finally. Not a concurrency or all-input proof.

[Python 3.12 expressions](https://docs.python.org/3.12/reference/expressions.html#calls) supports argument evaluation before invocation; [evaluation order](https://docs.python.org/3.12/reference/expressions.html#evaluation-order) supports ordering of expressions. [Decimal](https://docs.python.org/3.12/library/decimal.html) supports local-context copies, restoration, signals and explicit context construction; [functional HOWTO](https://docs.python.org/3.12/howto/functional.html), [random reproducibility](https://docs.python.org/3.12/library/random.html#notes-on-reproducibility) and [doctest](https://docs.python.org/3.12/library/doctest.html) support scoped concepts. [OpenStax 7.2](https://openstax.org/books/principles-finance/pages/7-2-time-value-of-money-tvm-basics) and [8.4](https://openstax.org/books/principles-finance/pages/8-4-stated-versus-effective-rates) support compounding and rate conversion; the derivations here are independently reasoned.

## Short-prompt records

| Prompt | Scoped answer / evidence type |
|---|---|
| 3.11 E1 | Supplemental nested expression over exact helpers: agrees on valid positive horizon, but invalid amount string with frequency 0 produces staged wrapper TypeError vs nested ValueError. At n=0 long Decimal gets rounded by multiplication in naive rewrite. Preserve amount-first validation and zero-horizon object identity; original wrapper stays. |
| 3.11 E2 | Exact composition and project: 104.04/(1.02)^2=100; independently derived Fraction, staged and wrapper comparisons. |
| 3.11 E3 | Exact factor path with deliberately wrong .12 monthly versus .01 yields approximately 289.23 instead of 1000. The oracle uses the two conventions separately. |
| 3.11 E4 | Exact wrapper rejects infinite amount, fractional frequency, negative horizon, and all tested invalid domains/representations with documented exception categories. |
| 3.11 E5 | Exact wrapper nominal -.12 monthly (periodic -.01) at one period produces PV >100, while zero rate returns 100, for future amount 100. |
| 3.11 E6 | Supplemental 2.345 quantized half-even to 2.34, multiplied by 2 gives 4.68 rather than unquantized 4.690; reporting policy is separate. |
| 3.11 E7 | Conceptual plus exact wiring agreement/rational checks: nested/staged can share an incorrect rate or helper; independent known case and explicit convention needed. |
| 3.11 E8 | Design only: preserve quotation value/text, nominal convertible frequency, effective rate per matching period, horizon and valuation timeline, source/as-of, units, rounding and policy revision. No external source or new metadata API implemented. |
| 3.11 E9 | Supplemental print-only function returns None, confirmed rejected by exact apply_factor TypeError; numeric return must precede reporting. |
| 3.12 E1 | Supplemental hidden global rate modified from .05 to .10; identical amount 100 call returns different PV. Not a deployed market feed. |
| 3.12 E2 | Supplemental print return None vs numeric-returning exact lab; deterministic return with appended log still changes caller state. |
| 3.12 E3 | Exact fixed model with ROUND_UP/DOWN/FLOOR/CEILING, narrow precision/exponents and all traps enabled; original flags/settings/traps/identity preserved, repeated/reversed selected scenarios match in representation. |
| 3.12 E4 | Exact validation failure sNaN and wrong amount type tested under hostile caller; state unchanged. Overflow and unusable growth failures restore context too. |
| 3.12 E5 | Supplemental context-precision 6 vs 40 computation and Fraction tolerance; changing fixed policy requires version/settings/rationale, expected results, numerical compatibility and recorded regression, not silently editing model. |
| 3.12 E6 | Original precision example inherited traps and failed under restrictive caller; corrected explicit starting context isolates selected precision. Original companion test similarly inherited exponent limits. Exact fixed valuation does not inherit DefaultContext settings. |
| 3.12 E7 | Conceptual: exact input representations, authorized dataset identity/version and retrieval cutoff, transformations, units/sign/time, code, runtime/dependencies, context, output quantization, expected result/tolerance; avoid retaining unauthorized raw data. |
| 3.12 E8 | Supplemental passed list mutated through parameter alias; local name adds no ownership guarantee. |
| 3.12 E9 | Conceptual: a seed gives limited reproducibility, fixed precision omits other policy, repeatability can preserve wrong formula; independent known values and correct model assumptions are essential. |

Chapter-wide answers 14, 17, 19: exact project calls and staged multiplication isolated, project fixed PV tested in restrictive caller with state restored, provenance requirements explained. Answer 19 is a conceptual record, not external data execution. Chapter-wide 18 and 20 remain pending detailed review.

## Reproduction

From Book 1:

```sh
python qa/authenticity-ch03-11-12/check_composition_reproducibility.py chapter-03
python qa/ch03-claim-review-2026-12-21/check_fences.py chapter-03
python qa/ch03-claim-review-2026-12-21/run_native.py chapter-03 /tmp/ch03-composition-repro-native
python qa/authenticity-ch03-01-03/check_render.py . qa/authenticity-ch03-11-12/render-blobs.tsv
python qa/authenticity-ch03-11-12/check_static.py chapter-03
```

CPython 3.12.16 Linux. [Initial baseline](baseline.log) 278/280; [strengthened baseline](baseline-strengthened.log) 279/282 with three failed predicates (fee copy NameError, precision example Inexact, native answer-14 Overflow); [final](final.log) 282/282. Eight distinct exact source listings: all four in 3.11, two in 3.12, project library and companion test module. Explicit supplemental probes separately labeled. The standalone labs and their exact six doctests passed, silent imports and exact stdout; the valuation implementations are unchanged. [Native summary](native-summary.log), [results](native-results.json), [complete logs](native-all.log): 31 existing methods, 21 doctests, nine standalone labs, one project demo and 15 compilations passed. [Baseline fences](fences-baseline.json), [final fences](fences-final.json): all 128 compile, 125 unchanged, three changed, no new/removed listings. [Static runner](check_static.py), [blocked output](static-blocked.log): mypy module unavailable, no diagnostics executed; prior install attempt evidence retained.

[Expression sample](overlap.jsonl), using [prior screen](../authenticity-ch02-01-04/screen_overlap.py): nine retrieved excerpts, 13 selected prose comparisons, no shared eight-word sequences. No external excerpts persisted, no originality, rights, or independent acceptance determination. [Static render](render.log), [manifest](render-blobs.tsv): 18 documents; static render/local-link check only. No new external data or figures introduced.

Inventory: 38/322 numbered sections, 2/8 fully scoped companions, 18/20 Chapter 3 chapter-wide answers, 79/88 short prompts. These are scope counts, not completion percentages or release acceptance; no new historical methods/workflows/formal-exercise counts. F28/external deferrals, broader F32/F209/F256, rights, refreshed whole-book proof, F295 strict static checks and final acceptance remain open.

Next: 3.13–3.15 including remaining short prompts and chapter-wide answers 18 and 20, then sequence as tracked. Retry checker when available.
