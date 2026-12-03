# V-385 — Section 21.9 nested component contracts

Baseline revision `2b51745f3b6a751388f96f2b9ef9a4a1fa1c7d17`. The retained report passes 2/12 predicates because numerical results and pending states remain correct, but it has no executable nested component validator.

The corrected validator applies each component's declared required input and output fields to the five fixed payloads. It accepts the current report and an additive component field while rejecting a missing payload, registry mismatch, missing cash-flow output and missing account input. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. Numerical results and pending execution/review/approval states remain unchanged.

This scoped candidate-Linux evidence is newer than V-383 and does not replace its full-runtime counts. The validator checks field presence and mapping structure, not arbitrary nested types, numerical correctness, economic meaning, supported-platform behavior, independent review, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: another substantive report/manuscript obligation; refresh full runtime after further executable accumulation.
