# Chapter 4 review · 23 December 2026

The [starting revision](https://github.com/sssamant21/python-financial-mathematics/commit/31218bd92e8abd259523c3ad5e2f9b70825051e4) had an exercise coverage gap. At S3 the two remaining positions already appear alphabetically. Exercise 18 now checks S1 before the zero holding is removed. The solution distinguishes stored order B, A, C from report order A, B, C. Replacing the report sort with input order in a temporary module failed that specific exercise. Exercise 17 now rejects a negative later holding even when the requested zero holding appears first. The portfolio implementation is unchanged.

## Section evidence

| Section | What the example establishes |
|---|---|
| 4.1 | A signed zero is a valid amount. A timestamp fails the date-only contract. |
| 4.2 | Filtering keeps tiny positive amounts and repetitions in order. A trailing signaling NaN invalidates the input. |
| 4.3 | With no intervening flows, 99.95 less 125.25 gives a loss of 25.30 currency units. The amount example uses the earlier Decimal import. Repeated periods survive selection and a Boolean period fails. |
| 4.4 | Duplicate keys fail before indexing. A leading space creates a distinct nonblank ID here. Later holdings rules reject padding. |
| 4.5 | Receiving B, C, B against A, B leaves A missing, C unexpected and B repeated. Membership alone cannot prove quantities. |
| 4.6 | An empty parent produces no flat rows. Zero and 25.5 remain separate quantities. |
| 4.7 | Only the two positive positions enter the active lookup. Absence from this view does not establish absence from the source. |
| 4.8 | All 120 permutations at precision two select USD BETA then ALPHA. The EUR position is excluded. Stable sorting resolves the 100 tie before truncation. |
| 4.9 | All 24 permutations retain four events, including zero and two on one date. The signed nominal sum is 40 USD, before discounting. Mutating a normalized row leaves the grouped view intact. |
| 4.10 | The catalog supplies quotation currencies. Holdings remain 0 and 12.5 instrument units. A market value would require prices. |
| 4.11 | Replacing a zero quantity with seven leaves the captured baseline unchanged across six input orders. |
| 4.12 | Snapshot, lookup and membership agree across those orders. Only the snapshot records the sequence of pairs explicitly. |
| 4.13 | The three revisions produce quantities (0, 12.5, 3), (0, 20, 3) and (20, 3). Replacement sets an absolute amount. No cross-instrument total is meaningful. |
| 4.14 | Exercises 1–6, 14–15 and 20 require written reasoning. The sheet contains two runnable illustrations and no standalone unit suite. Its coverage flag remains open. |
| 4.14 solutions | Exercises 7–13 and 16–19 use the companion suite. The threshold includes equality and lookup distinguishes held zero from an absent holding. Shared validators mean the companion alone cannot serve as an independent oracle. |

## Evidence and limits

The [source register](ch04_sources.tsv) maps 34 URLs to 20 retrieved documentation pages. Selected checks covered [stable sorting](https://docs.python.org/3.12/howto/sorting.html), [copy semantics](https://docs.python.org/3.12/library/copy.html) and [Decimal finiteness](https://docs.python.org/3.12/library/decimal.html). Exact built-in types, supported currencies and long-only quantities are local teaching choices. The review does not certify every source claim or fragment.

Run the following from the Book 1 directory with Python 3.12 and mypy installed in the active environment. For user-site packages, export PYTHONPATH pointing at the user site before running the isolated suites.

```sh
python qa/book1-audit/ch04_checks.py
python qa/book1-audit/ch04_suites.py
python qa/book1-audit/ch04_record.py
python qa/book1-audit/editorial_queue.py
```

The [suite log](ch04_suites.log) records 101 passing methods across 14 independent test runs and strict mypy on each extracted suite. All 64 Python blocks compiled. Compilation alone does not establish that a fragment runs in isolation. [Additional checks](ch04_checks.py) use fixed expectations and permutations. The [record script](ch04_record.py) applies only to the [reviewed blobs](ch04_manifest.txt). Run it after restoring prior phases if regenerating the tracker. No full-book executable regression or independent acceptance is claimed.
