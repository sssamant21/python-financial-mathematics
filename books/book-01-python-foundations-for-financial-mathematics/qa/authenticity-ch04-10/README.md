# Book 1 — Detailed authenticity: Section 4.10

Date: 2026-12-22. Baseline main `1786288455b43ad02fea87e81b755c0982750ccf`. Scope: complete Section 4.10, four Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F325 — Exact catalog, portfolio and holding representations | Baseline accepts subclass containers at all five container boundaries. Overridden catalog or holding iteration can hide invalid records or inject unprovided observations; custom dict lookup substitutes metadata, parent identity or quantity. String subclasses and equal non-string keys can impersonate all three schemas, and unrelated integer keys raise a domain rather than representation error. Require exact list/dict and str field keys before iteration, set equality or lookup. Seven native methods retained and extended. |
| F326 — Identity, metadata, ownership and scope qualifications | Distinguish name from identity, combine portfolio/snapshot/security keys under an explicit namespace, document exact text/whitespace and signed-zero policy, trusted stable data, first-failure validation and duplicate source-field loss at ingestion. Explicitly test reversed catalog, unused valid catalog and Decimal context. Qualify historical validation, provenance, rights and independent release. |

## Source support and independent checks

Python 3.12 [dictionaries](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries), [mapping types](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict), [Decimal](https://docs.python.org/3.12/library/decimal.html), [Decimal.is_finite](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type) and [copy](https://docs.python.org/3.12/library/copy.html) support collection and scalar semantics, not actual market-data, security-master, accounting or valuation correctness.

Independent join oracle scans catalog rows for exactly one matching security for every holding and constructs expected output in source order, rather than duplicating the lab's dictionary lookup. The bounded grid checks 5,881 combinations across catalog and holding subsets/permutations of A, a, B using same display names for the case-distinct IDs, USD/EUR metadata, and five quantities (0, -0.000, 0.25, 1e10000, 1e-10000). Checks verify exact enriched values, order, immutable source scalar identities, separate mutable containers within and across calls, and unchanged source fingerprints after report mutation. Additional cases verify empty holdings, unused valid and invalid catalog records, duplicate same-ID rows with conflicting metadata, missing references even with zero/signed zero, nonadjacent duplicate holdings, case-distinct unresolved IDs, all three field schemas, invalid metadata and quantities (including subclasses), and supported internal whitespace. Baseline fails 21 new exact-representation predicates: twelve container probes and nine field-key probes; ordinary valid grid already passes. Corrected lab rejects unsupported representations before overridden methods. Fail-fast behavior is not a full raw-ingestion parser or a synchronized snapshot guarantee.

Under caller Decimal precision 2, exponent limits ±2, all traps and flags enabled, seven native methods and selected extreme/signed-zero and invalid quantities pass without changing context. Quote currency is a supplied metadata label, not portfolio reporting currency, price, FX conversion or proof of instrument units. No valuation, arithmetic, netting or performance calculation is introduced.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Reverse catalog rows; exact enriched report remains unchanged, holding order retained. Native and independent checks. |
| 2 | Add a valid unused security; holdings unchanged, while invalid unused metadata still fails. Native and independent. |
| 3 | Extra holding field raises ValueError; numeric holding ID raises TypeError. Added native and independent checks. |
| 4 | Two portfolios can hold the same security. Combined key (portfolio_id, snapshot_id, security_id) within a declared namespace; same instrument in two separately enriched portfolios demonstrated, no combined-report production API. |
| 5 | Design: add a unique lot ID scoped to portfolio/snapshot/security, acquisition date, quantity/units, and cost basis with currency/date policy; separate lots may share one security. Composite identity illustrated; no accounting implementation. |
| 6 | Separate exercise-only tagged catalog variant: exact list of exact str tags; validate primary projected fields, copy each tag list into each report. Shallow alias and copy-independence demonstrated, invalid non-string tag rejected. This works for this immutable-member schema, not arbitrary mutable object graphs. |
| 7 | Design: include price source, source security ID, observation timestamp/timezone, currency, price units (including per-unit or nominal basis), freshness/status and relevant adjustment/effective-date policy. No value calculation. |
| 8 | Changing synthetic quote currency EUR to USD changes metadata only; quantity remains unchanged, and no exchange rate or conversion applies. Executed. |
| 9 | Design: preserve original row, source index, portfolio/snapshot identity, unresolved security ID, reason and count; quarantine or fail closed under a documented policy, never synthesize zero. Actual primary missing-reference rejection independently tested; no separate rejection-report API. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-10/check_review.py chapter-04/4.10-representing-securities-and-portfolios.md
    python qa/authenticity-ch04-10/check_render.py . qa/authenticity-ch04-10/render-blobs.tsv
    python qa/authenticity-ch04-10/check_static.py chapter-04/4.10-representing-securities-and-portfolios.md

[Baseline](baseline.log): 6,014/6,035; [final](final.log): 6,035/6,035 including 5,881 bounded oracle cases. Four exact Python fences compile; three introductory examples unchanged and executed in order; one lab revised. Seven native methods together, individually and under restrictive Decimal context; [actual script invocation](native.log) follows manuscript. Supplemental predicates and exercise variants are not new historical native methods or primary API features. Logs identify CPython version and platform.

[Expression sample](overlap.jsonl): seven retrieved official excerpts compared with non-fenced prose before references; zero common eight-word sequences, external excerpts not retained. Limited sample, not independent originality, author provenance, distribution-rights or release-acceptance certification.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv), [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable, current diagnostics not executed (F295 open). Historical checker result remains historical.

Inventory: 51/322 numbered sections, 3/8 fully scoped companions, 10/14 Chapter 4 sections, 90 reviewed short Section 4.1–4.10 prompts; no new chapter-wide answers or historical method/workflow counts. F28/external deferrals, F32/F209/F256, F295, rights, renewed whole-book proof and final release acceptance remain open. Next 4.11 — Mutable vs. Immutable Data.
