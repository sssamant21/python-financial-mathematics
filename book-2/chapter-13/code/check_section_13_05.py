"""Independent reference checks for Book 02 Section 13.5."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from section_13_04 import FactorVector, project_line
from section_13_05 import finite,checked_labels,solve_one_column,assessment

def close(actual: float, expected: float) -> None:
    assert math.isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-10),(actual,expected)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def grid() -> None:
    names = ("RATE", "CREDIT", "FX")
    limits = (0.5, 0.25, 0.0)
    unit = "standardized_exposure"
    for a in product((-1,0,1), repeat=3):
        if not any(a):
            continue
        for b in product((-1,0,1), repeat=3):
            # Recover the quadratic from three objective samples, without normal equations.
            minus, zero, plus = (Fraction(sum((y-v*t)**2 for v,y in zip(a,b)),2)
                                 for t in (-1,0,1))
            curvature = plus + minus - 2*zero
            slope = (plus-minus)/2
            q = -slope/curvature
            best = zero + slope*q/2
            result = solve_one_column(names,a,names[::-1],b[::-1],names,limits)
            assert Fraction(result["exact_position"]) == q
            assert result["position"] == float(q)
            assert result["objective_half_squared_l2"] == float(best)
            assert result["gradient"] == 0
            projection = project_line(FactorVector(names,a,unit), FactorVector(names,b,unit),
                                      FactorVector(names,limits,unit))
            assert result["achieved"] == projection["projected"]
            assert result["residual_target_minus_achieved"] == projection["residual_target_minus_projected"]
            assert result["factor_pass"] == projection["factor_pass"]
            assert result["decision"] == projection["decision"]


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    grid()
    p=assessment()["reference"]
    close(p["position"],3.4)
    close(p["achieved"]["RATE"],3.4)
    close(p["achieved"]["CREDIT"],6.8)
    close(p["residual_target_minus_achieved"]["RATE"],-0.4)
    close(p["residual_target_minus_achieved"]["CREDIT"],0.2)
    close(p["objective_half_squared_l2"],0.1)
    close(p["gradient"],0)
    assert p["factor_pass"]=={"RATE":True,"CREDIT":False}
    assert p["decision"]=="REJECT"
    assert not p["runtime_certified"]
    reordered=solve_one_column(("RATE","CREDIT"),(1,2),
                               ("RATE","CREDIT"),(3,7),
                               ("RATE","CREDIT"),(0.5,0.1))
    assert reordered==p
    exact=solve_one_column(("RATE","CREDIT"),(1,2),
                           ("RATE","CREDIT"),(4,8),
                           ("RATE","CREDIT"),(0,0))
    close(exact["position"],4)
    close(exact["objective_half_squared_l2"],0)
    assert exact["decision"]=="ACCEPT"
    rejects(ValueError,solve_one_column,("RATE","CREDIT"),(0,0),
            ("RATE","CREDIT"),(3,7),("RATE","CREDIT"),(0.5,0.1))
    rejects(ValueError,solve_one_column,("RATE","CREDIT"),(1,2),
            ("RATE","WRONG"),(3,7),("RATE","CREDIT"),(0.5,0.1))
    rejects(ValueError,solve_one_column,("RATE","CREDIT"),(1,2),
            ("RATE","CREDIT"),(3,7),("RATE","CREDIT"),(-0.5,0.1))
    rejects(ValueError,checked_labels,("RATE","RATE"),"factors")
    rejects(ValueError,solve_one_column,("RATE","CREDIT"),(1,float("nan")),
            ("RATE","CREDIT"),(3,7),("RATE","CREDIT"),(0.5,0.1))
    rejects(TypeError,finite,True,"value")
    keys = ("RATE","CREDIT")
    args = (keys,(1,2),keys,(3,7),keys,(0.4,0.2))
    assert solve_one_column(*args)["decision"] == "ACCEPT"
    for limits in ((math.nextafter(0.4,0),0.2),(0.4,math.nextafter(0.2,0))):
        assert solve_one_column(keys,(1,2),keys,(3,7),keys,limits)["decision"] == "REJECT"
    for t,loss in ((3,Fraction(1,2)),(Fraction(69,20),Fraction(17,160)),(Fraction(7,2),Fraction(1,8))):
        assert Fraction((3-t)**2+(7-2*t)**2,2) == loss
    rejects(ValueError,solve_one_column,*args,target_unit="USD")
    rejects(ValueError,solve_one_column,*args,tolerance_unit="USD")
    rejects(ValueError,solve_one_column,*args,unit="USD")
    rejects(TypeError,solve_one_column,keys,{1,2},keys,(3,7),keys,(1,1))
    rejects(TypeError,checked_labels,"AB","labels")
    rejects(ValueError,solve_one_column,keys,(1,),keys,(3,7),keys,(1,1))
    assert solve_one_column(keys,(1,1),keys,(1e308,1e308),keys,(0,0))["position"] == 1e308
    large = solve_one_column(keys,(1,0),keys,(1,1.5e154),keys,(0,1))
    assert large["objective_half_squared_l2"] == float(Fraction(1.5e154)**2/2)
    for y in (1e-200,1e308):
        rejects(ValueError,solve_one_column,keys,(1,0),keys,(1,y),keys,(0,0))
    rejects(ValueError,solve_one_column,keys,(5e-324,0),keys,(1,0),keys,(0,0))
    for scale in (1e-200,-1.0,1e200):
        scaled = solve_one_column(keys,(scale,2*scale),keys,(3,7),keys,(0.5,0.1))
        assert scaled["achieved"] == p["achieved"] and scaled["gradient"] == 0
    print("PASS: Section 13.5 independent reference checks")

if __name__=="__main__":
    run()
