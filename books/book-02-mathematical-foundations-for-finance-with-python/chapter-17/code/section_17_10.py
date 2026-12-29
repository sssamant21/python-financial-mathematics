"""Book 02 Section 17.10: Chapter 17 exercise and applied-problem lab."""
import json
import math
import section_17_05 as lp_lab

from fractions import Fraction
from typing import TypedDict
from section_17_08 import Report, verify
from section_17_09 import financial_report, finite as finite, optimize

TRANSITION = 8/11
EXACT_TRANSITION = Fraction(8, 11)
Pair = tuple[float, float]

Portfolio = TypedDict("Portfolio", {
    "cap": float, "model_cap": str, "cap_active": bool,
    "weights": Pair, "variance": float, "lambda": float,
    "multipliers": tuple[float, float, float], "inequalities": tuple[float, ...],
    "stationarity": Pair, "complementarity": tuple[float, ...],
    "feasible": bool, "certificate": Report
})

TwoSided = TypedDict("TwoSided", {
    "interval": Pair, "weights": Pair, "lambda": float,
    "multipliers": tuple[float, ...], "variance": float
})


class Linear(TypedDict):
    vertices: tuple[Pair, ...]
    scores: tuple[float, ...]
    optimal_point: Pair
    primal_value: float
    dual_multipliers: Pair
    dual_value: float
    certificate: lp_lab.Certificate
    scope: str


class Assessment(TypedDict):
    portfolio_regimes: list[Portfolio]
    two_sided: TwoSided
    linear_program: Linear
    financial_report: dict[str, float]
    financial_assumptions: dict[str, object]
    rejected_candidates: dict[str, Report]
    runtime_certified: bool
    independent_review_completed: bool


def portfolio(cap: float) -> Portfolio:
    return _regime(Fraction(finite(cap, "cap")))


def _regime(u: Fraction) -> Portfolio:
    if not 0 <= u <= 1:
        raise ValueError("cap must lie in [0,1]")
    x = min(u, EXACT_TRANSITION)
    weights = float(x), float(1-x)
    lam = float((8*x-9)/50)
    multipliers = (0., 0., float((8-11*x)/50))
    # Activity belongs to the model. Residuals describe the displayed floats.
    report = verify(weights, lam, multipliers, float(u))
    return {"cap":float(u), "model_cap":str(u), "cap_active":x==u,
            "weights":weights, "variance":report["objective"],
            "lambda":lam, "multipliers":multipliers,
            "inequalities":report["inequality_residuals"],
            "stationarity":report["stationarity"],
            "complementarity":report["complementarity"],
            "feasible":report["primal_violation"]<=report["tolerances"]["primal"],
            "certificate":report}


def two_sided(cap1: float, cap2: float) -> TwoSided:
    result = optimize(cap1, cap2)
    return {"interval":result["feasible_interval"], "weights":result["weights"],
            "lambda":result["lambda"], "multipliers":result["multipliers"],
            "variance":result["variance"]}


def linear_program_reference() -> Linear:
    solution=lp_lab.solve_vertices()
    # Retain the manuscript's origin/positive-axis/angular display order,
    # while obtaining every point from the actual fixed-model computation.
    vertices=tuple(sorted(solution["vertices"],
                          key=lambda p:(math.atan2(p[1],p[0]),p[0]*p[0]+p[1]*p[1])))
    scores=tuple(lp_lab.benefit(*p) for p in vertices)
    # Both default optimal coordinates are positive: A^T u=c gives this
    # pair. This is the fixed example's analytic dual, not a general solver.
    dual=(2*lp_lab.C[1]-lp_lab.C[0],lp_lab.C[0]-lp_lab.C[1])
    certificate=lp_lab.certificate(*solution["allocation"],*dual)
    return {"vertices":vertices,"scores":scores,
            "optimal_point":solution["allocation"],
            "primal_value":solution["benefit"],
            "dual_multipliers":dual,
            "dual_value":certificate["dual"]["dual_objective"],
            "certificate":certificate,
            "scope":"fixed Section 17.5 two-variable LP; not a general solver"}

def financial_reference() -> dict[str, float]:
    report = financial_report(portfolio(0.6)["weights"])
    return {"expected_return":report["expected_return"],
            "gross_turnover":report["gross_turnover"],
            "gross_traded_notional":report["gross_traded_notional"],
            "modeled_cost":report["modeled_transaction_cost"]}


def assessment() -> Assessment:
    regimes = [portfolio(0.4), portfolio(0.6), _regime(EXACT_TRANSITION), portfolio(0.9)]
    return {"portfolio_regimes":regimes,
            "two_sided":two_sided(0.9,0.2),
            "linear_program":linear_program_reference(),
            "financial_report":financial_reference(),
            "financial_assumptions":{"capital_usd":1000000, "current_weights":(0.5,0.5),
                "annual_simple_returns":(0.08,0.05), "gross_cost_bps":10,
                "fee_funding":"external", "excluded":["taxes","slippage","market impact"]},
            "rejected_candidates":{
                "infeasible":verify((0.7,0.3),-0.084,(0,0,0.028)),
                "nonstationary":verify((0.5,0.5),0,(0,0,0))},
            "runtime_certified":False,"independent_review_completed":False}


if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
