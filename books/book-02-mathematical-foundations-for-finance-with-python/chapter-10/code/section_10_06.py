"""Section 10.6: improper integrals and infinite horizons."""
import json
import math
from typing import NotRequired, TypedDict
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

class Scenario(TypedDict):
    growth: float
    discount: float
    converges: bool
    finite_horizons: dict[str, float]
    perpetuity: NotRequired[float]
    tail_at_100: NotRequired[float]
    one_percent_tail_horizon: NotRequired[float]


class Assessment(TypedDict):
    scenarios: list[Scenario]
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: float, name: str) -> float:
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        v=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(v):
        raise ValueError(f"{name} must be finite")
    return v

def inputs(payment: float, growth: float, discount: float) -> tuple[float, float]:
    c=finite(payment,"payment")
    g=finite(growth,"growth")
    r=finite(discount,"discount")
    delta=r-g
    if not math.isfinite(delta):
        raise ValueError("nonfinite net decay")
    return c,delta

def _finite_exponential_integral(c: Fraction, k: Fraction, t: Fraction) -> float:
    # Inputs are exact fractions of validated finite floats. Preserve the full
    # growth-minus-discount difference and scale before final float reporting.
    if not c or not t:
        return 0.0
    if not k:
        value=c*t
        try:
            result=float(value)
        except OverflowError as exc:
            raise ValueError("nonfinite exponential integral") from exc
    else:
        exponent=k*t
        high,gap=max(Fraction(0),exponent),abs(exponent)
        if high>10000:
            raise ValueError("nonfinite exponential integral")
        with localcontext(Context(prec=800,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
            def decimal(value: Fraction) -> Decimal:
                return Decimal(value.numerator)/Decimal(value.denominator)
            tail=Decimal(1) if gap>10000 else Decimal(1)-(-decimal(gap)).exp()
            magnitude=abs(decimal(c/k))*decimal(high).exp()*tail
            result=float(-magnitude if c<0 else magnitude)
    if not math.isfinite(result):
        raise ValueError("nonfinite exponential integral")
    return result

def finite_horizon_pv(payment: float, growth: float, discount: float, horizon: float) -> float:
    c=Fraction(finite(payment,"payment"))
    g=Fraction(finite(growth,"growth"))
    r=Fraction(finite(discount,"discount"))
    t=Fraction(finite(horizon,"horizon"))
    if t<0:
        raise ValueError("horizon must be nonnegative")
    return _finite_exponential_integral(c,g-r,t)

def perpetuity_pv(payment: float, growth: float, discount: float) -> float:
    # Preserve the exact represented decay difference through convergence
    # classification and the complete quotient. Other helpers retain their
    # own declared finite-horizon/tail contracts.
    c=Fraction(finite(payment,"payment"))
    g=Fraction(finite(growth,"growth"))
    r=Fraction(finite(discount,"discount"))
    if not c:
        return 0.0
    d=r-g
    if d<=0:
        raise ValueError("nonzero exponential perpetuity diverges: require discount > growth")
    try:
        result=float(c/d)
    except OverflowError as exc:
        raise ValueError("nonfinite perpetuity") from exc
    if not math.isfinite(result):
        raise ValueError("nonfinite perpetuity")
    return result

def tail_value(payment: float, growth: float, discount: float, horizon: float) -> float:
    c=Fraction(finite(payment,"payment"))
    g=Fraction(finite(growth,"growth"))
    r=Fraction(finite(discount,"discount"))
    t=Fraction(finite(horizon,"horizon"))
    if t<0:
        raise ValueError("horizon must be nonnegative")
    if not c:
        return 0.0
    d=r-g
    if d<=0:
        raise ValueError("tail requires a convergent perpetuity")
    value: Fraction | Decimal
    if not t:
        value=c/d
    elif d*t>10000:
        return 0.0
    else:
        with localcontext(Context(prec=800,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
            def decimal(v: Fraction) -> Decimal:
                return Decimal(v.numerator)/Decimal(v.denominator)
            value=decimal(c/d)*(-decimal(d*t)).exp()
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError("nonfinite tail") from exc
    if not math.isfinite(result):
        raise ValueError("nonfinite tail")
    return result

def horizon_for_tail_fraction(growth: float, discount: float, fraction: float) -> float:
    g=Fraction(finite(growth,"growth"))
    r=Fraction(finite(discount,"discount"))
    f=finite(fraction,"fraction")
    d=r-g
    if d<=0:
        raise ValueError("require discount > growth")
    if not 0<f<1:
        raise ValueError("fraction must be between 0 and 1")
    with localcontext(Context(prec=800,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        decay=Decimal(d.numerator)/Decimal(d.denominator)
        value=-Decimal.from_float(f).ln()/decay
        result=float(value)
        if not math.isfinite(result):
            raise ValueError("nonfinite target horizon")
        # Report an upper float, including a minimum-subnormal report when a
        # nearest report would be zero. No finite upper float means rejection.
        if Decimal.from_float(result)<value:
            result=math.nextafter(result,math.inf)
        if not math.isfinite(result):
            raise ValueError("no finite upper target horizon")
        return result

def p_integral_from_one(p: float) -> float:
    power=Fraction(finite(p,"p"))
    if power<=1:
        raise ValueError("integral diverges for p <= 1")
    return float(1/(power-1))

def assessment() -> Assessment:
    rows: list[Scenario] = []
    for growth in (0,0.02,0.04,0.049,0.05):
        converges=growth<0.05
        row: Scenario = {"growth":growth,"discount":0.05,"converges":converges,
             "finite_horizons":{str(t):finite_horizon_pv(1000,growth,0.05,t)
                                for t in (10,30,100)}}
        if converges:
            row["perpetuity"]=perpetuity_pv(1000,growth,0.05)
            row["tail_at_100"]=tail_value(1000,growth,0.05,100)
            row["one_percent_tail_horizon"]=horizon_for_tail_fraction(growth,0.05,0.01)
        rows.append(row)
    return {"scenarios":rows,"runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
