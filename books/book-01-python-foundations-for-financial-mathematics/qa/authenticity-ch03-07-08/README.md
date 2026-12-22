# Book 1 — Detailed authenticity: Sections 3.7–3.8 and chapter-wide answers 8–9

Date: 2026-12-22. Baseline main `806e6195c55b923efca213cf3de11889f1cd7fe6`. [Source blob identities](source-blobs.tsv), [exercise digests](exercise-digests.tsv), [authenticity tracker](../AUTHENTICITY-TRACKER.md). Scope: both entire numbered sections, their 18 existing short prompts, and two existing primary answers. Historical evidence is not replaced.

| Finding | Corrected scoped behavior |
|---|---|
| F292 — typed lab numerical guard | With a restricted Decimal exponent range and disabled traps, the exact original lab returned infinity, zeroed factors/powers and positive amounts rounded to zero. Align with guarded Sections 3.4–3.6: require positive finite factors and accumulated growth, reject unusable output; valid zero principal and exact validated zero horizon still work. |
| F293 — Literal timing and input semantics | A non-string object implementing equality was previously accepted as timing. Require exact str, then restrict the value; clarify trusted inputs, matching observation periods, signed cash flows, tuple gain assumptions and nontrapping context scope. |
| F294 — documented numeric contract | Repair the same nontrapping factor/output defect in 3.8; specify exact Decimal/int (excluding subclasses), ValueError for unusable arithmetic results, propagating trapped exceptions, context flags and finite rounding limits. Verify silent import, executable examples, intentionally failing expected value and passing prose-only drift. |
| F295 — exercise answers and evidence/status scope | Strengthen answers 8–9 with explicit type/financial distinctions and the actual project fixed context, including its ArithmeticError guards and caller-state preservation. Review all short prompts, modernize source links, qualify publication/rights language. Current strict mypy rerun blocked, explicitly recorded separately from runtime. |

## Independent derivations and source support

For one principal p at period 0 and constant effective periodic rate r, with no intervening flows, p times the product of n factors (1+r) yields p(1+r)^n. 1000 at 5% for two periods gives 1102.50, and at -10% for one period gives 900. 2000 at 4% for three periods gives 2249.728. The test oracle uses Fraction rather than the Decimal function; tolerance max(1, |expected|) × 10^-25 only for selected 28-digit fixtures. A single end-period contribution C gives B(1+r)+C; beginning gives (B+C)(1+r); difference Cr (exact arithmetic). For B=1000, C=100, r=.05 results are 1150/1155, zero rate both 1100, rate -.10 gives 1000/990. Under restricted precision 3, Emax 2, Emin -2, with traps disabled, 900 × 2² overflows; nearly minus-one rate or small positive factor powers can round to zero, and .0001 × .1 rounds to zero. The revised two teaching labs reject those cases, not every finite error, and preserve legitimate input zero. The active context is not isolated. The project policy is different: time-0 PV of 144 at .2 over two periods = 100; explicit fixed-context oracle verifies caller flags/traps/settings remain unchanged. The project may still underflow to a finite zero result. An extremely small positive accumulated factor with rate consisting of 1001 nines after the negative decimal point and horizon 1000 raises ArithmeticError under that policy.

Technical claims checked against [Python 3.12 typing](https://docs.python.org/3.12/library/typing.html), [collections.abc](https://docs.python.org/3.12/library/collections.abc.html), [mypy getting started](https://mypy.readthedocs.io/en/stable/getting_started.html), [PEP 257](https://peps.python.org/pep-0257/), [doctest](https://docs.python.org/3.12/library/doctest.html), [inspect.getdoc](https://docs.python.org/3.12/library/inspect.html#inspect.getdoc), [optimization options](https://docs.python.org/3.12/using/cmdline.html#cmdoption-OO), [Decimal](https://docs.python.org/3.12/library/decimal.html). Ordinary annotations, aliases and cast do not establish runtime validity, values or units; docstrings are normal leading string literals, absent under -OO, and doctest compares selected observable output. The [OpenStax time-value chapter](https://openstax.org/books/principles-finance/pages/7-3-methods-for-solving-time-value-of-money-problems) supports accumulation/discounting conventions; [annuity timing](https://openstax.org/books/principles-finance/pages/8-2-annuities) illustrates the positive-rate timing difference. The signed-rate relation above is derived independently; same-sign balance examples differ from calculator transaction-sign conventions.

## Existing section exercise records

| Prompt | Verified result or conceptual/supplemental answer |
|---|---|
| 3.7 E1 | Supplemental signed cash flow difference annotated Decimal to Decimal; 20/0/-20, compatible currency and scale. |
| 3.7 E2 | Exact typed lab rejects NaN, sNaN and infinities even at zero horizon under both InvalidOperation trap settings. |
| 3.7 E3 | bool is a subclass of int; exact guarded lab rejects bool and an int subclass. |
| 3.7 E4 | Exact typed target search returns 1, 0, None; accepts list/tuple, rejects generators, text and later invalid items before early match. |
| 3.7 E5 | Exact aliases refer to Decimal; reversed amount/rate call accepts both and returns 50.05 rather than 1050. |
| 3.7 E6 | Exact typed lab rejects string principal and negative horizon, along with fractional/None/too-large horizons. |
| 3.7 E7 | Exact Literal keyword-only timing checks, positive/zero/negative-rate contribution oracles; rejects wrong timing strings and a non-string equality impersonator. |
| 3.7 E8 | Conceptual: compatible currency/scale, periodic-rate convention and finite/domain values are not enforced by ordinary Decimal annotation. |
| 3.7 E9 | Supplemental cast(D, "1000") still returns a str; parsing requires explicit construction and value validation. |
| 3.8 E1 | Draft contract: return ending amount less starting amount in same currency and scale; investment gain interpretation assumes no intervening flows. Exact signed_difference yields -10 for 90 versus 100. |
| 3.8 E2 | Document one effective period, same currency/scale, finite nonnegative balance/contribution, rate greater than -1, keyword timing end (default) or beginning; equations above. Exact 3.7 transition tested and exact 3.5 lab rerun by native verifier. |
| 3.8 E3 | Supplemental doctest against exact lab: zero principal, .05, 10 periods equals zero; independent direct probe also passes. |
| 3.8 E4 | Exact documented lab infinite principal raises ValueError, matching domain documentation. |
| 3.8 E5 | Conceptual: 5% effective monthly differs from effective annual or nominal annual; specify conversion, frequency and horizon units. |
| 3.8 E6 | Supplemental half-even quantization of 1102.505 to exponent -2 gives 1102.50, original unchanged. Document scale, increment, mode, stage and context; display formatting alone is not quantization. |
| 3.8 E7 | Disposable copy false expected Boolean fails doctest, while a prose-only claim of unsupported contributions passes the five examples. Review claims against signature and data flow. |
| 3.8 E8 | Disposable variant cap 12 accepts 12 and rejects 13, illustrating coordinated domain docs, guard/message and boundary tests; canonical cap remains 1000. |
| 3.8 E9 | Conceptual: Decimal annotation expresses intended representation; docstring describes units, timing/domain, state and failure behavior; executable guards/tests enforce only selected behavior. |

Chapter-wide answer 8 distinguishes representation, finite/range, rate-period, Boolean/subclass and units; exact annotation introspection and runtime rejection checked. Answer 9 now describes actual 3.14 fixed policy: exact amount/rate/horizon type, zero-horizon validation, sign/valuation time, compatible units, no quantization or extra flows, fixed context and exact exception classes. Project source executed; known PV, invalid cases, narrow caller context, zero-horizon identity and unusable growth factor checked. No project source or companion Python fence changed.

## Runnable evidence

From Book 1:

```sh
python qa/authenticity-ch03-07-08/check_types_docs.py chapter-03
python qa/ch03-claim-review-2026-12-21/check_fences.py chapter-03
python qa/ch03-claim-review-2026-12-21/run_native.py chapter-03 /tmp/ch03-types-docs-native
python qa/authenticity-ch03-01-03/check_render.py . qa/authenticity-ch03-07-08/render-blobs.tsv
# When mypy is available in an isolated environment:
python qa/authenticity-ch03-07-08/check_static.py chapter-03
```

CPython 3.12.16 Linux, standard library for runtime. [Initial baseline](baseline.log) 181/193, [first candidate](first-candidate.log) 193/193; strengthened with three supplemental doctest/quantization checks: [baseline](baseline-strengthened.log) 184/196, [final](final.log) 196/196. Twelve failed predicates on baseline, not twelve distinct defects. 15 distinct exact source listings (10 from 3.7, four from 3.8, one exact project); 3.7 listing 11 deliberately invalid static fixture only compiled, never executed. The standalone 3.8 file also executed directly, imported silently, and passed five doctests; its short net-flow example supplies one distinct doctest, plus supplemental zero-principal example. Separate subprocess checks and intentional defect copies are recorded; no historical test-method count increase.

[Strict-check runner](check_static.py), [blocked output](static-blocked.log), [isolated installation attempts](static-install.log): mypy unavailable, pinned 2.4.0 and unpinned pip install returned no matching distribution; no checker diagnostics executed. Historical mypy results are not evidence of current source. F295 static follow-up remains OPEN: install mypy in an environment with package availability, run the retained exact extraction/check script, record version and rerun. This does not block other validation.

[Native summary](native-summary.log), [results](native-results.json), [complete logs](native-all.log): 31 existing methods, 21 doctests, nine labs, one project demo and 15 compilations all pass. [Baseline fences](fences-baseline.json), [final fences](fences-final.json): 128 compiled both, 124 unchanged, four changed, none added/removed. [Expression sample](overlap.jsonl) via [prior screen](../authenticity-ch02-01-04/screen_overlap.py): 13 retrieved excerpts, 16 prose comparisons, zero common eight-word sequences in selected sample. Excludes code, tables, headings, references and unscreened companion prose; no originality or rights determination. No external datasets/figures introduced.

[Static render](render.log) and [manifest](render-blobs.tsv) cover 18 Chapter 3 documents. No browser visual acceptance claimed. Scope inventory now 34/322 numbered sections reviewed, 2/8 fully scoped companions, 10/20 Chapter 3 chapter-wide answer records and 43/88 short prompts; static checker pending for 3.7/3.8. Counts are not completion percentages, professional certification or release acceptance. F28/external deferrals, F32/F209/F256, author rights, refreshed whole-book proof and acceptance remain open.

Next: 3.9–3.10 — present/future-value function design and reusable rate/discounting functions, short prompts and chapter-wide answers 11–13, 15–16 as applicable; then 3.11–3.15. Retry F295 when a checker is available.
