# V-384 — Section 21.9 schema compatibility policy

Baseline revision `9e7c8eababb8dfa81700b0d9095e30aaf69aeb8c`. The retained report passes 2/12 predicates because its numerical results and pending states are unchanged, but it has no executable compatibility policy or envelope validator.

The corrected report requires an exact schema-version match, enumerates thirteen required top-level fields and allowed status values, and explicitly permits additive fields under the same version. The companion validator accepts the current and additive envelopes while rejecting missing required data, a version mismatch and invalid execution/review states. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. Numerical results and pending execution/review/approval states remain unchanged.

This scoped candidate-Linux evidence is newer than V-383 and does not replace its full-runtime counts. It is a bounded top-level consumer rule, not JSON Schema, a migration framework, backward-compatibility certification, supported-platform validation, independent review, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: another substantive report/manuscript obligation; refresh full runtime after further executable accumulation.
