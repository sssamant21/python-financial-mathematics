"""Independent reference checks for Section 11.8."""
import math
from collections.abc import Callable, Sequence
from itertools import permutations, product
from section_11_08 import Vector,Matrix,finite,broadcast_shape,market_value,portfolio_returns,assessment

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_exact_arithmetic() -> None:
    def v(xs: Sequence[float], unit: str) -> Vector:
        return Vector(tuple("ABC"[:len(xs)]),xs,unit)
    def mv(p: Sequence[float], q: Sequence[float]) -> float:
        return market_value(v(p,"USD/share"),v(q,"shares"))
    def pr(row: Sequence[float], w: Sequence[float]) -> float:
        return portfolio_returns(Matrix(("D",),tuple("ABC"[:len(row)]),(row,),"simple_return"),v(w,"weight"))["D"]
    assert mv([1e308,1e308,1],[2,-2,1])==1
    assert mv([5e-324,5e-324],[.5,.5])==5e-324
    rejects(ValueError,mv,[5e-324],[.5])
    assert pr([1e308,1e308,1],[2,-2,1])==1
    assert pr([5e-324,5e-324],[.5,.5])==5e-324
    rejects(ValueError,pr,[5e-324,0],[.5,.5])
    assert pr([0,0],[1,1e-12])==0
    rejects(ValueError,pr,[0,0],[1,-1.00001e-12])

def check_permutations() -> None:
    prices = {"A": 100, "B": 50, "C": 25}
    shares = {"A": 2, "B": 4, "C": 10}
    tenths = {"A": 5, "B": 3, "C": 2}
    percent = {"D1": {"A": 1, "B": -2, "C": 3}, "D2": {"A": 2, "B": 1, "C": -1}}
    for left, right in product(permutations(prices), repeat=2):
        p = Vector(left, [prices[k] for k in left], "USD/share")
        q = Vector(right, [shares[k] for k in right], "shares")
        assert market_value(p, q) == 650
        weights = Vector(right, [tenths[k]/10 for k in right], "weight")
        for dates in permutations(percent):
            rows = [[percent[d][k]/100 for k in left] for d in dates]
            matrix = Matrix(dates, left, rows, "simple_return")
            returns = portfolio_returns(matrix, weights)
            assert tuple(returns) == dates
            for date in dates:
                expected = sum(percent[date][k]*tenths[k] for k in prices)/1000
                close(returns[date], expected)


def check_contracts() -> None:
    keys = ("A", "B")
    w = Vector(keys, (0.75, 0.25), "weight")
    rows = [[0.1, 0.2], [-0.3, 0.4]]
    matrix = Matrix(keys, keys, rows, "simple_return")
    transposed = Matrix(keys, keys, list(zip(*rows)), "simple_return", "asset", "date")
    rows[0][0] = 999
    close(portfolio_returns(matrix, w)["A"], 0.125)
    rejects(ValueError, portfolio_returns, transposed, w)
    rejects(ValueError, portfolio_returns, matrix, Vector(keys, w.values, "weight", "time"))
    rejects(ValueError, portfolio_returns, matrix, Vector(keys, w.values, "shares"))
    rejects(ValueError, market_value, Vector(keys, w.values, "USD/share", "time"),
            Vector(keys, w.values, "shares"))
    rejects(ValueError, Matrix, keys, ("A", "A"), rows, "simple_return")
    rejects(ValueError, Matrix, ("D", "D"), keys, rows, "simple_return")
    rejects(ValueError, Matrix, keys, keys, [[1, 2], [1]], "simple_return")
    for invalid in (math.inf, -math.inf, math.nan):
        rejects(ValueError, Matrix, ("D",), keys, [[1, invalid]], "simple_return")
    rejects(TypeError, Matrix, ("D",), keys, [[1, True]], "simple_return")
    for raw in ("AB", b"12", {"A", "B"}, {"A": 1, "B": 2}):
        rejects(TypeError, Vector, raw, (1, 2), "USD")
        rejects(TypeError, Matrix, ("D",), keys, [raw], "simple_return")
        rejects(TypeError, broadcast_shape, raw, (1,))
    assert broadcast_shape((0, 3), (1, 3)) == (0, 3)
    assert broadcast_shape((), ()) == ()
    rejects(ValueError, broadcast_shape, (True,), (1,))
    rejects(ValueError, broadcast_shape, (0,), (2,))


def run() -> None:
    check_permutations()
    check_contracts()
    check_exact_arithmetic()
    assert broadcast_shape((4,3),(3,))==(4,3)
    assert broadcast_shape((4,1),(1,3))==(4,3)
    assert broadcast_shape((3,1),(3,))==(3,3)
    assert broadcast_shape((),(3,))==(3,)
    rejects(ValueError,broadcast_shape,(4,3),(4,))
    rejects(ValueError,broadcast_shape,(2,-1),(2,1))
    p=Vector(("A","B","C"),(100,50,25),"USD/share")
    q=Vector(("C","A","B"),(10,2,4),"shares")
    close(market_value(p,q),650)
    rejects(ValueError,market_value,p,Vector(("A","B","D"),(2,4,10),"shares"))
    rejects(ValueError,Vector,("A","A"),(1,2),"shares")
    rejects(TypeError,finite,True,"component")
    rejects(ValueError,Matrix,("D1",),("A","B"),((1,),),"simple_return")
    matrix=Matrix(("D1","D2"),("C","A","B"),
                  ((0.03,0.01,-0.02),(-0.01,0.02,0.01)),"simple_return")
    w=Vector(("A","B","C"),(0.5,0.3,0.2),"weight")
    returns=portfolio_returns(matrix,w)
    close(returns["D1"],0.005)
    close(returns["D2"],0.011)
    rejects(ValueError,portfolio_returns,matrix,Vector(("A","B","D"),(0.5,0.3,0.2),"weight"))
    report=assessment()
    close(report["market_value_USD"],650)
    close(report["portfolio_returns"]["DAY1"],0.005)
    close(report["portfolio_returns"]["DAY2"],0.011)
    assert report["broadcast_4x3_and_3"] == (4, 3)
    assert report["broadcast_3x1_and_3"] == (3, 3)
    assert report["independent_review_completed"] is False
    assert report["runtime_certified"] is False
    print("PASS: Section 11.8 independent reference checks")

if __name__=="__main__":
    run()
