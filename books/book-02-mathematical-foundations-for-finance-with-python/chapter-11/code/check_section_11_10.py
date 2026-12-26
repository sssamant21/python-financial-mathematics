"""Independent mathematical checks for Chapter 11 final assessment."""
from collections.abc import Callable
from itertools import permutations, product
import json
import math
from section_11_10 import Vector,finite,add,norm,project,portfolio,assessment

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_final_nonfinite_paths() -> None:
    labels=("A","B")
    for unit in ("USD/share","shares","simple_return"):
        for index in range(2):
            for invalid in (math.nan,math.inf,-math.inf):
                values=[1.0,2.0]
                values[index]=invalid
                rejects(ValueError,Vector,labels,tuple(values),unit)
    prices=Vector(labels,(100,50),"USD/share")
    holdings=Vector(labels,(1,2),"shares")
    returns=Vector(labels,(0.01,0.02),"simple_return")
    for invalid in (math.nan,math.inf,-math.inf,-1):
        rejects(ValueError,portfolio,prices,holdings,invalid,returns)
    rejects(TypeError,portfolio,prices,holdings,True,returns)
    # Valid finite records whose subsequent arithmetic is unrepresentable.
    rejects(ValueError,portfolio,Vector(("A",),(1e308,),"USD/share"),
            Vector(("A",),(2,),"shares"),1e308,
            Vector(("A",),(0,),"simple_return"))
    rejects(ValueError,portfolio,Vector(("A",),(1e308,),"USD/share"),
            Vector(("A",),(1,),"shares"),1e308,
            Vector(("A",),(2,),"simple_return"))
    rejects(ValueError,portfolio,prices,holdings,5e-324,returns)
    rejects(ValueError,portfolio,Vector(labels,(100,50),"EUR/share"),
            holdings,1000,returns)
    # The successful assessment must serialize with nonfinite JSON disabled.
    encoded=json.dumps(assessment(),sort_keys=True,allow_nan=False)
    assert json.loads(encoded)["portfolio"]["scenario_pnl_USD"]==1900

def check_exact_intermediates() -> None:
    labels=("A","B")
    def v(xs: tuple[float, ...], unit: str) -> Vector: return Vector(labels,xs,unit)
    assert project(v((1.7e308,1.7e308),"USD"),v((1,1),"dimensionless")).values==(1.7e308,1.7e308)
    assert project(v((1e308,0),"USD"),v((1e308,1e-308),"dimensionless")).values==(1e308,1e-308)
    rejects(ValueError,project,v((5e-324,0),"USD"),v((1,2),"dimensionless"))
    assert portfolio(v((1e308,1e308),"USD/share"),v((1,-1),"shares"),1e308,v((2,2),"simple_return"))["scenario_pnl_USD"]==0
    assert portfolio(v((1e-200,1e-200),"USD/share"),v((1,1),"shares"),1,v((2e-124,2e-124),"simple_return"))["scenario_pnl_USD"]==5e-324
    assert portfolio(v((1e16,1),"USD/share"),v((1,-1),"shares"),1e16,v((0,0),"simple_return"))["unexplained_nav_gap_USD"]==1
    rejects(ValueError,portfolio,v((1e-200,0),"USD/share"),v((1e-200,0),"shares"),1,v((0,0),"simple_return"))

def check_exercises() -> None:
    a, b = (2, -1, 3), (-4, 5, 1)
    assert tuple(-2*x for x in a) == (-4, 2, -6)
    assert sum(x*y for x, y in zip(a, b)) == -10
    close(math.dist(a, b), math.sqrt(76))
    assert 2*1 + 1*(-2) == 0
    close(math.degrees(math.acos(1 / math.hypot(1, 1))), 45)
    px, py = assessment()["projection"]
    rx, ry = 4-px, 2-py
    assert (rx, ry) == (1, -1) and rx + ry == 0
    assert px**2 + py**2 + rx**2 + ry**2 == 20
    # Date rows in percentage points, weights in percent.
    assert [sum(x*w for x,w in zip(row,(50,30,20))) for row in
            ((1,-2,3),(2,1,-1))] == [50,110]
    labels = ("ALPHA", "BETA", "GAMMA")
    orders = list(permutations(labels))
    def feed(order: tuple[str, ...], values: tuple[float, ...], unit: str) -> Vector:
        by_asset = dict(zip(labels, values, strict=True))
        return Vector(order, tuple(by_asset[k] for k in order), unit)
    for i,j,k in product(orders, repeat=3):
        result = portfolio(feed(i,(100,50,25),"USD/share"), feed(j,(500,-200,800),"shares"),
                           100000, feed(k,(0.02,-0.01,0.04),"simple_return"))
        assert result == assessment()["portfolio"]
        assert [key for key,w in result["weights"].items() if abs(w)>0.4] == ["ALPHA"]
        assert result["gross"] > 0.75
        assert sum(result["values_USD"].values()) == 60000
    assert 100*800 + 50*500 - 25*200 == 100000
    rejects(TypeError, Vector, "AB", (1,2), "USD")
    rejects(TypeError, Vector, {"A","B"}, (1,2), "USD")
    rejects(TypeError, Vector, ("A","B"), {1,2}, "USD")
    rejects(ValueError, Vector, labels, (1,2), "USD")
    x = Vector(labels, (1,2,3), "USD")
    rejects(ValueError, add, x, Vector(labels,(1,2,3),"USD","date"))
    rejects(ValueError, project, x, Vector(labels,(1,2,3),"dimensionless","date"))
    rejects(ValueError, portfolio, Vector(labels,(1,2,3),"USD/share"),
            Vector(labels,(1,2,3),"shares"), 10, Vector(labels,(0,0,0),"simple_return","date"))
    for kind in ("l1", "l2"):
        rejects(ValueError, norm, Vector(("A","B"), (1.7e308,1.7e308), "USD"), kind)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_exercises()
    check_final_nonfinite_paths()
    check_exact_intermediates()
    report=assessment()
    assert tuple(report["vector_sum"])==(-2.0,4.0,4.0)
    close(report["l1_norm"],6)
    close(report["l2_norm"],math.sqrt(14))
    close(report["linf_norm"],3)
    expected: float
    for actual,expected in zip(report["projection"],(3,3)):
        close(actual,expected)
    p=report["portfolio"]
    for asset,expected in {"ALPHA":50000,"BETA":-10000,"GAMMA":20000}.items():
        close(p["values_USD"][asset],expected)
    for asset,expected in {"ALPHA":0.5,"BETA":-0.1,"GAMMA":0.2}.items():
        close(p["weights"][asset],expected)
    close(p["net"], 0.6)
    close(p["gross"], 0.8)
    close(p["long"], 0.7)
    close(p["short"], 0.1)
    close(p["unexplained_nav_gap_USD"],40000)
    close(p["scenario_pnl_USD"],1900)
    close(p["nav_return_contribution"],0.019)
    assert json.dumps(report,sort_keys=True)==json.dumps(assessment(),sort_keys=True)
    x=Vector(("X","Y"),(4,2),"USD")
    rejects(ValueError,project,x,Vector(("X","Y"),(0,0),"dimensionless"))
    rejects(ValueError,project,x,Vector(("X","Y"),(1,1),"USD"))
    rejects(ValueError,Vector,("X","X"),(1,2),"USD")
    rejects(TypeError,finite,True,"component")
    prices=Vector(("ALPHA","BETA"),(100,50),"USD/share")
    holdings=Vector(("ALPHA","BETA"),(1,2),"shares")
    returns=Vector(("ALPHA","BETA"),(0.01,0.02),"simple_return")
    rejects(ValueError,portfolio,prices,holdings,0,returns)
    rejects(ValueError,portfolio,prices,holdings,1000,Vector(("ALPHA","GAMMA"),(0.01,0.02),"simple_return"))
    assert report["runtime_certified"] is False
    print("PASS: Section 11.10 independent reference checks")

if __name__=="__main__":
    run()
