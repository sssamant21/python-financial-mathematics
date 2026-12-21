# F32 — bounded external handoff (2026-12-21)

Assistant scoped QA; Linux x86_64, Python 3.12.16. Source pinned at `95c9df7b457e741d56f1c45b902c5a849c9418e2`, Chapter 19.14 manuscript blob `4ca34078c5e53e82d7b0585e0205532ba7cead53` verified against Git blob bytes before extracting the unchanged fenced listing. Run from the repository:

```sh
python books/book-01-python-foundations-for-financial-mathematics/qa/f32-bounded-input-2026-12-21/check_bounded_input.py
```

[Runner](check_bounded_input.py) · [Actual output](results.txt).

The source explicitly does not bound arbitrary coefficient/exponent resources. This **supplemental** adapter imposes an illustrative external policy: at most 4096 raw bytes, depth two outside quoted strings, length 40 for cutoff text, exactly two records with all source string fields, ASCII decimal syntax with at most 32 mantissa digits and absolute explicit exponent at most 100. Parse numbers as rejects and duplicate keys as errors. The byte limit bounds scanning and parsing; the decimal policy bounds Fraction inputs before the producer is called. This is not a streaming ingress limit, universal financial schema or provider policy.

Six controls (including equality at byte/digit/exponent boundaries and escaped structural characters) passed through unchanged. Independently, 101.50/100−1=3/200 and doubling any positive close gives 1. Each accepted control matched the direct exact listing, including both SHA-256 digests on original bytes. Thirteen malformed/oversized cases rejected before any producer invocation. Three contract failures (zero close, wrong currency, unavailable observation) were delegated to the exact source and rejected there. In three safely sized probes the unwrapped source accepted data outside the supplemental policy (4097 bytes, 33 mantissa digits, exponent 101); this is a documented source limitation, not a newly discovered violation. No extreme exponent arithmetic was attempted. All twelve existing source unit tests passed separately. Counts: 22 adapter cases, three source demonstrations, twelve native unit tests. No new exercise, workflow or historical-method total.

Remaining: establish actual external source/retrieval/revision provenance and bounded ingestion, verify broader metadata/real shared-input integration and independent acceptance. F32 remains open; F28 notebook/kernel/UI and other-platform checks remain open (environment denies kernel sockets in prior run).
