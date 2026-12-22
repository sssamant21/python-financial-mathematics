# Book 1 — Detailed authenticity: Section 4.6

Date: 2026-12-22. Baseline main `cf204f9bab89117a1b9cdbe1caed17ba958aa44b`. Scope: complete Section 4.6, four Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F317 — Exact nested representation and field-key contract | Baseline accepts dict/list subclasses at portfolio, positions and inner record levels; custom lookup substitutes reporting currency or quantity, custom iteration hides invalid entries or appends unprovided entries. A str subclass or equal custom non-string key can impersonate schema field names; unrelated integer keys are rejected as a domain rather than representation error. Require exact built-in dict/list containers and exact str keys before set comparison and lookup. Existing six native methods retained and extended. |
| F318 — Identity, ownership, Decimal and source qualifications | Explain sequential example dependency, exact whitespace/case-sensitive identity, duplicate source fields already lost at dictionary construction, signed zero retention, stable input and trusted ingestion. Clarify no valuation/conversion, no concurrent snapshot or transaction guarantee, and no caller context modification. Recheck versioned references and qualify historical status, provenance and rights. |

## Source support and independent checks

Python 3.12 [data structures](https://docs.python.org/3.12/tutorial/datastructures.html), [sequence operations](https://docs.python.org/3.12/library/stdtypes.html#common-sequence-operations), [copy](https://docs.python.org/3.12/library/copy.html), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type), [Decimal.is_finite](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) and [unittest](https://docs.python.org/3.12/library/unittest.html) support shape/traversal, shared references, runtime representations, finite classification and tests. These establish Python semantics, not actual portfolio holdings correctness or production valuation certification.

The independent harness checks both currencies, empty and nonempty portfolios, exact identity, position order, case-distinct and whitespace-bearing IDs, zero, signed zero, fractional and extreme finite quantities. Expected flat row values are separately constructed; output outer and inner containers are fresh (including repeated calls), exact scalar references retained, and output mutation does not modify source. Invalid later records, missing and extra fields, unsupported containers and scalars including subclasses, duplicate identical/conflicting/nonadjacent IDs, blank IDs, invalid currencies and negative/nonfinite Decimal values are rejected. The baseline fails 13 explicit new representation-contract probes (seven container and six field-key checks), including hidden/mutating list iterators, substituting dict lookups, ordinary subclasses, equal-key impersonation and integer keys. The corrected lab refuses unsupported types before invoking overridden access/iteration or comparing field keys. Source fingerprints confirm no mutation on supported invalid input; both normal and constrained numerical state are tested. Under precision 2, exponent range ±2, all Decimal flags and traps enabled, six native methods and selected extreme/signed-zero and invalid quantity probes pass without altering context. This is a bounded instructional review, not a general arbitrary-object security or concurrent snapshot guarantee.

No pricing, aggregation, lot-size validation, short selling, FX conversion or market valuation is performed; common USD/EUR reporting labels do not imply trading currency or conversion. Flat output cannot represent empty parent identity by itself.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Design only: portfolio( portfolio_id, reporting_currency, accounts ); account( account_id, positions ); position( instrument_id, quantity ). Define each required field, container type, identity scope, reporting units and ownership. No new account-level lab API. |
| 2 | Missing mandatory positions raises ValueError, explicit empty list yields no flat rows. Executed. |
| 3 | Missing inner instrument_id on a later record raises ValueError; added native and supplemental cases. |
| 4 | Outer shallow copy has a different dictionary but shares its positions list. Executed. |
| 5 | Repetition of a position reference shares mutations; deep copy of the repeated graph retains aliasing inside the copy. Executed. |
| 6 | Proposed composite identity (portfolio_id, instrument_id, lot_id) within a defined source namespace; include account or source namespace if needed. Two lot IDs coexist in supplemental demonstration. No lot-level implementation. |
| 7 | Preserve a separate parent table with portfolio_id and currency or explicitly return parent metadata alongside flat rows; empty portfolio produces zero rows, parent metadata remains in the original source. Demonstrated. |
| 8 | A proposed mutable tag list with nested dictionaries needs explicit schema validation and ownership; shallow copies share descendants. Executed demonstration. Reconstruct supported descendants or use a deliberately immutable representation; no tag-level implementation. |
| 9 | Design only: instrument/price identity, quantity and price unit, instrument conventions/multiplier, price source and valuation timestamp, trading/reporting currencies, approved FX quote orientation and as-of rate when needed, precision/rounding and missing/stale-price rules. No valuation introduced. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-06/check_review.py chapter-04/4.06-nested-financial-structures.md
    python qa/authenticity-ch04-06/check_render.py . qa/authenticity-ch04-06/render-blobs.tsv
    python qa/authenticity-ch04-06/check_static.py chapter-04/4.06-nested-financial-structures.md

[Baseline](baseline.log): 93/106; [final](final.log): 106/106. Four exact Python fences compile; three introductory listings unchanged and run in order, one lab listing revised. Six native methods run together, individually and under restrictive caller context; [actual native module execution](native.log) passes. Supplemental predicates do not add historical native test methods. Logs identify CPython version and platform.

[Expression sample](overlap.jsonl): seven retrieved official excerpts compared to non-fenced prose before references, zero common eight-word sequences; external excerpts not retained. Limited comparison only, not an originality, distribution-rights, author provenance or independent acceptance determination.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv), [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable; no current strict diagnostics executed (F295 open). Historical checker result remains historical.

Inventory: 47/322 numbered sections, 3/8 fully scoped companions, 6/14 Chapter 4 sections, 54 reviewed short Section 4.1–4.6 prompts. No new chapter-wide answers or historical method/workflow counters. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, renewed whole-book proof and final release acceptance remain open. Next 4.7 — List and Dictionary Comprehensions.
