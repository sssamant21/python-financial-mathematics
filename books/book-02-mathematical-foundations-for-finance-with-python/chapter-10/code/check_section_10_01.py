"""Independent reference checks for Section 10.1."""
import math
from fractions import Fraction
from collections.abc import Callable

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_10_01 import finite,boundaries,riemann_sum,uniform_sums,convergence_report

def close(a: float,b: float,rel_tol: float=1e-11,abs_tol: float=1e-11) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[...,object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    for n in (1,2,4,8,16,64):
        row=uniform_sums(lambda t:100+20*t,0,2,n)
        close(row["midpoint"],240)
        close(row["left"],240-40/n)
        close(row["right"],240+40/n)
        assert row["left"]<=240<=row["right"]
    for n in (1,2,4,8,16,64):
        row=uniform_sums(lambda t:t*t,0,1,n)
        close(row["left"],(n-1)*n*(2*n-1)/(6*n**3))
        close(row["right"],n*(n+1)*(2*n+1)/(6*n**3))
        close(row["midpoint"],1/3-1/(12*n*n))
        assert row["left"]<=row["midpoint"]<=row["right"]
    close(riemann_sum(lambda t:800,[0,0.25],"left"),200)
    close(riemann_sum(lambda t:100+20*t,[0,0.2,0.7,2],"midpoint"),240)
    report=convergence_report(lambda t:t*t,0,1,[2,4,8,16],1/3)
    errors=[row["midpoint_absolute_error"] for row in report["rows"]]
    assert all(x>y for x,y in zip(errors,errors[1:]))
    rejects(ValueError,boundaries,1,1,4)
    rejects(ValueError,boundaries,0,1,0)
    rejects(ValueError,riemann_sum,lambda t:t,[0,0.5,0.4])
    rejects(ValueError,riemann_sum,lambda t:t,[0,1],"unknown")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    assert boundaries(0,1e308,4)==[0.,2.5e307,5e307,7.5e307,1e308]
    close(riemann_sum(lambda t:1e308 if t<2 else -1e308,[0,1,2,3,4],"left"),0)
    close(riemann_sum(lambda t:1e308 if t<2 else -1e308,[0,2,4],"left"),0)
    rejects(ValueError,riemann_sum,lambda t:1e308,[0,1,2],"left")
    rejects(ValueError,convergence_report,lambda t:-1e308,0,1,[1],1e308)
    assert riemann_sum(lambda t:5e-324,[0,.25],"left")==0
    rejects(ValueError, convergence_report, lambda t:t, 0, 1, iter([]), .5)
    rejects(ValueError, convergence_report, lambda t:t, 1, 0, [], .5)
    rejects(TypeError, convergence_report, None, 0, 1, [], .5)
    rejects(ValueError, boundaries, 0, 1, 10**400)
    rejects(ValueError, boundaries, 1, math.nextafter(1.,2.), 2)
    rejects(ValueError, boundaries, 0, 1, True)
    rejects(ValueError, riemann_sum, lambda t:t, [0,0,1])
    rejects(ValueError, riemann_sum, lambda t:math.inf, [0,1])
    assert [r["n"] for r in convergence_report(lambda t:t,0,1,iter([4,2,4]),.5)["rows"]] == [4,2,4]
    # Every subset of seven interior eighths. Compare against integrated
    # affine and quadratic formulas, independent of the sampled summation.
    for mask in range(128):
        nodes = [0]+[i for i in range(1,8) if mask & (1 << (i-1))]+[8]
        intervals = [(Fraction(a,8), Fraction(b,8)) for a,b in zip(nodes,nodes[1:])]
        widths2 = sum(((b-a)**2 for a,b in intervals), Fraction(0))
        widths3 = sum(((b-a)**3 for a,b in intervals), Fraction(0))
        correction = sum(((a+b)*(b-a)**2/2 for a,b in intervals), Fraction(0))
        for rule, sign in (("left",-1),("right",1),("midpoint",0)):
            points = [i/8 for i in nodes]
            assert riemann_sum(lambda t: 2*t-1,iter(points),rule) == sign*widths2
            assert riemann_sum(lambda t: 1-2*t,points,rule) == -sign*widths2
            expected = Fraction(1,3)+sign*correction+widths3*(Fraction(1,6) if sign else Fraction(-1,12))
            assert riemann_sum(lambda t:t*t,points,rule) == expected
    print("PASS: Section 10.1 independent reference checks")

if __name__=="__main__":
    run()
