"""Independent reference checks for Section 12.2."""
from collections.abc import Callable
import math
from section_12_02 import Rows,Matrix,finite,multiply,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_financial_product() -> None:
    assets = ("ALPHA", "BETA", "GAMMA")
    factors = ("RATE", "CREDIT")
    scenarios = ("BASE", "STRESS")
    unit = "dimensionless"
    rows = [[2, 1], [-1, 3], [0, 4]]
    s = Matrix(assets, factors, rows, unit, "asset", "factor")
    rows[0][0] = 999
    t = Matrix(factors, scenarios, ((1, 2), (3, -1)), unit, "factor", "scenario")
    reverse = Matrix(factors[::-1], scenarios, t.rows[::-1], unit, "factor", "scenario")
    st = multiply(s, t)
    assert st == multiply(s, reverse)
    assert st.rows == ((5, 3), (8, -5), (12, -4))
    assert (st.row_labels, st.column_labels) == (assets, scenarios)
    assert (st.row_axis, st.column_axis) == ("asset", "scenario")
    missing = Matrix(("RATE",), scenarios, ((1, 2),), unit, "factor", "scenario")
    rejects(ValueError, multiply, s, missing)
    rejects(ValueError, Matrix, assets, ("RATE","RATE"), rows, unit, "asset", "factor")
    rejects(TypeError, Matrix, set(assets), factors, rows, unit, "asset", "factor")
    rejects(TypeError, Matrix, assets, "RC", rows, unit, "asset", "factor")
    rejects(TypeError, Matrix, assets, factors, [b"12"]*3, unit, "asset", "factor")
    rejects(TypeError, Matrix, assets, factors, [{1,2}]*3, unit, "asset", "factor")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_financial_product()
    report=assessment()
    assert report["AB"] == ((4,6),(10,12))
    assert report["BA"] == ((2,4),(10,14))
    assert set(report["factor_exposures"]) == {"RATE","CREDIT"}
    assert set(report["scenario_coordinates"]) == set(report["associative_path"]) == {"BASE","STRESS"}
    for name,expected in {"RATE":0.7,"CREDIT":2.2}.items():
        close(report["factor_exposures"][name],expected)
    for name,expected in {"BASE":7.3,"STRESS":-0.8}.items():
        close(report["scenario_coordinates"][name],expected)
        close(report["associative_path"][name],expected)
    a=Matrix(("R1","R2"),("K1","K2"),((1,2),(3,4)),"dimensionless","rows","inner")
    b=Matrix(("K1","K2"),("C1","C2"),((2,0),(1,3)),"dimensionless","inner","columns")
    shuffled=Matrix(("K2","K1"),("C1","C2"),((1,3),(2,0)),"dimensionless","inner","columns")
    assert multiply(a,b).rows==multiply(a,shuffled).rows
    rejects(ValueError,multiply,a,Matrix(("X","Y"),("C1","C2"),((2,0),(1,3)),"dimensionless","inner","columns"))
    rejects(ValueError,multiply,a,Matrix(("K1","K2"),("C1","C2"),((2,0),(1,3)),"USD","inner","columns"))
    rejects(ValueError,multiply,a,Matrix(("K1","K2"),("C1","C2"),((2,0),(1,3)),"dimensionless","wrong_axis","columns"))
    rejects(ValueError,Matrix,("R1","R1"),("C",),((1,),(2,)),"dimensionless","row","col")
    rejects(ValueError,Matrix,("R1","R2"),("C",),((1,),(2,3)),"dimensionless","row","col")
    rejects(TypeError,finite,True,"entry")
    rejects(ValueError,Matrix,("R1",),("C",),((float("nan"),),),"dimensionless","row","col")
    def product(a: tuple[float, ...], b: Rows) -> Rows:
        inner=tuple(str(i) for i in range(len(b)))
        return multiply(Matrix(("R",),inner,(a,),"dimensionless","r","k"),Matrix(inner,("C",),b,"dimensionless","k","c")).rows
    assert product((1e308,1e308,1),((2,),(-2,),(1,)))==((1,),)
    assert product((1e-200,1e-200),((2e-124,),(2e-124,)))==((5e-324,),)
    assert product((1e16,1e16,1),((1.0000000000000002,),(-1,),(1,)))==((3.220446049250313,),)
    rejects(ValueError,product,(1e-200,),((1e-200,),))
    rejects(ValueError,product,(1e308,),((2,),))
    assert report["runtime_certified"] is False
    print("PASS: Section 12.2 independent reference checks")

if __name__=="__main__":
    run()
