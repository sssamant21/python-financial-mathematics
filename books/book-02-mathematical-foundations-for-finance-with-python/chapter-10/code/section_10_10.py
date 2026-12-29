"""Section 10.10: Chapter 10 integrated assessment and numerical evidence."""
from typing import TypedDict
import json
import math

from section_10_09 import (Stream,Curve,analytic_pv,numerical_pv,
                           discrete_pv,portfolio_pv,parallel_shift_derivative)
from section_10_07 import integrate


class Grid(TypedDict):
    subintervals: int
    total_pv: float
    absolute_error: float


class Model(TypedDict):
    horizon_years: int
    streams: list[dict[str, str | float]]
    payments: list[dict[str, float]]
    flat_curve: dict[str, float]
    affine_curve: dict[str, float]


class Contract(TypedDict):
    flat_simpson_subintervals: list[int]
    affine_simpson_subintervals: int
    parallel_shift_bump: float
    flat_reconciliation_tolerance: float
    refinement_is_error_certificate: bool


class IntegratedCase(TypedDict):
    flat_analytic_components: list[float]
    flat_analytic_discrete: float
    flat_analytic_total: float
    simpson_reconciliation: list[Grid]
    maximum_reported_absolute_discrepancy: float
    affine_numerical_total: float
    flat_rate_derivative_1bp_bump: float
    affine_rate_derivative_1bp_bump: float


class Assessment(TypedDict):
    model: Model
    units: dict[str, str]
    numerical_contract: Contract
    assumptions: list[str]
    examples: dict[str, float]
    integrated_case: IntegratedCase
    runtime_certified: bool
    independent_review_completed: bool


def assessment() -> Assessment:
    streams=[Stream("constant",1000),Stream("linear",200,50),
             Stream("exponential",150,0.02)]
    payments=[(2,500)]
    flat=Curve(0.05)
    affine=Curve(0.03,0.005)
    exact_components=[analytic_pv(s,flat,4) for s in streams]
    exact_discrete=discrete_pv(payments,flat)
    exact_total=math.fsum(exact_components+[exact_discrete])
    grids: list[Grid] = []
    for n in (128,256,512):
        result=portfolio_pv(streams,payments,flat,4,n)
        grids.append({"subintervals":n,"total_pv":result["total"],
                      "absolute_error":abs(result["total"]-exact_total)})
    affine_value=portfolio_pv(streams,payments,affine,4,512)
    examples: dict[str, float] = {
        "accumulation_linear":1470,
        "fundamental_theorem_at_2":1280/3,
        "substitution_integral":-math.expm1(-4),
        "level_stream_pv":1500*(-math.expm1(-0.16))/0.04,
        "growing_stream_pv":800*(-math.expm1(-0.125))/0.025,
        "growth_matches_discount_pv":4000,
        "zero_rate_linear_pv":2200,
        "affine_level_pv":numerical_pv(Stream("constant",900),Curve(0.03,0.004),3,512),
        "level_perpetuity_pv":20000,
        "growing_perpetuity_pv":30000,
        "tail_one_percent_years":math.log(100)/0.04,
        "discrete_two_payments_pv":500*(math.exp(-0.05)+math.exp(-0.10)),
        "quadrature_midpoint":integrate(lambda t:t*t,0,1,2,"midpoint"),
        "quadrature_trapezoid":integrate(lambda t:t*t,0,1,2,"trapezoid"),
        "quadrature_simpson":integrate(lambda t:t*t,0,1,2,"simpson"),
    }
    return {"model": {
            "horizon_years": 4,
            "streams": [{"kind": s.kind, "a": s.a, "b": s.b} for s in streams],
            "payments": [{"time_years": t, "amount": amount} for t, amount in payments],
            "flat_curve": {"r0": flat.base, "slope": flat.slope},
            "affine_curve": {"r0": affine.base, "slope": affine.slope},
        },
        "units":{'time': 'years', 'continuous_payment_rate': 'currency/year', 'linear_payment_slope': 'currency/year^2', 'exponential_growth': '1/year', 'curve_r0': '1/year', 'curve_slope': '1/year^2', 'discrete_payment': 'currency', 'present_value': 'currency', 'parallel_shift_derivative': 'currency*years', 'rate_convention': 'annual continuously compounded decimals'},
        "numerical_contract":{'flat_simpson_subintervals': [128, 256, 512], 'affine_simpson_subintervals': 512, 'parallel_shift_bump': 0.0001, 'flat_reconciliation_tolerance': 1e-06, 'refinement_is_error_certificate': False},
        "assumptions":['Deterministic teaching cash flows and curves; no market calibration.', 'No default, termination or liquidity adjustment.', 'Continuous streams integrate over the stated horizon; supplied discrete dates are valued explicitly.', 'Finite-grid Simpson and central differences carry numerical error; reconciliation is not certification.'],
        "examples":examples,"integrated_case":{
        "flat_analytic_components":exact_components,
        "flat_analytic_discrete":exact_discrete,
        "flat_analytic_total":exact_total,
        "simpson_reconciliation":grids,
        "maximum_reported_absolute_discrepancy":max(row["absolute_error"] for row in grids),
        "affine_numerical_total":affine_value["total"],
        "flat_rate_derivative_1bp_bump":parallel_shift_derivative(
            streams,payments,flat,4,512,0.0001),
        "affine_rate_derivative_1bp_bump":parallel_shift_derivative(
            streams,payments,affine,4,512,0.0001),
    },"runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
