# F32 — Transaction and portfolio identity bridge

Source revision `9dc9bac2916bb2d20bc87bfa5e3ced104f549149`. Run `python -B review.py`. The supplemental adapter executes exact Sections 7.01 and 10.10. It expands the ALPHA/BETA/CASH opening and terminal values into six uniquely identified transactions under one `PORT-1`/`USD` identity. The independent rational return is 4.5%; opening transactions sum to -1000, terminal transactions to 1045, and their NPV at 4.5% is zero.

Corrected and repeat runs each pass 14 supplemental predicates, all 8 Section 7.01 tests and all 12 Section 10.10 tests. Asset identity/order, unique transaction IDs, portfolio identity, currency identity, period totals and PV/FV reconciliation are checked. Missing portfolio or currency identities reject. Exact source hashes are printed in both logs.

This is a bounded supplemental adapter, not a native transaction ledger. It does not cover transaction lifecycle, duplicate detection across batches, FX, settlement dates, persistence or external acceptance. Sources are unchanged. Next: shared scenario lineage/version metadata. F28, F32, F209 and F165 remain open.
