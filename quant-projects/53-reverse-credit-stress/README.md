# Project 53 — Reverse credit stress testing (synthetic)

**Business question:** How severe would a common increase in borrower default probabilities need to be for a fixed portfolio's *expected credit loss* to reach a predeclared risk budget?

This is **reverse stress testing**, not a prediction: specify the adverse outcome first, then find the smallest stress multiplier that reaches it. Unlike Project 18's forward credit concentration and Project 52's transition-parameter uncertainty, this lab solves a **threshold-inversion** problem with capped probabilities.

## Mathematics

For borrower i, exposure at default EAD_i, probability of default PD_i, and loss given default LGD_i, define:

`EL(m) = sum_i EAD_i * min(1, m * PD_i) * LGD_i`.

The common stress multiplier `m >= 1` is fixed across borrowers. Bisection locates the smallest `m` in a **predeclared bounded interval** such that `EL(m) >= budget`. If the upper bound cannot reach the budget, report **unreachable**, never silently extrapolate. A baseline already above the budget returns `m=1`. This monotone deterministic calculation does **not** model default dependence, loss quantiles, exposure changes, liquidity, dynamic recoveries, or macroeconomic transmission.

## Reproduce

Python 3.11+; **standard library only**. No third-party downloads or market data.

```bash
cd quant-projects/53-reverse-credit-stress
python -m unittest -v test_reverse_stress.py
python -m py_compile reverse_stress.py test_reverse_stress.py
python reverse_stress.py --budget 25 --max-multiplier 20
```

The example uses invented EAD/PD/LGD observations. The JSON reports baseline loss, maximum loss within the bounded search, the budget, and either a breach multiplier or `null`. Interpret the multiplier only as a *model sensitivity*; it is not a plausible macro scenario without separate calibration.

## Guardrails and validation

Require 1–10,000 aligned borrowers; finite nonnegative EAD, PD and LGD; PD/LGD <= 1; positive finite budget and multiplier; 1–200 bisection iterations; reject booleans and overflow. The portfolio and threshold are predeclared: no optimization or selection on observed outcomes. Tests cover exact arithmetic, saturation, monotonicity, threshold identity, unreachable cases and invalid inputs. Two analytical cases check a piecewise-linear PD-cap kink (threshold m=3) and exact search-bound reachability. Two further tests use predeclared borrower-specific PD inputs (analytical baseline EL 31.5, threshold m=2 for budget 63) and confirm that a zero-exposure borrower cannot change the threshold. These checks are included in the verified suite below.

## Borrower-specific forward stress

`borrower_stress(exposures, pds, lgds, multipliers)` applies a predeclared multiplier of at least 1 to each borrower, caps PD at 1, and reports baseline, stressed and incremental loss per borrower and in aggregate. It is a forward scenario, not a reverse optimization over vectors. Example:

```python
from reverse_stress import borrower_stress
r = borrower_stress([100, 200, 300], [.5, .1, 0], [.5, .25, 1], [3, 2, 100])
print(r['baseline_loss'], r['stressed_loss'], r['incremental_loss'])
# 30.0, 60.0, 30.0
```

The incremental contributions are 25, 5 and 0. Four additional tests cover attribution, common-multiplier equivalence, invalid vectors and overflow. Floating-point totals may differ by rounding. No market data or broker connection.

## Validation evidence

On 2026-11-26, [GitHub Actions run 45779990471](https://github.com/sssamant21/python-financial-mathematics/actions/runs/45779990471/job/139772830626) at commit `61c06b7c9114d0d45bcdb2ddfe08e8bce44a75a6` ran **16/16 tests successfully** in 0.003 s on Python 3.11.18; compilation and CLI threshold reconciliation (baseline 22.5, budget 25) passed. Both workflow jobs succeeded. On 2026-11-28 the implementation and test blob SHAs were confirmed identical at `4e294861f03e0674b85ae169708a39cece7b8f0a`. This is source-equivalence evidence, not a new CI run on that revision. Historical calibration, independent model review and production certification remain unverified.
