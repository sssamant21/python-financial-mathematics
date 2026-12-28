"""Independent reference checks for Book 02 Section 15.1."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from typing import ParamSpec
from section_15_01 import account_value,present_value,rate_for_target,assessment

P = ParamSpec("P")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-10),(a,b)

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
        for principal in (1.0, 1000.0, 1e-200, 1e200):
            for toward in (0.0, math.inf):
                target = math.nextafter(principal, toward)
                expected_rate = (Decimal(target)/Decimal(principal)).ln()
                assert math.isclose(rate_for_target(principal,target,1), float(expected_rate),
                                    rel_tol=1e-15, abs_tol=0)
        for amount in (1, 1000, 1000000):
            for rate in (-0.1, -0.01, 0.0, 0.05, 0.1):
                for years in (0, 0.5, 1, 2, 10):
                    growth = (Decimal(rate)*Decimal(years)).exp()
                    close(account_value(amount, rate, years), float(amount*growth))
                    close(present_value(-amount, rate, years), float(-amount/growth))
    rejects(ValueError, rate_for_target, 1, math.nextafter(1,2), 1e308)
    rejects(ValueError, account_value, 1, 1000, 1)
    assert account_value(1, -1000, 1) == 0
    assert rate_for_target(1000, 1000, 2) == 0
    p=assessment()
    assert f'{p["reference_value"]:.6f}' == "1105.170918"
    assert f'{p["scenario_difference"]:.6f}' == "22.325934"
    close(p["reference_value"],1000*math.exp(0.1))
    close(p["higher_rate_value"],1000*math.exp(0.12))
    close(p["scenario_difference"],1000*(math.exp(0.12)-math.exp(0.1)))
    close(p["reference_present_value"],1000*math.exp(-0.1))
    expected=((1000,1000),
              (1000*math.exp(0.05),1000*math.exp(0.1)),
              (1000*math.exp(0.1),1000*math.exp(0.2)))
    for row,reference in zip(p["scenario_grid"],expected,strict=True):
        for actual,answer in zip(row,reference,strict=True):
            close(actual,answer)
    close(p["recovered_rate"],0.05)
    close(account_value(0,0.05,2),0)
    close(account_value(1000,0,2),1000)
    close(present_value(-100,0,0),-100)
    rejects(ValueError,account_value,-1,0.05,2)
    rejects(ValueError,account_value,1000,0.05,-2)
    rejects(ValueError,account_value,1000,float("nan"),2)
    rejects(TypeError,account_value,True,0.05,2)
    rejects(ValueError,rate_for_target,1000,1100,0)
    rejects(ValueError,present_value,1000,0.05,-1)
    assert p["runtime_certified"] is False
    assert p["independent_review_completed"] is False
    print("PASS: Section 15.1 independent reference checks")

if __name__=="__main__":
    run()
