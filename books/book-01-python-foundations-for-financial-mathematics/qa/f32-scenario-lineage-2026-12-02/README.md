# F32 — Scenario lineage and version metadata bridge

Source revision `5798f5820baacaa7ff55bac3378a1e6dddbf7e2d`. Run `python -B review.py`. The supplemental adapter executes exact Sections 7.01 and 10.10 and records a scenario identity, positive integer version, optional parent, full source revision and canonical SHA-256 input fingerprint. Canonical asset ordering makes the fingerprint and generated flows invariant to supplied return order. The independent rational return is 4.5%; flows reconcile -1000/1045 and zero NPV at 4.5%.

Corrected and repeat runs each pass 15 supplemental predicates, all 8 Section 7.01 tests and all 12 Section 10.10 tests. Blank identity, version zero and abbreviated revision reject. Exact source hashes appear in both logs.

This is bounded supplemental lineage metadata, not a native version store or signed provenance record. It does not establish immutability, parent existence, authorization, persistence or external acceptance. Sources are unchanged. Next: shared evidence/status separation. F28, F32, F209 and F165 remain open.
