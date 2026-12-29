"""Independent reference checks for Section 11.9."""
import json
from collections.abc import Callable, Sequence
from itertools import permutations, product
from section_11_09 import Report
import math
from fractions import Fraction
from section_11_09 import Vector,Policy,finite,calculate,assessment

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

def check_policy_audit() -> None:
    prices=Vector(("A",),(1,),"USD/share")
    scenarios={"zero":Vector(("A",),(0,),"simple_return")}
    def report(holding: float, policy: Policy) -> Report:
        return calculate(prices,Vector(("A",),(holding,),"shares"),1,scenarios,policy)
    for field,breach in (("gross_cap","gross_cap"),("absolute_name_cap","absolute_name_cap:A")):
        limits: dict[str, float] = {"gross_cap":1,"absolute_name_cap":1,"max_unexplained_nav_gap_usd":1}
        limits[field]=0.5
        policy=Policy(**limits)
        threshold=0.5+1e-10
        for holding in (math.nextafter(threshold,0),threshold,math.nextafter(threshold,math.inf)):
            expected=[breach] if Fraction(holding)>Fraction(limits[field])+Fraction(1e-10) else []
            result=report(holding,policy)
            assert result["policy"]["limits"]==limits
            assert result["policy"]["comparison_tolerances"]=={"exposure":1e-10,"nav_gap_USD":1e-8}
            assert result["policy"]["breaches"]==expected
            assert result["policy"]["feasible"] is (not expected)
            close(result["exposures"]["gross"],abs(holding))
            close(result["unexplained_nav_difference_USD"],1-holding)
    # Construct the effective gap threshold at exactly one in float arithmetic.
    gap_limit=1-1e-8
    assert gap_limit+1e-8==1
    policy=Policy(gross_cap=2,absolute_name_cap=2,max_unexplained_nav_gap_usd=gap_limit)
    for holding in (2.0**-52,0,-2.0**-52):
        expected=["unexplained_nav_gap"] if abs(1-Fraction(holding))>Fraction(gap_limit)+Fraction(1e-8) else []
        result=report(holding,policy)
        assert result["policy"]["breaches"]==expected
        assert result["policy"]["feasible"] is (not expected)
        assert result["policy"]["limits"]["max_unexplained_nav_gap_usd"]==gap_limit
    reference=assessment()
    assert reference["policy"]["limits"]=={
        "gross_cap":1,"absolute_name_cap":0.6,"max_unexplained_nav_gap_usd":40000}
    for key in ("gross_cap","absolute_name_cap","max_unexplained_nav_gap_usd"):
        for value,exception in ((-1,ValueError),(float("nan"),ValueError),(True,TypeError)):
            try:
                Policy(**{key:value})
            except exception:
                pass
            else:
                raise AssertionError((key,value))
    rejects(ValueError,calculate,prices,Vector(("A",),(1,),"shares"),1,{})
    rejects(ValueError,calculate,prices,Vector(("A",),(1,),"shares"),1,
            {"bad":Vector(("A",),(0,),"USD")})

def check_exact_arithmetic() -> None:
    def run(p: Sequence[float], q: Sequence[float], nav: float, r: Sequence[float], policy: Policy = Policy()) -> Report:
        labels=tuple("ABC"[:len(p)])
        return calculate(Vector(labels,p,"USD/share"),Vector(labels,q,"shares"),nav,
                         {"S":Vector(labels,r,"simple_return")},policy)
    assert run([1e308,1e308,1],[1,-1,1],1e308,[2,2,1])["scenarios"]["S"]["pnl_USD"]==1
    assert run([5e-324,5e-324],[1,1],1,[.5,.5])["scenarios"]["S"]["pnl_USD"]==5e-324
    rejects(ValueError,run,[5e-324],[1],1,[.5])
    rejects(ValueError,run,[1e-308],[1e-308],1,[0])
    rejects(ValueError,run,[1e-308],[1],1e308,[0])
    assert "gross_cap" in run([1+1e-10],[1],1,[0],Policy(1,2,2))["policy"]["breaches"]
    assert "absolute_name_cap:A" in run([1+1e-10],[1],1,[0],Policy(2,1,2))["policy"]["breaches"]
    assert "unexplained_nav_gap" in run([1.000000001e-8],[-1],1,[0],Policy(2,2,1))["policy"]["breaches"]

def check_feed_orders() -> None:
    price = {"A":100, "B":50, "C":25}
    shares = {"A":500, "B":-200, "C":800}
    moves = {"up":{"A":2, "B":-1, "C":4}, "down":{"A":-3, "B":2, "C":-1}}
    values = {k:price[k]*shares[k] for k in price}
    for a, b, c in product(permutations(price), repeat=3):
        p = Vector(a, [price[k] for k in a], "USD/share")
        q = Vector(b, [shares[k] for k in b], "shares")
        scenarios = {name:Vector(c, [row[k]/100 for k in c], "simple_return")
                     for name, row in moves.items()}
        result = calculate(p, q, 100000, scenarios)
        assert result["assets"] == list(a) and result["position_values_USD"] == values
        assert result["weights"] == {k:v/100000 for k,v in values.items()}
        assert result["policy"]["feasible"]
        for name, row in moves.items():
            cents = sum(values[k]*row[k] for k in price)
            close(result["scenarios"][name]["pnl_USD"], cents/100)
            close(result["scenarios"][name]["nav_return_contribution"], cents/10000000)


def check_cash_and_axes() -> None:
    p = Vector(("A",), (100,), "USD/share")
    q = Vector(("A",), (600,), "shares")
    moves = {"S": Vector(("A",), (0.02,), "simple_return")}
    base = calculate(p, q, 100000, moves)
    assert base["supplied_cash_USD"] is None and base["nav_USD"] == 100000
    for cash in (0, 25000, 40000, 45000, -1000):
        result = calculate(p, q, 100000, moves, Policy(1, 1, 5000), cash_usd=cash)
        assert result["supplied_cash_USD"] == cash
        assert result["unexplained_nav_difference_USD"] == 40000-cash
        assert result["policy"]["feasible"] == (abs(40000-cash) <= 5000)
        assert result["exposures"] == base["exposures"]
        assert result["scenarios"] == base["scenarios"]
    for invalid, error in ((True, TypeError), (math.inf, ValueError), (math.nan, ValueError)):
        try:
            calculate(p, q, 100000, moves, cash_usd=invalid)
        except error:
            continue
        raise AssertionError(invalid)
    rejects(ValueError, calculate, Vector(p.labels, p.values, p.unit, "time"), q, 100000, moves)
    rejects(ValueError, calculate, p, q, 100000, {"S":Vector(p.labels, (0,), "simple_return", "factor")})
    for raw in ("AB", b"AB", {"A","B"}, {"A":1,"B":2}):
        rejects(TypeError, Vector, raw, (1,2), "shares")
        rejects(TypeError, p.align, raw)
    rejects(TypeError, Vector, ("A","B"), b"12", "shares")


def run() -> None:
    check_feed_orders()
    check_cash_and_axes()
    check_exact_arithmetic()
    check_policy_audit()
    result=assessment()
    expected: float
    for asset,expected in {"ALPHA":50000,"BETA":-10000,"GAMMA":20000}.items():
        close(result["position_values_USD"][asset],expected)
    for asset,expected in {"ALPHA":0.5,"BETA":-0.1,"GAMMA":0.2}.items():
        close(result["weights"][asset],expected)
    for key,expected in {"net":0.6,"gross":0.8,"long":0.7,"short":0.1}.items():
        close(result["exposures"][key],expected)
    close(result["signed_risky_position_value_USD"],60000)
    close(result["unexplained_nav_difference_USD"],40000)
    close(result["scenarios"]["A"]["pnl_USD"],1900)
    close(result["scenarios"]["A"]["nav_return_contribution"],0.019)
    close(result["scenarios"]["B"]["pnl_USD"],-1900)
    close(result["scenarios"]["B"]["nav_return_contribution"],-0.019)
    assert result["policy"]["feasible"]
    assert json.dumps(result,sort_keys=True)==json.dumps(assessment(),sort_keys=True)
    prices=Vector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    holdings=Vector(("GAMMA","ALPHA","BETA"),(800,500,-200),"shares")
    scenarios={"A":Vector(prices.labels,(0.02,-0.01,0.04),"simple_return")}
    breached=calculate(prices,holdings,100000,scenarios,Policy(gross_cap=0.5,absolute_name_cap=0.4,max_unexplained_nav_gap_usd=100))
    assert not breached["policy"]["feasible"]
    assert "gross_cap" in breached["policy"]["breaches"]
    assert "absolute_name_cap:ALPHA" in breached["policy"]["breaches"]
    assert "unexplained_nav_gap" in breached["policy"]["breaches"]
    rejects(ValueError,calculate,prices,holdings,0,scenarios)
    rejects(ValueError,calculate,prices,holdings,100000,{"A":Vector(("ALPHA","BETA","DELTA"),(0,0,0),"simple_return")})
    rejects(ValueError,Vector,("A","A"),(1,2),"shares")
    rejects(TypeError,finite,True,"value")
    assert result["independent_review_completed"] is False
    assert result["runtime_certified"] is False
    print("PASS: Section 11.9 independent reference checks")

if __name__=="__main__":
    run()
