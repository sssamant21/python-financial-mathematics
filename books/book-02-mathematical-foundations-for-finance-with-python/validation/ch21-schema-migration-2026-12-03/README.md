# V-389 — Section 21.9 schema migration contract

Baseline revision `c106e2934f17dd3034ec2212d91e4ecf6af1981a`. The retained report passes 1/13 predicates because construction of a legacy fixture does not mutate its source, but it exposes no migration path or executable migration policy.

The corrected report declares and implements one bounded path from `section-21.9-v0` to `section-21.9-v1`. It renames `review_status` to `independent_review` and `release_approval` to `approval`, preserves additive fields, records source/target/rename provenance, validates the migrated fixed report, and leaves input unchanged. It rejects unsupported sources and ambiguous payloads containing old and new names. Current v1 input returns as a detached equal copy. Corrected and repeat evidence passes 13/13; four changed Python files compile and all 19 Chapter 21 scripts pass. Numerical results and pending execution/review/approval states remain unchanged.

This is one synthetic legacy-envelope path, not general historical compatibility or a future-version promise. Independent review, supported-platform behavior, release acceptance and canonical approval remain open. V-388 remains the latest full runtime; this scoped change is newer. COV-90 and all 38 selected categories remain partial; none closed. Next: migration receipt/round-trip loss policy or another substantive numerical/report obligation.
