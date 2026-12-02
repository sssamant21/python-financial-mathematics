# F32 — Currency and unit metadata bridge

Source revision `17d1bf8ec4cf95b024fae1b1a16ed70307bc0b22`. Run `python -B review.py`. The supplemental adapter executes the exact Section 7.01 labeled-contribution lab and Section 10.10 payment-stream valuation listing. The independent rational oracle gives `0.6*0.1 + 0.3*(-0.05) = 0.045`. For a declared USD opening balance of 1000, that dimensionless return produces terminal currency 1045, and `-1000 + 1045/1.045 = 0`.

Corrected and repeat runs each pass 12 supplemental predicates, all 8 exact Section 7.01 tests and all 12 exact Section 10.10 tests. They retain asset order, reconcile contribution totals, and reject a currency mismatch, a currency-P&L label substituted for a return fraction, missing currency metadata, and an altered contribution total. Exact manuscript and listing SHA-256 values are printed in both logs.

This is a bounded supplemental adapter. It does not add currency conversion, FX dates, decimal accounting, a native shared schema, or external acceptance. Manuscript sources are unchanged. Next: shared transaction/portfolio identity metadata. F28, F32, F209 and F165 remain open.
