"""Independent interval boundary references for §17.7's two-asset model."""
from fractions import Fraction as F
import math
import sys
from section_17_07 import allocation

def check(u,v,expected):
    r=allocation(u,v)
    assert r["weights"]==tuple(map(float,expected)),r
    assert r["feasible"] is True,r
    x,y=r["weights"]
    assert 0<=x<=u and 0<=y<=v and abs(x+y-1)<1e-12,r
    assert r["caps"]==(u,v),r
    # Recompute with the published decimal model within reporting tolerance.
    assert math.isclose(r["variance"],float((4*F(x)**2+2*F(x)*F(y)+9*F(y)**2)/100),rel_tol=1e-15)
    assert math.isclose(r["expected_return"],float((8*F(x)+5*F(y))/100),rel_tol=1e-15)

def rejected(u,v):
    try: allocation(u,v)
    except ValueError: return
    raise AssertionError(("infeasible caps accepted",u,v,allocation(u,v)))

one=F(1)
cases={
    "interior":lambda: check(1.,1.,(F(8,11),F(3,11))),
    "first cap":lambda: check(.6,1.,(F(.6),one-F(.6))),
    "second cap":lambda: check(1.,.05,(one-F(.05),F(.05))),
    "second cap tiny":lambda: check(1.,5e-324,(one-F(5e-324),F(5e-324))),
    "first cap tiny":lambda: check(5e-324,1.,(F(5e-324),one-F(5e-324))),
    "zero first":lambda:check(0.,1.,(F(0),one)),
    "zero second":lambda:check(1.,0.,(one,F(0))),
    "exact singleton":lambda:check(.6,.4,(F(.6),F(.4))),
    "near singleton feasible":lambda:check(.7,math.nextafter(.3,math.inf),(F(.7),one-F(.7))),
    "rounded false cap sum":lambda:rejected(.7,.3),
    "adjacent below cap":lambda:rejected(.6,math.nextafter(.4,0)),
    "ordinary infeasible":lambda:rejected(.4,.4),
    "negative cap":lambda:rejected(-.1,1.),
    "excess cap":lambda:rejected(1.1,1.),
}
if __name__=="__main__":
    fails=0
    for k,f in cases.items():
        try:f()
        except Exception as exc:
            fails+=1
            print("FAIL",k,type(exc).__name__,exc)
        else:print("PASS",k)
    print(f"{len(cases)-fails}/{len(cases)} passed")
    sys.exit(bool(fails))
