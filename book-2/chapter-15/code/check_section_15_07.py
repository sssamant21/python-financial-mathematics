"""Independent analytic reference checks for Book 02 Section 15.7."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from itertools import product
from typing import ParamSpec
from section_15_07 import assessment,taylor_changes,valuation,polynomial

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    with localcontext() as ctx:
        ctx.prec = 90
        for rate, years, dr, dt, discount in product(
            (-0.1, 0.0, 0.05, 0.2), (0.5, 2, 10),
            (-0.01, 0.0, 0.005, 0.01), (-0.5, 0.0, 0.25, 0.5), (False, True)
        ):
            r, t, x, y = map(Decimal, (rate, years, dr, dt))
            s = -1 if discount else 1
            base = 1000*(s*r*t).exp()
            shocked = 1000*(s*(r+x)*(t+y)).exp()
            linear = s*base*(t*x+r*y)
            correction = base*(t*t*x*x/2+(r*t+s)*x*y+r*r*y*y/2)
            exact = shocked-base
            second = linear+correction
            result = taylor_changes(1000, rate, years, dr, dt, discount)
            reference = {"base":base, "shocked":shocked, "exact_change":exact,
                         "first_order_change":linear, "quadratic_correction":correction,
                         "second_order_change":second, "first_order_error":linear-exact,
                         "second_order_error":second-exact,
                         "first_order_absolute_error":abs(linear-exact),
                         "second_order_absolute_error":abs(second-exact)}
            for key, target in reference.items():
                assert math.isclose(result[key], float(target), rel_tol=1e-13, abs_tol=1e-25)
        stress = taylor_changes(1, -800, 1, -1e100, 0)
        expected = Decimal(-800).exp()*Decimal(-1e100)**2/2
        assert math.isclose(stress["quadratic_correction"], float(expected), rel_tol=1e-14)
    tiny = taylor_changes(1, 0, 1, 1e-20, 0)
    assert math.isclose(tiny["second_order_error"], -1e-60/6, rel_tol=1e-14)
    rejects(TypeError, taylor_changes, 1, 0, 1, 0, 0, "false")  # type: ignore[arg-type]

    a=assessment()
    close(a["polynomial_base"],15)
    close(a["polynomial_first_order_change"],-1.4)
    close(a["polynomial_second_order_change"],-1.37)
    close(a["polynomial_exact_change"],-1.37)
    v=1000*math.exp(0.1)
    f=a["future_value"]
    close(f["base"],v)
    close(f["shocked"],1000*math.exp(0.15))
    close(f["first_order_change"],0.045*v)
    close(f["quadratic_correction"],0.0060125*v)
    close(f["second_order_change"],0.0510125*v)
    close(f["exact_change"],1000*(math.exp(0.15)-math.exp(0.1)))
    close(f["first_order_error"],f["first_order_change"]-f["exact_change"])
    close(f["second_order_error"],f["second_order_change"]-f["exact_change"])
    p=1000*math.exp(-0.1)
    d=a["present_value"]
    close(d["base"],p)
    close(d["shocked"],1000*math.exp(-0.15))
    close(d["first_order_change"],-0.045*p)
    close(d["quadratic_correction"],-0.0039875*p)
    close(d["second_order_change"],-0.0489875*p)
    close(d["exact_change"],1000*(math.exp(-0.15)-math.exp(-0.1)))
    close(d["first_order_error"],d["first_order_change"]-d["exact_change"])
    close(d["second_order_error"],d["second_order_change"]-d["exact_change"])
    for half, full in ((a["half_shock_future_value"], f), (a["half_shock_present_value"], d)):
        close(half["first_order_change"], full["first_order_change"]/2)
        close(half["quadratic_correction"], full["quadratic_correction"]/4)
        assert half["second_order_absolute_error"] < full["second_order_absolute_error"]
    zero=taylor_changes(1000,0.05,2,0,0)
    close(zero["exact_change"],0)
    close(zero["second_order_change"],0)
    rejects(ValueError,taylor_changes,1000,0.05,2,0,-3)
    rejects(ValueError,valuation,-1,0.05,2)
    rejects(ValueError,valuation,1000,float("nan"),2)
    rejects(TypeError,valuation,True,0.05,2)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.7 independent reference checks")

if __name__=="__main__":
    run()
