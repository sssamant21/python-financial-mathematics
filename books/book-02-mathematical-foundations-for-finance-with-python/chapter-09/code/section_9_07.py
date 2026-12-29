"""Section 9.7: kinks, one-sided derivatives, and payoff scenarios."""
import math
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow
from typing import Callable, TypedDict


class Slopes(TypedDict):
    left: float
    right: float
    differentiable: bool


class Scenario(TypedDict):
    baseline_value: float
    shocked_value: float
    exact_change: float
    left_slope: float
    right_slope: float
    differentiable: bool



def finite(value: float, name: str) -> float:
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def call_payoff(spot: float, strike: float) -> float:
    s,k=finite(spot,"spot"),finite(strike,"strike")
    if s<0 or k<=0:
        raise ValueError("spot must be nonnegative and strike positive")
    return max(s-k,0.0)

def put_payoff(spot: float, strike: float) -> float:
    s,k=finite(spot,"spot"),finite(strike,"strike")
    if s<0 or k<=0:
        raise ValueError("spot must be nonnegative and strike positive")
    return max(k-s,0.0)

def call_slopes(spot: float, strike: float) -> Slopes:
    """At zero, left and differentiable refer to the algebraic extension only."""
    s,k=finite(spot,"spot"),finite(strike,"strike")
    call_payoff(s,k)
    if s<k:
        return {"left":0.0,"right":0.0,"differentiable":True}
    if s>k:
        return {"left":1.0,"right":1.0,"differentiable":True}
    return {"left":0.0,"right":1.0,"differentiable":False}

def put_slopes(spot: float, strike: float) -> Slopes:
    """At zero, left and differentiable refer to the algebraic extension only."""
    s,k=finite(spot,"spot"),finite(strike,"strike")
    put_payoff(s,k)
    if s<k:
        return {"left":-1.0,"right":-1.0,"differentiable":True}
    if s>k:
        return {"left":0.0,"right":0.0,"differentiable":True}
    return {"left":-1.0,"right":0.0,"differentiable":False}

def capped_floored_payment(rate: float, notional: float, floor: float, cap: float) -> float:
    r,n,a,c=(finite(v,name) for v,name in
             ((rate,"rate"),(notional,"notional"),(floor,"floor"),(cap,"cap")))
    if n<=0 or a>=c:
        raise ValueError("notional must be positive and floor less than cap")
    payment=n*min(max(r,a),c)
    if not math.isfinite(payment):
        raise ValueError("cap/floor payment outside finite float range")
    return payment

def cap_floor_slopes(rate: float, notional: float, floor: float, cap: float) -> Slopes:
    r,n,a,c=(finite(v,name) for v,name in
             ((rate,"rate"),(notional,"notional"),(floor,"floor"),(cap,"cap")))
    capped_floored_payment(r,n,a,c)
    if r<a or r>c:
        left=right=0.0
    elif a<r<c:
        left=right=n
    elif r==a:
        left,right=0.0,n
    else:
        left,right=n,0.0
    return {"left":left,"right":right,"differentiable":left==right}

def difference_report(function: Callable[[float], float], point: float, step: float) -> dict[str, float]:
    """Finite sampled quotients at rounded grid points, nominal h denominator."""
    if not callable(function):
        raise TypeError("function must be callable")
    x,h=finite(point,"point"),finite(step,"step")
    xm,xp=x-h,x+h
    if h<=0 or not math.isfinite(xm) or not math.isfinite(xp) or xm==x or xp==x:
        raise ValueError("step must form finite distinct neighboring points")
    f0=finite(function(x),"f(point)")
    fm=finite(function(xm),"f(point-step)")
    fp=finite(function(xp),"f(point+step)")
    A,B,C,H=map(Fraction,(f0,fm,fp,h))
    values=((A-B)/H,(C-A)/H,(C-B)/(2*H))
    try:
        reported=[float(value) for value in values]
    except OverflowError as exc:
        raise ValueError("difference report outside finite float range") from exc
    if not all(math.isfinite(value) for value in reported):
        raise ValueError("difference report outside finite float range")
    return dict(zip(("left_difference","right_difference","centered_difference"),reported))

def call_scenario(spot: float, strike: float, shock: float, rate: float=0, years: float=0) -> Scenario:
    """At zero the slope flags describe the extension, as in call_slopes."""
    s,k,h,r,t=(finite(v,name) for v,name in
               ((spot,"spot"),(strike,"strike"),(shock,"shock"),
                (rate,"rate"),(years,"years")))
    if t<0:
        raise ValueError("years must be nonnegative")
    call_payoff(s,k)
    shifted=s+h
    call_payoff(shifted,k)
    S,K,P,R,T=map(Fraction,(s,k,shifted,r,t))
    with localcontext(Context(prec=1700,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal: return Decimal(value.numerator)/Decimal(value.denominator)
        def report(value: Decimal) -> float:
            result=float(value)
            if not math.isfinite(result):
                raise ValueError("scenario report outside finite float range")
            return result
        exponent=-R*T
        if exponent>10000:
            raise ValueError("nonfinite discount factor")
        factor=Decimal(0) if exponent < -10000 else dec(exponent).exp()
        report(factor)  # Deliberately retain unreturned finite-factor prerequisite.
        base=max(S-K,Fraction(0));changed=max(P-K,Fraction(0))
        slopes=call_slopes(s,k)
        return {"baseline_value":report(factor*dec(base)),
                "shocked_value":report(factor*dec(changed)),
                "exact_change":report(factor*dec(changed-base)),
                "left_slope":report(factor*Decimal(slopes["left"])),
                "right_slope":report(factor*Decimal(slopes["right"])),
                "differentiable":slopes["differentiable"]}

if __name__=="__main__":
    import json
    result={
        "call_at_strike":call_slopes(100,100),
        "put_at_strike":put_slopes(100,100),
        "finite_differences":difference_report(lambda x:call_payoff(x,100),100,2),
        "call_up":call_scenario(100,100,2,0.04,2),
        "call_down":call_scenario(100,100,-2,0.04,2),
        "cap_at_threshold":cap_floor_slopes(0.05,1000,0.02,0.05)}
    print(json.dumps(result,indent=2,allow_nan=False))
