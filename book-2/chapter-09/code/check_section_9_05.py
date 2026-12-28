"""Independent checks for Section 9.5 Taylor remainder bounds."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from section_9_04 import portfolio_shock

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_9_05 import RemainderReport, finite, polynomial_example, single_report, portfolio_report

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def bound_holds(report: RemainderReport) -> None:
    # Scale rounding allowance to error/bound fields, never to the baseline value.
    for name, signed, bound in (
        ("linear", report["linear_error"], report["linear_bound"]),
        ("quadratic", report["quadratic_error"], report["quadratic_bound"]),
    ):
        error = abs(signed)
        assert math.isfinite(error) and math.isfinite(bound) and bound >= 0,(name,error,bound)
        allowance=1e-12*max(error,bound)
        assert error<=bound+allowance,(name,error,bound)

def run() -> None:
    for h in (-0.2,-0.1,0,0.1,0.2):
        p=polynomial_example(h)
        close(p["exact"]-p["quadratic"],h**3)
        close(abs(p["quadratic_remainder"]),p["quadratic_bound"])
    for rate in (-0.02,0,0.04,0.12):
        for h in (-0.02,-0.005,-0.001,0,0.001,0.005,0.02):
            x=single_report(10000,5,rate,h)
            v=10000*math.exp(-5*rate)
            close(x["baseline_value"],v)
            close(x["first_derivative"],-5*v)
            close(x["second_derivative"],25*v)
            close(x["exact_change"],v*math.expm1(-5*h))
            worst=10000*math.exp(-5*min(rate,rate+h))
            close(x["linear_bound"],12.5*worst*h*h)
            close(x["quadratic_bound"],125*worst*abs(h)**3/6)
            bound_holds(x)
    flows=[(100,1),(1100,2),(500,4)]
    for h in (-0.01,-0.001,0,0.001,0.01):
        bound_holds(portfolio_report(flows,0.04,h))
    # A baseline-scaled allowance used to accept these deliberately invalid bounds.
    tiny=single_report(10000,5,0.04,1e-8)
    for key,value in (("linear_bound",0.0),("quadratic_bound",0.0),("quadratic_bound",-1e-30)):
        changed = tiny.copy()
        if key == "linear_bound":
            changed["linear_bound"] = value
        else:
            changed["quadratic_bound"] = value
        rejects(AssertionError,bound_holds,changed)
    zero=single_report(10000,5,0.04,0)
    assert zero["linear_bound_utilization"] is None
    assert zero["quadratic_bound_utilization"] is None
    rejects(ValueError,portfolio_report,[],0.04,0.001)
    rejects(ValueError,single_report,0,5,0.04,0.001)
    rejects(ValueError,single_report,100,-1,0.04,0.001)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    for i in range(-128, 129):
        step = Fraction(i, 32)
        case = polynomial_example(float(step))
        residual = (2+step)**3 - (8+12*step+6*step**2)
        assert case["quadratic_remainder"] == float(residual)
        assert case["quadratic_bound"] == float(abs(residual))
    # The baseline alone is insufficient for a downward shock.
    up = single_report(10000, 5, .04, .001)
    down = single_report(10000, 5, .04, -.001)
    rejects(AssertionError, bound_holds, dict(down, linear_bound=up["linear_bound"]))
    rejects(AssertionError, bound_holds, dict(down, quadratic_bound=up["quadratic_bound"]))
    assert down["quadratic_bound"] < .0002 < down["linear_bound"]
    with localcontext(Context(prec=110)):
        for schedule in ([(10000,5)], [(100,1),(1100,2)], [(50,0),(200,3),(100,10)]):
            for rate in (-.02, 0., .04):
                for change in (-.01, -.001, .001, .01):
                    row = portfolio_report(schedule, rate, change)
                    reference = portfolio_shock(schedule, rate, change)
                    assert row["linear_error"] == reference["linear_error"]
                    assert row["quadratic_error"] == reference["quadratic_error"]
                    bound_holds(row)
                    for order, bound, utilization, error in (
                        (2, row["linear_bound"], row["linear_bound_utilization"], row["linear_error"]),
                        (3, row["quadratic_bound"], row["quadratic_bound_utilization"], row["quadratic_error"]),
                    ):
                        endpoints = (Decimal(rate), Decimal(rate)+Decimal(change))
                        maximum = max(sum(Decimal(c)*t**order/(r*t).exp() for c,t in schedule)
                                      for r in endpoints)
                        expected = maximum*abs(Decimal(change))**order/math.factorial(order)
                        close(bound, float(expected), 2e-15, 0)
                        assert utilization is not None and 0 < utilization <= 1
                        close(utilization, abs(error)/bound, 2e-15, 0)
    immediate = portfolio_report([(100,0),(200,0)], .04, -.001)
    assert immediate["linear_bound"] == immediate["quadratic_bound"] == 0
    assert immediate["linear_bound_utilization"] is None
    assert immediate["quadratic_bound_utilization"] is None
    print("PASS: Section 9.5 reference checks")

if __name__=="__main__":
    run()
