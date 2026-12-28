"""Book 02 Section 18.9: financial numerical solver and diagnostics."""

import json
import math

from collections.abc import Callable
from fractions import Fraction
from typing import TypedDict
from section_18_03 import finite as finite, upward, opposite_signs as opposite

Function = Callable[[float], float]


class Step(TypedDict):
    iteration: int
    lower: float
    upper: float
    proposal: float
    residual: float
    step_type: str


class Result(TypedDict):
    root: float
    bracket: tuple[float, float]
    width: float
    error_bound: float
    residual: float
    status: str
    iterations: int
    function_evaluations: int
    derivative_evaluations: int
    newton_steps: int
    bisection_steps: int
    tolerances: dict[str, float]
    max_iter: int
    trace: list[Step]
    runtime_certified: bool


class Assessment(TypedDict):
    zero_coupon: Result
    zero_coupon_analytic: float
    one_period_npv: Result
    one_period_analytic: float
    runtime_certified: bool
    independent_review_completed: bool


def solve(
    f: Function,
    df: Function,
    lower: float,
    upper: float,
    atol: float = 1e-12,
    rtol: float = 1e-12,
    max_iter: int = 200,
) -> Result:
    a, b = finite(lower, "lower"), finite(upper, "upper")
    atol, rtol = finite(atol, "atol"), finite(rtol, "rtol")
    if a >= b or atol <= 0 or rtol < 0:
        raise ValueError("invalid bracket or tolerances")
    if type(max_iter) is not int or max_iter < 1:
        raise ValueError("max_iter must be a positive integer")
    f_calls = d_calls = newton = bisection = 0
    trace: list[Step] = []

    def evaluate(x: float) -> float:
        nonlocal f_calls
        result = finite(f(x), "function value")
        f_calls += 1
        return result

    def derivative(x: float) -> float:
        nonlocal d_calls
        result = finite(df(x), "derivative value")
        d_calls += 1
        return result

    def report(
        root: float, residual: float, status: str, k: int, bracket: tuple[float, float]
    ) -> Result:
        lo, hi = bracket
        return {
            "root": root,
            "bracket": bracket,
            "width": upward(Fraction(hi) - Fraction(lo)),
            "error_bound": upward(
                max(Fraction(root) - Fraction(lo), Fraction(hi) - Fraction(root))
            ),
            "residual": residual,
            "status": status,
            "iterations": k,
            "function_evaluations": f_calls,
            "derivative_evaluations": d_calls,
            "newton_steps": newton,
            "bisection_steps": bisection,
            "tolerances": {"atol": atol, "rtol": rtol},
            "max_iter": max_iter,
            "trace": trace,
            "runtime_certified": False,
        }

    fa, fb = evaluate(a), evaluate(b)
    if fa == 0:
        return report(a, 0.0, "endpoint_root", 0, (a, a))
    if fb == 0:
        return report(b, 0.0, "endpoint_root", 0, (b, b))
    if not opposite(fa, fb):
        raise ValueError("initial bracket must have opposite signs")
    if not math.isfinite(b - a) or not math.isfinite(atol + rtol * max(abs(a), abs(b))):
        raise OverflowError("bracket width or tolerance exceeds float range")
    x = float((Fraction(a) + Fraction(b)) / 2)
    for k in range(max_iter + 1):
        left, right = Fraction(a), Fraction(b)
        width = right - left
        midpoint = float((left + right) / 2)
        limit = Fraction(atol) + Fraction(rtol) * max(abs(left), abs(right))
        if width <= limit or midpoint in (a, b) or k == max_iter:
            fm = evaluate(midpoint)
            if fm == 0:
                return report(midpoint, 0.0, "exact_root", k, (midpoint, midpoint))
            status = (
                "converged"
                if width <= limit
                else ("stagnation" if midpoint in (a, b) else "max_iter")
            )
            return report(midpoint, fm, status, k, (a, b))
        fx = evaluate(x)
        if fx == 0:
            return report(x, 0.0, "exact_root", k, (x, x))
        slope = derivative(x)
        proposal = None
        if slope != 0:
            candidate = x - fx / slope
            if (
                math.isfinite(candidate)
                and left + width / 4 < Fraction(candidate) < right - width / 4
            ):
                proposal = candidate
        if proposal is None:
            proposal = midpoint
            kind = "bisection"
            bisection += 1
        else:
            kind = "newton"
            newton += 1
        fp = evaluate(proposal)
        trace.append(
            {
                "iteration": k + 1,
                "lower": a,
                "upper": b,
                "proposal": proposal,
                "residual": fp,
                "step_type": kind,
            }
        )
        if fp == 0:
            return report(proposal, 0.0, "exact_root", k + 1, (proposal, proposal))
        if opposite(fa, fp):
            b, fb = proposal, fp
        else:
            a, fa = proposal, fp
        x = proposal
    raise AssertionError("unreachable")


def growth(rate: float) -> Fraction:
    """Keep the supplied binary rate exact until the last rounding."""
    r = finite(rate, "rate")
    if r <= -1:
        raise ValueError("rate must exceed -1")
    return 1 + Fraction(r)


def zero_coupon(rate: float) -> float:
    return float(1000 / growth(rate) ** 2 - 900)


def zero_coupon_derivative(rate: float) -> float:
    return float(-2000 / growth(rate) ** 3)


def one_period_npv(rate: float) -> float:
    return float(-1000 + 1100 / growth(rate))


def one_period_npv_derivative(rate: float) -> float:
    return float(-1100 / growth(rate) ** 2)


def assessment() -> Assessment:
    return {
        "zero_coupon": solve(zero_coupon, zero_coupon_derivative, 0, 0.2),
        "zero_coupon_analytic": math.sqrt(10 / 9) - 1,
        "one_period_npv": solve(one_period_npv, one_period_npv_derivative, 0, 0.2),
        "one_period_analytic": 0.1,
        "runtime_certified": False,
        "independent_review_completed": False,
    }


if __name__ == "__main__":
    print(json.dumps(assessment(), indent=2, allow_nan=False))
