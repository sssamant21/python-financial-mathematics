# Book 1 — Detailed authenticity: Section 4.7

Date: 2026-12-22. Baseline main `1ddf482dcde18ff25b10e03a25dc8a7594ee87f9`. Scope: complete Section 4.7, six Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F319 — Exact list/dict/key contract | Baseline accepts subclass containers: hidden iteration conceals bad positions, mutation appends an unsupplied position, overridden dictionary lookup substitutes a quantity. A str subclass and non-string key with equal hash/equality impersonate a field; unrelated integer fields raise domain instead of representation errors. Require exact types before iteration, field set comparison and lookup. Retain seven native methods, extending the existing tests. |
| F320 — Selection, identity, scope and context qualifications | Clarify active means positive quantity only; lookup absence cannot distinguish a zero record from a missing ID. Explicitly distinguish this section's padded-ID rejection from 4.6, retain case and internal whitespace, discuss duplicate source fields lost before a dict is constructed, signed zero and stable-source assumptions, comprehension target scope and numerical context. Recheck official sources and qualify historical validation, provenance and rights. |

## Source support and independent checks

Python 3.12 [list comprehensions and nested clauses](https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions), [expression displays](https://docs.python.org/3.12/reference/expressions.html#displays-for-lists-sets-and-dictionaries), [dictionary behavior](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict), [copy](https://docs.python.org/3.12/library/copy.html), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type), and [finite Decimal classification](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) support the language behavior, not actual portfolio accounting or valuation correctness.

An independent ordinary-loop oracle verifies 916 combinations of lengths zero through three over ordered distinct IDs A, a, B and quantity strings 0, -0.000, 0.25, 1e10000, 1e-10000. It checks selected rows, lookup and both insertion orders, fresh distinct mutable containers, original immutable scalar identities, source fingerprints, no cross-call mutation, and empty results. Additional checks exercise duplicate IDs even among zero positions, invalid later rows, missing/extra fields, scalar subclasses, blank/padded and valid internal-whitespace IDs, negative/nonfinite quantities, plain and overriding container subclasses, equal-key impersonation and integer field keys. Eight new representation predicates fail on baseline; the ordinary valid grid already passes. The revised lab rejects unsupported representations before overridden behavior. This is a bounded instructional contract, not a general object sandbox or concurrency guarantee.

Seven native methods pass together, individually and with caller Decimal precision 2, exponent limits ±2, all flags and traps enabled. Selected extreme/signed-zero and invalid values pass independent checks without context alteration. No quantity arithmetic, rounding, currency conversion, market valuation, or investment decision is implemented.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Explicit append loop with q > 0 matches the original comprehension and traversal order. Executed. |
| 2 | Active identifiers from the sample returned rows: BOND-A, ETF-B. Executed. |
| 3 | Include zeros in both output views using >= 0 in both selections; keep nonnegative validation and duplicate checks. An exercise-only variant of the exact function is executed with signed zero, positive quantity, zero, empty input and duplicate rejection. Not the primary lab contract. |
| 4 | Dict construction retains only the last value for one key; comparing lengths can flag loss but cannot reconstruct the overwritten quantity. Executed collision example. |
| 5 | A and a remain distinct; uppercase normalization creates a potential collision and must reject or resolve duplicates under a specified policy before building the dictionary. Executed. |
| 6 | Supplemental tagged schema requires exact list of exact string tags; projecting validated primary fields and copying each tags list prevents source and peer mutation for this known immutable-member schema. Shallow alias observed; copy and invalid-tag checks executed. Not a new primary API. |
| 7 | Supplemental grouped example keys by (portfolio_id, instrument_id), rejecting duplicated portfolio groups or duplicate IDs within a portfolio (including zero). Same instrument across portfolios tested. Illustrative API uses known grouped pairs, not a general multi-portfolio parser, and does not preserve empty parents in output. |
| 8 | A final padded-ID row with zero quantity must be rejected even though selection would exclude it; added native and independent checks. |
| 9 | Design/explanation: duplicate detection requires explicit seen-state updates; indexed errors require full traversal. Separating validation from two pure result comprehensions avoids hidden side effects and makes invariant review easier. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-07/check_review.py chapter-04/4.07-list-and-dictionary-comprehensions.md
    python qa/authenticity-ch04-07/check_render.py . qa/authenticity-ch04-07/render-blobs.tsv
    python qa/authenticity-ch04-07/check_static.py chapter-04/4.07-list-and-dictionary-comprehensions.md

[Baseline](baseline.log): 987/995; [final](final.log): 995/995 including 916 bounded oracle cases. Six exact Python fences compile; five introductory examples unchanged and executed in order; one lab revised. Seven existing native methods run together, individually and under restrictive caller context. [Actual script invocation](native.log) follows manuscript command. Supplemental predicates and exercise variants are not additional historical native methods or production features. Logs identify CPython and platform.

[Expression sample](overlap.jsonl): seven retrieved official excerpts compared with non-fenced prose before references; zero shared eight-word sequences, external excerpts not retained. Limited comparison only, not independently certified originality, author provenance, distribution rights or release acceptance.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv), [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable, no current strict diagnostics executed (F295 open). Historical strict result remains historical.

Inventory: 48/322 numbered sections, 3/8 fully scoped companions, 7/14 Chapter 4 sections, 63 reviewed short Section 4.1–4.7 prompts. No new chapter-wide answers or historical method/workflow counts. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, renewed whole-book proof and final release acceptance remain open. Next 4.8 — Sorting and Filtering Financial Records.
