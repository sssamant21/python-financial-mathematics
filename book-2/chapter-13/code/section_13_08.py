"""Book 02 Section 13.8: closed-form ridge for two identical hedge instruments."""
import json
from collections.abc import Mapping
from fractions import Fraction
from typing import TypedDict

from section_13_05 import finite as finite, rounded


class Report(TypedDict):
    ridge_strength: float
    unit: str
    limits: dict[str, float]
    exact_position_each: str
    positions: dict[str, float]
    achieved: dict[str, float]
    residual_target_minus_achieved: dict[str, float]
    data_objective: float
    penalty_objective: float
    total_objective: float
    gradient: dict[str, float]
    factor_pass: dict[str, bool]
    decision: str
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    penalty_sweep: dict[str, Report]
    independent_review_completed: bool


def solve_redundant_hedges(lam: float, limits: Mapping[str, float],
                           unit: str = "standardized_exposure") -> Report:
    strength = finite(lam, "ridge strength")
    if strength <= 0:
        raise ValueError("ridge strength must be positive")
    if unit != "standardized_exposure":
        raise ValueError("unsupported unit")
    if not isinstance(limits, Mapping) or set(limits) != {"RATE", "CREDIT"}:
        raise ValueError("factor limits must specify RATE and CREDIT")
    bounds = {k: finite(v, "factor limit") for k,v in limits.items()}
    if any(v < 0 for v in bounds.values()):
        raise ValueError("factor limits must be nonnegative")

    # Evaluate the optimizer before rounding positions for display.
    weight = Fraction(strength)
    t = 15 / (10 + weight)
    achieved = {"RATE": 2*t, "CREDIT": 4*t}
    residual = {"RATE": 3-achieved["RATE"], "CREDIT": 6-achieved["CREDIT"]}
    data = (residual["RATE"]**2 + residual["CREDIT"]**2) / 2
    penalty = weight*t*t
    derivative = weight*t - residual["RATE"] - 2*residual["CREDIT"]
    passed = {k: abs(r) <= Fraction(bounds[k]) for k,r in residual.items()}
    return {
        "ridge_strength": strength, "unit": unit, "limits": bounds,
        "exact_position_each": str(t),
        "positions": dict.fromkeys(("BOND_A","BOND_B"), rounded(t,"position")),
        "achieved": {k: rounded(v,"exposure") for k,v in achieved.items()},
        "residual_target_minus_achieved": {k: rounded(v,"residual") for k,v in residual.items()},
        "data_objective": rounded(data,"data objective"),
        "penalty_objective": rounded(penalty,"penalty objective"),
        "total_objective": rounded(data+penalty,"total objective"),
        "gradient": dict.fromkeys(("BOND_A","BOND_B"), rounded(derivative,"gradient")),
        "factor_pass": passed, "decision": "ACCEPT" if all(passed.values()) else "REJECT",
        "runtime_certified": False,
    }


def assessment() -> Assessment:
    limits={"RATE":0.4,"CREDIT":1.1}
    return {"reference":solve_redundant_hedges(2,limits),
            "penalty_sweep":{str(lam):solve_redundant_hedges(lam,limits)
                             for lam in (0.5,2,20)},
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
