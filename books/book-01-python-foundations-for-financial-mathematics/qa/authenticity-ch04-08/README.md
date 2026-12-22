# Book 1 — Detailed authenticity: Section 4.8

Date: 2026-12-22. Baseline main `9d4b9c94a9bda19dd0f31b0a95b5ae1a3041c25a`. Scope: complete Section 4.8, four Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F321 — Exact report representation and field-key validation | Baseline accepts list and dict subclasses, including an iterator that conceals an invalid row or appends an unsupplied record and a lookup that substitutes market_value. String subclasses and non-string keys with matching equality/hash impersonate field names; unrelated integer fields raise domain rather than representation errors. Require exact list/dict/str field keys before iteration, field-set comparison and lookup. Seven native methods retained and extended. |
| F322 — Sorting, scope, identity and numerical-context qualifications | Specify trusted stable input, caller-supplied observation comparability, exact ID order and representations, first-failure validation, duplicate source fields already overwritten during construction, signed zero and equal scaled Decimal amounts, and no context-dependent rounding. Clarify that reordered identical observations yield identical results, not reproducibility across changing datasets. Define an explicit exercise threshold step. Recheck versioned Python references and qualify historical evidence, provenance and rights. |

## Source support and independent checks

Python 3.12 [Sorting Techniques](https://docs.python.org/3.12/howto/sorting.html), [list types](https://docs.python.org/3.12/library/stdtypes.html#lists), [mapping types](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict), [Decimal.is_finite](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type), and [copy](https://docs.python.org/3.12/library/copy.html) support comparison, stable mixed-direction ordering, exact representations and ownership. They establish Python behavior, not market value, actual portfolio accounting, or investment ranking.

Independent pairwise selection oracle explicitly chooses the best remaining row by amount descending then ID ascending, rather than repeating the lab's two sorting passes. 27,848 cases over ordered distinct IDs A, a, B, lengths zero through three; each position uses one of two currencies and four Decimal amount representations (0, -0.00, 1.00, 2), with both selected currencies and four threshold/limit combinations. Each checks exact report values and order, independent mutable containers and immutable scalar identity, unchanged source fingerprint and repeat-call isolation. Additional cases include full sample permutations (120), extreme finite amounts, equal values with differing scales, signed zero, precise inclusive thresholds, enormous limits, unsupported and duplicate IDs across currencies, missing fields, nonfinite and negative excluded values, invalid arguments and scalar subclasses. Eight baseline failures are explicit container/key boundary predicates; the ordinary selection grid already passes. Revised input checks reject unsupported subclass/key representations before overridden iteration or access. Validation remains fail-fast, not an ingestion or collected-error implementation; no concurrency guarantee.

Under caller Decimal precision 2, exponent bounds ±2, all traps and flags enabled, seven native methods plus selected extreme/invalid probes pass without context changes. No amount arithmetic, FX rate use, pricing, reconciliation or valuation certification is implied. Currency selection is not conversion; common observation basis is a caller responsibility.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Separate exercise-only ascending-value/ascending-ID variant (remove reverse from second pass) expects ZERO, ALPHA, ZETA, BETA at USD minimum zero; executed with independent oracle, not changed in primary report. |
| 2 | A whole-tuple reverse also reverses ID ties, producing BETA, ZETA, ALPHA rather than BETA, ALPHA, ZETA. Executed. |
| 3 | At minimum 100, rows with Decimal("100") qualify and Decimal("99.99") do not. Exactly 0.01 lower for this example, not a universal currency unit. Executed without rounding. |
| 4 | All 120 permutations of five sample rows produce the same USD report, including ties. Executed. |
| 5 | Design: if one row per account and instrument, key by (account_id, instrument_id) within an identified snapshot; separate lot/source IDs if multiple records coexist. Demonstrate same instrument in two accounts. No new primary schema. |
| 6 | Design: collect row identity/source index, field, reason and rejected counts separately, preserve original observations, and decide fail-closed or explicitly quarantined output under reviewed governance. Never replace missing value with zero. Current fail-fast missing amount rejection executed; collected-error policy not implemented. |
| 7 | Separate exercise wrapper with nonblank caller snapshot ID, currency, exact minimum and limit plus returned rows. Executed with unchanged source fingerprints. The caller identifies the snapshot; wrapper does not freeze data or prove valuation time. |
| 8 | Design: counts of distinct instruments are not a common exposure measure; comparable valuation requires unit conventions, prices, multipliers, as-of times, currency/FX and a specified risk/exposure metric. No valuation implemented. |
| 9 | Unsupported GBP row rejected even with another currency selected, high minimum and limit zero. Supplemental and existing native evidence. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-08/check_review.py chapter-04/4.08-sorting-and-filtering-financial-records.md
    python qa/authenticity-ch04-08/check_render.py . qa/authenticity-ch04-08/render-blobs.tsv
    python qa/authenticity-ch04-08/check_static.py chapter-04/4.08-sorting-and-filtering-financial-records.md

[Baseline](baseline.log) 28,086/28,094 versus [final](final.log) 28,094/28,094 including 27,848 grid cases and 120 sample permutations. Four exact Python fences compiled; three introductory blocks unchanged and executed in order; one lab listing revised. Seven native methods together, individually and under restrictive Decimal caller state; [actual script invocation](native.log) follows the manuscript. Supplemental predicates and exercise-only variants are not additional historical native methods or production APIs. Logs identify CPython version and platform.

[Expression sample](overlap.jsonl): seven retrieved official excerpts compared with non-fenced prose before references, zero shared eight-word sequences; no external excerpts retained. Limited sample, not independent originality, author provenance, distribution-rights or release acceptance certification.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv), [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable, no current diagnostics executed (F295 open). Historical strict result remains historical.

Inventory: 49/322 numbered sections, 3/8 fully scoped companions, 8/14 Chapter 4 sections, 72 reviewed short Section 4.1–4.8 prompts; no new chapter-wide answer or historical method/workflow counts. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, renewed whole-book proof and final release acceptance remain open. Next 4.9 — Representing Cash-Flow Schedules.
