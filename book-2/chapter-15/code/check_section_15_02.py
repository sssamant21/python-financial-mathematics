"""Independent mathematical checks for Book 02 Section 15.2."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from typing import ParamSpec

P = ParamSpec("P")
from section_15_02 import (assessment,future_value,present_value,
                           future_partials,present_partials,centered_rate_difference)

def close(a: float, b: float, rel: float = 1e-12) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=1e-12),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    with localcontext(Context(prec=90)):
        for amount in (0, 1, 1000):
            for rate in (-0.1, -0.01, 0.0, 0.05, 0.1):
                for years in (0, 0.5, 1, 2, 10):
                    r, t = Decimal(str(rate)), Decimal(str(years))
                    for s, partials, key in ((1, future_partials, "principal"),
                                             (-1, present_partials, "cash_flow")):
                        factor = (s*r*t).exp()
                        result = partials(amount, rate, years)
                        close(result[key], float(factor))
                        close(result["rate"], float(s*t*amount*factor))
                        close(result["time"], float(s*r*amount*factor))
    for h in (1e-5, 1e-6):
        for sign, fn in ((1, future_value), (-1, present_value)):
            slope = centered_rate_difference(fn, 1000, 0.05, 2, h)
            close(slope, sign*2000*math.exp(sign*0.1), 1e-9)
    rejects(ValueError, centered_rate_difference, future_value, 1000, 0.05, 2, 1e-30)
    close(centered_rate_difference(lambda a,r,t: a*r, 1e308, 0, 1, 1), 1e308)
    with localcontext() as ctx:
        ctx.prec = 3
        ctx.Emin = -50
        assert math.isclose(future_partials(1, -8e-298, 1e300)["rate"],
                            3.667874584177687e-48,
                            rel_tol=1e-12)
    a=assessment()
    exp=math.exp(0.1)
    disc=math.exp(-0.1)
    close(a["future_value"],1000*exp)
    close(a["future_partials"]["principal"],exp)
    close(a["future_partials"]["rate"],2000*exp)
    close(a["future_partials"]["time"],50*exp)
    close(a["present_value"],1000*disc)
    close(a["present_partials"]["cash_flow"],disc)
    close(a["present_partials"]["rate"],-2000*disc)
    close(a["present_partials"]["time"],-50*disc)
    close(a["first_order_rate_change"],20*exp)
    close(a["exact_rate_change"],1000*(math.exp(0.12)-exp))
    close(a["first_order_present_rate_change"], -20*disc)
    close(a["exact_present_rate_change"], 1000*(math.exp(-0.12)-disc))
    close(a["centered_future_rate_derivative"],2000*exp,1e-9)
    close(a["centered_present_rate_derivative"],-2000*disc,1e-9)
    close(future_partials(1000,0.05,0)["rate"],0)
    close(present_partials(1000,0.05,0)["rate"],0)
    rejects(ValueError,future_value,-1,0.05,2)
    rejects(ValueError,present_value,1000,0.05,-1)
    rejects(TypeError,future_value,True,0.05,2)
    rejects(ValueError,future_value,1000,float("nan"),2)
    rejects(ValueError,centered_rate_difference,future_value,1000,0.05,2,0)
    rejects(ValueError,centered_rate_difference,future_value,1000,0.05,2,-1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.2 independent reference checks")

if __name__=="__main__":
    run()
