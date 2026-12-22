# Book 1 — Detailed authenticity: Section 4.5

Date: 2026-12-22. Baseline main `3e6463d86e584b3e5797089a903a7e093eab7e1b`. Scope: complete Section 4.5, five Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F315 — Exact list boundary | Baseline accepts list subclasses. A hidden iterator returns only a valid replacement for an invalid underlying ID; a mutating iterator appends an unprovided ID to source; even a plain subclass is accepted. Require exact built-in lists before iteration, preserving exact string checks, duplicate-expected rejection, and normal list results. Both sides tested; existing six native methods retained and extended. |
| F316 — Set identity and evidence limitations | Explain sequential example dependency, exact whitespace/case-sensitive identity, stable-source constraint, and trusted input. Reinforce duplicate versus membership dimensions, original events and lexical sorting versus timeline. Recheck versioned references and qualify historical validation, provenance and rights. |

## Source support and independent checks

Python 3.12 [set types](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) supports membership, directional operations, subset, mutation, frozenset and lack of insertion-order semantics. [Hashability](https://docs.python.org/3.12/glossary.html#term-hashable), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type), [sorted](https://docs.python.org/3.12/library/functions.html#sorted) and [unittest](https://docs.python.org/3.12/library/unittest.html) support the representation policy, deterministic display and exception/subtest testing. These are language references, not evidence of actual financial reconciliation or approval.

Independent Counter-based oracle checks 41 ordered expected lists of distinct IDs of lengths 0–3 and 341 ordered received lists of lengths 0–4 over four exact identifiers including case- and whitespace-distinct values (13,981 combinations). Each case checks all four categories, disjoint partitions, duplicate membership, unchanged inputs, fresh distinct result sets, and independence of repeated calls. Separate predicates reject duplicate expected IDs, invalid containers and elements, string subclasses and blank strings, and exercise list-subclass overrides on both input sides. This bounded grid does not establish correctness for every possible list or business identifier policy. The six baseline failures are specifically exact-list contract predicates; the ordinary data grid and existing unit methods already pass. The fix rejects unsupported representations before custom iteration.

No monetary arithmetic, amount comparisons, currency conversions, chronology recovery, or transaction approval is performed. A matching membership result does not resolve multiplicities, currencies or values.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Empty braces construct a dict; set() constructs an empty set. Executed. |
| 2 | Expected A,B,C and received B,C,D: missing A, unexpected D, matched B,C. Executed. |
| 3 | Repeated unexpected D belongs both in unexpected and in duplicate_received; added native case plus supplemental check. |
| 4 | discard of absent B leaves set unchanged; remove raises KeyError. Executed. |
| 5 | Equal amounts can be separate payments; set conversion loses multiplicity. Two equal amounts collapse; numeric/Boolean equality illustrated. Executed. |
| 6 | Use (source_system, payment_id) for identity where the source namespace is authoritative; test same payment ID in two namespaces. Not a new lab API; use a properly defined key format and retain original observations. |
| 7 | Compare missing and matched partition of expected; unexpected and matched partition of received. Verified over the bounded grid. |
| 8 | Sorting set members gives lexical presentation, cannot restore original sequence or repeated events. Executed. |
| 9 | Design only: source event IDs, record counts, signed amounts, currency/unit, date/time, status, version/reversal rules, valuation/conversion source and as-of policy if applicable, tolerances and traceable investigation of discrepancies. Not implemented in this membership lab. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-05/check_review.py chapter-04/4.05-sets.md
    python qa/authenticity-ch04-05/check_render.py . qa/authenticity-ch04-05/render-blobs.tsv
    python qa/authenticity-ch04-05/check_static.py chapter-04/4.05-sets.md

[Baseline](baseline.log): 14,029/14,035; [final](final.log): 14,035/14,035. Five exact Python fences compile; four introductory/application listings unchanged and run with specified dependencies; one lab listing revised. Six native methods run together and individually; [actual native module execution](native.log) passes. Supplemental grid predicates are not additional historical native test methods. See logs for CPython version and platform.

[Expression sample](overlap.jsonl): seven retrieved official excerpts compared with non-fenced manuscript prose before references, zero shared eight-word sequences; external excerpts not retained. Limited comparison only, not originality, provenance, distribution-rights, or independent acceptance certification.

[Source identities](source-blobs.tsv); [static render](render.log) and [render manifest](render-blobs.tsv); [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable; no current strict diagnostics executed (F295 open). Historical strict results remain historical.

Inventory: 46/322 numbered sections, 3/8 fully scoped companions, 5/14 Chapter 4 sections, 45 reviewed short Section 4.1–4.5 prompts. No new chapter-wide answers or historical method/workflow counts. F28/external deferrals, F32/F209/F256, F295, author provenance/rights, renewed whole-book proof and final release acceptance remain open. Next 4.6 — Nested Financial Structures.
