# V-373 — Section 21.9 integrated component assumptions

Baseline revision `8c53119ced1a0c8db82b84a3bc7dd2f81624ca72`. The retained baseline passes 2/12 predicates and fails ten assumption-registry predicates. Although assumptions appeared across prose and component payloads, the integrated report had no machine-readable component assumption registry. Existing results and pending states already pass.

The corrected report adds two explicit assumptions for each of five components: cash-flow pairing and continuous rate; continuous-discount sensitivity and local centered difference; two-state replication and nonsingular 2x2 screening; the specific allocation objective and long-only budget; constant account coefficients and no intervening jumps. Corrected and repeat evidence passes 12/12, and all 19 Chapter 21 check scripts pass. Prior results and pending statuses are unchanged.

This scoped Linux evidence is newer than V-371 and does not replace its full-runtime counts. Stated assumptions do not prove input compliance, suitability or acceptance. COV-90 and all 38 selected categories remain partial; none closed. Next substantive report/manuscript obligation; refresh runtime after more executable accumulation.
