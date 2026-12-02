# F32 — Append-only evidence-index conflicts

Source revision `ed7d14a8832ff84711fa4b8fdd167abdfaf10160`. The retained permissive updater passes 9/12 predicates but fails to reject a conflicting producer ID and two duplicate-revision cases. The corrected updater passes 12/12 twice: it preserves the original index and producer order, appends a third schema-conformant producer, treats an exact duplicate as an idempotent no-op, and rejects producer-ID conflicts or source revisions already indexed under another producer.

The third producer references the exact Sections 7.01/10.10 rerun-linkage artifacts. Its source checker was rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run. Review and approval stay pending. The updater is a supplemental evidence workflow; it is not a transactional database, signature system, concurrent writer lock or external acceptance mechanism.

Run `python -B review.py update.py` to repeat the contract. Next: atomic index-write and stale-base detection under concurrent candidate updates. F28, F32, F209 and F165 remain open.
