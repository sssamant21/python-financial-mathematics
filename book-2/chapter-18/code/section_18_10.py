"""Book 02 Section 18.10: Chapter 18 applied exercises and reference calculations."""

import json
import math
from section_18_07 import central_difference as _shared_central_difference
import section_18_06 as interpolation_lab
import section_18_09 as solver_project
import section_18_07 as numerical_lab
from section_18_05 import periodic_npv as _shared_periodic_npv

from collections.abc import Callable, Sequence
from typing import TypedDict
from section_18_03 import Result, bisection, finite as finite

Function = Callable[[float], float]


class Comparison(TypedDict):
    bisection: Result
    safeguarded_newton: solver_project.Result
    bisection_width: float
    bisection_residual: float
    bisection_function_evaluations: int
    bisection_residual_evaluations: int
    initial_bracket: tuple[float, float]
    absolute_width_tolerance: float
    model: str
    count_convention: str


class Sensitivity(TypedDict):
    rate: float
    face: float
    years: float
    price: float
    analytic_first_derivative: float
    analytic_second_derivative: float
    analytic_duration: float
    analytic_convexity: float
    rows: list[dict[str, float]]
    error_reference: str
    step_selection: str
    rate_convention: str


class PVStudy(TypedDict):
    cashflow_rate: float
    discount_rate: float
    years: float
    analytic_reference: float
    rows: list[dict[str, float]]
    refinement: list[dict[str, float]]
    refinement_estimate_is_bound: bool
    rate_convention: str
    cashflow_units: str
    pv_units: str
    error_reference: str


class Assessment(TypedDict):
    yield_reference: float
    yield_solution: Result
    solver_comparison: Comparison
    interpolation_comparison: interpolation_lab.Financial
    sensitivity_study: Sensitivity
    continuous_pv_study: PVStudy
    multiple_irr_solutions: tuple[Result, Result]
    required_return_npvs: list[dict[str, float]]
    rate_interpolation: float
    discount_interpolation: float
    discount_log_interpolation: float
    discount_from_rate_interpolation: float
    duration_estimate: float
    duration_reference: float
    simpson_continuous_pv: float
    continuous_pv_reference: float
    runtime_certified: bool
    independent_review_completed: bool


def zero_price(r: float, face: float = 1000.0, years: float = 2.0) -> float:
    return numerical_lab.zero_price(r, face, years)


def npv(rate: float, flows: Sequence[float]) -> float:
    return _shared_periodic_npv(rate, flows)


def bisect(
    f: Function, a: float, b: float, tol: float = 1e-12, max_iter: int = 200
) -> Result:
    return bisection(f, a, b, atol=tol, rtol=0.0, max_iter=max_iter)


def interpolate(x0: float, y0: float, x1: float, y1: float, x: float) -> float:
    return interpolation_lab.linear_segment(x0, y0, x1, y1, x)


def central_derivative(f: Function, x: float, h: float) -> float:
    return _shared_central_difference(f, x, h)


def simpson(f: Function, a: float, b: float, n: int) -> float:
    return numerical_lab.simpson(f, a, b, n)


def solver_comparison() -> Comparison:
    calls = 0

    def objective(rate: float) -> float:
        nonlocal calls
        calls += 1
        return zero_price(rate) - 900

    bisection = bisect(objective, 0.0, 0.2, tol=1e-12, max_iter=200)
    safeguarded = solver_project.solve(
        solver_project.zero_coupon,
        solver_project.zero_coupon_derivative,
        0.0,
        0.2,
        atol=1e-12,
        rtol=0.0,
        max_iter=200,
    )
    return {
        "bisection": bisection,
        "safeguarded_newton": safeguarded,
        "bisection_width": bisection["width"],
        "bisection_residual": zero_price(bisection["root"]) - 900,
        "bisection_function_evaluations": calls,
        "bisection_residual_evaluations": 1,
        "initial_bracket": (0.0, 0.2),
        "absolute_width_tolerance": 1e-12,
        "model": "face1000,price900,maturity2; annual effective rate",
        "count_convention": "solver calls; separate bisection residual verification",
    }


def sensitivity_study() -> Sensitivity:
    rate = 0.05
    price = numerical_lab.zero_price(rate)
    first = -2000 / (1 + rate) ** 3
    second = 6000 / (1 + rate) ** 4
    rows: list[dict[str, float]] = []
    for h in (2e-4, 1e-4, 5e-5):
        forward = numerical_lab.forward_difference(numerical_lab.zero_price, rate, h)
        central = numerical_lab.central_difference(numerical_lab.zero_price, rate, h)
        curvature = numerical_lab.second_difference(numerical_lab.zero_price, rate, h)
        rows.append(
            {
                "step": h,
                "forward_derivative": forward,
                "central_derivative": central,
                "second_derivative": curvature,
                "numerical_duration": -central / price,
                "numerical_convexity": curvature / price,
                "forward_error": forward - first,
                "central_error": central - first,
                "second_error": curvature - second,
            }
        )
    return {
        "rate": rate,
        "face": 1000.0,
        "years": 2.0,
        "price": price,
        "analytic_first_derivative": first,
        "analytic_second_derivative": second,
        "analytic_duration": 2 / (1 + rate),
        "analytic_convexity": 6 / (1 + rate) ** 2,
        "rows": rows,
        "error_reference": "retained rounded analytic derivatives",
        "step_selection": "diagnostic only; no optimal step selected",
        "rate_convention": "annual effective",
    }


def continuous_pv_study() -> PVStudy:
    cashflow, rate, years = 100.0, 0.03, 5.0
    exact = numerical_lab.continuous_cashflow_pv(cashflow, rate, years)

    def integrand(t: float) -> float:
        return cashflow * math.exp(-rate * t)

    rows: list[dict[str, float]] = []
    for n in (20, 40, 80):
        trap = numerical_lab.trapezoid(integrand, 0.0, years, n)
        simp = numerical_lab.simpson(integrand, 0.0, years, n)
        rows.append(
            {
                "panels": n,
                "step": years / n,
                "trapezoid": trap,
                "simpson": simp,
                "trapezoid_error": trap - exact,
                "simpson_error": simp - exact,
            }
        )
    refinement: list[dict[str, float]] = []
    for coarse, fine in zip(rows, rows[1:]):
        refinement.append(
            {
                "coarse_panels": coarse["panels"],
                "fine_panels": fine["panels"],
                "trapezoid_error_ratio": abs(
                    coarse["trapezoid_error"] / fine["trapezoid_error"]
                ),
                "simpson_error_ratio": abs(
                    coarse["simpson_error"] / fine["simpson_error"]
                ),
            }
        )
    return {
        "cashflow_rate": cashflow,
        "discount_rate": rate,
        "years": years,
        "analytic_reference": exact,
        "rows": rows,
        "refinement": refinement,
        "refinement_estimate_is_bound": False,
        "rate_convention": "continuous compounding",
        "cashflow_units": "currency per year",
        "pv_units": "currency",
        "error_reference": "retained rounded analytic_reference",
    }


def assessment() -> Assessment:
    yield_reference = math.sqrt(10 / 9) - 1
    comparison = solver_comparison()
    solved = comparison["bisection"]
    two_irrs = (
        bisect(lambda r: npv(r, (-100, 230, -132)), 0, 0.15),
        bisect(lambda r: npv(r, (-100, 230, -132)), 0.15, 0.3),
    )
    curve = interpolation_lab.financial_comparison()
    rate = curve["rate_midpoint"]
    sensitivity = sensitivity_study()
    pv_study = continuous_pv_study()
    return {
        "yield_reference": yield_reference,
        "yield_solution": solved,
        "solver_comparison": comparison,
        "interpolation_comparison": curve,
        "sensitivity_study": sensitivity,
        "continuous_pv_study": pv_study,
        "multiple_irr_solutions": two_irrs,
        "required_return_npvs": [
            {"required_return": r, "npv": npv(r, (-100, 230, -132))}
            for r in (0.05, 0.15, 0.25)
        ],
        "rate_interpolation": rate,
        "discount_interpolation": curve["discount_linear"],
        "discount_log_interpolation": curve["discount_log_linear"],
        "discount_from_rate_interpolation": curve["discount_from_rate"],
        "duration_estimate": sensitivity["rows"][1]["numerical_duration"],
        "duration_reference": 2 / 1.05,
        "simpson_continuous_pv": pv_study["rows"][1]["simpson"],
        "continuous_pv_reference": pv_study["analytic_reference"],
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
