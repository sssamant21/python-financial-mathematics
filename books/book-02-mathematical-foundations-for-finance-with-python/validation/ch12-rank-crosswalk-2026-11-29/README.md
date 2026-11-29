# V321 — Section12.5 rank/solutions worked-answer crosswalk

Pin `38cb83b968a2b205a258bfa4459ff49c886eca43`; executable source unchanged. Run `python -B review.txt`. [Results](results.txt), [repeat](repeat.txt):30738 supplemental predicates pass twice;5103 small integer matrix/RHS fixtures (all2x2 ternary entries and RHS, all2x3 and3x2 ternary entries with three targets). Independent maximum nonzero determinant-minor oracle, not echelon elimination; default threshold selected far from small-integer nonzero pivots. Exact CLI/checker pass.

| Answers | Disposition |
|---|---|
| 1–6 | Native maximum rank3 for3x5, identity2, zero0, dependent1; conceptual full-column and augmented rank criterion |
| 7–9 | Native unique3/3, two free variables2/4, inconsistent1/2 |
| 10–12 | Supplemental parametric substitution11 selected t, native inconsistent and one-free-variable rectangular case |
| 13–15 | Native2x1 consistent unique/inconsistent; solution2 conceptually verified by substitution; invertible square rank n |
| 16–18 | Proportional hedge directions and missing cost constraints conceptual; eight equation/unknown/RHS permutations for both targets, actual adjacent threshold decision |

All nine nested report fields, flags and five rejection paths reviewed. Eighteen answers dispositioned, no new answer arithmetic defect found; escaped command markup and scoped link corrected. Exact rank oracle is only for selected integer fixtures; numerical threshold classification, near-dependent pivot order, economic constraints and external acceptance remain distinct. All38 COV partial,none closed. Next full pinned refresh then12.6.
