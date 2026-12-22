# Book 1 — Detailed authenticity: Section 4.3

Date: 2026-12-22. Baseline main `5254cea5fe92387f4a429ff48d03f635bca67d31`. Scope: entire Section 4.3, all six exact Python listings including the lab, and nine short exercise prompts. Chapter-wide answers remain pending separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F311 — Exact container, shape and positional representation | Baseline uses isinstance for list and tuple, accepting subclasses that may hide invalid later rows, mutate a list, replace a period/amount during unpacking or lie about tuple length. Require exact list and exact two-item tuple before iteration or shape/unpacking operations. Preserve exact scalar checks and valid-input behavior. Extend existing six native methods with container/scalar subclass, period endpoints, and signaling NaN checks. |
| F312 — Positional, arithmetic and ownership qualifications | Clarify introductory example dependencies, point-in-time origin/period meaning, active-context illustrative gain rather than rate or valuation, hashability/identity limitations, zero treatment and stable input requirement. Pin references; distinguish historical and current verification and independent rights/release status. No new primary API. |

## Source support and independent verification

Python 3.12 [tuples](https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences) and [immutable sequences](https://docs.python.org/3.12/library/stdtypes.html#immutable-sequence-types) support packing, sequence properties and mutable children; [assignment](https://docs.python.org/3.12/reference/simple_stmts.html#assignment-statements) supports target binding and unpacking shape; [type](https://docs.python.org/3.12/library/functions.html#type) and [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance) distinguish exact type and subclass-inclusive testing. [Decimal context](https://docs.python.org/3.12/library/decimal.html#context-objects) and [finite classification](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) support separate arithmetic and finite-input checks. [Hashable](https://docs.python.org/3.12/glossary.html#term-hashable) supports compound-key requirements and equality/hash relationship; [unittest](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises) supports native exception checks. No real financial product, prices or external transaction data involved.

Baseline accepts plain list and tuple subclasses plus overridden iterator cases. Selected list override conceals invalid late row, a mutating variant appends to source, tuple override replaces invalid period and amount with valid-looking values, and a tuple subclass with three underlying fields claims length two and yields only two replacement objects. Original behavior is observed, not inferred; the final function rejects before overridden methods execute. Exact scalar validation continues to reject bool, int subclasses, nonfinite Decimal and wrong types. No guarantee against arbitrary code execution outside the validator or concurrent mutation.

The independent oracle uses each exact finite Decimal's sign/coefficient tuple instead of comparison to zero, checking original amount identities and period/order/multiplicity, including equal receipts on period 3 and unsorted periods. Tested extreme finite signed magnitudes, signed zero, and endpoints 0 and 1000. Fresh exact lists and rebuilt tuple entries do not share mutable containers with source; immutable scalar identities can safely be retained. Six native methods plus selected positive/invalid cases pass with constrained caller precision and exponent range, all traps and flags enabled, preserving caller state and identity. The introductory amount_and_gain remains deliberately active-context arithmetic: exact rational expected gains for 1000→1100 (100), 1000→900 (−100), 1000→1000 (0), and 10.25→10.125 (−0.125) compared to ordinary-context result. Under precision 2, ROUND_DOWN, 1000→1123.456 gives rounded 120 and sets Inexact; the example's assumption and distinction from no-arithmetic selection are explicit. It computes an amount difference, not a percentage return.

## Nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Empty () and singleton (Decimal("100"),) have lengths 0 and 1; omitting the comma around one value leaves a Decimal. Exact listing and independent probe. |
| 2 | A supplied (3, Decimal("400")) unpacks into period 3 and amount 400. Under the stated timeline this is a receipt at end of matching period 3, not necessarily three years or any known calendar date. Executed. |
| 3 | Unpacking one or three values into two names raises ValueError. Both cases executed. |
| 4 | Tuple item assignment raises TypeError; binding another name to a new tuple does not mutate the original. Executed. |
| 5 | Extended existing native period test with valid endpoints 0 and 1000 with positive amounts; independent 1000 case also executed. |
| 6 | Two (3, 400) pairs may be separate economic events. Retain both unless identified by a declared event key/source revision policy; no equality-only deduplication. Executed duplicate retention. |
| 7 | Exact Decimal values are immutable; a tuple holding a mutable dict still shares it. Mutating the child changes what can be read from that tuple. Finite scalar pair usable as dictionary key; dict child not hashable. Executed. |
| 8 | Design proposal (not implemented): exact named fields payment_id, period, amount, currency, payment_date, perspective; require documented dataset ID scope, period origin/unit and date/time convention, finite exact Decimal, allowed currency and sign perspective. Define mapping if both period and date present. Prefer explicit record validation over six ambiguous positions. |
| 9 | A selection of receipt pairs from (0,-1000), (3,400), (1,0), (3,400), (7,100) preserves original periods 3,3,7 and source order. Re-enumerating selected amounts creates wrong positions 0,1,2. Original timing remains conditional on model period definition. Executed. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-03/check_review.py chapter-04/4.03-tuples.md
    python qa/authenticity-ch04-03/check_render.py . qa/authenticity-ch04-03/render-blobs.tsv
    python qa/authenticity-ch04-03/check_static.py chapter-04/4.03-tuples.md

CPython 3.12.16 Linux. [Baseline](baseline.log) **112/122** (10 failed container-subclass predicates) vs [final](final.log) **122/122**. Six exact Python fences compile, five sequential introductory listings unchanged, one lab listing corrected. Six native unittest methods pass together, individually and under restrictive caller context; [full native module run](native.log) passes. Supplemental exercise tests are separate, not new historical native methods or comprehensive certification.

[Expression sample](overlap.jsonl): nine official retrieved excerpts compared to section prose before references with fenced code omitted; no common eight-word sequences observed. External excerpts not retained. Limited sampled screen, not originality, author-provenance, rights or independent acceptance determination.

[Source identities](source-blobs.tsv); [static render](render.log) and [render manifest](render-blobs.tsv) record scoped static checks. [Static checker](check_static.py) [blocked output](static-blocked.log): mypy unavailable, no strict diagnostics executed (F295 open). Historical strict result is retained as historical evidence only.

Inventory: **44/322** numbered sections, 3/8 fully scoped companions, 3/14 Chapter 4 sections and 27 reviewed short Section 4.1–4.3 prompts. No new chapter-wide answer or historical method/workflow count. F28/external deferrals, F32/F209/F256, F295, rights, refreshed whole-book proof and final release acceptance remain open. Next 4.4 — Dictionaries.
