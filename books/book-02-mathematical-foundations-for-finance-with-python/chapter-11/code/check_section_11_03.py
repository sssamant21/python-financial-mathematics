"""Independent reference checks for Section 11.3."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from itertools import permutations, product
from section_11_03 import (Vector,finite,dot,market_value,gross_notional,
                           weighted_return,factor_pnl,assessment)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-9),(a,b)

def check_permutations() -> None:
    prices = {"A": 100, "B": 50, "C": 25}
    weights = {"A": 0.5, "B": 0.3, "C": 0.2}
    returns = {"A": 0.02, "B": -0.01, "C": 0.04}
    with localcontext() as ctx:
        ctx.prec = 150
        expected_return = sum(Decimal.from_float(weights[k])*Decimal.from_float(returns[k])
                              for k in prices)
        for left, right in product(permutations(prices), repeat=2):
            p = Vector(left, [prices[k] for k in left], "USD/share")
            w = Vector(left, [weights[k] for k in left], "weight")
            r = Vector(right, [returns[k] for k in right], "simple_return")
            assert weighted_return(w, r) == float(expected_return)
            for positions in ((2, 4, 10), (2, -4, 10), (1, -2, 0), (0, 0, 0)):
                shares = dict(zip(prices, positions, strict=True))
                q = Vector(right, [shares[k] for k in right], "shares")
                values = [prices[k]*shares[k] for k in prices]
                assert market_value(p, q) == sum(values)
                assert gross_notional(p, q) == sum(map(abs, values))
                assert dot(q, p) == dot(p, q)
                assert p.labels == left and q.labels == right
        costs = {"X": 10000, "Y": -5000}
        moves = {"X": 0.01, "Y": -0.02}
        expected = sum(costs[k]*Decimal.from_float(moves[k]) for k in costs)
        for a, b in product(permutations(costs), repeat=2):
            sensitivity = Vector(a, [costs[k] for k in a], "USD/factor_unit", "factor")
            shock = Vector(b, [moves[k] for k in b], "factor_unit", "factor")
            assert factor_pnl(sensitivity, shock) == float(expected)


def check_inputs() -> None:
    v = Vector(("A", "B"), (1, 2), "unit")
    for raw in ("AB", {"A", "B"}, {"A": 1, "B": 2}, b"AB"):
        rejects(TypeError, Vector, raw, v.values, "unit")
        rejects(TypeError, v.align, raw)
    rejects(TypeError, Vector, v.labels, b"12", "unit")
    for function in (market_value, gross_notional, weighted_return, factor_pnl, dot):
        rejects(TypeError, function, [], v)
        rejects(TypeError, function, v, None)
    r = Vector(v.labels, (0.02, 0.01), "simple_return")
    close(weighted_return(Vector(v.labels, (1.5, -0.5), "weight"), r), 0.025)
    for sign in (-1, 1):
        w = Vector(v.labels, (1, sign*5e-11), "weight")
        close(weighted_return(w, r), 0.02 + sign*5e-13)
        rejects(ValueError, weighted_return, Vector(v.labels, (1, sign*2e-10), "weight"), r)
    rejects(ValueError, factor_pnl, Vector(v.labels, v.values, "USD/factor_unit", "factor"),
            Vector(v.labels, v.values, "basis_points", "factor"))
    rejects(ValueError, gross_notional, Vector(v.labels, v.values, "EUR/share"),
            Vector(v.labels, v.values, "shares"))
    rejects(ValueError, dot, Vector(("A",), (1e308,), "unit"), Vector(("A",), (2,), "unit"))


def run() -> None:
    check_permutations()
    check_inputs()
    x=Vector(("A","B","C"),(2,3,4),"unit")
    y=Vector(("C","A","B"),(2,5,-1),"unit")
    close(dot(x,y),15)
    close(dot(x,y),dot(y,x))
    close(dot(x,x),29)
    z=Vector(("A","B","C"),(1,1,1),"unit")
    summed=Vector(x.labels,tuple(a+b for a,b in zip(x.values,y.align(x.labels).values)),"unit")
    close(dot(summed,z),dot(x,z)+dot(y,z))
    p=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    q=Vector(("GAMMA","ALPHA","BETA"),(10,2,4),"shares")
    close(market_value(p,q),650)
    short=Vector(p.labels,(2,-4,10),"shares")
    close(market_value(p,short),250)
    close(gross_notional(p,short),650)
    w=Vector(p.labels,(0.5,0.3,0.2),"weight")
    returns=Vector(("GAMMA","ALPHA","BETA"),(0.04,0.02,-0.01),"simple_return")
    close(weighted_return(w,returns),0.015)
    s=Vector(("F1","F2"),(10000,-5000),"USD/factor_unit","factor")
    shocks=Vector(("F2","F1"),(-0.02,0.01),"factor_unit","factor")
    close(factor_pnl(s,shocks),200)
    rejects(ValueError,dot,x,Vector(("A","B","D"),(1,2,3),"unit"))
    rejects(ValueError,dot,x,Vector(x.labels,(1,2,3),"unit","time"))
    rejects(ValueError,weighted_return,Vector(p.labels,(0.5,0.3,0.1),"weight"),returns)
    rejects(ValueError,market_value,p,Vector(p.labels,(1,2,3),"USD"))
    rejects(ValueError,Vector,("A","A"),(1,2),"unit")
    rejects(TypeError,finite,True,"component")
    huge=Vector(("A","B"),(1e308,1e308),"unit")
    tiny=Vector(("A","B"),(5e-324,5e-324),"unit")
    assert dot(huge,Vector(("A","B"),(2,-2),"unit"))==0
    assert dot(huge,Vector(("A","B"),(2,-1),"unit"))==1e308
    assert dot(tiny,Vector(("A","B"),(.5,.5),"unit"))==5e-324
    rejects(ValueError,dot,Vector(("A",),(5e-324,),"unit"),Vector(("A",),(.5,),"unit"))
    tiny_prices=Vector(("A","B"),(5e-324,5e-324),"USD/share")
    assert gross_notional(tiny_prices,Vector(("A","B"),(.5,-.5),"shares"))==5e-324
    rejects(ValueError,gross_notional,Vector(("A",),(5e-324,),"USD/share"),Vector(("A",),(.5,),"shares"))
    labels=("A","B","C","D","E")
    assert weighted_return(Vector(labels,(1e308,1e308,-1e308,-1e308,1),"weight"),Vector(labels,(1,1,1,1,1),"simple_return"))==1
    report=assessment()
    close(report["portfolio_value_USD"],650)
    close(report["signed_short_portfolio_value_USD"],250)
    close(report["gross_short_portfolio_notional_USD"],650)
    assert report["independent_review_completed"] is False
    close(report["weighted_simple_return"],0.015)
    close(report["linear_factor_pnl_USD"],200)
    assert report["runtime_certified"] is False
    print("PASS: Section 11.3 independent reference checks")

if __name__=="__main__":
    run()
