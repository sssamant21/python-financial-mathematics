# V-376 — Section 21.9 component input/output contracts

Baseline revision `764078c92e34f4d22e309670d1fe80e5598b0023`. The retained baseline passes 2/12 predicates and fails ten missing-contract predicates. Existing numerical results and pending execution/review/approval states already pass.

The corrected report adds a five-component registry of the required input and output field names for the fixed cash-flow, sensitivity, replication, allocation and account teaching examples. The manuscript explains that the registry is report metadata, not a general runtime type system. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. The cash-flow value remains 50, the account result remains 1600, and all pending states remain unchanged.

This scoped candidate-Linux evidence is newer than V-371 and does not replace its full-runtime counts. Named fields do not prove arbitrary inputs satisfy a contract, mathematical correctness, suitability or acceptance. COV-90 and all 38 selected categories remain partial; none closed. Next substantive report/manuscript obligation; refresh the full runtime after further executable accumulation.
