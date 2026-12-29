"""Independent reference checks for Section 9.7."""
import math
from fractions import Fraction
from typing import Callable
if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")
from section_9_07 import (
    finite,call_payoff,put_payoff,call_slopes,put_slopes,
    capped_floored_payment,cap_floor_slopes,difference_report,call_scenario)

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    for s,call,put in ((98,0,2),(100,0,0),(102,2,0)):
        close(call_payoff(s,100),call)
        close(put_payoff(s,100),put)
        close(call-put,s-100)
    assert call_slopes(100,100)=={"left":0.0,"right":1.0,"differentiable":False}
    assert put_slopes(100,100)=={"left":-1.0,"right":0.0,"differentiable":False}
    assert call_slopes(99,100)["differentiable"]
    assert call_slopes(101,100)["differentiable"]
    d=difference_report(lambda x:call_payoff(x,100),100,2)
    close(d["left_difference"],0)
    close(d["right_difference"],1)
    close(d["centered_difference"],0.5)
    for r,expected in ((0.01,20),(0.03,30),(0.06,50)):
        close(capped_floored_payment(r,1000,0.02,0.05),expected)
    assert cap_floor_slopes(0.02,1000,0.02,0.05)=={
        "left":0.0,"right":1000.0,"differentiable":False}
    assert cap_floor_slopes(0.05,1000,0.02,0.05)=={
        "left":1000.0,"right":0.0,"differentiable":False}
    factor=math.exp(-0.08)
    up=call_scenario(100,100,2,0.04,2)
    down=call_scenario(100,100,-2,0.04,2)
    close(up["exact_change"],2*factor)
    close(down["exact_change"],0)
    close(up["left_slope"],0)
    close(up["right_slope"],factor)
    assert not up["differentiable"]
    rejects(ValueError,call_payoff,-1,100)
    rejects(ValueError,put_payoff,100,0)
    rejects(ValueError,cap_floor_slopes,0.03,1000,0.05,0.02)
    rejects(ValueError,difference_report,lambda x:x,1,0)
    rejects(ValueError,call_scenario,100,100,-101)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    # Exact dyadic grid. Compare both slopes against independent branch formulas.
    for k in (1, 10, 100, 1000):
        for j in range(-16, 17):
            x = Fraction(k) + Fraction(j, 32)
            spot = float(x)
            call_ref = (x-k+abs(x-k))/2
            put_ref = (k-x+abs(k-x))/2
            assert call_payoff(spot,k) == call_ref
            assert put_payoff(spot,k) == put_ref
            cs, ps = call_slopes(spot,k), put_slopes(spot,k)
            assert cs["differentiable"] == ps["differentiable"] == (x != k)
            for side in ("left", "right"):
                a = cs["left"] if side == "left" else cs["right"]
                b = ps["left"] if side == "left" else ps["right"]
                assert a-b == 1
            for h in (1/64, 1/128, 1/256):
                for payoff, slopes in ((call_payoff,cs),(put_payoff,ps)):
                    q = difference_report(lambda y: payoff(y,k),spot,h)
                    assert q["left_difference"] == slopes["left"]
                    assert q["right_difference"] == slopes["right"]
                    assert q["centered_difference"] == (slopes["left"]+slopes["right"])/2
    for rate in (-.25, 0., .25, .5, .75):
        slopes = cap_floor_slopes(rate,1000,0,.5)
        q = difference_report(lambda y: capped_floored_payment(y,1000,0,.5),rate,1/64)
        assert q["left_difference"] == slopes["left"]
        assert q["right_difference"] == slopes["right"]
    for step, target in ((2., .25), (.5, 0.)):
        q = difference_report(lambda y: call_payoff(y,100),99,step)
        assert q["centered_difference"] == target
    close(call_scenario(99,100,2)["exact_change"],1)
    close(call_scenario(101,100,-2)["exact_change"],-1)
    assert call_slopes(0,100)["right"] == 0
    assert put_slopes(0,100)["right"] == -1
    rejects(ValueError,difference_report,lambda y: call_payoff(y,100),0,1)
    rejects(ValueError,difference_report,lambda y:y,100,1e-20)
    # Rounded neighbors make the nominal-step quotient differ from 1/2.
    q = difference_report(lambda y: call_payoff(y,100),100,.75*math.ulp(100.))
    close(q["centered_difference"],2/3)
    print("PASS: Section 9.7 reference checks")

if __name__=="__main__":
    run()
