# Book 1 — Detailed authenticity: Section 4.1

Date: 2026-12-22. Baseline main `38cb4d0670169de8a91b5ccec7b483b1a45d8cbc`. Scope: entire Section 4.1, all three exact Python listings and all nine short prompts. Chapter-wide answers remain pending separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F307 — Record container and key representations | The baseline used subclass-inclusive dict checking and set equality without checking exact key types. A dict subclass could return changed data through overridden lookup; a str subclass or equal/hash-compatible non-string key could impersonate a required field; an integer key raised the schema-domain error rather than the representation error. Require exact dict and validate exact str key types before key-set comparison or lookup. Extend the existing schema and nonfinite test methods while retaining six methods. |
| F308 — Data ownership, ingestion and source status | Clarify that the second listing depends on the first and shares its dictionary, repeated source fields may already be overwritten at dictionary construction, nonblank whitespace-bearing IDs are preserved, and row validation is not a concurrency or provenance guarantee. Correct reference numbering, pin official Python 3.12 sources, link next section, qualify historical validation and independent rights/release status. |

## Independent probes and source support

Python's [dictionary types](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) and [type versus isinstance](https://docs.python.org/3.12/library/functions.html#type) explain why equivalent keys and subclasses are not necessarily exact representations; [data structures](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries) supports the keyed-record model. Exact source listings execute sequentially for the introductory pair and independently for the full lab. A separate object with a custom hash/equality impersonates "amount" in the original dictionary. The baseline accepts the object and calls its comparison; the corrected validator rejects it without invoking comparison. A custom dict subclass overrides lookup and the baseline calls that method, returning a changed amount. Correction rejects before any lookup. This is a schema boundary, not a sandbox for arbitrary Python objects, nor concurrent-edit protection.

The [date reference](https://docs.python.org/3.12/library/datetime.html#date-objects) supports date-only interpretation; [Decimal finite checks](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) support nonfinite rejection; [copy](https://docs.python.org/3.12/library/copy.html) supports shallow-copy/reference behavior; [unittest](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises) supports native regression checks. No financial formula or product guidance is involved. The amounts are synthetic, denominated in whole units of their named currency, with the investor receipt/payment convention. Exact finite signed/zero Decimal values including negative zero and extreme finite exponents remain unmodified; validation does not impose cent scale or perform arithmetic. No currency conversion or market rate is inferred.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Design a versioned required field source_record_id and source system namespace. Define whether it identifies an event or a revision; allow the same source ID in different namespaces. Existing strict five-field schema rejects an extra field; no change implemented for that proposed extension. |
| 2 | Known zero is a valid Decimal observation; None is an invalid missing representation, absent key is an incomplete record. All checked directly. |
| 3 | P001 and P002 may both have the original example amount of 1000.00 USD and date 2027-01-15. Exact validator accepts both separately; identity differs. |
| 4 | Dataset policy: use (dataset/schedule identity, payment_id) unique per active snapshot; explicitly retain a correction revision and source/availability timestamps, then replace or supersede only under that declared policy. Row validator cannot enforce collection uniqueness. Design only. |
| 5 | A date-only record gives a calendar day, not an intraday instant. Need timestamp with known timezone/offset and a tie-breaking policy; exact datetime rejected by date-only schema. |
| 6 | Native test_invalid_amounts now checks Infinity, -Infinity, NaN and sNaN; independent checks under restrictive Decimal context demonstrate rejection without state change. |
| 7 | A newly copied dict shares an embedded list; appending through the copy also affects source, directly demonstrated. Nested schema requires explicit validation and ownership/copy strategy; no new nested API implemented. |
| 8 | A signed investor payment can be negative; Chapter 3 nonnegative valuation amount contract rejects negatives. Model signed amounts separately or design a signed cash-flow interface; do not silently drop sign. |
| 9 | Require compatible currency and scale, valuation/conversion date, approved FX source and quote direction, applicable conversion/rounding policy, and aligned perspective; otherwise group by currency rather than sum. Design only. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-01/check_review.py chapter-04/4.01-financial-data-as-structured-information.md
    python qa/authenticity-ch04-01/check_render.py . qa/authenticity-ch04-01/render-blobs.tsv
    python qa/authenticity-ch04-01/check_static.py chapter-04/4.01-financial-data-as-structured-information.md

CPython 3.12.16 Linux. [Baseline](baseline.log) **85/92** (7 failed predicates) vs [final](final.log) **92/92**. The six native unittest methods passed normally, individually and under restrictive Decimal state; [native execution](native.log) passes. All three exact Python fences compile, the two introductory listings unchanged, one lab fence revised. Caller context preservation is checked under constrained precision/exponents, all traps and flags enabled, on both finite and nonfinite cases. These selected predicates are not exhaustive proof.

[Expression overlap](overlap.jsonl): seven retrieved official excerpts compared to non-fenced section prose before references; no common eight-word sequences in that sample. External excerpts not retained. Not originality, provenance, rights clearance or independent acceptance.

[Source identities](source-blobs.tsv); [static render](render.log) and [manifest](render-blobs.tsv) record scoped static checks. [Static checker](check_static.py), [blocked output](static-blocked.log): mypy module unavailable, no strict diagnostics executed; F295 remains open. Historical strict result is not contradicted or reused as current evidence.

Inventory: **42/322** numbered sections, 3/8 fully scoped companions, 1/14 Chapter 4 sections and 9 Section 4.1 short prompts. No new chapter-wide answer or historical method/workflow count; Chapter 4 companion remains pending. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, refreshed whole-book proof and final release acceptance remain open. Next 4.2 — Lists.
