"""Independent reference checks for Section 9.4."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_9_04 import (
    finite, taylor_change, single_cash_flow, cash_flow_portfolio,
    single_shock, portfolio_shock)

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(taylor_change(12,12,0.1,1),1.2)
    close(taylor_change(12,12,0.1,2),1.26)
    close((2.1)**3-(8+taylor_change(12,12,0.1,2)),0.001)
    for rate in (-0.02,0,0.04,0.1):
        model=single_cash_flow(10000,5,rate)
        v=10000*math.exp(-5*rate)
        close(model["value"],v)
        close(model["first"],-5*v)
        close(model["second"],25*v)
        close(model["duration"],5)
        close(model["convexity"],25)
        for h in (-0.01,-0.001,0.001,0.01):
            report=single_shock(10000,5,rate,h)
            close(report["exact_change"],v*math.expm1(-5*h))
            assert abs(report["quadratic_error"])<abs(report["linear_error"])
    flows=[(100,1),(1100,2)]
    portfolio=cash_flow_portfolio(flows,0.04)
    v1=100*math.exp(-0.04)
    v2=1100*math.exp(-0.08)
    close(portfolio["value"],v1+v2)
    close(portfolio["duration"],(v1+2*v2)/(v1+v2))
    close(portfolio["convexity"],(v1+4*v2)/(v1+v2))
    shock=portfolio_shock(flows,0.04,0.005)
    close(shock["exact_change"],
          v1*math.expm1(-0.005)+v2*math.expm1(-0.01))
    assert abs(shock["quadratic_error"])<abs(shock["linear_error"])
    rejects(ValueError,taylor_change,1,2,0.1,3)
    rejects(ValueError,single_cash_flow,0,5,0.04)
    rejects(ValueError,single_cash_flow,100,-1,0.04)
    rejects(ValueError,cash_flow_portfolio,[],0.04)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    # For a cubic, subtract the exact remainder from the full change.
    for i in range(-8, 9):
        for j in range(-8, 9):
            x, step = Fraction(i, 2), Fraction(j, 8)
            target = (x+step)**3 - x**3 - step**3
            assert taylor_change(float(3*x*x), float(6*x), float(step)) == float(target)
    immediate = cash_flow_portfolio([(100, 0), (200, 0)], .04)
    assert immediate["duration"] == immediate["convexity"] == 0
    assert single_shock(100, 0, .04, .01)["quadratic_error"] == 0
    # Independent repricing with the reciprocal accumulation factor.
    with localcontext(Context(prec=110)):
        for schedule in ([(10000, 5)], flows, [(500, 0), (200, 3), (100, 10)]):
            for r in (-.02, 0., .04):
                base = Decimal(r)
                amounts = [(Decimal(c)/(base*t).exp(), t) for c,t in schedule]
                value = sum(v for v,t in amounts)
                d1 = -sum(v*t for v,t in amounts)
                d2 = sum(v*t*t for v,t in amounts)
                summary = cash_flow_portfolio(schedule, r)
                for field, reference in (("value", value), ("first", d1), ("second", d2),
                                         ("duration", -d1/value), ("convexity", d2/value)):
                    close(summary[field], float(reference), 2e-15, 0)
                for bump in (-.01, -.005, -.001, .001, .005, .01):
                    dh = Decimal(bump)
                    change = sum(Decimal(c)/((base+dh)*t).exp() for c,t in schedule)-value
                    linear = d1*dh
                    quadratic = linear + d2*dh*dh/2
                    limit = sum(t**3*Decimal(c)/(min(base,base+dh)*t).exp()
                                for c,t in schedule)*abs(dh)**3/6
                    assert abs(change-quadratic) <= limit
                    row = portfolio_shock(schedule, r, bump)
                    assert row["linear_error"] > 0 and row["quadratic_error"]*bump < 0
                    for field, reference in (("exact_change", change), ("linear_change", linear),
                                             ("quadratic_change", quadratic), ("linear_error", change-linear),
                                             ("quadratic_error", change-quadratic)):
                        close(row[field], float(reference), 2e-15, 0)
                    if len(schedule) == 1:
                        assert row == single_shock(10000, 5, r, bump)
    large = single_shock(100, 30, .04, .15)
    assert large["quadratic_change"] > 0 > large["exact_change"]
    assert abs(large["quadratic_error"]) > abs(large["linear_error"])
    print("PASS: Section 9.4 reference checks")

if __name__=="__main__":
    run()
