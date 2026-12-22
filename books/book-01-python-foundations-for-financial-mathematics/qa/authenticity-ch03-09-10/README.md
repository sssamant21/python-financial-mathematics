# Book 1 — Detailed authenticity: Sections 3.9–3.10 and chapter-wide answers 11–13, 15–16

Date: 2026-12-22. Baseline main `6d198a4530827ffed3e14642d9137a28f5985c0b`. [Source blob identities](source-blobs.tsv), [exercise digests](exercise-digests.tsv), [authenticity tracker](../AUTHENTICITY-TRACKER.md). Scope: two entire numbered sections, their 18 existing short prompts, and five existing chapter-wide primary answers. Historical evidence is retained.

| Finding | Scoped resolution |
|---|---|
| F296 — PV/FV domain and numerical-policy explanation | Exact input types, positive-amount/positive-horizon mathematical direction, finite-context round-trip limits, and explicit permitted finite final underflow versus earlier guarded labs. No code defect observed and no change to numerical policy. |
| F297 — Rate and factor precision | Exact int frequency/horizon and Decimal rates; distinguish mathematical monotonicity from rounded equality and retained rejection of unusable factors. Added independently verified direct-versus-staged discount example at low precision. |
| F298 — Prompt/answer and source/status alignment | Five primary answers now make project calls, convention and error substitutions explicit. Versioned Python references, finance derivation sources and qualified provenance/status record. Current strict mypy rerun blocked; F295 remains open and applies also to these two labs. |

## Independent mathematics and authoritative sources

Under constant effective periodic rate r > -1 and no intervening flows, iterating the one-period multiplication gives F = P(1+r)^n; division solves for P. For 5% twice, 1.1025 = 441/400; 1000 grows to 1102.50 and 1000 due then discounts to 400000/441 (907.029478...); 2000 × (26/25)^3 = 2249.728, and 144/(6/5)^2 = 100. Rate -10% gives 900 and the reciprocal 10/9; at -20%, the PV of 1000 due after one period is 1250. The nominal definition j = m r gives .08/4 = .02; (51/50)^4 - 1 = .08243216. For monthly .01, (101/100)^12 - 1 = .126825030131969720661201. A nominal -2 with four equal periods is algebraically valid at periodic -.5; j <= -m is not. Suitability for actual products is outside scope. The expected-value oracle uses exact Fraction arithmetic rather than reusing the tested Decimal algorithms; max(1, |expected|) × 10^-25 is a selected-fixture tolerance under ordinary 28-digit context only.

In a three-digit half-even context, Emin -2, Emax 2, disabled traps, 8/(1.03)^2 has exact rational value 80000/10609 ≈ 7.54076727. Direct computation uses rounded growth 1.06 and returns 7.55; a rounded reciprocal .943 yields 7.54 on multiplication. Tiny distinct positive rates can produce equal discount factors of 1; nominal division and effective-annual subtraction can lose a tiny rate. The two labs reject invalid inputs before zero horizon and reject unusable factors; Section 3.9 deliberately permits final positive values rounding to finite zero, as documented and actually tested with Underflow flags. Trapped Overflow propagates. The project has its separate fixed context and remains unchanged. No universal accuracy, monotonicity at every precision, signed-amount support or general rate conversion is inferred.

Source claims checked against [Python 3.12 Decimal](https://docs.python.org/3.12/library/decimal.html) (signals/flags/traps, localcontext), [doctest](https://docs.python.org/3.12/library/doctest.html), [function definitions](https://docs.python.org/3.12/reference/compound_stmts.html#function-definitions), [OpenStax 7.2](https://openstax.org/books/principles-finance/pages/7-2-time-value-of-money-tvm-basics), [7.3](https://openstax.org/books/principles-finance/pages/7-3-methods-for-solving-time-value-of-money-problems) and [8.4](https://openstax.org/books/principles-finance/pages/8-4-stated-versus-effective-rates). Calculator transaction sign conventions differ from this same-sign equivalent-amount model. The financial derivations above are independent; the source supports the general relationships and not a guarantee of the library's implementation.

## Short prompt records

| Prompt | Scoped answer / evidence type |
|---|---|
| 3.9 E1 | Exact FV lab: 2000 × 1.04³ = 2249.728, end period 3. |
| 3.9 E2 | Exact PV lab: 2249.728/1.04³ = 2000; rational oracle. |
| 3.9 E3 | Exact PV lab: at -.2, 1250 versus 1000/.9 ≈1111.11 at -.1, both above 1000, holding one-period future receipt fixed. |
| 3.9 E4 | Exact lab rejects fractional horizon and string amount with TypeError; guards also reject subclasses, invalid values and keyword violations. |
| 3.9 E5 | Design only: permit finite signed Decimal cash flows from an explicit investor/borrower perspective; positive factor preserves sign, no silent timing/currency change; choose whether signed zero and finite underflow are accepted; adapt validation and tests. Current exact lab still rejects negatives. |
| 3.9 E6 | Supplemental rational comparison: twelve applications of 12% effective annual rate give 1.12^12, not 1.12. Equivalent effective monthly rate solves (1+r)^12=1.12; dividing annual effective by 12 is also unequal. |
| 3.9 E7 | Supplemental intentionally wrong pair uses (1+2r)^n; inverse round trip passes but FV 1000 at .05 twice is 1210 instead of 1102.50. |
| 3.9 E8 | Exact lab context probes: factor zero/overflow and final nonfinite raise ArithmeticError with traps disabled; final finite zero allowed with Underflow flag; trapped Overflow propagates; full caller state restored by localcontext. |
| 3.9 E9 | Supplemental display vs quantization: 2.345 displays 2.34 at half-even, original ×2 is 4.690 while cent-quantized ×2 is 4.68. Separate business rounding policy. |
| 3.10 E1 | Exact nominal conversion: .08/4=.02. |
| 3.10 E2 | Exact annual conversion: (51/50)^4−1=.08243216. |
| 3.10 E3 | Exact factor: 1/(5/4)=4/5=.8; exact 125 discounting to 100. |
| 3.10 E4 | Exact factor lab: supported -.1 gives reciprocal 10/9 >1 at positive horizon; close with ordinary-context tolerance. |
| 3.10 E5 | Exact functions reject bool horizon, fractional frequency and infinite rates; invalid rates rejected at zero horizon. |
| 3.10 E6 | Conceptual distinction: equivalent periodic r=(1+R)^(1/m)−1, not R/m; the latter only applies to nominal quotation j. Supplemental .01 monthly comparison above. |
| 3.10 E7 | Exact source functions plus supplemental staging: direct 7.55 vs 7.54 for 8, .03, two periods at three-digit precision; rational expectation above. |
| 3.10 E8 | Conceptual spec only: exact finite Decimal effective annual R > −1, exact int frequency in 1..366, real positive root, no fees; define precision/inexact, cancellation, trap and unusable-rate handling plus known-value and reconstruction tests before implementation. Not implemented in this lab. |
| 3.10 E9 | Exact restrictive-context probes: rounded zero/overflow factor, reciprocal overflow, annual rate rounding to −1, implied periodic rate rounding to −1; explicit tiny-rate loss allowed; context restored. |

Chapter-wide answers 11–13, 15–16: original numbers and exception categories verified; primary answer text expanded with project import/calls, direction and one-input-at-a-time rejection cases. Exact project functions executed for these numerical fixtures and four invalid-input cases; exact companion module passed seven existing methods. No answer 14 or 17–20 detailed review claimed in this batch.

## Reproduction and scope

From Book 1:

```sh
python qa/authenticity-ch03-09-10/check_valuation_rates.py chapter-03
python qa/ch03-claim-review-2026-12-21/check_fences.py chapter-03
python qa/ch03-claim-review-2026-12-21/run_native.py chapter-03 /tmp/ch03-valuation-rates-native
python qa/authenticity-ch03-01-03/check_render.py . qa/authenticity-ch03-09-10/render-blobs.tsv
python qa/authenticity-ch03-09-10/check_static.py chapter-03
```

CPython 3.12.16 Linux. [Initial baseline](baseline.log) 247/247; [strengthened baseline](baseline-strengthened.log) and [final](final.log) 257/257 predicates. Five distinct exact source listings (3.9 lab, both 3.10 listings, project library, companion test module); both direct scripts produced exact expected output, both imported silently; deliberate incorrect inverse pair is a supplemental illustration, not an original-source failure. No baseline runtime defect observed, so no code fence changed. [Native summary](native-summary.log), [results](native-results.json), [complete logs](native-all.log): 31 existing methods, 21 doctests, nine standalone labs, one project demo and 15 compilations pass. [Baseline fences](fences-baseline.json), [final fences](fences-final.json) 128 compiled, all unchanged. [Static-blocked output](static-blocked.log) and [runner](check_static.py): no mypy module available; original F295 pinned/unpinned package resolution failure remains documented. No static diagnostics executed or passed.

[Expression sample](overlap.jsonl), using [prior screen](../authenticity-ch02-01-04/screen_overlap.py): seven retrieved excerpts, ten manuscript comparisons, zero shared eight-word sequences in selected prose sample. No external excerpts persisted, no originality, authorship or rights determination. No external code/data/figures added. [Static render](render.log), [manifest](render-blobs.tsv): 18 Chapter 3 documents, static render and local-link checks only; browser visual and supported-platform acceptance remain open.

Scope inventory: 36/322 numbered sections reviewed, 2/8 fully scoped companions, 15/20 Chapter 3 chapter-wide answer records, 61/88 short prompts. These counts are not completion percentages, certification, or publication approval; no historical method/workflow/formal exercise totals increase. F28/external deferrals, broader F32/F209/F256, rights, current whole-book proof, F295 static checks and final acceptance remain open.

Next: 3.11–3.12, their short prompts and applicable chapter-wide answers (14, 17 and 19 as applicable), then 3.13–3.15 and remaining answers. Retry static checker when available.
