"""Independent reference checks for Section 10.3."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_10_03 import (
    finite,polynomial_value,polynomial_accumulation,balance,
    endpoint_derivative,rolling_accumulation,rolling_derivative,centered_derivative)

def close(a: float,b: float,rel_tol: float=1e-8,abs_tol: float=1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    coeff=[600,50]
    close(polynomial_accumulation(coeff,0,3),2025)
    close(balance(1000,coeff,0,3),3025)
    close(polynomial_value(coeff,2),700)
    for t in (0.5,1,2,2.5):
        close(centered_derivative(lambda x:polynomial_accumulation(coeff,0,x),t),
              polynomial_value(coeff,t))
    close(polynomial_accumulation([3,2],0,4),28)
    close(polynomial_accumulation([0,4],1,3),16)
    close(polynomial_accumulation([-1,1],0,2),0)
    close(endpoint_derivative([1,1],0,4,0,8),40)
    close(endpoint_derivative([0,0,1],2,3,2,3),3*9-2*4)
    for t in (1,2,3):
        close(rolling_derivative(coeff,t),50)
        close(centered_derivative(lambda x:rolling_accumulation(coeff,x),t),50)
    close(polynomial_accumulation(coeff,0,3),
          polynomial_accumulation(coeff,0,1)+polynomial_accumulation(coeff,1,3))
    def jump_accumulation(t: float) -> float:
        return 0 if t<=1 else 2*(t-1)
    close((jump_accumulation(1)-jump_accumulation(1-1e-4))/1e-4,0)
    close((jump_accumulation(1+1e-4)-jump_accumulation(1))/1e-4,2)
    rejects(ValueError,polynomial_value,[],1)
    rejects(ValueError,rolling_accumulation,[1],1,0)
    rejects(ValueError,centered_derivative,lambda t:t,1,0)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    close(polynomial_value(iter([3,2]),4),11)
    close(polynomial_value([0,0,1e-308],1e200),1e92)
    assert polynomial_value([1,0,0],1e200)==1
    assert polynomial_value([0,1e308,-5e307],2)==0
    assert polynomial_accumulation([0,1],1e200,1e200)==0
    assert polynomial_accumulation([1e308,-1e308],0,2)==0
    close(polynomial_accumulation([0,1e-308],0,1e200),5e91)
    close(polynomial_accumulation([1,0],0,1e200),1e200)
    rejects(ValueError,polynomial_accumulation,[0,1],0,1e200)
    assert balance(1e16,[-1e16,1],0,1)==0.5
    close(balance(-1e308,[1e308],0,2),1e308)
    rejects(ValueError,balance,1e308,[1e308],0,1)
    close(endpoint_derivative(iter([1,0,1]),1,3,2,3),26)
    assert endpoint_derivative([1e308],1,2,2,2)==0
    assert endpoint_derivative([0,0,1],1e200,1e200,1,1)==0
    rejects(ValueError,endpoint_derivative,[1e308],0,1,0,3)
    close(rolling_derivative(iter([600,50]),2),50)
    assert rolling_accumulation([1],1e16,1)==1
    assert rolling_derivative([0,1],1e16,1)==1
    assert rolling_accumulation([1],1,math.ulp(0.0))==math.ulp(0.0)
    assert centered_derivative(lambda x:x,1e16,3)==1
    assert centered_derivative(lambda x:x,0,1e308)==1
    close(centered_derivative(lambda x:1e308 if x>0 else -1e308,0,1),1e308)
    calls: list[float] = []
    def record(x: float) -> float:
        calls.append(x)
        return 0.0
    rejects(ValueError,centered_derivative,record,1e308,1e308)
    assert calls==[]
    assert centered_derivative(lambda x:x,0,math.ulp(0.0))==1
    # Simpson integration is exact for cubics. Moving the endpoints
    # linearly gives a quartic, differentiated exactly by five points.
    for cs in product((-1,0,2), repeat=4):
        def cubic(z: Fraction) -> Fraction:
            a,b,c,d = cs
            return ((d*z+c)*z+b)*z+a
        def integral(lo: Fraction, hi: Fraction) -> Fraction:
            return (hi-lo)*(cubic(lo)+4*cubic((lo+hi)/2)+cubic(hi))/6
        def slope(a: int,b: int,da: int,db: int) -> Fraction:
            def shifted(j: int) -> Fraction:
                return integral(Fraction(a+j*da),Fraction(b+j*db))
            return (shifted(-2)-8*shifted(-1)+8*shifted(1)-shifted(2))/12
        for lo,hi,dl,du in ((0,3,0,1),(3,0,1,-1),(1,1,2,3),(-2,1,-1,0)):
            area = integral(Fraction(lo),Fraction(hi))
            assert polynomial_accumulation(iter(cs),lo,hi) == float(area)
            assert balance(1000,iter(cs),lo,hi) == float(1000+area)
            assert endpoint_derivative(iter(cs),lo,hi,dl,du) == float(slope(lo,hi,dl,du))
        for end,width in ((2,1),(3,2),(0,3)):
            start = end-width
            assert rolling_accumulation(iter(cs),end,width) == float(integral(Fraction(start),Fraction(end)))
            assert rolling_derivative(iter(cs),end,width) == float(slope(start,end,1,1))
    assert endpoint_derivative([1,0,1],1,3,2,3)==26
    assert rolling_accumulation(coeff,2)==675
    assert rolling_derivative([600,-50],2)==-50
    assert balance(200,[100],0,2)==400
    for t in (-1.,0.,.5,1.):
        close(centered_derivative(lambda x: math.exp(3*x)-math.exp(2*x),t),
              3*math.exp(3*t)-2*math.exp(2*t))
    for h in (.5,.25,.125):
        assert centered_derivative(jump_accumulation,1,h)==1
        assert centered_derivative(lambda x:x**3,1,h)==3+h*h
    print("PASS: Section 10.3 independent reference checks")

if __name__=="__main__":
    run()
