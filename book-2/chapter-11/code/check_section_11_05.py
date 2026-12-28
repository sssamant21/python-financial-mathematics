"""Independent reference checks for Section 11.5."""
import math
from collections.abc import Callable, Sequence
from itertools import product, permutations
from section_11_05 import Vector,finite,cosine,angle_degrees,orthogonal,assessment

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, abs_tol: float = 1e-10) -> None:
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_exact_geometry() -> None:
    def v(xs: Sequence[float]) -> Vector:
        return Vector(tuple("ABC"[:len(xs)]),xs,"exposure")
    x,y=v([1,3,5]),v([3,-1,0])
    assert cosine(x,y)==0 and orthogonal(x,y,0)
    x,y=v([1e308,1e308,1e-10]),v([1e308,-1e308,1e-10])
    rejects(ValueError,cosine,x,y)
    assert not orthogonal(x,y,0) and orthogonal(x,y,1e-12)
    assert angle_degrees(x,y)==90
    assert angle_degrees(v([1e308,5e-18]),v([1e308,0]))==5e-324

def check_plane() -> None:
    # Independent two-dimensional reference using signed area and integer coordinates.
    points = [(a, b) for a, b in product(range(-2, 3), repeat=2) if a or b]
    for (a, b), (c, d) in product(points, repeat=2):
        x = Vector(("X", "Y"), (a, b), "exposure")
        y = Vector(("Y", "X"), (d, c), "exposure")
        dot = a*c + b*d
        determinant = a*d - b*c
        close(angle_degrees(x, y), math.degrees(math.atan2(abs(determinant), dot)))
        close(cosine(x, y), dot/(math.hypot(a, b)*math.hypot(c, d)), 1e-15)
        assert orthogonal(x, y, 0) == (dot == 0)


def check_orders_and_boundaries() -> None:
    first = {"RATE": 2, "CREDIT": 1}
    second = {"RATE": 1, "CREDIT": -2}
    for a, b in product(permutations(first), repeat=2):
        for scale in (1e-300, 1., 2., 1e300):
            x = Vector(a, [scale*first[k] for k in a], "exposure")
            y = Vector(b, [second[k] for k in b], "exposure")
            assert cosine(x, y) == 0 and angle_degrees(x, y) == 90
            assert orthogonal(x, y, 0)
    x = Vector(("A", "B"), (1, 0), "exposure")
    y = Vector(x.labels, (3, 4), x.unit)
    # The binary float 0.6 is slightly below the exact cosine 3/5.
    assert cosine(x, y) == 0.6
    assert not orthogonal(x, y, 0.6)
    assert orthogonal(x, y, math.nextafter(0.6, 1.0))
    assert orthogonal(x, x, 1)
    rejects(ValueError, orthogonal, x, y, math.nextafter(1., 2.))
    rejects(TypeError, orthogonal, x, y, True)
    zero = Vector(x.labels, (0, 0), x.unit)
    for fn in (angle_degrees, cosine, orthogonal):
        rejects(ValueError, fn, x, zero)
        rejects(ValueError, fn, x, Vector(x.labels, y.values, x.unit, "asset"))
    for raw in ("AB", b"AB", {"A", "B"}, {"A": 1, "B": 2}):
        rejects(TypeError, Vector, raw, x.values, x.unit)
        rejects(TypeError, x.align, raw)
    rejects(TypeError, Vector, x.labels, b"12", x.unit)
    almost = Vector(x.labels, (1, 1e-12), x.unit)
    assert cosine(x, almost) == 1
    close(angle_degrees(x, almost), math.degrees(math.atan(1e-12)), 0)
    rejects(ValueError, angle_degrees, x, Vector(x.labels, (1e308, 1e-300), x.unit))


def run() -> None:
    check_plane()
    check_orders_and_boundaries()
    check_exact_geometry()
    x=Vector(("X","Y"),(1,0),"exposure")
    y=Vector(("Y","X"),(1,0),"exposure")
    close(cosine(x,y),0)
    close(angle_degrees(x,y),90)
    assert orthogonal(x,y)
    close(angle_degrees(x,x),0)
    close(angle_degrees(x,Vector(x.labels,(-1,0),"exposure")),180)
    diagonal=Vector(x.labels,(1,1),"exposure")
    close(cosine(diagonal,x),1/math.sqrt(2))
    close(angle_degrees(diagonal,x),45)
    a=Vector(("RATE","CREDIT"),(3,4),"exposure")
    b=Vector(("CREDIT","RATE"),(-3,4),"exposure")
    assert orthogonal(a,b)
    big=Vector(x.labels,(1e300,0),"exposure")
    big_perp=Vector(x.labels,(0,1e300),"exposure")
    close(angle_degrees(big,big_perp),90)
    rejects(ValueError,cosine,x,Vector(x.labels,(0,0),"exposure"))
    rejects(ValueError,cosine,x,Vector(("X","Z"),(1,0),"exposure"))
    rejects(ValueError,cosine,x,Vector(x.labels,(1,0),"other"))
    rejects(ValueError,orthogonal,x,y,-0.01)
    rejects(ValueError,Vector,("X","X"),(1,2),"exposure")
    rejects(TypeError,finite,True,"value")
    report=assessment()
    assert report["orthogonality_tolerance"]==1e-12
    close(report["angle_orthogonal_degrees"],90)
    assert report["angle_rescaled_pair_degrees"] == 90
    assert report["cosine_orthogonal"] == 0
    assert report["independent_review_completed"] is False
    close(report["angle_positive_rescale_degrees"],0)
    close(report["angle_opposite_degrees"],180)
    assert report["is_orthogonal"] and report["runtime_certified"] is False
    print("PASS: Section 11.5 independent reference checks")

if __name__=="__main__":
    run()
