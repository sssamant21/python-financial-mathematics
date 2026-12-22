# Book 1 — Detailed authenticity: Chapter 3.4–3.6 and answers 4–7, 10

Date: 2026-12-22. Pinned baseline `1360dfd6c76ab54628f699f13ebb099d3ab1fb72` on main. [Source blobs](source-blobs.tsv), [exercise digests](exercise-digests.tsv), [authenticity tracker](../AUTHENTICITY-TRACKER.md). Review covers every numbered subsection in 3.4–3.6, the 25 existing short section exercise prompts (7 + 9 + 9), and five existing chapter-wide primary answers. Remaining answers and sections are not claimed.

| Finding | Correction and verification |
|---|---|
| F288 — 3.4 return and numerical contract | Clarify finite validated inputs, net-flow magnitude and period-0 observation. Guarded lab previously accepted a non-finite result in a nontrapping context or a zero growth factor/power or positive amount rounded to zero. Reject unusable factors and output after validation; zero horizon remains exact and legitimate zero principal is supported. |
| F289 — 3.5 timing/default interface | One-period beginning balance minus end balance equals contribution × effective periodic rate in exact arithmetic; qualify negative and zero rates. Under low exponent bounds each timing previously returned infinity or zero for a positive amount. Guarded lab rejects non-finite/nonpositive factor and unusable output. |
| F290 — 3.6 scope and scenario isolation | The iterative lab previously accepted non-finite or zeroed positive scenarios with disabled traps. Validate the factor and balance at each compounding step, keep validated zero-horizon identity, distinguish staged rounding and a closure's captured binding from its active Decimal context. |
| F291 — exercise, source and manuscript qualification | Review all 25 section exercises and chapter-wide answers 4–7 and 10. Add concrete primary answer examples and links to the exact instructional listings; qualify internal status/rights, reference the timing and accumulation sources, replace outdated forward-only solution statements with links. Source overlap is only a sampled screen. |

## Independent derivations and references

Let p be a period-0 amount, r an effective rate per matching period and n a nonnegative whole number of periods. With no intermediate flows, recurring multiplication yields p(1+r)^n; discounting a lump sum uses division. For p=1000 and r=.05, after two periods the result is 1102.50, signed gain 102.50; with r=.03 and .07, the independent products yield 1060.90 and 1144.90. With r=-.10, 1000 becomes 900 in one period and 810 in two periods. The target-period index is zero for an initially reached target, not absence. Amount comparisons exclude intervening flows. Outflow in the subtraction example denotes a nonnegative magnitude.

For balance B, nonnegative contribution C, and one period, end timing is B(1+r)+C; beginning is (B+C)(1+r). Difference Cr is positive, zero or negative with the sign of r (exact arithmetic). At B=1000, C=100, r=.05, the results are 1150 and 1155; at r=0 both are 1100; at r=-.1 they are 1000 and 990. The tests use independent Fraction powers/products rather than another invocation of the same model; tolerance max(1, |expected|) × 10^-25 only for these selected 28-digit fixtures. 144 discounted two periods at .2 is 100 at time 0. Source-support: [OpenStax 7.3](https://openstax.org/books/principles-finance/pages/7-3-methods-for-solving-time-value-of-money-problems), [8.2](https://openstax.org/books/principles-finance/pages/8-2-annuities) (positive-rate timing illustration only; negative/zero-rate difference derived above). The book models same-sign balance amounts, distinct from a financial calculator's transaction-sign convention.

Python 3.12 documentation reviewed: [return and assignment](https://docs.python.org/3.12/reference/simple_stmts.html), [default/keyword arguments](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions), [function definitions](https://docs.python.org/3.12/reference/compound_stmts.html#function-definitions), [execution model](https://docs.python.org/3.12/reference/executionmodel.html#resolution-of-names), [namespaces](https://docs.python.org/3.12/tutorial/classes.html#python-scopes-and-namespaces), [global/nonlocal](https://docs.python.org/3.12/reference/simple_stmts.html#the-global-statement), [Decimal](https://docs.python.org/3.12/library/decimal.html). Return/print, None, default evaluation per definition, argument kinds, local binding and sharing, lexical closure capture, and signal traps support the explanations. Decimal construction is not limited by the active arithmetic precision; arithmetic is. At precision 3, Emax 2, Emin -2 and disabled Overflow/InvalidOperation/Underflow traps, 900 doubled over two periods or a single period overflows to infinity; the almost-minus-one rate produces a factor rounded to zero. A positive .0001 multiplied by .1 underflows to zero at this exponent range. These are controlled educational contract failures; they do not imply that all rounding or overflow under every rounding mode is detected. The revised labs still use active context (flags may change), propagate trapped exceptions, do not promise accurate finite rounding or detect all subnormals, and do not implement the project's fixed-context policy.

## Prompt-by-prompt short exercise review

| Section/exercise | Expected and evidence type |
|---|---|
| 3.4 / 1 | Supplemental AST-modified introductory listing prints 1102.50, returns None; canonical listing returns Decimal. |
| 3.4 / 2 | Exact net-flow function, 250 / 0 / -4 for independently subtracted amounts. |
| 3.4 / 3 | Exact calculation returns Decimal; formatting makes string, changing the interface. |
| 3.4 / 4 | Exact first-target function with [100,110,121] and target 121 gives 2; first/absent/empty branches also checked. |
| 3.4 / 5 | Guarded lab rejects NaN, sNaN, ±Infinity principal and rate under both InvalidOperation trap settings, even for zero horizon. |
| 3.4 / 6 | Exact same_schedule returns original identity; appending through it changes caller list. |
| 3.4 / 7 | Conceptual output contract: period-0 amount in input currency; matching effective rate, nonnegative finite amount, rate > -1, integer 0–1000 excluding bool, project fixed 40-digit policy, no explicit currency quantization or extra flows, TypeError/ValueError/trapped arithmetic exceptions. Project exact PV(144 at .2, 2) = 100, invalid rate at zero horizon rejected. |
| 3.5 / 1 | Exact one-period default: omitted and explicit 1 both 1050; explicit 0 = 1000. |
| 3.5 / 2 | Exact future_value call with named parameters reordered gives 1102.50. |
| 3.5 / 3 | Exact next_balance rejects missing required timing and positional timing; keyword-only is a binding kind, not optionality. |
| 3.5 / 4 | Supplemental AST edit removes timing default without changing lab file; unique successful lab cases supplied explicit timings (six cases, plus omission rejects). |
| 3.5 / 5 | Exact lab both timings produce 1100 at r=0; positive, negative and zero balances/contributions checked against independent oracle. |
| 3.5 / 6 | Exact lab rejects non-finite balance/rate/contribution in both trap settings and rates -1/-1.1. |
| 3.5 / 7 | Exact helper preserves supplied empty identity; supplemental truthiness example creates a different object. |
| 3.5 / 8 | Exact future_value rejects unrecognized principal keyword; conceptual explanation: public keyword renaming breaks callers even if formula is unchanged. |
| 3.5 / 9 | Conceptual: a zero contribution default is reasonable when no addition is intended; require periodic-rate convention and timing explicitly when ambiguous. |
| 3.6 / 1 | Exact local balance rebinding leaves module balance 1000. |
| 3.6 / 2 | Exact project_balance/make_projector, forward and reverse rates .03/.07/-.1; 810 for negative case, order stable. |
| 3.6 / 3 | Exact global lookup yields updated 1100; exact broken assignment raises UnboundLocalError. |
| 3.6 / 4 | Supplemental empty-input loop binding fails; exact conditional example fails at equal amounts. |
| 3.6 / 5 | Two exact running-total closures interleave 100, 5, 80, 8; separate state. |
| 3.6 / 6 | Exact factory closure remains callable after factory returns; 104 for 100 at .04. |
| 3.6 / 7 | Exact explicit-rate function gives 1080 for 1000 at .08. |
| 3.6 / 8 | Exact append_observation changes caller list and returns None. |
| 3.6 / 9 | Exact explicit-rate function gives different results at precision 3 and 28; high-precision result checked against rational expectation. Conceptual reproducibility also requires input, timing and numerical-policy identity. |

## Chapter-wide answer alignment

4: exact incomplete positive-gain function returns 20, None, None; signed result 20/0/-20. 5: exact selected_periods gives 1/0/None for omission/zero/None; guarded financial call rejects None. 6: execute exact companion append_flow, independent omitted calls, explicit None, supplied list identity and content, invalid type and sNaN. 7: exact broken assignment produces UnboundLocalError; adjusted_rate(.05,.01)=.06, no caller mutation. 10: exact local Decimal rebind and caller-owned list mutation. Primary answer prose expanded without changing the executable companion or increasing historical exercise counts.

## Runnable evidence

From Book 1:

```sh
python qa/authenticity-ch03-04-06/check_returns_scope.py chapter-03
python qa/ch03-claim-review-2026-12-21/check_fences.py chapter-03
python qa/ch03-claim-review-2026-12-21/run_native.py chapter-03 /tmp/ch03-scope-native
python qa/authenticity-ch03-01-03/check_render.py . qa/authenticity-ch03-04-06/render-blobs.tsv
```

CPython 3.12.16 on Linux; standard library for execution. [First baseline](baseline.log): 239/247; [first candidate](first-candidate.log): 247/247. [Strengthened baseline](baseline-strengthened.log): 242/254, twelve failed predicates (not twelve defects); [final](final.log) 254/254. Strengthening removes a redundant truthiness predicate and adds eight underflow/legitimate-zero predicates. All 48 selected section listings (15+14+19) execute in their stated section order with standalone labs isolated; exact project and companion modules add two distinct listings, giving 50 source executions. Supplemental AST variants and conceptual reviews are separately labeled. Full chapter [native summary](native-summary.log), [results](native-results.json), [all logs](native-all.log): 15 groups, 31 existing unit methods, 21 doctests, nine standalone labs, one project demonstration, 15 compilations; all pass. [Fence baseline](fences-baseline.json), [final](fences-final.json): 128 compiled both; 125 unchanged, three lab fences changed, no added/removed ordinal. No new native methods counted.

[Sampled expression screen](overlap.jsonl) using the [prior screen](../authenticity-ch02-01-04/screen_overlap.py): seven retrieved excerpts, twelve prose comparisons, zero shared eight-word sequences in screened sample. Headings, tables, code, reference tails, broader corpus and companion prose not screened; no originality or rights assurance. Retains hashes and counts, not external passages. No external figures or datasets in these sections.

Static GFM chapter render: see [results](render.log) and [manifest](render-blobs.tsv). All 18 chapter documents, 390 headings/IDs, 15 display and six inline math nodes, 205 nonmath code blocks, 30 tables, and inspected local links have zero defined findings. This does not replace browser visual proof.

Next: 3.7–3.8 (type hints and docstrings), their corresponding section exercises and chapter-wide answers 8–9; then 3.9–3.15 and remaining chapters/companions. Inventory 32/322 numbered sections, 2/8 completed scoped companions, 8/20 Chapter 3 chapter-wide answers and 25/88 chapter short exercise prompts covered in this manual detailed pass. Counts are inventory, not completion percentages or certification. F28/external review explicitly deferred; F32/F209/F256, author rights, refreshed whole-book proof and final publication acceptance remain open.
