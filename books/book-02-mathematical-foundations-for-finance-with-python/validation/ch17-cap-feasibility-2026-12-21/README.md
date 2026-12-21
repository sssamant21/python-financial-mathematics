# §17.7 — represented cap feasibility and rounded reporting (2026-12-21)

Assistant scoped QA in Linux x86_64 / Python 3.12.16. Original revision `2fffc5fd87a3ec6ebe391e62f457f90ab2d867ec`; verified original implementation blob `4e6d8a48c09b2012421c3ec4cb334977e28315a3`, manuscript `58872be1ff0149ec88bcbd02ec1a778786f5ae73`, legacy checker `203f990363c1e7c588c3d4ff7d49446edf523c94`, preceding boundary checker `434123bed41573df17785644f5da40e66a952c91`. Corrected implementation `0d433a96e26eeb0a144f64ba56e1764477ea554b`.

[Runner](../../chapter-17/code/check_allocation_cap_feasibility.py) · [Initial](baseline.txt) · [Corrected](corrected.txt) · [Assessment](assessment.json).

For the stated model, expand V(x)=.11x²−.16x+.09, hence the minimum at 8/11. With cap pair (u,v), the interval is [1−v,u]; it is nonempty exactly when the represented numbers satisfy u+v≥1. Project 8/11 onto that interval before rounding complementary weights separately. This retains a tiny positive second weight when the first rounds to one, and monotonic rounding cannot push a rounded weight beyond its represented cap. The reported budget is tested at the existing 1e−12 tolerance; exact represented cap sums may differ from their printed decimal sums (e.g. binary .7+.3 is below 1).

Four failures on original source (10/14 pass): second cap .05 falsely reported infeasible, smallest subnormal second cap lost the intended positive weight, and two exact infeasibility cases were accepted due to rounded cap-sum comparison. Corrected 14/14 pass. Independent variance/return formulas in the checker use decimal coefficients and reported weights within 1e−15 relative tolerance; all numeric inputs here are represented floats. Original reference checker and earlier 15-case covariance/report checker pass; four Python files compile and the assessment produces strict JSON. These are scoped runs only; no new COV closure or full-book runtime.

Next: §17.7 trade weight shape and budget tolerance contract, then §17.8 independent optimality/feasibility checks.
