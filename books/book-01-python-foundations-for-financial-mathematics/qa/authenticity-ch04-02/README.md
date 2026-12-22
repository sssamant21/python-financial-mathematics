# Book 1 — Detailed authenticity: Section 4.2

Date: 2026-12-22. Baseline main `5ffdea78abd24573559834377813702165d67453`. Scope: entire Section 4.2, all eight exact Python listings, all nine short prompts. Chapter-wide answers remain pending separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F309 — Exact list boundary | Baseline used isinstance(values, list), admitting subclasses that could conceal invalid data or mutate themselves in overridden iteration. Require exact list before iteration, matching preceding exact-dict guidance. Add native cases for list/Decimal subclasses and signaling NaN, preserve the six existing methods. Retain all successful valid-list behavior and selected amount identities. |
| F310 — Sequence and timeline qualifications | Explicitly distinguish sequential example dependencies, forward slices vs omitted bounds for reverse steps, zero-step error, signed zero exclusion, stable input and no concurrent-mutation guarantee. Correct sorting qualification and return annotation meaning. Include supplemental tested index-preserving exercise answer; no new primary API. Pin references and qualify historical execution and independent rights/release status. |

## Source support and independent checks

Python 3.12 [list methods](https://docs.python.org/3.12/tutorial/datastructures.html#more-on-lists), [sequence operations](https://docs.python.org/3.12/library/stdtypes.html#common-sequence-operations), and [mutable sequence types](https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types) support indexing, slicing, updates, duplicate handling, membership, shallow copying and repeated references. [enumerate](https://docs.python.org/3.12/library/functions.html#enumerate) supplies sequential indexes; actual model periods require the stated origin and regular spacing. [type](https://docs.python.org/3.12/library/functions.html#type) versus [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance) explains the exact-list contract choice. [Decimal finite classification](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite) supports rejecting both NaNs and infinities. [Copying](https://docs.python.org/3.12/library/copy.html) supports shared nested object behavior. [unittest](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises) supports native exception expectations. [deque](https://docs.python.org/3.12/library/collections.html#collections.deque) supports the queue guidance and list-front movement cost. These are versioned reference semantics, not a performance benchmark.

Original input accepts a plain list subclass and a subclass that overrides iteration to return only valid replacement data, hiding an invalid later value. A second override appends an amount during iteration. Tests record those observed failures, including invocation/mutation. Corrected code rejects subclasses before any iteration and preserves original lists. This is an exact representation contract, not a security sandbox or concurrent modification guarantee.

The independent selected-value oracle checks a finite Decimal's tuple sign and nonzero coefficient digits rather than duplicating the implementation comparison. It preserves the input objects and order, including equal amounts with different exponents. Zero and negative zero are excluded; arbitrarily small and large finite positive values in tested cases are selected without rounding. In a restrictive caller context (precision 2, exponent limits ±2, all flags and traps enabled), correct classification and all context state/identity remain intact on successful and invalid-input cases. No monetary arithmetic, valuation, unit conversion or assumption about actual market data is involved. Amount-only collections do not prove currency or event identity.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Example list [-1000, 100, 100, 200, 300] as Decimal values with a period-0 outflow and four equal-spaced later receipt periods; original idx 0–4 identifies periods only under this stated mapping. Executed. |
| 2 | flows[1:3] returns two future receipts at source indexes 1 and 2; stop index 3 is excluded. Executed. |
| 3 | Append a two-element list to an empty list: one nested element (same object). Extend an empty list by the two values: two flat elements. Executed. |
| 4 | Numeric equality of 100.00 and 100.0 does not identify either payment; remove(Decimal("100")) removes the first equal value. Both original identities are inspected in the supplemental test. |
| 5 | Empty-list pop raises IndexError. Added boundary to existing native method and verified independently. |
| 6 | Aliased list sees appended item; shallow copy outer list remains its former length. Executed. |
| 7 | Shallow copying dictionaries in a list preserves references to those dictionaries; editing nested amount changes the original. List repetition is similarly reference-sharing. Executed. |
| 8 | Supplemental function indexed_positive in check_review.py returns original (index, amount) pairs. Exact list and Decimal checks, finite-domain checks, signed/zero inputs allowed, strict positives selected. Verified expected pairs, empty input and late type/domain failures. This is an exercise implementation, not a modification to the primary lab API. |
| 9 | For [-1000, 400, 0, 400, 100], positive original positions 1, 3, 4 become positions 0, 1, 2 if filtered then enumerated with default start; this loses the timeline. Even a start offset cannot restore internal gaps. Retain original indexes and their declared period mapping (or actual dates). Executed comparison. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-02/check_review.py chapter-04/4.02-lists.md
    python qa/authenticity-ch04-02/check_render.py . qa/authenticity-ch04-02/render-blobs.tsv
    python qa/authenticity-ch04-02/check_static.py chapter-04/4.02-lists.md

CPython 3.12.16 Linux. [Baseline](baseline.log) **104/109** (five failed subclass-behavior predicates) vs [final](final.log) **109/109**. Eight exact Python fences compiled; the seven introductory listings execute in succession and are unchanged, one lab fence revised. Six existing native methods execute together, separately and under restrictive context; [actual native module run](native.log) passes. Supplemental exercise predicates are separate, not new historical native methods or universal certification.

[Expression sample](overlap.jsonl): ten retrieved official excerpts compared to section prose before references with fenced code removed, no common eight-word sequences observed. External excerpts not retained. This limited screen is not an originality, provenance, rights or independent acceptance determination.

[Source identities](source-blobs.tsv), [static render](render.log) and [render manifest](render-blobs.tsv) record scoped checks. [Static checker](check_static.py), [blocked output](static-blocked.log): mypy not available; no strict diagnostics executed. F295 remains open; historical strict results are retained only as historical evidence.

Inventory: **43/322** numbered sections, 3/8 fully scoped companions, 2/14 Chapter 4 sections and 18 reviewed short Section 4.1–4.2 prompts. No new chapter-wide answer or historical method/workflow count. F28/external deferrals, F32/F209/F256, F295, rights, refreshed whole-book proof and final acceptance remain open. Next 4.3 — Tuples.
