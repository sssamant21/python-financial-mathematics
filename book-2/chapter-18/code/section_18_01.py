"""Book 02 Section 18.1: financial numerical error taxonomy lab."""
import json
import math
from decimal import Context, Decimal, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow, localcontext
from fractions import Fraction

from typing import TypedDict


class Errors(TypedDict):
    absolute: float
    relative: float | None


class Estimate(TypedDict):
    estimate: float
    errors: Errors


class Approximation(TypedDict):
    exact: float  # Legacy field name for the rounded math.exp reference.
    first_order: float
    error: Errors


class Assessment(TypedDict):
    present_value_reference: float
    period_specification_error: Estimate
    rate_unit_error: Estimate
    simple_interest_model_error: Estimate
    discount_truncation_error: Estimate
    approximation: Approximation
    cancellation: dict[str, float]
    binary_float_example: float
    rounded_cents: str
    runtime_certified: bool
    independent_review_completed: bool


def finite(value: object, name: str) -> float:
    if not isinstance(value,(float,int)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def _round_result(value: Fraction | Decimal, name: str) -> float:
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside floating-point range")
    return result

def present_value(payment: float, rate: float, periods: float) -> float:
    c,r,n=(finite(v,name) for v,name in
           ((payment,"payment"),(rate,"rate"),(periods,"periods")))
    if c<0 or r<=-1 or n<0:
        raise ValueError("invalid payment, rate, or period")
    if c==0 or n==0 or r==0:
        return c
    # This coarse bound is beyond the combined payment and result ranges.
    if abs(n*math.log1p(r))>2000:
        raise ValueError("present value outside floating-point range")
    with localcontext(Context(prec=850,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        value=Decimal(c)*(1+Decimal(r))**(-Decimal(n))
    return _round_result(value,"present value")

def errors(reference: float, estimate: float) -> Errors:
    y=finite(reference,"reference")
    z=finite(estimate,"estimate")
    delta=abs(Fraction(z)-Fraction(y))
    return {"absolute":_round_result(delta,"absolute error"),
            "relative":None if y==0 else _round_result(
                delta/abs(Fraction(y)),"relative error")}

def exponential_approximation(x: float) -> Approximation:
    x=finite(x,"x")
    try:
        exact=math.exp(x)
    except OverflowError as exc:
        raise ValueError("exponential reference outside floating-point range") from exc
    if exact==0 or not math.isfinite(exact):
        raise ValueError("exponential reference outside floating-point range")
    first_order=1+x
    return {"exact":exact,"first_order":first_order,
            "error":errors(exact,first_order)}

def cancellation_demo(x: float = 1e-12) -> dict[str, float]:
    x=finite(x,"x")
    try:
        direct=math.exp(x)-1
        stable=math.expm1(x)
    except OverflowError as exc:
        raise ValueError("exponential change outside floating-point range") from exc
    # The direct path deliberately exhibits cancellation. Both paths can
    # legitimately round to -1 even if the exponential itself underflows.
    if not math.isfinite(stable) or (x!=0 and stable==0):
        raise ValueError("exponential change outside floating-point range")
    return {"x":x,"direct":direct,"stable":stable}

def money_cents(value: float) -> str:
    v=finite(value,"value")
    # A finite binary64 can need 309 integer digits and two cent digits.
    with localcontext(Context(prec=311,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        return str(Decimal(str(v)).quantize(Decimal("0.01")))

def assessment() -> Assessment:
    reference=present_value(1000,0.05,2)
    def scenario(estimate: float) -> Estimate:
        return {"estimate":estimate, "errors":errors(reference,estimate)}

    return {"present_value_reference":reference,
            "period_specification_error":scenario(present_value(1000,0.05,3)),
            "rate_unit_error":scenario(present_value(1000,5,2)),
            "simple_interest_model_error":scenario(1000/(1+2*0.05)),
            "discount_truncation_error":scenario(1000*(1-2*0.05)),
            "approximation":exponential_approximation(0.1),
            "cancellation":cancellation_demo(),
            "binary_float_example":0.1+0.2,
            "rounded_cents":money_cents(reference),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
