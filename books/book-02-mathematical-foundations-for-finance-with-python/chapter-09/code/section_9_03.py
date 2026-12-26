"""Book 02 Section 9.3: first-order Taylor approximation."""
import math
from collections.abc import Callable, Iterable
from typing import TypedDict
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

class ChangeReport(TypedDict):
    baseline_value: float
    exact_change: float
    linear_change: float
    linear_value: float
    signed_error: float
    absolute_error: float
    relative_change_error: float | None


class ShockRow(ChangeReport):
    shock: float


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

def _report_fraction(exact: Fraction) -> float:
    try:
        result = float(exact)
    except OverflowError as exc:
        raise ValueError("Taylor report outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError("Taylor report outside finite float range")
    return result

def linear_taylor(value: float, derivative: float, shock: float) -> float:
    v, d, h = finite(value,"value"), finite(derivative,"derivative"), finite(shock,"shock")
    exact = Fraction(v)+Fraction(d)*Fraction(h)
    if exact == 0:
        return v+d*h
    return _report_fraction(exact)

def compare_change(function: Callable[[float], float], derivative: Callable[[float], float], baseline: float, shock: float) -> ChangeReport:
    if not callable(function) or not callable(derivative):
        raise TypeError("function and derivative must be callable")
    x, h = finite(baseline,"baseline"), finite(shock,"shock")
    point = x+h
    if not math.isfinite(point):
        raise ValueError("shocked point must be finite")
    v0 = finite(function(x),"baseline value")
    v1 = finite(function(point),"shocked value")
    slope = finite(derivative(x),"derivative")
    V,W,D,H = map(Fraction,(v0,v1,slope,h))
    exact, approx = W-V, D*H
    error = exact-approx
    return {"baseline_value":v0, "exact_change":_report_fraction(exact),
            "linear_change":_report_fraction(approx), "linear_value":_report_fraction(V+approx),
            "signed_error":_report_fraction(error), "absolute_error":_report_fraction(abs(error)),
            "relative_change_error":None if exact == 0 else _report_fraction(abs(error)/abs(exact))}

def discount_value(cash_flow: float, years: float, rate: float) -> float:
    c, t, r = finite(cash_flow,"cash_flow"), finite(years,"years"), finite(rate,"rate")
    if c <= 0 or t < 0:
        raise ValueError("cash_flow must be positive and years nonnegative")
    if t == 0:
        return c
    exponent = -Fraction(t)*Fraction(r)
    # A finite binary64 coefficient cannot rescue these exponent bounds.
    if exponent > 10000:
        raise ValueError("discounted value outside finite float range")
    if exponent < -10000:
        return 0.0
    with localcontext(Context(prec=1300,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        power = Decimal(exponent.numerator)/Decimal(exponent.denominator)
        result = float(Decimal(c)*power.exp())
    if not math.isfinite(result):
        raise ValueError("discounted value outside finite float range")
    return result

def discount_shock(cash_flow: float, years: float, rate: float, shock: float) -> ChangeReport:
    c, t, r, h = (finite(v,n) for v,n in
                  ((cash_flow,"cash_flow"),(years,"years"),
                   (rate,"rate"),(shock,"shock")))
    v0 = discount_value(c,t,r)
    C,T,R,H = map(Fraction,(c,t,r,h))
    power, z = -T*R, -T*H
    if z == 0:
        zero = -t*0.0*h
        return {"baseline_value":v0, "exact_change":zero,
                "linear_change":zero, "linear_value":v0+zero,
                "signed_error":0.0, "absolute_error":0.0,
                "relative_change_error":None}
    with localcontext(Context(prec=1700,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(x: Fraction) -> Decimal:return Decimal(x.numerator)/Decimal(x.denominator)
        def report(value: Decimal) -> float:
            result = float(value)
            if not math.isfinite(result):
                raise ValueError("shock report outside finite float range")
            return result
        def amount(coefficient: Decimal, exponent: Fraction) -> float:
            if coefficient == 0:
                return float(coefficient)
            if exponent > 10000:
                raise ValueError("shock report outside finite float range")
            if exponent < -10000:
                return -0.0 if coefficient < 0 else 0.0
            return report(coefficient*dec(exponent).exp())
        dc, dz = Decimal(c), dec(z)
        # B*(exp(z)-1) and B*(exp(z)-1-z),scaled before float reporting.
        if z > 0:
            damp = Decimal(0) if z > 10000 else (-dz).exp()
            delta_factor = 1-damp
            error_factor = 1-(1+dz)*damp
            exact = amount(dc*delta_factor,power+z)
            error = amount(dc*error_factor,power+z)
        else:
            w = -dz
            damp = Decimal(0) if -z > 10000 else (-w).exp()
            delta_factor = 1-damp
            error_factor = w-delta_factor
            exact = amount(-dc*delta_factor,power)
            error = amount(dc*error_factor,power)
        approx = amount(dc*dz,power)
        linear = amount(dc*(1+dz),power)
        relative = report(error_factor/delta_factor)
    return {"baseline_value":v0, "exact_change":exact,
            "linear_change":approx, "linear_value":linear,
            "signed_error":error, "absolute_error":abs(error),
            "relative_change_error":relative}

def discount_step_ladder(cash_flow: float, years: float, rate: float, steps: Iterable[float]) -> list[ShockRow]:
    c, t, r = (finite(v,n) for v,n in
               ((cash_flow,"cash_flow"),(years,"years"),(rate,"rate")))
    if c <= 0 or t < 0:
        raise ValueError("cash_flow must be positive and years nonnegative")
    return [{"shock":finite(h,"shock"),
             **discount_shock(c,t,r,h)} for h in steps]

def revenue(quantity: float) -> float:
    q = finite(quantity,"quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    if q == 0:
        return q
    Q = Fraction(q)
    return _report_fraction(40*Q-Q*Q/10)

def revenue_derivative(quantity: float) -> float:
    q = finite(quantity,"quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    return _report_fraction(40-Fraction(q)/5)

if __name__ == "__main__":
    import json
    report = {
        "quadratic":compare_change(lambda x:x*x,lambda x:2*x,3,0.2),
        "discount_10bp":discount_shock(10000,5,0.04,0.001),
        "discount_ladder":discount_step_ladder(10000,5,0.04,
                                             (0.01,0.005,0.001,0.0001)),
        "revenue":compare_change(revenue,revenue_derivative,100,5)}
    print(json.dumps(report,indent=2,allow_nan=False))
