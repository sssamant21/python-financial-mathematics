"""Independent reference checks for Section 13.1."""
from collections.abc import Callable
from itertools import product
import math
from section_13_01 import finite,labels,classify,assessment

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_grid() -> None:
    # For these integer inputs every unique solution has half-integer
    # coordinates of magnitude <= 4 (nonzero determinant magnitude 1 or 2).
    # A dependent attainable target needs at most one nonzero coefficient
    # of magnitude <= 2. Enumerate doubled positions to avoid rounding.
    axes, names = ("R","C"), ("A","B")
    count = 0
    for u,v,w,z in product((-1,0,1), repeat=4):
        reachable: set[tuple[int,int]] = set()
        cone: set[tuple[int,int]] = set()
        for i,j in product(range(-8,9), repeat=2):
            point = (u*i+v*j,w*i+z*j)
            reachable.add(point)
            if min(i,j) >= 0:
                cone.add(point)
        for p,q in product(range(-2,3),repeat=2):
            r = classify(axes,names,((u,v),(w,z)),axes[::-1],(q,p),True)
            assert r["in_span"] == ((2*p,2*q) in reachable)
            assert r["long_only_feasible"] == ((2*p,2*q) in cone)
            assert r["unique"] == ((2,0) in reachable and (0,2) in reachable)
            positions = r["positions"]
            if positions is not None:
                x,y = positions["A"],positions["B"]
                assert (u*x+v*y,w*x+z*y) == (p,q)
            else:
                assert not r["unique"]
            count += 1
    assert count == 2025


def check_boundaries() -> None:
    f,n = ("R","C"), ("A","B")
    for scale in (1e-200,1.0,1e200):
        rows = ((scale,0),(0,scale))
        assert classify(f,n,rows,f,(scale,scale),True)["positions"] == {"A":1,"B":1}
        assert not classify(f,n,((scale,scale),(0,0)),f,(0,1e-20),True)["in_span"]
    assert not classify(f,n,((1,0),(0,1)),f,(-1e-12,0),True)["long_only_feasible"]
    assert classify(f,n,((1,-1e-20),(0,0)),f,(-1,0),True)["long_only_feasible"]
    assert not classify(f,n,((1,2),(0,0)),f,(-1e-20,0),True)["long_only_feasible"]
    near = ((1,0),(0,1e-12))
    r = classify(f,n,near,f,(1,0))
    assert r["unique"] and r["near_singular"] and r["long_only_feasible"] is None
    assert not classify(f,n,near,f,(1,0),False,1e-13)["near_singular"]
    rejects(ValueError,classify,f,n,((1e-300,0),(0,1)),f,(1e300,0))
    rejects(ValueError,classify,f,n,((1e300,0),(0,1)),f,(1e-300,0))
    rejects(TypeError,classify,f,n,near,f,(1,0),1)
    rejects(TypeError,classify,f,n,near,f,{1,0})
    rejects(TypeError,classify,f,n,(b"12",b"34"),f,(1,0))
    rejects(TypeError,labels,"RC","factors")
    rejects(TypeError,labels,set(f),"factors")
    for tol in (0,1,-1,math.nan,math.inf):
        rejects(ValueError,classify,f,n,near,f,(1,0),True,tol)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_grid()
    check_boundaries()
    report=assessment()
    a=report["independent"]
    assert a["in_span"] and a["unique"] and a["long_only_feasible"]
    assert a["positions"] is not None
    assert math.isclose(a["positions"]["BOND_A"],2)
    assert math.isclose(a["positions"]["BOND_B"],1)
    short=report["requires_short"]
    assert short["in_span"] and short["unique"] and not short["long_only_feasible"]
    assert short["positions"] is not None
    assert math.isclose(short["positions"]["BOND_A"],1)
    assert math.isclose(short["positions"]["BOND_B"],-2)
    assert report["redundant_attainable"]["in_span"]
    assert not report["redundant_attainable"]["unique"]
    assert report["redundant_attainable"]["long_only_feasible"]
    assert not report["redundant_unattainable"]["in_span"]
    assert not report["redundant_unattainable"]["long_only_feasible"]
    assert classify(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),
                    ("RATE","CREDIT"),(5,1),True)==a
    rejects(ValueError,labels,("RATE","RATE"),"factors")
    rejects(ValueError,classify,("RATE","CREDIT"),("A","B"),((1,2),(3,)),
            ("RATE","CREDIT"),(1,2))
    rejects(ValueError,classify,("RATE","CREDIT"),("A","B"),((1,2),(3,4)),
            ("RATE","WRONG"),(1,2))
    rejects(TypeError,finite,True,"entry")
    rejects(ValueError,finite,float("inf"),"entry")
    assert not a["runtime_certified"]
    print("PASS: Section 13.1 independent reference checks")

if __name__=="__main__":
    run()
