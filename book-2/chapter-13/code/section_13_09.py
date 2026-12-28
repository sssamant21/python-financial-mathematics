"""Book 02 Section 13.9: least-squares replication analyzer project."""
import json
from collections.abc import Mapping, Sequence
from fractions import Fraction
from typing import TypedDict
from section_13_02 import Rows, matrix_checked, pivot_basis
from section_13_06 import solve_qr, finite, labels, rounded


class Report(TypedDict):
    factors: tuple[str,...]
    instruments: tuple[str,...]
    sensitivities: tuple[tuple[float,...],...]
    target: dict[str,float]
    scales: dict[str,float]
    hard_limits: dict[str,float]
    positions: dict[str,float]
    achieved: dict[str,float]
    residual_target_minus_achieved: dict[str,float]
    standardized_residual: dict[str,float]
    weighted_objective: float
    weighted_gradient: dict[str,float]
    gradient_underflow: list[str]
    factor_units: dict[str,str]
    factor_pass: dict[str,bool]
    decision: str
    solver: str
    relative_tolerance: float
    runtime_certified: bool


class Assessment(TypedDict):
    reference: Report
    independent_review_completed: bool


def checked_mapping(mapping: Mapping[str,float], keys: Sequence[str], name: str,
                    positive: bool = False, nonnegative: bool = False) -> dict[str,float]:
    if not isinstance(mapping,Mapping) or set(mapping)!=set(keys):
        raise ValueError(f"{name}: labels mismatch")
    result = {key:finite(mapping[key],name) for key in keys}
    if positive and any(v<=0 for v in result.values()):
        raise ValueError(f"{name}: positive values required")
    if nonnegative and any(v<0 for v in result.values()):
        raise ValueError(f"{name}: nonnegative values required")
    return result


def analyze(factors: Sequence[str], instruments: Sequence[str], rows: Rows,
            target: Mapping[str,float], scales: Mapping[str,float],
            hard_limits: Mapping[str,float], units: Mapping[str,str], *,
            target_units: Mapping[str,str] | None = None,
            scale_units: Mapping[str,str] | None = None,
            limit_units: Mapping[str,str] | None = None) -> Report:
    keys = labels(factors,"factor labels")
    names = labels(instruments,"instrument labels")
    b = checked_mapping(target,keys,"target")
    s = checked_mapping(scales,keys,"scales",positive=True)
    limits = checked_mapping(hard_limits,keys,"hard limits",nonnegative=True)
    if not isinstance(units,Mapping) or set(units)!=set(keys):
        raise ValueError("factor units mismatch")
    if any(type(units[k]) is not str or not units[k].strip() for k in keys):
        raise ValueError("factor unit missing")
    for declaration in (target_units,scale_units,limit_units):
        if declaration is not None and declaration != dict(units):
            raise ValueError("inconsistent factor units")
    matrix = matrix_checked(rows,keys,names)
    # Row division can perturb exact dependencies in floating-point arithmetic.
    if len(keys) < len(names) or pivot_basis(matrix,keys,names)["rank"] < len(names):
        raise ValueError("full column rank required")
    scaled = tuple(tuple(rounded(Fraction(x)/Fraction(s[k]),"scaled entry") for x in row)
                   for k,row in zip(keys,matrix,strict=True))
    rhs = tuple(rounded(Fraction(b[k])/Fraction(s[k]),"scaled target") for k in keys)
    result = solve_qr(keys,names,scaled,keys,rhs)
    positions = result["positions"]

    # Audit the positions that the solver actually returned in the original units.
    q = [Fraction(positions[j]) for j in names]
    exposure = {k:sum((Fraction(x)*y for x,y in zip(row,q,strict=True)),Fraction())
                for k,row in zip(keys,matrix,strict=True)}
    residual = {k:Fraction(b[k])-exposure[k] for k in keys}
    z = {k:residual[k]/Fraction(s[k]) for k in keys}
    loss = sum((v*v for v in z.values()),Fraction())/2
    gradient = {name:-sum((Fraction(row[j])*z[k]/Fraction(s[k])
                          for k,row in zip(keys,matrix,strict=True)),Fraction())
                for j,name in enumerate(names)}
    passed = {k:abs(residual[k])<=Fraction(limits[k]) for k in keys}
    return {
        "factors":keys, "instruments":names, "sensitivities":matrix,
        "target":b, "scales":s, "hard_limits":limits, "positions":positions,
        "achieved":{k:rounded(x,"exposure") for k,x in exposure.items()},
        "residual_target_minus_achieved":{k:rounded(x,"residual") for k,x in residual.items()},
        "standardized_residual":{k:rounded(x,"standardized residual") for k,x in z.items()},
        "weighted_objective":rounded(loss,"objective"),
        "weighted_gradient":{j:rounded(x,"gradient") for j,x in gradient.items()},
        "gradient_underflow":[j for j,x in gradient.items() if x and float(x)==0],
        "factor_units":dict(units), "factor_pass":passed,
        "decision":"ACCEPT" if all(passed.values()) else "REJECT",
        "solver":result["solver"], "relative_tolerance":result["relative_tolerance"],
        "runtime_certified":False,
    }


def assessment() -> Assessment:
    factors=("RATE","CREDIT","LIQUIDITY")
    return {"reference":analyze(factors,("BOND_A","BOND_B"),
            ((1,0),(0,1),(1,1)),
            {"RATE":2,"CREDIT":3,"LIQUIDITY":6},
            {"RATE":1,"CREDIT":1,"LIQUIDITY":1},
            {"RATE":0.4,"CREDIT":0.4,"LIQUIDITY":0.25},
            {f:"standardized_exposure" for f in factors}),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
