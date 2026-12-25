"""Section 8.9: analytic versus numerical derivative comparator."""
from collections.abc import Callable, Iterable
from typing import NotRequired, TypedDict
import json
import math
from fractions import Fraction
from section_8_01 import _scaled_pv

Function = Callable[[float], float]
Model = tuple[Function, Function, Function, float, str]
Estimate = TypedDict("Estimate", {
    "estimate": float, "signed_error": float, "absolute_error": float, "pass": bool,
})


class SecondEstimate(Estimate):
    analytic: float


class Comparison(TypedDict):
    x: float
    step: float
    analytic_first: float
    abs_tol: float
    rel_tol: float
    comparison_rule: str
    first_derivatives: dict[str, Estimate]
    second_derivative: NotRequired[SecondEstimate]


class ModelReport(TypedDict):
    variable_unit: str
    comparisons: list[Comparison]


def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def evaluated(function: Function, x: float) -> float:
    if not callable(function):
        raise TypeError("function must be callable")
    return finite(function(x), "function result")

def _report(exact: Fraction, zero: float = 0.0) -> float:
    if exact == 0:
        return zero
    try:
        return finite(float(exact), "derivative estimate")
    except OverflowError as exc:
        raise ValueError("derivative estimate outside finite float range") from exc

def _within_tolerance(error: float, absolute: float, relative: float, analytic: float) -> bool:
    # Exact threshold for the represented finite report fields and controls.
    return abs(Fraction(error)) <= Fraction(absolute)+Fraction(relative)*abs(Fraction(analytic))

def compare_derivatives(function: Function, first: Function, x: float, step: float, second: Function | None = None, abs_tol: float = 1e-5, rel_tol: float = 1e-5) -> Comparison:
    if not callable(first):
        raise TypeError("first derivative must be callable")
    if second is not None and not callable(second):
        raise TypeError("second derivative must be callable")
    x, h = finite(x, "x"), finite(step, "step")
    a, r = finite(abs_tol, "abs_tol"), finite(rel_tol, "rel_tol")
    if h <= 0 or a < 0 or r < 0:
        raise ValueError("step must be positive and tolerances nonnegative")
    if x+h == x or x-h == x or x+h/2 == x or x-h/2 == x:
        raise ValueError("step is too small to perturb x")
    if not math.isfinite(x+h) or not math.isfinite(x-h) or not math.isfinite(2*h):
        raise ValueError("perturbations and denominator must be finite")
    if second is not None and (h*h==0 or not math.isfinite(h*h)):
        raise ValueError("squared step must be finite and nonzero")
    f0, fp, fm = (evaluated(function, z) for z in (x, x+h, x-h))
    fhp, fhm = (evaluated(function, z) for z in (x+h/2, x-h/2))
    analytic_first = evaluated(first, x)
    F0, FP, FM, FHP, FHM = map(Fraction, (f0,fp,fm,fhp,fhm))
    H = Fraction(h)
    # In the subnormal range h/2 may round to a different spacing.
    half = Fraction(h/2)
    coarse, fine = (FP-FM)/(2*H), (FHP-FHM)/(2*half)
    forward = _report((FP-F0)/H, fp-f0 if fp == f0 else 0.0)
    backward = _report((F0-FM)/H, f0-fm if f0 == fm else 0.0)
    centered = _report(coarse, fp-fm if fp == fm else 0.0)
    richardson_zero = ((4*((fhp-fhm)/h)-(fp-fm)/(2*h))/3
                       if coarse == 0 and fine == 0 else 0.0)
    # Cancel the leading squared-step error using the two represented steps.
    weight = (H/half)**2
    richardson = _report((weight*fine-coarse)/(weight-1), richardson_zero)
    methods: dict[str, Estimate] = {}
    for name, approx in (("forward",forward),("backward",backward),
                         ("centered",centered),("richardson",richardson)):
        approx = finite(approx, "derivative estimate")
        error = finite(approx-analytic_first, "signed derivative error")
        methods[name] = {"estimate":approx,"signed_error":error,
                         "absolute_error":abs(error),
                         "pass":_within_tolerance(error,a,r,analytic_first)}
    result: Comparison = {"x":x,"step":h,"analytic_first":analytic_first,
              "abs_tol":a,"rel_tol":r,
              "comparison_rule":"abs(error) <= abs_tol + rel_tol*abs(analytic)",
              "first_derivatives":methods}
    if second is not None:
        analytic_second = evaluated(second, x)
        second_zero = (fp-2*f0+fm)/(h*h) if fp == f0 == fm == 0 else 0.0
        estimate = _report((FP-2*F0+FM)/(H*H),second_zero)
        error = finite(estimate-analytic_second, "signed second derivative error")
        result["second_derivative"] = {
            "analytic":analytic_second,"estimate":estimate,
            "signed_error":error,"absolute_error":abs(error),
            "pass":_within_tolerance(error,a,r,analytic_second)}
    return result

def step_ladder(function: Function, first: Function, x: float, steps: Iterable[float], second: Function | None = None, abs_tol: float = 1e-5, rel_tol: float = 1e-5) -> list[Comparison]:
    return [compare_derivatives(function, first, x, step, second,
                                abs_tol, rel_tol) for step in steps]

def accumulation_model() -> Model:
    principal, rate = Fraction(1000), Fraction(0.04)
    def expression(t: float, order: int) -> float:
        t = finite(t, "years")
        return _scaled_pv(principal*rate**order,rate*Fraction(t))
    return (lambda t:expression(t,0),lambda t:expression(t,1),
            lambda t:expression(t,2),5.0,"years")

def discounted_cash_flow_model() -> Model:
    def expression(rate: float, order: int) -> float:
        rate = finite(rate, "rate")
        return _scaled_pv(Fraction(5000)*Fraction(-4)**order,-4*Fraction(rate))
    return (lambda rate:expression(rate,0),lambda rate:expression(rate,1),
            lambda rate:expression(rate,2),0.03,"decimal rate")

def profit_model() -> Model:
    def quantity(q: float) -> Fraction:
        q = finite(q, "quantity")
        if not 0 <= q <= 500:
            raise ValueError("quantity must be in [0,500]")
        return Fraction(q)
    def f(q: float) -> float:
        units = quantity(q)
        return _report(-1000+80*units-units*units/4)
    def d1(q: float) -> float:
        return _report(80-quantity(q)/2)
    def d2(q: float) -> float:
        quantity(q)
        return -0.5
    return f,d1,d2,160.0,"units"

def ratio_model() -> Model:
    def denominator(x: float) -> Fraction:
        x = finite(x, "x")
        if x <= 0:
            raise ValueError("x must be positive")
        return Fraction(50)+3*Fraction(x)
    def f(x: float) -> float:
        d = denominator(x)
        # x=(d-50)/3; evaluate the complete rational expression.
        return _report((100+8*(d-50)/3)/d)
    def d1(x: float) -> float:
        return _report(Fraction(100)/denominator(x)**2)
    def d2(x: float) -> float:
        return _report(Fraction(-600)/denominator(x)**3)
    return f,d1,d2,2.0,"time units"

def run_demo(*, full: bool = False) -> dict[str, ModelReport]:
    models = {
        "accumulation":accumulation_model(),
        "discounted_cash_flow":discounted_cash_flow_model(),
        "profit":profit_model(),
        "ratio":ratio_model()}
    steps = (1e-2, 1e-3, 1e-4, 1e-5)
    if full:
        f, d1, d2, _, unit = profit_model()
        models["profit_100"] = (f, d1, d2, 100.0, unit)
    ladder = (*steps, 1e-6) if full else steps
    report: dict[str, ModelReport] = {}
    for name, (f, d1, d2, x, unit) in models.items():
        report[name] = {"variable_unit":unit,
                        "comparisons":step_ladder(f, d1, x, ladder, d2)}
    return report

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Include q=100 and the 1e-6 step")
    print(json.dumps(run_demo(full=parser.parse_args().full), indent=2, allow_nan=False))
