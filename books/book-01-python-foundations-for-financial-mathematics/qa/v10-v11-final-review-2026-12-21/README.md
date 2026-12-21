# V10/V11 selected numerical and chart contracts — 2026-12-21

Baseline: `b233db5da021a9445a5fc582055e129c107f2975`. Reviewer: assistant scoped review. The runners extract and execute the actual Python listings; manuscript and listing SHA-256 values are printed in the retained logs. Run from the respective pinned worktree with Python 3, NumPy, Matplotlib and Pillow available:

```sh
python -B qa/v10-v11-final-review-2026-12-21/check_risk.py
python -B qa/v10-v11-final-review-2026-12-21/check_siblings.py
python -B qa/v10-v11-final-review-2026-12-21/check_chart.py /tmp/new-chart-output
```

## F252 — exact displayed-decimal order

For the float `1e23`, the represented binary value is 99999999999999991611392 but its displayed-decimal value is 100000000000000000000000. The integer 99999999999999995000000 lies strictly between them. Sorting or testing raw equality before exact conversion can therefore change rank, quantile, tail membership, ties and threshold classification. Compare and sort in the documented exact displayed-decimal domain. The supplemental independent references use discrete CDF atoms and tail-mass intervals, order-statistic interpolation, exact tie counts and threshold comparisons. The upper fractional-tail and lower ceil-count conventions remain distinct.

- Risk 18.12: [86/126 baseline](risk-baseline.log), [126/126 corrected](risk-corrected.log).
- Siblings 14.17, 15.02, 15.06, 15.11, 15.14, 18.14: [211/316 baseline](siblings-baseline.log), [316/316 corrected](siblings-corrected.log).
- Total 145 initial failed predicates, all 442 corrected predicates pass. These are comparisons, not new historical native methods. Binary-representation contracts elsewhere are not redefined.

## F253 — timestamp labels and chart resolution

[Baseline](chart-baseline.log): four timestamp cases produced repeated minute-only labels; the daily case failed the newly specified observed-endpoint policy (not itself evidence of prior incorrect daily prices). Two subsecond inputs were accepted, outside the new explicit whole-second resolution policy. [Corrected](chart-corrected.log): five rendered plots with distinct observed UTC labels (daily, one-second, two-second, irregular, far-date) and two subsecond rejection cases all pass. Tests check exact plotted values, strictly increasing positions, units, observed labels, bounding boxes and controlled default-style contrast; PNGs verified as 960×720. A visual inspection of the five corrected plots found no overlapping labels or clipped axes at the inspected size. The manuscript supplies a textual table for its two-price example and states the whole-second limit. This is a selected local Agg rendering and structural review, not general WCAG, screen-reader, browser or supported-platform validation.

## Retained regression

Exact local corrected source candidate `e0cd17f0ec6750271d5264fcd9e1bbb238b97ca1`. All eight reviewed manuscript blobs unchanged from that candidate in the published evidence batch. The [prior chart observer replay](prior-chart-contracts.json) passes 41/41; the [adapted runner](check_prior_chart_contracts.py) replaces the old DateFormatter implementation-specific timezone observation with the actual UTC endpoint text observation, retaining input, ownership, DST, resource cap and lifecycle cases. The historical checker remains unchanged.

The existing [native reference runner](../final-reference-regression-2026-12-21/run_reference_regression.py) on Python 3.12.16/Linux passed all 268 suites/2,929 existing methods and verified 288 required manuscript blobs. The existing [static audit](../final-readiness-2026-12-21/audit.py) rendered 358 documents and verified 1,009 local links, 1,161 Python fences (two contextual loop fragments), 688 tables, zero defined findings. Refer to [summary](summary.json) and [retained full native logs, static JSON and ten baseline/corrected PNGs](evidence.tar.gz). Chapters 1–2, 5 installed workflows and advisory/citation availability checks retain their earlier recorded scope, not fresh executions in this batch. The local candidate is a source pin, not a separate remote acceptance commit.

V10/V11 remain in progress. The earlier marker queue already has a scoped disposition. Remaining bounded obligations include F165 disclosed relative-tail/error certification limits, F185 economic/position/currency/horizon/cash-flow reconciliation and broader F32/F209, source/attribution and release decision. F28 platform-specific execution and external independent reviewer acceptance are deferred/open under [release scope](../RELEASE-SCOPE.md). No claim of comprehensive accessibility, financial model acceptance, canonical approval or new historical methods, exercises or workflows.
