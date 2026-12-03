# F32 — External audit-head anchor boundary

Baseline revision `ff58c72fc7629be769615bf5a9f4c23c77fecd45`. The retained replay/validity wrapper passes 5/13 predicates. It authenticates its bounded local audit but exposes no separate anchor interface, so there is no independently keyed checkpoint against local audit rollback.

The corrected candidate-Linux wrapper verifies a separately keyed, hash-chained anchor journal before mutation and appends the new local audit head only after a successful write. Two accepted writes produce sequential checkpoints with an explicit index identity and previous-anchor link. A rolled-back local audit, altered anchor sequence and wrong anchor key all reject before index mutation; corrected and repeat evidence passes all 13 predicates. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

The test anchor is a separate local path standing in for an external sink; it is not a deployed immutable service or cross-host consensus system. Secure anchor-key custody, service availability, retention governance, independent review, supported-platform validation, release acceptance and approval remain open. Next: remote sink receipt/idempotency policy or multi-writer anchor publication. F28, F32, F209 and F165 remain open.
