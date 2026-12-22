# Book 1 — Detailed authenticity: Section 4.4

Date: 2026-12-22. Baseline main `36804f531ef92cddff580d6ebb733c6cb0faca70`. Scope: complete Section 4.4, six exact Python listings including the lab, and nine short prompts. Chapter-wide answers remain pending separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F313 — Exact container and field-key boundary | Baseline uses subclass-inclusive list/dict checks and set equality before key type validation. List overrides can hide invalid rows or append records, dict override can replace amounts, and a str subclass or equivalent non-string field name can pass the required field-name check. Require exact list, exact dict and exact str keys before iteration/lookup/set equality. Preserve duplicate-ID policy, exact scalar checks and valid inputs. Extend existing native methods without adding historical method count. |
| F314 — Identity, currency, ownership and reference qualifications | Specify example dependencies, duplicate source-field collapse before construction, absent-key del behavior, exact case/whitespace policy, metadata vs real currency conversion, stable source and retained signed zero. Verify case-distinct IDs and differing-payload duplicates; clarify no arithmetic or persistent transaction. Recheck versioned official sources and qualify historical validation and independent rights/release status. |

## Source support and independent verification

Python 3.12 [dictionaries](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries), [mapping operations](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict), and [view objects](https://docs.python.org/3.12/library/stdtypes.html#dictionary-view-objects) support keyed lookup, duplicate equal-key replacement, insertion order, view changes and equality semantics. [type](https://docs.python.org/3.12/library/functions.html#type) and [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance) support exact versus subclass-inclusive representation checks. [Decimal finite classification](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) supports finite amount validation. [Copying](https://docs.python.org/3.12/library/copy.html) supports shallow-copy ownership limits, [unittest](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises) supports exception assertions, and [TypedDict](https://docs.python.org/3.12/library/typing.html#typing.TypedDict) distinguishes static field types and runtime checks. These references support Python semantics, not an assertion of actual payment or market-data correctness.

The original lab accepts plain list/dict subclasses. A list override returns only a replacement valid record while underlying data holds an invalid row; another inserts a new payment during iteration. A dict override returns a different amount during field access. A field-name str subclass and a custom non-string key with the same hash/equality as "amount" pass schema comparison; an unrelated integer key raises ValueError instead of the representation TypeError. The corrected validator refuses unsupported containers and key representations before those custom methods run. These observed probes are scoped, not a security sandbox or a concurrent-update guarantee.

Independent expected-ID order and exact source field identities are checked for valid records, case-distinct IDs, whitespace-bearing IDs, zero, negative zero, signed amounts and extreme finite magnitudes. Output outer/inner mutable dictionaries are distinct; replacing values and clearing output does not edit source. Duplicate rejection covers identical records, conflicting same-ID amounts/currencies, and nonadjacent duplicates, preserving sources. Key-presence and absent/explicit-None/zero distinction, numeric/Boolean equal keys, dynamic views, reinsertion order, and duplicate source-field loss are independently demonstrated. Finite Decimal objects are passed without any arithmetic or quantization; constrained caller context (precision 2, exponent limits ±2, all flags and traps enabled) retains state and identity across native tests and selected success/failure checks. No actual FX conversion or valuation is performed.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | For sample payment, "currency" is a key, "USD" is not a key but is in values. Exact intro and supplemental check. |
| 2 | Missing mandatory amount indexing raises KeyError. get defaults to None, which can also be stored explicitly; use membership or unique sentinel. Explicit Decimal zero is a valid known observation. Executed. |
| 3 | Change currency USD to EUR on a copy: the original Decimal amount object remains unchanged. An actual conversion needs approved rate/quote direction, source and as-of, unit/scale and rounding/valuation policy. No conversion implemented. |
| 4 | Ordinary assignment of second P001 overwrites first; index_payments rejects same ID regardless of identical or different valid payload. Both behaviors executed. |
| 5 | Added a native case checking P001 and p001 both retained in order; supplemental checks preserve whitespace-bearing IDs too. No normalization. |
| 6 | Proposed compound identity (source_system, payment_id) where ID namespace is source-scoped; retain explicit version/snapshot if appropriate. Supplemental lookup distinguishes the same payment ID across two source namespaces. Not an extension of the primary lab. |
| 7 | Adding mutable notes means shallow copying the record still shares the notes list; mutating it changes the source. Executed, no new nested API. |
| 8 | A,B,C inserted in that order; update B retains position; delete then reinsert B yields A,C,B. Live view reflects changes, materialized prior scalar item list does not. Executed. |
| 9 | Design only: retain immutable original event ID and version, use an explicit monotonic revision or known effective/as-of policy, validate new payload; reject conflicting same-revision data and keep auditable prior snapshot. No implicit overwrite; primary duplicate-rejection contract unchanged. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-04/check_review.py chapter-04/4.04-dictionaries.md
    python qa/authenticity-ch04-04/check_render.py . qa/authenticity-ch04-04/render-blobs.tsv
    python qa/authenticity-ch04-04/check_static.py chapter-04/4.04-dictionaries.md

CPython 3.12.16 Linux. [Baseline](baseline.log) **122/134** (12 failed boundary predicates) vs [final](final.log) **134/134**. Six exact Python fences compile, all five introductory listings run in order and remain unchanged, one lab listing revised. Existing six native methods pass together, individually and under restrictive caller context; [actual native module run](native.log) passes. Supplemental checks do not constitute additional historical native methods or exhaustive model certification.

[Expression sample](overlap.jsonl): nine retrieved official excerpts compared to non-fenced prose before references; no common eight-word sequences observed. External excerpts not retained. Limited sample, not an originality, provenance, distribution-rights or independent acceptance finding.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv). [Static checker](check_static.py), [blocked output](static-blocked.log): mypy unavailable, no current diagnostics executed (F295 open). Historical strict results remain historical evidence only.

Inventory: **45/322** numbered sections, 3/8 fully scoped companions, 4/14 Chapter 4 sections and 36 reviewed short Section 4.1–4.4 prompts; no new chapter-wide answers or historical method/workflow count. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, renewed whole-book proof and final release acceptance remain open. Next 4.5 — Sets.
