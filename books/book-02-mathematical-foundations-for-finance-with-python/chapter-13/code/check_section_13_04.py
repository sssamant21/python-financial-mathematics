"""Independent reference checks for Book 02 Section 13.4."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from section_13_04 import FactorVector,finite,project_line,assessment

def close(actual: float, expected: float) -> None:
    assert math.isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-10),(actual,expected)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def vector(a: float, b: float) -> FactorVector:
    return FactorVector(("RATE", "CREDIT"), (a, b), "standardized_exposure")


def grid() -> None:
    # In two dimensions the residual lies on the perpendicular axis (-d, c).
    for c,d,x,y in product(range(-3, 4), repeat=4):
        if c == d == 0:
            continue
        alpha = Fraction(c*y-d*x, c*c+d*d)
        h, k = -d*alpha, c*alpha
        report = project_line(vector(c,d), vector(x,y), vector(0.5,0.25))
        assert report["residual_target_minus_projected"] == {"RATE":float(h), "CREDIT":float(k)}
        assert report["projected"] == {"RATE":float(x-h), "CREDIT":float(y-k)}
        assert report["coefficient"] == float((x-h)/c if c else (y-k)/d)
        assert report["direction_dot_residual"] == 0
        assert report["factor_pass"] == {"RATE":abs(h)<=0.5, "CREDIT":abs(k)<=0.25}
        close(report["distance_l2"], math.sqrt(float(h*h+k*k)))


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    grid()
    report=assessment()
    p=report["approximate"]
    close(p["coefficient"],3.4)
    close(p["projected"]["RATE"],3.4)
    close(p["projected"]["CREDIT"],6.8)
    close(p["residual_target_minus_projected"]["RATE"],-0.4)
    close(p["residual_target_minus_projected"]["CREDIT"],0.2)
    close(p["distance_l2"],math.sqrt(0.2))
    close(p["direction_dot_residual"],0)
    assert p["factor_pass"]=={"RATE":True,"CREDIT":False}
    assert p["decision"]=="REJECT"
    assert report["exact"]["decision"]=="ACCEPT"
    close(report["exact"]["distance_l2"],0)
    direction=FactorVector(("RATE","CREDIT"),(1,2),"standardized_exposure")
    target=FactorVector(("RATE","CREDIT"),(3,7),"standardized_exposure")
    limits=FactorVector(("RATE","CREDIT"),(0.5,0.1),"standardized_exposure")
    assert project_line(direction,target,limits)==p
    rejects(ValueError,project_line,
            FactorVector(("RATE","CREDIT"),(0,0),"standardized_exposure"),target,limits)
    rejects(ValueError,project_line,direction,target,
            FactorVector(("RATE","CREDIT"),(-1,1),"standardized_exposure"))
    rejects(ValueError,project_line,direction,
            FactorVector(("RATE","WRONG"),(3,7),"standardized_exposure"),limits)
    rejects(ValueError,FactorVector,("RATE","RATE"),(1,2),"standardized_exposure")
    rejects(ValueError,FactorVector,("RATE",),(float("nan"),),"standardized_exposure")
    rejects(TypeError,finite,True,"value")
    assert not p["runtime_certified"]
    assert project_line(direction,target,vector(0.4,0.2))["decision"] == "ACCEPT"
    for a,b in ((math.nextafter(0.4,0),0.2),(0.4,math.nextafter(0.2,0))):
        assert project_line(direction,target,vector(a,b))["decision"] == "REJECT"
    assert project_line(direction,vector(1,-0.5),limits)["coefficient"] == 0
    assert project_line(vector(1,1),vector(1e308,1e308),vector(0,0))["coefficient"] == 1e308
    for scale in (1e-200, -1.0, 1e200):
        result = project_line(vector(scale,2*scale),target,limits)
        assert result["projected"] == p["projected"]
        assert result["factor_pass"] == p["factor_pass"]
    rejects(ValueError,project_line,vector(5e-324,0),target,limits)
    rejects(ValueError,project_line,vector(1e308,0),vector(5e-324,0),limits)
    rejects(ValueError,project_line,vector(1e308,1e-100),vector(1e308,0),limits)
    rejects(ValueError,vector,1,math.inf)
    rejects(ValueError,FactorVector,("A",),(1,2),"standardized_exposure")
    rejects(ValueError,FactorVector,("A",),(1,),"USD")
    rejects(TypeError,FactorVector,"AB",(1,2),"standardized_exposure")
    rejects(TypeError,FactorVector,("A","B"),{1,2},"standardized_exposure")
    print("PASS: Section 13.4 independent reference checks")

if __name__=="__main__":
    run()
