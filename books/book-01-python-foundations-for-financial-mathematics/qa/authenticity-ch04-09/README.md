# Book 1 — Detailed authenticity: Section 4.9

Date: 2026-12-22. Baseline main `129820f19b5e5fe5667b6bed40c1679ba34a9c76`. Scope: complete Section 4.9, four Python listings including the lab, and nine short prompts. Chapter-wide answers await separate detailed review.

| Finding | Scoped resolution |
|---|---|
| F323 — Exact schedule/event schemas | Baseline accepts subclass dictionaries at both record levels and subclass event lists. Custom lookup substitutes currency or amount, iteration hides an invalid event or injects a new event. A str subclass and an equal non-string key impersonate schema fields; unrelated integer keys produce a domain instead of representation failure. Require exact built-in dict/list containers and exact str keys before iteration, set comparison and field access. Seven existing native methods retained and extended. |
| F324 — Time, identity, sign and source qualifications | Distinguish introductory grouping order from lab chronological/date-ID order, with no implied same-day chronology. Document case/whitespace, signed zero, trusted stable input and ingestion field uniqueness, fail-fast validation, currency metadata and context preservation. Add strict date parsing exercise evidence and qualify historical validation, originality, rights and independent release. |

## Source support and independent checks

Python 3.12 [datetime types](https://docs.python.org/3.12/library/datetime.html#available-types), [date.fromisoformat](https://docs.python.org/3.12/library/datetime.html#datetime.date.fromisoformat), [Decimal.is_finite](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.is_finite), [isinstance](https://docs.python.org/3.12/library/functions.html#isinstance), [type](https://docs.python.org/3.12/library/functions.html#type), [sorting](https://docs.python.org/3.12/howto/sorting.html), [mapping types](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) and [re.fullmatch](https://docs.python.org/3.12/library/re.html#re.fullmatch) support exact calendar objects, parsing, finite amount classification, runtime representations and deterministic views. Python semantics do not establish any real contractual payment, applicable day count, or valuation.

Independent oracle chooses the next event by date ordinal and ID, then separately groups the ordered records by date. The bounded grid checks 13,262 combinations of ordered distinct IDs A, a, B (lengths zero through three), two dates spanning a year and including leap day, five signed amounts (-100, 0, -0.000, 0.25, 100), and both reporting currencies. Each checks normalized metadata, ordered events and grouped keys/rows, original scalar object identities, distinct output containers within/across both views and calls, and unchanged source fingerprints after output mutation. Additional cases cover same-day repeated values, extreme calendar dates, leap day, extreme signed finite Decimal amounts, exact date versus naive/aware datetime and date subclasses, invalid metadata and IDs, nonfinite amounts, missing/extra fields, invalid late events, nonadjacent duplicate IDs across dates, and container/key impersonation. Thirteen baseline failures are exact container/key acceptance predicates; ordinary data grid already passes. Corrected lab rejects unsupported representation before custom behavior. Validation is fail-fast and scoped to trusted stable data; not a concurrency or general security guarantee.

Seven native methods pass together, individually and in constrained Decimal caller context (precision 2, exponent bounds ±2, all flags and traps enabled); additional extreme and invalid cases leave context unchanged. No arithmetic, rounding, FX, discounting or contractual schedule generation occurs. Both signs of Decimal zero remain valid, exact scalar representations are retained, and absent date does not mean absence of a contractual obligation.

## All nine short prompts

| Prompt | Scoped answer / evidence |
|---|---|
| 1 | Add E-4 to the first date; group preserves E-0 and E-4 in ID order. Executed. |
| 2 | Date locates an event on the timeline; unique event ID distinguishes multiple observations on the same date. Two same-date events retained. Executed. |
| 3 | Relabel a separate synthetic fixture EUR; event amounts are unchanged. This is not a valid conversion of real USD cash flows. Executed. |
| 4 | Numeric event ID raises TypeError; extra exact string field raises ValueError. Native and independent cases added. |
| 5 | Separate exercise parser: require exact str, re.fullmatch with ASCII [0-9] pattern of four digits, hyphen, two digits, hyphen, two digits, then date.fromisoformat. Valid leap day and date.min accepted; impossible, padded, compact, week-date, non-ASCII and other noncanonical inputs rejected. Executed. No parser added to primary lab. |
| 6 | Design only: define allowed planned/settled/canceled states, preserve one event identity across revisions if they describe the same economic event, retain version/status history and separately identify partial settlements or replacement events; avoid counting planned and settled copies twice. No new schema. |
| 7 | Design only: require consistent currency and investor perspective; preserve original event IDs and grouped rows, explicitly document amount scale/precision, chosen Decimal context and rounding with reconciliation controls; emit net amount as a separate derived view. No summation or rounding added to primary contract. |
| 8 | Design only: define valuation/initial timestamp, period unit and interval, time origin, timing convention, sign perspective, currency, handling of missing or irregular periods, and day count/calendar when relevant; index alone does not establish year fraction. |
| 9 | All 24 permutations of four original sample events yield identical normalized/grouped content; native reverse-order check and supplemental permutations. Executed. |

## Reproduction

From Book 1:

    python qa/authenticity-ch04-09/check_review.py chapter-04/4.09-representing-cash-flow-schedules.md
    python qa/authenticity-ch04-09/check_render.py . qa/authenticity-ch04-09/render-blobs.tsv
    python qa/authenticity-ch04-09/check_static.py chapter-04/4.09-representing-cash-flow-schedules.md

[Baseline](baseline.log): 13,391/13,404; [final](final.log): 13,404/13,404 including 13,262 bounded oracle cases and 24 sample permutations. Four exact Python fences compile; three introductory examples unchanged and executed in sequence; one lab revised. Seven native methods run together, individually and under restrictive caller context; [actual script invocation](native.log) follows Linux manuscript command. Supplemental predicates and separate parsing exercise do not change historical native method counts or primary API. Logs identify CPython version and platform.

[Expression sample](overlap.jsonl): eight retrieved official excerpts compared with non-fenced prose before references; zero common eight-word sequences, external excerpts not retained. Limited sample, not independent originality, author provenance, distribution rights or release acceptance certification.

[Source identities](source-blobs.tsv), [static render](render.log), [render manifest](render-blobs.tsv), [strict checker runner](check_static.py) and [blocked output](static-blocked.log): mypy unavailable, current diagnostics not executed (F295 open). Historical strict result remains historical.

Inventory: 50/322 numbered sections, 3/8 fully scoped companions, 9/14 Chapter 4 sections, 81 reviewed short Section 4.1–4.9 prompts; no new chapter-wide answers or historical method/workflow counts. F28/external deferrals, F32/F209/F256, F295, rights, refreshed whole-book proof and final release acceptance remain open. Next 4.10 — Representing Securities and Portfolios.
