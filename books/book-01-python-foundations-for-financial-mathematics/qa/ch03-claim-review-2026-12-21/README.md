# Chapter 3 selected claims, numerical contracts and static rendering

Review date: 2026-12-21. Baseline current main: `2015c640ad78b383a43f334f2a3957d717fffc4a`. [Baseline blob manifest](baseline-blobs.tsv) pins 22 fetched files (17 chapter markdown files, two trackers, release scope and historic runtime driver/evidence index). Every local baseline blob was independently Git-hashed before review. This is a scoped author-side verification, not independent sign-off.

## Findings and corrections

| Finding | Baseline / correction |
| --- | --- |
| F234 | Six tests across 3.10 and 3.11 showed that unary minus on Decimal frequency rounds the domain threshold in precision 1. With monthly frequency, j=-10.5 is valid (j/12=-0.875, rounded down to -0.8); -12 and -12.1 violate j>-12 even if the context rounds -12 to -20. Construct Decimal from the negative integer instead; 3.14 uses the same exact comparison. Rounded division remains governed by the declared context and separately guarded. |
| F235 | Four unsupported containers in 3.7 silently produced None (including a one-shot iterator consumed by validation); require a non-text Sequence, snapshot it, validate every observation before search. List and tuple controls and invalid trailing observation checked. |
| F236 | 38 scalar representation predicates showed subclass acceptance, including overridden comparison admitting a negative principal. The complete guarded listings in 3.4–3.12 (except 3.13), 3.14 and the 3.15 companion now require exact validated scalar types. Illustrative fragments and unrelated list mutation demonstrations remain unchanged. This is a representation policy for these teaching contracts, not arbitrary-object isolation. |
| F237 | 13 zero-horizon predicates failed: low-precision multiplication/division rounded amounts, and an irrelevant huge rate overflowed during growth computation. Validate first, return exact amount or factor at zero horizon; nominal composition still converts its quotation before returning the amount. Positive-horizon arithmetic and rounding remain subject to the documented context. |
| F238 | 3.3 had three top-level headings in the rendered document. Demoted References and Closing Principle; added directly navigable primary Python reference links to 3.1–3.3 and Sequence reference to 3.7. |

## Runnable evidence

- [Native driver](run_native.py), copied from historical Chapter 3 runtime review: 15 source groups; nine standalone labs, three snippet groups, 21 doctest examples, 31 existing unittest methods (12+12+7), project demonstration and 15 compilation commands. [Baseline summaries](native-before-summary.log), [initial actual logs](native-before-all.log), [baseline source hashes](native-before-results.json); [final summary](native-final-summary.log), [final actual logs](native-final-all.log), [final source hashes](native-final-results.json). All native operations passed before and after.
- [Supplemental checker](check_contracts.py) executes exact selected source fences directly, not reimplemented financial functions. Independent Fraction oracles use exact rational (1+r)^n, reciprocal, amount multiplication/division and j/m, plus independently specified boundary results. Oracle comparisons use an 80-digit local context, mixed absolute/relative 1e-25 tolerance for active-context cases and 1e-37 for fixed-policy cases. The initial harness run incorrectly inherited Inexact trap in its oracle; [retained](contracts-before-harness.log). Corrected harness (with additional PV cases) produced [207/268 pass, 61 failures on baseline](contracts-before.log) and [268/268 pass after corrections](contracts-final.log). These are supplemental predicates, not new historical unit methods/workflows/exercise records.
- [All Python fence compilation](check_fences.py): 128 exact fences compiled before and after; [baseline hashes](fences-before.json), [final hashes](fences-final.json). Isolated prose fragments are compiled only, not assumed standalone executions.
- [Static render checker](check_render.py): Pandoc GFM AST and HTML, headings/IDs/table structure, verbatim nonmath fences, math AST, link target identities and basic active markup. [First run](render-before-incomplete.log) included false mismatches for GitHub dollar/backtick math; normalized delimiters and [baseline rerun](render-before.log) isolated the real H1 problem. [Final render](render-final.log) checks all 17 chapter documents, including the companion and chapter index. No browser, MathJax visual rasterization or remote link sweep. [Candidate render manifest](render-blobs.tsv) pins rendered sources and local link targets (the evidence README itself is included).

Reproduce from a checkout at the baseline revision or the corrected revision, with Python 3 and (for rendering) Pandoc and lxml installed:

```bash
cd books/book-01-python-foundations-for-financial-mathematics
q=qa/ch03-claim-review-2026-12-21
python "$q/run_native.py" chapter-03 /tmp/book1-ch03-new-native
python "$q/check_contracts.py" chapter-03
python "$q/check_fences.py" chapter-03
python "$q/check_render.py" . "$q/render-blobs.tsv"
```

Use a new native output directory on every run. For baseline replay, obtain the checkers from the corrected tree and point them at the baseline chapter; use baseline-blobs.tsv for baseline render. These are expected to fail at the listed baseline defects.

## Selected reference and answer alignment

- Python [function definitions and defaults](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions): parameter binding, default evaluation at definition, explicit input functions and keyword-only signatures (3.1–3.6). Native snippets and lab runs check return values, printing, defaults, state and scope. Finance timeline and beginning/end payments independently derived: 100×1.05+20=125; (100+20)×1.05=126.
- [Typing](https://docs.python.org/3.12/library/typing.html) and [abstract container interfaces](https://docs.python.org/3.12/library/collections.abc.html): annotations do not enforce runtime contracts; the selected target search is intentionally a sequence rather than any iterable (3.7).
- [Decimal arithmetic](https://docs.python.org/3.12/library/decimal.html): precision applies to arithmetic including unary minus, while Decimal construction from integers is exact; context-isolated calculations and signal policies (3.8–3.12, 3.14). The independent Fraction oracle and context snapshot cover selected explicit contracts, including active and fixed context distinction, not every possible Decimal signal or rate/exponent.
- [doctest](https://docs.python.org/3.12/library/doctest.html) and [unittest](https://docs.python.org/3.12/library/unittest.html): selected executable documentation, assertions, independent expected outcomes and named suite execution (3.8, 3.13–3.15). The existing 20 answer records, 88 section-exercise records, 10 lab-step records and six extension records remain separate. Checked changed contract alignment with answers 6, 8, 14, 16, 17 and 20; their expectations remain valid (quarterly rate .02, EAR .08243216, 104.04/1.02²=100, one-month factor 1.01; exact zero horizon now explicitly enforced). No new answer or workflow count.

Selected official implementation documentation was consulted; original instructional synthesis, comprehensive claim verification, full copyright clearance, supported-platform testing, external review and release acceptance are not established by this batch. F28 platform / external review remain deferred under RELEASE-SCOPE; broader F32 remains open. V14 remains in progress. Next: Chapter 2 selected claims, current source/static render and remaining publication-readiness reconciliation.
