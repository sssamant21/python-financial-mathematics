"""Independent reference checks for Section 12.3."""
from collections.abc import Callable
import math
from section_12_03 import Rows,Matrix,finite,transpose,identity,diagonal,multiply,assessment

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    a=Matrix(("R1","R2"),("C1","C2","C3"),((1,2,3),(4,5,6)),"dimensionless","row","column")
    at=transpose(a)
    assert at.shape==(3,2)
    assert at.rows==((1,4),(2,5),(3,6))
    assert transpose(at)==a
    assert multiply(identity(a.row_labels,"row"),a)==a
    assert multiply(a,identity(a.column_labels,"column"))==a
    b=Matrix(("C1","C2","C3"),("X","Y"),((2,1),(0,3),(1,4)),"dimensionless","column","factor")
    lhs=transpose(multiply(a,b))
    rhs=multiply(transpose(b),transpose(a))
    assert lhs.row_labels==rhs.row_labels and lhs.column_labels==rhs.column_labels
    for leftrow,rightrow in zip(lhs.rows,rhs.rows):
        for x,y in zip(leftrow,rightrow):
            close(x,y)
    d=diagonal(("R2","R1"),(3,2),"row")
    scaled=multiply(d,a)
    assert scaled.rows==((12,15,18),(2,4,6))
    report=assessment()
    assert tuple(report["transpose_shape"])==(2,3)
    close(report["factor_exposures"]["RATE"],0.7)
    close(report["factor_exposures"]["CREDIT"],2.2)
    assert report["identity_preserves_matrix"]
    assert report["factor_labels"] == ("RATE", "CREDIT")
    assert report["scaled_factors"] == {"ALPHA": (20,100), "BETA": (-10,300), "GAMMA": (0,400)}
    for factor in report["factor_labels"]:
        close(report["factor_exposures"][factor], report["direct_exposures"][factor])
    assert lhs == rhs
    swapped = multiply(identity(("R2","R1"), "row"), a)
    assert swapped.row_labels == a.row_labels[::-1] and swapped.rows == a.rows[::-1]
    right = diagonal(("C3","C1","C2"), (0,-1,2), "column")
    assert multiply(a,right).rows == ((0,-1,4),(0,-4,10))
    assert transpose(multiply(a,right)) == multiply(transpose(right),at)
    rejects(ValueError, multiply, a, identity(("C1","C2"),"column"))
    rejects(ValueError, multiply, a, identity(a.column_labels,"row"))
    rejects(TypeError, identity, "AB", "asset")
    rejects(TypeError, identity, {"A","B"}, "asset")
    rejects(TypeError, diagonal, ("A","B"), {1,2}, "asset")
    rejects(TypeError, diagonal, ("A","B"), b"12", "asset")
    rejects(TypeError, Matrix, ("A",), ("B",), [b"1"], "dimensionless","row","column")
    rejects(ValueError, diagonal, ("A",), (math.nan,), "asset")
    rejects(TypeError, diagonal, ("A",), (True,), "asset")
    rejects(ValueError,identity,("A","A"),"asset")
    rejects(ValueError,diagonal,("A","B"),(1,),"asset")
    rejects(ValueError,multiply,a,identity(("WRONG","C2","C3"),"column"))
    rejects(TypeError,finite,True,"entry")
    rejects(ValueError,Matrix,("R",),("C",),((float("inf"),),),"dimensionless","row","column")
    def product(a: tuple[float,...], b: Rows) -> Rows:
        inner=tuple(str(i) for i in range(len(b)))
        return multiply(Matrix(("R",),inner,(a,),"dimensionless","r","k"),Matrix(inner,("C",),b,"dimensionless","k","c")).rows
    assert product((1e308,1e308,1),((2,),(-2,),(1,)))==((1,),)
    assert product((1e-200,1e-200),((2e-124,),(2e-124,)))==((5e-324,),)
    assert product((1e16,1e16,1),((1.0000000000000002,),(-1,),(1,)))==((3.220446049250313,),)
    rejects(ValueError,product,(1e-200,),((1e-200,),))
    assert report["runtime_certified"] is False
    print("PASS: Section 12.3 independent reference checks")

if __name__=="__main__":
    run()
