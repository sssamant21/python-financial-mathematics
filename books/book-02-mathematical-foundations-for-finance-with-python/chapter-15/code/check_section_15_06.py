"""Independent reference checks for Book 02 Section 15.6."""
import math
from collections.abc import Callable, Sequence
from decimal import Decimal, localcontext
from itertools import product
from typing import ParamSpec
from section_15_06 import (assessment,polynomial,polynomial_hessian,value,
                           rate_time_hessian,second_order_change,portfolio_hessian)

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def vector(a: Sequence[float], b: Sequence[float]) -> None:
    assert len(a)==len(b)
    for x,y in zip(a,b):
        close(x,y)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    assert rate_time_hessian(0, 1e300, 1e300) == ((0, 0), (0, 0))
    assert rate_time_hessian(2, 0, 0) == ((0, 2), (2, 0))
    assert rate_time_hessian(2, -0.5, 2)[0][1] == 0
    with localcontext() as ctx:
        ctx.prec = 90
        tiny = second_order_change(1, -800, 1, -1e100, 0)
        expected = Decimal(-800).exp()*Decimal(-1e100)**2/2
        assert math.isclose(tiny["quadratic"], float(expected), rel_tol=1e-14)
        step = Decimal("1e-16")
        for principal, rate, years in product((1, 1000), (-1, -0.5, -0.1, 0, 0.05, 0.1),
                                              (0.25, 1, 2, 5, 10)):
            r, t = Decimal(rate), Decimal(years)
            def f(i: int, j: int) -> Decimal:
                return principal*((r+i*step)*(t+j*step)).exp()
            rr = (f(1,0)-2*f(0,0)+f(-1,0))/step**2
            tt = (f(0,1)-2*f(0,0)+f(0,-1))/step**2
            rt = (f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/(4*step**2)
            hess = rate_time_hessian(principal, rate, years)
            for row, reference in zip(hess, ((rr,rt), (rt,tt))):
                for actual, target in zip(row, reference):
                    assert math.isclose(actual, float(target), rel_tol=1e-13, abs_tol=1e-24)
            for dr, dt in ((0.01, 0.5), (-0.02, -0.125), (0.0, 0.25)):
                change = second_order_change(principal, rate, years, dr, dt)
                correction = (rr*Decimal(dr)**2+2*rt*Decimal(dr)*Decimal(dt)+tt*Decimal(dt)**2)/2
                assert math.isclose(change["quadratic"], float(correction),
                                    rel_tol=1e-12, abs_tol=1e-23)
    a=assessment()
    v=1000*math.exp(0.1)
    close(a["polynomial_value"],15)
    vector(a["polynomial_gradient"],(8,11))
    assert a["polynomial_hessian"]==((2.0,3.0),(3.0,4.0))
    close(a["polynomial_hessian_determinant"],-1)
    close(a["polynomial_exact_change"],-1.37)
    close(a["future_value"],v)
    vector(a["rate_time_gradient"],(2*v,0.05*v))
    h=a["rate_time_hessian"]
    vector(h[0],(4*v,1.1*v))
    vector(h[1],(1.1*v,0.0025*v))
    close(h[0][1],h[1][0])
    close(a["first_order_change"],0.045*v)
    close(a["quadratic_correction"],0.0060125*v)
    close(a["second_order_change"],0.0510125*v)
    close(a["exact_change"],1000*(math.exp(0.15)-math.exp(0.1)))
    vector(a["portfolio_hessian"][0],(0.08,0.02))
    vector(a["portfolio_hessian"][1],(0.02,0.18))
    rejects(ValueError,value,1000,0.05,-1)
    rejects(TypeError,value,True,0.05,2)
    rejects(ValueError,value,1000,float("nan"),2)
    rejects(ValueError,portfolio_hessian,((1,2),(3,1)))
    rejects(ValueError,portfolio_hessian,((1,2),(2,1)))
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.6 independent reference checks")

if __name__=="__main__":
    run()
