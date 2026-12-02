# F32 — Initial-failure and corrected-rerun linkage

Source revision `064b2308ff820110a6124dbadaced3c2e0674621`. Run `python -B review.py --baseline` for the retained initial receipt and `python -B review.py` for the correction. The baseline passes 13/15 predicates and fails because it has neither a `corrects_run_id` nor an initial-failure disposition. It still runs all 20 exact native tests and preserves the valid 4.5%/zero-NPV source result.

The corrected and repeat runs pass 15/15 supplemental predicates and all 20 native tests. The corrected run has a distinct stable ID, links the baseline ID, records that only the metadata contract changed, and leaves independent review and approval pending. Exact Section 7.01/10.10 hashes are retained in every log.

This links local evidence records; it is not a signed audit trail, external review or immutable store. Sources are unchanged. Next: shared artifact-manifest linkage. F28, F32, F209 and F165 remain open.
