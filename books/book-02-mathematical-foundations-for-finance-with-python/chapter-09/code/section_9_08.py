"""Section 9.8: reproducible valuation sensitivity and scenario reports."""
import json
import math
from fractions import Fraction
from decimal import Context, Decimal, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

from collections.abc import Iterable
from typing import NotRequired, TypedDict

Flows = Iterable[tuple[float, float]]


class Changes(TypedDict):
    exact_change: float
    linear_change: float
    quadratic_change: float
    linear_error: float
    quadratic_error: float
    absolute_linear_error: float
    absolute_quadratic_error: float


class Row(Changes):
    exact_value: float
    linear_value: float
    quadratic_value: float
    shock_bp: float
    shock_decimal: float
    linear_within_tolerance: NotRequired[bool]
    quadratic_within_tolerance: NotRequired[bool]


class ParallelReport(TypedDict):
    model: str
    baseline_rate: float
    baseline_value: float
    first_derivative: float
    second_derivative: float
    duration: float
    convexity: float
    cash_flows: list[dict[str, float]]
    error_tolerance_currency: float | None
    scenarios: list[Row]


class SpotReport(Changes):
    model: str
    baseline_value: float
    spot_rates: list[float]
    shock_bp: list[float]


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

def validate_flows(flows: Flows) -> list[tuple[float, float]]:
    items=list(flows)
    if not items:
        raise ValueError("at least one cash flow required")
    result=[]
    for cash,years in items:
        c,t=finite(cash,"cash"),finite(years,"years")
        if c<=0 or t<0:
            raise ValueError("cash must be positive and years nonnegative")
        result.append((c,t))
    return result

def bp_to_decimal(basis_points: float) -> float:
    return finite(basis_points,"basis_points")/10000.0

def scenario_from_terms(terms: Iterable[float], years: Iterable[float], shocks: Iterable[float]) -> Changes:
    """Complete seven-field change/error report on represented baseline terms.

    Vectors are consumed once and must have equal lengths; empty is allowed.
    Terms/times are finite nonnegative numbers; shocks finite. No independent
    baseline-value eligibility gate is added by this direct helper.
    """
    values=[finite(x,"term") for x in terms]
    times=[finite(x,"years") for x in years]
    bumps=[finite(x,"shock") for x in shocks]
    if len(values)!=len(times) or len(values)!=len(bumps):
        raise ValueError("term, time and shock vectors must have equal lengths")
    if any(x<0 for x in values) or any(x<0 for x in times):
        raise ValueError("terms and years must be nonnegative")
    with localcontext(Context(prec=1700,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal: return Decimal(value.numerator)/Decimal(value.denominator)
        def reported(value: Decimal) -> float:
            result=float(value)
            if not math.isfinite(result):
                raise ValueError("scenario report outside finite float range")
            return result
        exact=linear=second=Decimal(0)
        for v,t,h in zip(values,times,bumps):
            V,T,H=map(Fraction,(v,t,h))
            if V==0:
                continue
            exponent=-T*H
            if exponent>10000:
                raise ValueError("scenario report outside finite float range")
            baseline=dec(V)
            endpoint=Decimal(0) if exponent < -10000 else baseline*dec(exponent).exp()
            TT,HH=dec(T),dec(H)
            exact+=endpoint-baseline;linear-=TT*baseline*HH
            second+=TT*TT*baseline*HH*HH/2
        quadratic=linear+second
        return {"exact_change":reported(exact),"linear_change":reported(linear),
                "quadratic_change":reported(quadratic),
                "linear_error":reported(exact-linear),
                "quadratic_error":reported(exact-quadratic),
                "absolute_linear_error":reported(abs(exact-linear)),
                "absolute_quadratic_error":reported(abs(exact-quadratic))}

def _parallel_baseline(items: Flows, rate: float) -> tuple[list[float], float, float, float, float, float]:
    """Complete positive baseline fields; latent normalization before conversion."""
    R=Fraction(rate)
    with localcontext(Context(prec=1500,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal: return Decimal(value.numerator)/Decimal(value.denominator)
        def reported(value: Decimal) -> float:
            result=float(value)
            if not math.isfinite(result):
                raise ValueError("baseline report outside finite float range")
            return result
        value=first=second=Decimal(0);amounts=[]
        for cash,years in items:
            C,T=map(Fraction,(cash,years));exponent=-R*T
            if exponent>10000:
                raise ValueError("baseline report outside finite float range")
            amount=Decimal(0) if exponent < -10000 else dec(C)*dec(exponent).exp()
            TT=dec(T);value+=amount;first-=TT*amount;second+=TT*TT*amount
            amounts.append(amount)
        v=reported(value)
        if v<=0:
            raise ValueError("baseline value must report positive")
        return ([reported(x) for x in amounts],v,reported(first),reported(second),
                reported(-first/value),reported(second/value))

def _parallel_row(items: Flows, rate: float, shock: float, bp: float) -> Row:
    """Complete facade row from original cash/rate inputs, before rounding."""
    R,H=map(Fraction,(rate,shock))
    with localcontext(Context(prec=1700,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal: return Decimal(value.numerator)/Decimal(value.denominator)
        def amount(C: Fraction, exponent: Fraction) -> Decimal:
            if exponent>10000:
                raise ValueError("parallel row outside finite float range")
            return Decimal(0) if exponent < -10000 else dec(C)*dec(exponent).exp()
        def reported(value: Decimal) -> float:
            result=float(value)
            if not math.isfinite(result):
                raise ValueError("parallel row outside finite float range")
            return result
        baseline=shifted=first=second=Decimal(0)
        for cash,years in items:
            C,T=map(Fraction,(cash,years));v=amount(C,-R*T);TT=dec(T)
            baseline+=v;shifted+=amount(C,-(R+H)*T)
            first-=TT*v;second+=TT*TT*v
        HH=dec(H);exact=shifted-baseline;linear=first*HH
        quadratic=linear+second*HH*HH/2
        return {"exact_change":reported(exact),"linear_change":reported(linear),
                "quadratic_change":reported(quadratic),
                "linear_error":reported(exact-linear),
                "quadratic_error":reported(exact-quadratic),
                "absolute_linear_error":reported(abs(exact-linear)),
                "absolute_quadratic_error":reported(abs(exact-quadratic)),
                "shock_bp":bp, "shock_decimal":shock,
                "exact_value":reported(shifted),
                "linear_value":reported(baseline+linear),
                "quadratic_value":reported(baseline+quadratic)}

def parallel_report(flows: Flows, rate: float, shock_bp_grid: Iterable[float],
                    error_tolerance: float | None = None) -> ParallelReport:
    items=validate_flows(flows)
    r=finite(rate,"rate")
    if error_tolerance is not None:
        tol=finite(error_tolerance,"error_tolerance")
        if tol<0:
            raise ValueError("error_tolerance must be nonnegative")
    else:
        tol=None
    _terms,value,first,second,duration,convexity=_parallel_baseline(items,r)
    scenarios=[]
    for bp in shock_bp_grid:
        b=finite(bp,"shock_bp")
        h=bp_to_decimal(b)
        data=_parallel_row(items,r,h,b)
        if tol is not None:
            data["linear_within_tolerance"]=data["absolute_linear_error"]<=tol
            data["quadratic_within_tolerance"]=data["absolute_quadratic_error"]<=tol
        scenarios.append(data)
    return {"model":"positive fixed cash flows; flat continuous annual rate",
            "baseline_rate":r,"baseline_value":value,
            "first_derivative":first,"second_derivative":second,
            "duration":duration,"convexity":convexity,
            "cash_flows":[{"cash":c,"years":t} for c,t in items],
            "error_tolerance_currency":tol,"scenarios":scenarios}

def spot_scenario(flows: Flows, spot_rates: Iterable[float], shock_bp: Iterable[float]) -> SpotReport:
    items=validate_flows(flows)
    rates=[finite(x,"spot_rate") for x in spot_rates]
    used_bp=[finite(x,"basis_points") for x in shock_bp]
    bumps=[bp_to_decimal(x) for x in used_bp]
    if len(items)!=len(rates) or len(items)!=len(bumps):
        raise ValueError("one spot rate and shock required per cash flow")
    # Form the complete report from original cash/rate inputs. Rounded
    # baseline coefficients cannot recover a rescued scenario endpoint.
    with localcontext(Context(prec=1700,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,capitals=1,clamp=0,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        def dec(value: Fraction) -> Decimal: return Decimal(value.numerator)/Decimal(value.denominator)
        def amount(C: Fraction, exponent: Fraction) -> Decimal:
            if exponent>10000:
                raise ValueError("spot report outside finite float range")
            return Decimal(0) if exponent < -10000 else dec(C)*dec(exponent).exp()
        def reported(value: Decimal) -> float:
            result=float(value)
            if not math.isfinite(result):
                raise ValueError("spot report outside finite float range")
            return result
        baseline=Decimal(0);latent=[]
        for (cash,years),rate,h in zip(items,rates,bumps):
            C,T,R,H=map(Fraction,(cash,years,rate,h));v=amount(C,-R*T)
            baseline+=v;latent.append((C,T,R,H,v))
        value=reported(baseline)
        if value<=0:
            raise ValueError("baseline spot value must report positive")
        shifted=linear=second=Decimal(0)
        for C,T,R,H,v in latent:
            TT,HH=dec(T),dec(H);shifted+=amount(C,-(R+H)*T)
            linear-=TT*v*HH;second+=TT*TT*v*HH*HH/2
        exact=shifted-baseline;quadratic=linear+second
        data: Changes={"exact_change":reported(exact),"linear_change":reported(linear),
              "quadratic_change":reported(quadratic),
              "linear_error":reported(exact-linear),
              "quadratic_error":reported(exact-quadratic),
              "absolute_linear_error":reported(abs(exact-linear)),
              "absolute_quadratic_error":reported(abs(exact-quadratic))}

    return {"model":"independent cash-flow spot rates; continuous annual",
            "baseline_value":value,"spot_rates":rates,
            "shock_bp":used_bp,
            **data}

if __name__=="__main__":
    flows=[(100,1),(1100,2)]
    result={
        "parallel":parallel_report(flows,0.04,
                                   [-100,-50,-25,-10,0,10,25,50,100],
                                   error_tolerance=0.25),
        "nonparallel":spot_scenario(flows,[0.035,0.04],[10,-20])}
    print(json.dumps(result,indent=2,allow_nan=False))
