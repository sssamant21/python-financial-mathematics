"""Independent analytic reference checks for Book 02 Section 18.8."""
import math
from fractions import Fraction
from typing import Any, Callable
from section_18_08 import Report

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_18_08 import assessment,audited_bisection,finite,zero_coupon_residual

def near(a: float,b: float,tol: float=1e-9) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any,**kwargs: Any) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def verify_audit(function: Callable[[float],float],lower: float,upper: float,
                 atol: float=1e-10,rtol: float=1e-10,max_iter: int=100) -> Report:
    calls: list[float]=[]
    def observed(x: float) -> float:
        calls.append(x)
        return function(x)
    report=audited_bisection(observed,lower,upper,atol,rtol,max_iter)
    assert report["evaluations"]==len(calls)
    assert report["evaluations"]==2+len(report["trace"])
    lo,hi=report["bracket"]
    assert lower<=lo<=hi<=upper
    assert report["iterations"]<=max_iter
    assert report["width"]>=Fraction(hi)-Fraction(lo)
    assert calls==[lower,upper]+[row["midpoint"] for row in report["trace"]]
    if report["status"]=="converged":
        assert Fraction(hi)-Fraction(lo)<=Fraction(atol)+Fraction(rtol)*max(abs(Fraction(lo)),abs(Fraction(hi)))
    expected=(function(lo),function(hi))
    assert tuple(report["bracket_endpoint_residuals"])==expected
    assert report["residual"]==function(report["root"])
    if lo==hi:
        assert expected==(0,0)
    else:
        assert (expected[0]<0<expected[1]) or (expected[1]<0<expected[0])
    previous=None
    for row in report["trace"]:
        a,b=row["lower"],row["upper"]
        fa,fb=function(a),function(b)
        assert row["lower_residual"]==fa and row["upper_residual"]==fb
        assert (fa<0<fb) or (fb<0<fa)
        assert a<row["midpoint"]<b
        assert row["width"]>=Fraction(b)-Fraction(a)
        assert row["residual"]==function(row["midpoint"])
        if previous is not None:
            pa,pb=previous["lower"],previous["upper"]
            mid,fmid=previous["midpoint"],previous["residual"]
            assert pa<=a<b<=pb
            if (function(pa)<0<fmid) or (fmid<0<function(pa)):
                assert (a,b)==(pa,mid)
            else:
                assert (a,b)==(mid,pb)
        previous=row
    assert report["bracket_invariant"] is True
    return report

def check_audit_paths() -> None:
    verify_audit(zero_coupon_residual,0,0.2)
    assert verify_audit(lambda x:x-1,1,2)["status"]=="endpoint_root"
    assert verify_audit(lambda x:x-2,1,2)["status"]=="endpoint_root"
    assert verify_audit(lambda x:x-0.5,0,1)["status"]=="exact_root"
    assert verify_audit(lambda x:x*x-2,1,2,1e-6,0,100)["status"]=="converged"
    assert verify_audit(lambda x:2-x*x,1,2,1e-16,0,1)["status"]=="max_iter"
    left=1.0
    right=math.nextafter(left,2)
    assert verify_audit(lambda x:-1 if x==left else 1,left,right,1e-20,0,5)["status"]=="stagnation"

def run() -> None:
    check_audit_paths()
    a=assessment()
    d=a["result"]
    exact=math.sqrt(10/9)-1
    assert d["status"] in ("converged","exact_root")
    near(d["root"],exact)
    lo,hi=map(Fraction,d["bracket"])
    assert 9*(1+lo)**2<=10<=9*(1+hi)**2
    assert d["residual_met"]==(abs(d["residual"])<=1e-8)
    assert d["width"]<=d["atol"]+d["rtol"]*max(abs(x) for x in d["bracket"])
    assert d["evaluations"]>=d["iterations"]+2
    assert d["bracket_invariant"] is True
    near(zero_coupon_residual(0),100)
    near(zero_coupon_residual(0.2),1000/1.44-900)
    for prev,curr in zip(d["trace"],d["trace"][1:]):
        assert curr["width"]<=prev["width"]
    endpoint=audited_bisection(lambda x:x-1,1,2)
    assert endpoint["status"]=="endpoint_root"
    exhausted=audited_bisection(lambda x:x*x-2,1,2,1e-16,0,1)
    assert exhausted["status"]=="max_iter"
    assert exhausted["bracket_invariant"]
    # Adjacent floating-point numbers cannot be bisected.
    x=1.0
    y=math.nextafter(x,2.0)
    stagnant=audited_bisection(lambda z:-1 if z==x else 1,x,y,1e-20,0,5)
    assert stagnant["status"]=="stagnation"
    rejects(ValueError,audited_bisection,lambda x:x*x+1,-1,1)
    rejects(ValueError,audited_bisection,lambda x:float("nan"),-1,1)
    rejects(ValueError,audited_bisection,lambda x:x,2,1)
    rejects(TypeError,finite,True,"value")
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    adjacent=verify_audit(lambda z:-1 if z==x else 1,x,y)
    assert adjacent["status"]=="converged" and adjacent["evaluations"]==2
    assert adjacent["error_bound"]==math.ulp(x)
    final=verify_audit(lambda z:z-.25,0,1,1e-12,0,1)
    assert final["iterations"]==1 and final["status"]=="exact_root"
    flat=audited_bisection(lambda z:1e-20*(z-.3),0,1,max_iter=1,residual_tol=1e-10)
    assert flat["residual_met"] and flat["status"]=="max_iter"
    assert abs(flat["root"]-.3)>.01
    steep=audited_bisection(lambda z:1e20*(z-.3),0,1,atol=1e-6,residual_tol=.01)
    assert not steep["residual_met"] and steep["status"]=="converged"
    for invalid in (-1,math.inf,math.nan):
        rejects(ValueError,audited_bisection,lambda z:z,-1,1,residual_tol=invalid)
    for i in range(-32,33):
        target=Fraction(i,37)
        for scale in (1e-100,-1.,1e100):
            def linear(z: float) -> float:
                return float((Fraction(z)-target)*Fraction(scale))
            for budget in (1,60):
                result=verify_audit(linear,-1,1,1e-12,1e-12,budget)
                left,right=map(Fraction,result["bracket"])
                assert left<=target<=right
                assert abs(Fraction(result["root"])-target)<=result["error_bound"]
                expected_status="exact_root" if not i else ("max_iter" if budget==1 else "converged")
                assert result["status"]==expected_status
    print("PASS: Section 18.8 independent analytic reference checks")

if __name__=="__main__":
    run()
