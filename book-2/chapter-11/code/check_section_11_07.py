"""Independent reference checks for Section 11.7."""
import math
from collections.abc import Callable, Sequence
from itertools import permutations, product
from section_11_07 import Vector,finite,weights_from_values,values_from_holdings,exposures,check_constraints,assessment

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_isolated_budget_and_boundaries() -> None:
    isolated=check_constraints(Vector(("A","B"),(0.5,0.25),"weight"),
                               long_only=True,absolute_cap=0.6,gross_cap=1)
    assert isolated["feasible"] is False and isolated["breaches"]==["budget"]
    assert isolated["exposures"]=={"net":0.75,"long":0.75,"short":0,"gross":0.75}
    tol=2.0**-20  # exact dyadic value within the supported tolerance range
    for weight,expected in ((1-tol,[]),(1+tol,[]),
                            (math.nextafter(1-tol,0),["budget"]),
                            (math.nextafter(1+tol,math.inf),["budget"])):
        result=check_constraints(Vector(("A",),(weight,),"weight"),tolerance=tol)
        assert result["breaches"]==expected
        assert result["feasible"] is (not expected)
    exact=Vector(("A",),(1,),"weight")
    adjacent=Vector(("A",),(math.nextafter(1,math.inf),),"weight")
    assert check_constraints(exact,tolerance=0)["feasible"]
    assert check_constraints(adjacent,tolerance=0)["breaches"]==["budget"]

    for setting,breach in (("absolute_cap","absolute_cap:A"),("gross_cap","gross_cap")):
        for weight,expected in ((0.5+tol,[]),(math.nextafter(0.5+tol,math.inf),[breach])):
            result=check_constraints(Vector(("A",),(weight,),"weight"),
                                     budget=weight, tolerance=tol,
                                     absolute_cap=0.5 if setting=="absolute_cap" else None,
                                     gross_cap=0.5 if setting=="gross_cap" else None)
            assert result["breaches"]==expected
            assert result["feasible"] is (not expected)
    for short,expected in ((-tol,[]),(math.nextafter(-tol,-math.inf),["long_only:B"])):
        weights=Vector(("A","B"),(1-short,short),"weight")
        result=check_constraints(weights,long_only=True,tolerance=tol)
        assert result["breaches"]==expected
    rejects(ValueError, check_constraints, exact, 1, False, None, None, -1)
    rejects(ValueError, check_constraints, exact, 1, False, None, None, 1e-5)
    rejects(ValueError, check_constraints, exact, 1, False, -1)
    rejects(ValueError, check_constraints, exact, 1, False, None, -1)


def check_exact_range_and_constraints() -> None:
    def v(xs: Sequence[float], unit: str = "weight") -> Vector:
        return Vector(tuple("ABC"[:len(xs)]),xs,unit)
    assert check_constraints(v([1,2**-54]),tolerance=0)["breaches"]==["budget"]
    assert check_constraints(v([1,2**-54]),gross_cap=1,tolerance=0)["breaches"]==["budget","gross_cap"]
    x=math.nextafter(1,math.inf)
    assert check_constraints(v([x]),budget=x,absolute_cap=1,tolerance=3*2**-54)["breaches"]==["absolute_cap:A"]
    assert check_constraints(v([1,-2**-54]),long_only=True,tolerance=0)["breaches"]==["budget","long_only:B"]
    rejects(ValueError,weights_from_values,v([1e-308],"USD"),1e308)
    rejects(ValueError,values_from_holdings,v([1e-308],"USD/share"),v([1e-308],"shares"))
    rejects(ValueError,exposures,v([1.7e308,1.7e308]))

def check_policy_grid() -> None:
    # Use integer quarter-NAV units for an independent comparison.
    labels = ("A", "B", "C")
    for units in product(range(-6, 7), repeat=3):
        w = Vector(labels, [n/4 for n in units], "weight")
        net = sum(units)
        gross = sum(map(abs, units))
        expected = [] if net == 4 else ["budget"]
        expected.extend("long_only:" + k for k, n in zip(labels, units) if n < 0)
        expected.extend("absolute_cap:" + k for k, n in zip(labels, units) if abs(n) > 3)
        if gross > 6:
            expected.append("gross_cap")
        result = check_constraints(w, long_only=True, absolute_cap=.75, gross_cap=1.5, tolerance=0)
        assert result["breaches"] == expected
        assert result["feasible"] == (not expected)
        assert result["exposures"] == {"net": net/4, "gross": gross/4,
                                       "long": (gross+net)/8, "short": (gross-net)/8}


def check_feeds() -> None:
    prices = {"A": 100, "B": 50, "C": 25}
    for holdings in ((500, 600, 800), (1200, -800, 800)):
        shares = dict(zip(prices, holdings))
        for left, right in product(permutations(prices), repeat=2):
            p = Vector(left, [prices[k] for k in left], "USD/share")
            q = Vector(right, [shares[k] for k in right], "shares")
            values = values_from_holdings(p, q)
            w = weights_from_values(values, 100000)
            assert w.labels == values.labels == left and q.labels == right
            assert values.values == tuple(prices[k]*shares[k] for k in left)
            assert w.values == tuple(prices[k]*shares[k]/100000 for k in left)
    risky = weights_from_values(Vector(("A", "B"), (50000, 30000), "USD"), 100000)
    assert check_constraints(risky)["breaches"] == ["budget"]
    assert check_constraints(risky, budget=.8)["feasible"]
    cash = weights_from_values(Vector(("A","B","CASH"), (50000,30000,20000), "USD"), 100000)
    assert check_constraints(cash)["feasible"]
    neutral = weights_from_values(Vector(("A","B"), (50000,-50000), "USD"), 100000)
    assert check_constraints(neutral, budget=0, gross_cap=1)["feasible"]
    for raw in ("AB", b"AB", {"A", "B"}, {"A": 1, "B": 2}):
        rejects(TypeError, Vector, raw, (1, 2), "USD")
        rejects(TypeError, risky.align, raw)
    rejects(TypeError, Vector, risky.labels, b"12", "USD")
    rejects(ValueError, weights_from_values, Vector(("A",), (1,), "USD", "time"), 100)
    rejects(ValueError, values_from_holdings, p, Vector(q.labels, q.values, "shares", "factor"))
    rejects(ValueError, check_constraints, Vector(("A",), (1,), "weight", "time"))


def run() -> None:
    check_policy_grid()
    check_feeds()
    check_exact_range_and_constraints()
    check_isolated_budget_and_boundaries()
    p=Vector(("A","B","C"),(100,50,25),"USD/share")
    q=Vector(("C","A","B"),(800,500,600),"shares")
    values=values_from_holdings(p,q)
    assert values.values==(50000,30000,20000)
    weights=weights_from_values(values,100000)
    for actual,expected in zip(weights.values,(0.5,0.3,0.2)):
        close(actual,expected)
    exp=exposures(weights)
    close(exp["net"],1)
    close(exp["gross"],1)
    assert check_constraints(weights,long_only=True,absolute_cap=0.6,gross_cap=1)["feasible"]
    assert not check_constraints(weights,absolute_cap=0.4)["feasible"]
    short=weights_from_values(Vector(p.labels,(120000,-40000,20000),"USD"),100000)
    exp=exposures(short)
    for name,expected in [("net",1),("long",1.4),("short",0.4),("gross",1.8)]:
        close(exp[name],expected)
    result=check_constraints(short,long_only=True,absolute_cap=0.6,gross_cap=1.5)
    assert not result["feasible"]
    assert "long_only:B" in result["breaches"] and "gross_cap" in result["breaches"]
    rejects(ValueError,weights_from_values,values,0)
    rejects(ValueError,weights_from_values,values,-1)
    rejects(ValueError,values_from_holdings,p,Vector(("A","B","D"),(1,2,3),"shares"))
    rejects(ValueError,Vector,("A","A"),(1,2),"USD")
    rejects(TypeError,finite,True,"value")
    report=assessment()
    assert report["long_only_policy"]["feasible"]
    assert not report["long_short_policy"]["feasible"]
    assert report["long_short_weights"] == {"ALPHA":1.2, "BETA":-0.4, "GAMMA":0.2}
    assert report["long_short_values_USD"] == {"ALPHA":120000, "BETA":-40000, "GAMMA":20000}
    assert report["long_short_policy"]["breaches"] == ["long_only:BETA", "absolute_cap:ALPHA", "gross_cap"]
    assert report["independent_review_completed"] is False
    assert report["runtime_certified"] is False
    print("PASS: Section 11.7 independent reference checks")

if __name__=="__main__":
    run()
