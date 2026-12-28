"""Independent reference checks for Book 02 Section 13.7."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from section_13_05 import solve_one_column
from section_13_07 import finite,checked_labels,solve_weighted,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def pair(x: float,y: float) -> dict[str,float]:
    return {"R":x,"C":y}


def grid() -> None:
    keys = ("R","C")
    units = {"R":"u","C":"v"}
    for a,b,x,y in product(range(-2,3), repeat=4):
        if a == b == 0:
            continue
        for s,t in product((1,2),repeat=2):
            p = solve_weighted(keys,pair(a,b),pair(x,y),pair(s,t),pair(0.5,0.25),units)
            # The transformed residual is parallel to (-b/t, a/s).
            u,v = Fraction(a,s),Fraction(b,t)
            alpha = (u*Fraction(y,t)-v*Fraction(x,s))/(u*u+v*v)
            h,k = -v*alpha,u*alpha
            q = (x-s*h)/a if a else (y-t*k)/b
            assert Fraction(p["exact_position"]) == q
            assert p["standardized_residual"] == pair(float(h),float(k))
            assert p["weighted_objective"] == float((h*h+k*k)/2)
            assert p["weighted_gradient"] == 0
            assert p["factor_pass"] == {"R":abs(s*h)<=0.5,"C":abs(t*k)<=0.25}
            converted = solve_weighted(keys[::-1],pair(8*a,b/4),pair(8*x,y/4),
                                       pair(8*s,t/4),pair(4,0.0625),{"R":"u/8","C":"4v"})
            assert converted["exact_position"] == p["exact_position"]
            assert converted["weighted_objective"] == p["weighted_objective"]
            assert converted["standardized_residual"] == p["standardized_residual"]
            assert converted["factor_pass"] == p["factor_pass"]
            assert converted["decision"] == p["decision"]
            if s == t == 1:
                plain = solve_one_column(keys,(a,b),keys,(x,y),keys,(0.5,0.25))
                assert plain["exact_position"] == p["exact_position"]
                assert plain["objective_half_squared_l2"] == p["weighted_objective"]
                assert plain["decision"] == p["decision"]


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    grid()
    p=assessment()["reference"]
    close(p["position"],3.25)
    close(p["achieved"]["RATE"],3.25)
    close(p["achieved"]["CREDIT"],6.5)
    close(p["residual_target_minus_achieved"]["RATE"],-0.25)
    close(p["residual_target_minus_achieved"]["CREDIT"],0.5)
    close(p["standardized_residual"]["RATE"],-0.25)
    close(p["standardized_residual"]["CREDIT"],0.25)
    close(p["weighted_objective"],0.0625)
    close(p["weighted_gradient"],0)
    assert p["factor_pass"]=={"RATE":False,"CREDIT":True}
    assert p["decision"]=="REJECT"
    assert not p["runtime_certified"]
    factors=("RATE","CREDIT")
    units={"RATE":"rate_sensitivity_units","CREDIT":"credit_sensitivity_units"}
    converted=solve_weighted(factors,{"RATE":1000,"CREDIT":2},
        {"RATE":3000,"CREDIT":7},{"RATE":1000,"CREDIT":2},
        {"RATE":200,"CREDIT":0.6},{"RATE":"rate_milliunits","CREDIT":units["CREDIT"]})
    close(converted["position"],3.25)
    close(converted["weighted_objective"],0.0625)
    assert converted["factor_pass"]==p["factor_pass"]
    rejects(ValueError,solve_weighted,factors,{"RATE":1,"CREDIT":2},
        {"RATE":3,"CREDIT":7},{"RATE":0,"CREDIT":2},
        {"RATE":0.2,"CREDIT":0.6},units)
    rejects(ValueError,solve_weighted,factors,{"RATE":1,"CREDIT":2},
        {"RATE":3,"CREDIT":7},{"RATE":1,"CREDIT":2},
        {"RATE":-0.2,"CREDIT":0.6},units)
    rejects(ValueError,solve_weighted,factors,{"RATE":1,"CREDIT":2},
        {"RATE":3,"WRONG":7},{"RATE":1,"CREDIT":2},
        {"RATE":0.2,"CREDIT":0.6},units)
    rejects(ValueError,solve_weighted,factors,{"RATE":1,"CREDIT":2},
        {"RATE":3,"CREDIT":7},{"RATE":1,"CREDIT":2},
        {"RATE":0.2,"CREDIT":0.6},{"RATE":"rate_sensitivity_units","CREDIT":""})
    rejects(ValueError,checked_labels,("RATE","RATE"),"factors")
    rejects(TypeError,finite,True,"entry")
    keys = ("R","C")
    u = {"R":"usd","C":"eur"}
    args = (keys,pair(1,2),pair(3,7),pair(1,1),pair(0.4,0.2),u)
    assert solve_weighted(*args)["decision"] == "ACCEPT"
    for limit in (pair(math.nextafter(0.4,0),0.2),pair(0.4,math.nextafter(0.2,0))):
        assert solve_weighted(keys,pair(1,2),pair(3,7),pair(1,1),limit,u)["decision"] == "REJECT"
    for field in ("target_units","scale_units","limit_units"):
        rejects(ValueError,solve_weighted,*args,**{field:{"R":"eur","C":"eur"}})
    rejects(ValueError,solve_weighted,keys,pair(0,0),pair(3,7),pair(1,2),pair(0,0),u)
    rejects(ValueError,solve_weighted,keys,pair(1,2),pair(3,math.inf),pair(1,2),pair(0,0),u)
    rejects(TypeError,checked_labels,set(keys),"factors")
    for x,d in ((1e308,1e-100),(1e-250,1e200)):
        exact = solve_weighted(keys,pair(x,0),pair(x,0),pair(d,1),pair(0,0),u)
        assert exact["position"] == 1 and exact["decision"] == "ACCEPT"
    for y in (1e-200,1e308):
        rejects(ValueError,solve_weighted,keys,pair(1,0),pair(0,y),pair(1,1),pair(0,0),u)
    assert (Fraction(2,5)**2+Fraction(1,10)**2)/2 == Fraction(17,200)
    assert 3+Fraction(1,5) == (7-Fraction(3,5))/2 == Fraction(16,5)
    assert (Fraction(1,5)**2+Fraction(3,10)**2)/2 == Fraction(13,200)
    print("PASS: Section 13.7 independent reference checks")

if __name__=="__main__":
    run()
