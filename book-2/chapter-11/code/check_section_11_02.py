"""Independent reference checks for Section 11.2."""
import math
from collections.abc import Callable
from dataclasses import FrozenInstanceError
from decimal import Decimal, localcontext
from itertools import permutations, product
from section_11_02 import Vector,finite,add,subtract,scale,linear_combination,assessment

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def close_vector(a: Vector, b: Vector) -> None:
    assert a.labels==b.labels and a.unit==b.unit and a.axis==b.axis
    assert all(math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-8) for x,y in zip(a.values,b.values))

def check_orders() -> None:
    left = {"ALPHA": 100000, "BETA": -20000, "GAMMA": 40000}
    right = {"GAMMA": -10000, "ALPHA": 50000, "BETA": 30000}
    pairs = ((1., 1.), (1., -1.), (0., 0.), (1.1, -0.3), (-2., 0.5))
    with localcontext() as ctx:
        ctx.prec = 120
        for a, b in product(permutations(left), permutations(right)):
            x = Vector(a, [left[k] for k in a], "USD")
            y = Vector(b, [right[k] for k in b], "USD")
            before = (x.labels, x.values, y.labels, y.values)
            for k1, k2 in pairs:
                expected = Vector(a, [float(Decimal.from_float(k1)*left[k] +
                                            Decimal.from_float(k2)*right[k]) for k in a], "USD")
                assert linear_combination(k1, x, k2, y) == expected
                if (k1, k2) == (1., 1.):
                    assert add(x, y) == expected
                if (k1, k2) == (1., -1.):
                    assert subtract(x, y) == expected
            assert before == (x.labels, x.values, y.labels, y.values)


def check_contracts() -> None:
    labels = ["A", "B"]
    values = [5, -1]
    v = Vector(labels, values, "USD")
    labels.reverse()
    values.clear()
    assert v.labels == ("A", "B") and v.values == (5, -1)
    rejects(FrozenInstanceError, setattr, v, "axis", "time")
    for raw in ("AB", {"A", "B"}, {"A": 5, "B": -1}, b"AB"):
        rejects(TypeError, Vector, raw, v.values, "USD")
        rejects(TypeError, v.align, raw)
    for invalid in (b"12", {1, 2}, "12", bytearray(b"12")):
        rejects(TypeError, Vector, v.labels, invalid, "USD")
    rejects(ValueError, v.align, ("A", "A"))
    rejects(TypeError, scale, v, True)
    rejects(ValueError, linear_combination, 1, v, 0, Vector(v.labels, v.values, "EUR"))
    assert add(v, scale(v, 0)) == v
    assert scale(v, 2+3) == add(scale(v, 2), scale(v, 3))
    assert scale(scale(v, 3), 2) == scale(v, 6)
    # The same three binary inputs give different sums after rounding.
    x = Vector(("A",), (1e16,), "USD")
    y = scale(x, -1)
    z = Vector(("A",), (1,), "USD")
    assert add(add(x, y), z).values == (1,)
    assert add(x, add(y, z)).values == (0,)


def run() -> None:
    check_orders()
    check_contracts()
    x=Vector(("A","B","C"),(2,-3,4),"USD")
    y=Vector(("C","A","B"),(1,5,7),"USD")
    close_vector(add(x,y),Vector(("A","B","C"),(7,4,5),"USD"))
    close_vector(subtract(x,y),Vector(("A","B","C"),(-3,-10,3),"USD"))
    close_vector(scale(x,3),Vector(("A","B","C"),(6,-9,12),"USD"))
    close_vector(scale(x,0),Vector(("A","B","C"),(0,0,0),"USD"))
    close_vector(add(x,scale(x,-1)),scale(x,0))
    close_vector(add(x,y),add(y,x).align(x.labels))
    close_vector(scale(add(x,y),1.1),add(scale(x,1.1),scale(y,1.1)))
    close_vector(linear_combination(2,x,-1,y),subtract(scale(x,2),y))
    rejects(ValueError,add,x,Vector(("A","B","C"),(1,2,3),"EUR"))
    rejects(ValueError,add,x,Vector(("A","B","C"),(1,2,3),"USD","time"))
    rejects(ValueError,add,x,Vector(("A","B","D"),(1,2,3),"USD"))
    rejects(ValueError,Vector,("A","A"),(1,2),"USD")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,scale,x,float("nan"))
    huge=Vector(("A",),(1e308,),"USD")
    tiny=Vector(("A",),(5e-324,),"USD")
    assert linear_combination(2,huge,-2,huge).values==(0.0,)
    assert linear_combination(2,huge,-1,huge).values==(1e308,)
    assert linear_combination(.5,tiny,.5,tiny).values==(5e-324,)
    rejects(ValueError,scale,tiny,.5)
    rejects(ValueError,linear_combination,.5,tiny,0,tiny)
    rejects(ValueError,linear_combination,2,huge,1,huge)
    report=assessment()
    assert report["combined_exposure_USD"]=={"ALPHA":150000.0,"BETA":10000.0,"GAMMA":30000.0}
    assert report["signed_total_USD"] == report["gross_total_USD"] == 190000
    assert report["gross_before_desk_netting_USD"] == 250000
    assert report["stressed_exposure_USD"] == {"ALPHA": 165000, "BETA": 11000, "GAMMA": 33000}
    assert math.fsum(report["incorrect_positional_exposures_USD"]) == report["signed_total_USD"]
    assert report["independent_review_completed"] is False
    assert report["incorrect_positional_exposures_USD"]==(90000.0,30000.0,70000.0)
    assert report["distributive_residual_max_USD"]<1e-8
    assert report["runtime_certified"] is False
    print("PASS: Section 11.2 independent reference checks")

if __name__=="__main__":
    run()
