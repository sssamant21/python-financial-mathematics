"""Independent analytic reference checks for Book 02 Section 18.5."""
import math
from fractions import Fraction
from typing import Any, Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_05 import (assessment,finite,npv,scan_brackets,
                           bisect_npv,discover_roots)

def near(a: float,b: float,tol: float=1e-9) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    a=assessment()
    roots=a["discovered"]["roots"]
    assert len(roots)==2,roots
    near(roots[0],0.1)
    near(roots[1],0.2)
    near(npv(0),-2)
    near(npv(0.1),0,1e-10)
    near(npv(0.2),0,1e-10)
    expected=-100+230/1.15-132/(1.15**2)
    near(a["npv_at_15_percent"],expected)
    assert expected>0
    assert npv(0.05)<0 and npv(0.25)<0
    scan=scan_brackets((-100,230,-132),0.0,0.3,7)
    assert scan["exhaustive"] is False
    assert len(scan["brackets"])==2
    near(bisect_npv((-100,230,-132),0.05,0.15),0.1)
    near(bisect_npv((-100,230,-132),0.15,0.25),0.2)
    # A repeated root need not produce a sign change:
    # -(1-z)^2 = -1+2z-z^2 has a double root at r=0.
    repeated=scan_brackets((-1,2,-1),-0.5,0.5,3)
    assert repeated["brackets"]==[]
    assert repeated["exhaustive"] is False
    rejects(ValueError,npv,-1)
    rejects(ValueError,npv,0,(0,0,0))
    rejects(ValueError,scan_brackets,(-100,230,-132),0.3,0)
    rejects(ValueError,bisect_npv,(-100,230,-132),0,0.3)
    rejects(TypeError,finite,True,"value")
    assert a["discovered"]["completeness_certified"] is False
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    assert a["numerator_coefficients_descending"]==(-100,30,-2)
    assert a["npv_at_15_percent"]==float(Fraction(100,529))
    for r,value in a["required_rate_profile"]:
        q=Fraction(r)
        assert value==float(-(10*q-1)*(10*q-2)/(1+q)**2)
    for row,exact in zip(a["discovered"]["refinements"],(Fraction(1,10),Fraction(1,5)),strict=True):
        lo,hi=map(Fraction,row["bracket"])
        assert lo<=exact<=hi and hi-lo<=Fraction(1e-12)
        assert abs(Fraction(row["root"])-exact)<=row["error_bound"]
    assert bisect_npv((-4,5),0,1,.5,1)==.25
    assert bisect_npv((-10,11),0,1,.5,1)==.25
    rejects(ArithmeticError,bisect_npv,(-10,11),0,1,.25,1)
    left=math.nextafter(.1,0.)
    assert bisect_npv((-10,11),left,.1) in (left,.1)
    rejects(ArithmeticError,bisect_npv,(-10,11),left,.1,1e-20)
    assert discover_roots((-100,230,-132),0,.3,1)["roots"]==[]
    assert discover_roots((0,-1,1),-.5,.5,2)["roots"]==[0.]
    assert discover_roots((-1,1,-1))["roots"]==[]
    # The numerator is -(16r-i)(16r-j). No root is on this odd grid.
    for i in range(-8,9):
        for j in range(i,9):
            flows=(-256,512+16*(i+j),-(16+i)*(16+j))
            found=discover_roots(flows,-.53125,.53125,33,0)
            assert not found["scan"]["exact_grid_roots"]
            assert not found["completeness_certified"]
            if i==j:
                assert found["roots"]==[]
                assert npv(i/16,flows)==0
                continue
            assert len(found["roots"])==2
            for ref,target in zip(found["refinements"],(i/16,j/16),strict=True):
                assert ref["bracket"][0]<=target<=ref["bracket"][1]
                assert abs(ref["root"]-target)<=ref["error_bound"]
                for step in ref["trace"]:
                    assert step["bracket"][0]<target<step["bracket"][1]
    print("PASS: Section 18.5 independent analytic reference checks")

if __name__=="__main__":
    run()
