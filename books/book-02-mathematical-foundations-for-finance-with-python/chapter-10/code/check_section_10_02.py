"""Independent reference checks for Section 10.2."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_10_02 import (
    finite,polynomial_antiderivative,polynomial_definite,
    exponential_definite,midpoint_sum)

def close(a: float,b: float,rel_tol: float=1e-9,abs_tol: float=1e-9) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[...,object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(polynomial_antiderivative([0,0,6],2,5),21)
    close(polynomial_antiderivative([100,20],2),240)
    close(polynomial_definite([100,20],0,2),240)
    close(polynomial_definite([-1,1],0,2),0)
    close(polynomial_definite([0,0,3],2,0),-8)
    close(polynomial_definite([2,3,4],1,1),0)
    close(polynomial_definite([0,0,1],0,1),1/3)
    for coeff in ([3,2],[1,-2,4],[0,0,6]):
        x=0.7
        h=1e-5
        numerical=(polynomial_antiderivative(coeff,x+h)-polynomial_antiderivative(coeff,x-h))/(2*h)
        expected=math.fsum(c*x**i for i,c in enumerate(coeff))
        close(numerical,expected,rel_tol=1e-7)
    c,k=500,0.03
    exact=c*math.expm1(2*k)/k
    close(exponential_definite(c,k,0,2),exact)
    close(exponential_definite(c,0,0,2),1000)
    close(exponential_definite(c,k,2,0),-exact)
    close(exponential_definite(c,k,0,2),
          exponential_definite(c,k,0,1)+exponential_definite(c,k,1,2))
    errors=[abs(midpoint_sum(lambda t:c*math.exp(k*t),0,2,n)-exact)
            for n in (4,16,64)]
    assert errors[0]>errors[1]>errors[2]
    close(midpoint_sum(lambda t:100+20*t,0,2,4),240)
    rejects(ValueError,polynomial_antiderivative,[],1)
    rejects(ValueError,midpoint_sum,lambda t:t,0,1,0)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("inf"),"value")
    close(polynomial_definite(iter([100,20]),0,2),240)
    right=math.nextafter(1.0,2.0)
    close(polynomial_definite([1e308],1,right),1e308*(right-1))
    assert polynomial_definite([1e308],2,2)==0
    close(polynomial_antiderivative([0,1e-308],1e200),5e91)
    close(polynomial_antiderivative([1,0],1e200),1e200)
    close(polynomial_antiderivative([1e308],2,-1e308),1e308)
    assert polynomial_antiderivative([1e308,-1e308],2)==0
    right=math.nextafter(2.0,3.0)
    close(polynomial_definite([1e308],2,right),1e308*(right-2))
    rejects(ValueError,polynomial_antiderivative,[0,1],1e200)
    assert midpoint_sum(lambda t:1e308 if t<2 else -1e308,0,4,2)==0
    rejects(ValueError,midpoint_sum,lambda t:1e308,0,4,4)
    close(midpoint_sum(lambda t:1e-308,-1e308,1e308,2),2)
    calls: list[float]=[]
    def record(t: float) -> float:
        calls.append(t)
        return 1.0
    rejects(ValueError,midpoint_sum,record,
            1,math.nextafter(1,2),2)
    assert calls==[]
    rejects(ValueError,midpoint_sum,lambda t:1,0,math.ulp(0.0),2)
    assert exponential_definite(0,1,1000,1001)==0
    assert exponential_definite(1,1,1000,1000)==0
    close(exponential_definite(1e-308,0,-1e308,1e308),2)
    close(exponential_definite(1e-300,1,1000,1001),3.3851373959875596e+134)
    assert exponential_definite(1,1e308,-2,-1)==0
    rejects(ValueError,exponential_definite,1,1,1000,1001)
    # Simpson's rule integrates every cubic exactly. Use rational samples
    # so this oracle does not rely on the lab's antiderivative formula.
    for coeffs in product((-2,0,3),repeat=4):
        def cubic(xq: Fraction) -> Fraction:
            a0,a1,a2,a3 = coeffs
            return ((a3*xq+a2)*xq+a1)*xq+a0
        for a,b in ((-2,1),(1,-2),(0,3),(-1,0),(1,1)):
            target = Fraction(b-a,6)*(cubic(Fraction(a))+4*cubic(Fraction(a+b,2))+cubic(Fraction(b)))
            assert polynomial_definite(iter(coeffs),a,b) == float(target)
        assert polynomial_antiderivative(coeffs,0,500) == 500
    # Direct endpoint subtraction at 110 digits, including tiny growth.
    with localcontext() as ctx:
        ctx.prec = 110
        for scale in (-7,500):
            for growth in (-.03,-1e-20,0.,1e-20,.03):
                for a,b in ((-1,2),(2,-1),(0,2),(2,2)):
                    g = Decimal(growth)
                    answer = Decimal(scale)*(((g*b).exp()-(g*a).exp())/g if g else Decimal(b-a))
                    assert exponential_definite(scale,growth,a,b) == float(answer)
    for n in (4,16,64,256):
        estimate = midpoint_sum(lambda t: 500*math.exp(.03*t),0,2,n)
        error = exact-estimate
        assert 0 < error <= 500*.03**2*math.exp(.06)*8/(24*n*n)
        assert midpoint_sum(lambda t: 500*math.exp(.03*t),2,0,n) == -estimate
    assert midpoint_sum(record,2,2,1)==0 and calls==[]
    rejects(ValueError,polynomial_definite,[],1,1)
    rejects(ValueError,exponential_definite,0,float("nan"),1,1)
    print("PASS: Section 10.2 independent reference checks")

if __name__=="__main__":
    run()
