"""Book 02 Section 13.7: labeled, unit-aware, one-column weighted least squares."""
import json
from collections.abc import Mapping, Sequence
from fractions import Fraction
from typing import TypedDict

from section_13_05 import checked_labels as checked_labels, finite as finite, rounded


class Report(TypedDict):
    position: float
    exact_position: str
    units: dict[str,str]
    target: dict[str,float]
    scales: dict[str,float]
    hard_limits: dict[str,float]
    achieved: dict[str,float]
    residual_target_minus_achieved: dict[str,float]
    standardized_residual: dict[str,float]
    weighted_objective: float
    weighted_gradient: float
    factor_pass: dict[str,bool]
    decision: str
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    independent_review_completed: bool


def checked_map(data: Mapping[str,float], factors: Sequence[str], name: str) -> tuple[float,...]:
    if not isinstance(data, Mapping) or set(data) != set(factors):
        raise ValueError(f"{name}: factor labels mismatch")
    return tuple(finite(data[factor],name) for factor in factors)


def solve_weighted(factors: Sequence[str], sensitivities: Mapping[str,float],
                   target: Mapping[str,float], scales: Mapping[str,float],
                   hard_limits: Mapping[str,float], units: Mapping[str,str], *,
                   target_units: Mapping[str,str] | None = None,
                   scale_units: Mapping[str,str] | None = None,
                   limit_units: Mapping[str,str] | None = None) -> Report:
    factors = checked_labels(factors,"factor labels")
    a = checked_map(sensitivities,factors,"sensitivity")
    b = checked_map(target,factors,"target")
    s = checked_map(scales,factors,"scale")
    limits = checked_map(hard_limits,factors,"hard limit")
    if not isinstance(units, Mapping) or set(units) != set(factors):
        raise ValueError("unit labels mismatch")
    if any(type(units[f]) is not str or not units[f].strip() for f in factors):
        raise ValueError("missing factor unit")
    for declaration in (target_units, scale_units, limit_units):
        if declaration is not None and dict(units) != declaration:
            raise ValueError("inconsistent factor units")
    if any(v <= 0 for v in s):
        raise ValueError("scales must be positive")
    if any(v < 0 for v in limits):
        raise ValueError("hard limits must be nonnegative")

    # Work with the represented values, including ratios outside binary64 range.
    axis = [Fraction(x)/Fraction(d) for x,d in zip(a,s,strict=True)]
    rhs = [Fraction(y)/Fraction(d) for y,d in zip(b,s,strict=True)]
    denominator = sum((x*x for x in axis), Fraction())
    if not denominator:
        raise ValueError("zero sensitivity vector")
    q = sum((x*y for x,y in zip(axis,rhs,strict=True)), Fraction()) / denominator
    achieved = [Fraction(x)*q for x in a]
    residual = [Fraction(y)-p for y,p in zip(b,achieved,strict=True)]
    z = [r/Fraction(d) for r,d in zip(residual,s,strict=True)]
    loss = sum((v*v for v in z),Fraction())/2
    gradient = -sum((x*v for x,v in zip(axis,z,strict=True)),Fraction())
    passed = {f: abs(r) <= Fraction(limit)
              for f,r,limit in zip(factors,residual,limits,strict=True)}
    return {
        "position": rounded(q,"position"), "exact_position": str(q),
        "units": dict(units), "target": dict(zip(factors,b)),
        "scales": dict(zip(factors,s)), "hard_limits": dict(zip(factors,limits)),
        "achieved": {k:rounded(x,"exposure") for k,x in zip(factors,achieved)},
        "residual_target_minus_achieved": {k:rounded(x,"residual") for k,x in zip(factors,residual)},
        "standardized_residual": {k:rounded(x,"standardized residual") for k,x in zip(factors,z)},
        "weighted_objective": rounded(loss,"weighted objective"),
        "weighted_gradient": rounded(gradient,"weighted gradient"),
        "factor_pass": passed, "decision": "ACCEPT" if all(passed.values()) else "REJECT",
        "runtime_certified": False,
    }


def assessment() -> Assessment:
    factors=("RATE","CREDIT")
    return {"reference":solve_weighted(
        factors,{"RATE":1,"CREDIT":2},{"RATE":3,"CREDIT":7},
        {"RATE":1,"CREDIT":2},{"RATE":0.2,"CREDIT":0.6},
        {"RATE":"rate_sensitivity_units","CREDIT":"credit_sensitivity_units"}),
        "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
