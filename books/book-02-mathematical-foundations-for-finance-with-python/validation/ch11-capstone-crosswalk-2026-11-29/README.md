# V303 — Section 11.9 worked-answer and report crosswalk

Source pin `1d94fb00038e83f0b7e07eb0f2e7e6fd1491ea0a`. [Runnable review](review.txt), [results](results.txt), [repeat](repeat.txt): 24,675 supplemental predicates per run; 1,296 combinations of price, holdings and both scenario label orders. Two Python files compile, exact CLI and existing checker pass. No executable source change.

| Exercises | Independent derivation and disposition |
|---|---|
| 1–3 | 500×100=50000; -200×50=-10000; 800×25=20000, actual outputs checked |
| 4–5 | Signed sum 60000; divide each by NAV 100000: .5,-.1,.2 |
| 6–9 | Positive sum .7; short magnitude .1; difference .6; sum magnitudes .8 |
| 10 | NAV minus signed sum =40000 |
| 11–13 | A dot product 1000+100+800=1900, /100000=.019; B=-1500-200-200=-1900; B contribution also checked |
| 14 | Max absolute weight .5 ≤ .6; independent isolated name-cap failure checked |
| 15 | Conceptual: gap is not necessarily cash; assumption field checked; accounting components unverified |
| 16 | Conceptual: feasibility is not production readiness; both acceptance flags false |

All 11 report fields checked including configured policy limits/tolerances, individual breach labels and rejection of mixed units, zero NAV, missing/duplicate labels, invalid scenario unit/mapping and NaN. Rubric criteria 1–8 scoped to stated data/model, valuation, exposure, reconciliation, scenario and constraint output, supplied implementation/checker and the above answers. External timestamps, price/NAV provenance, financial/model-risk review and canonical approval remain open; no implication of supported-platform certification. V302 historical baseline failures retained. Next pinned full runtime refresh then 11.10. All 38 COV categories remain partial, none closed.
