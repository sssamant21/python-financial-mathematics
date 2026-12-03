# V-382 — Section 21.9 deterministic serialization contract

Baseline revision `609b9a5343864b4fbc5d12f4342f15744dfeefef`. The retained CLI passes 5/12 predicates: it exits successfully, writes no stderr, emits one parseable mapping whose bytes match an independently reconstructed canonical JSON document, and preserves pending states. Seven report-metadata predicates fail because the serialization contract is absent.

The corrected report records one UTF-8 JSON document, lexicographic key ordering, two-space indentation and rejection of nonfinite JSON values. Corrected and repeat evidence passes 12/12 through fresh subprocess execution; all 19 Chapter 21 check scripts pass. Numerical results and pending execution/review/approval states remain unchanged.

This scoped candidate-Linux evidence is newer than V-379 and does not replace its full-runtime counts. It verifies the selected Python CLI's current bytes, not cross-platform byte identity, locale-independent behavior in every environment, a stable public wire protocol, independent review, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: another substantive report/manuscript contract, with a full-runtime refresh after further executable accumulation.
