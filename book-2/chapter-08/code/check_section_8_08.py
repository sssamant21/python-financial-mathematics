"""Reference checks for Section 8.8."""
import math
from collections.abc import Callable
import section_8_06 as curvature

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_8_08 import (
    finite, validated_step, forward_difference, backward_difference,
    centered_difference, second_difference, suggested_step,
    richardson_first, discounted_price, rate_sensitivity)

def close(a: float, b: float, rel_tol: float = 1e-7, abs_tol: float = 1e-7) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], function: Callable[..., object], *args: object) -> None:
    try:
        function(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def check_helper_guards() -> None:
    methods=(forward_difference,backward_difference,centered_difference,
             second_difference,richardson_first)
    for method in methods:
        for x,h,exc in ((1,0,ValueError),(1,-0.1,ValueError),
                        (1,1e-30,ValueError),(1,True,TypeError),
                        (True,0.1,TypeError),(math.inf,0.1,ValueError),
                        (1e308,1e308,ValueError)):
            calls: list[float]=[]
            def callback(z: float) -> float:
                calls.append(z)
                return z
            rejects(exc,method,callback,x,h)
            assert not calls
        rejects(ValueError,method,lambda z:math.nan,0,0.25)
        rejects(TypeError,method,lambda z:True,0,0.25)
        assert method(lambda z:3*z+4,0,0.25)==(0 if method is second_difference else 3)
    # Finite callback results can still overflow the subtraction or stencil.
    rejects(ValueError,forward_difference,lambda z:-1e308 if z==0 else 1e308,0,1)
    rejects(ValueError,backward_difference,lambda z:1e308 if z==0 else -1e308,0,1)
    assert centered_difference(lambda z:1e308*z,0,1)==1e308
    rejects(ValueError,second_difference,lambda z:1e308*z*z,0,1)
    # Rational extrapolation avoids overflowing the intermediate 4*fine.
    assert richardson_first(lambda z:1e308*z,0,0.25)==1e308
    def constant(z: float) -> float:
        calls.append(z)
        return 1.
    def identity(z: float) -> float:
        calls.append(z)
        return z
    for h in (1e-200,1e200):
        calls=[]
        assert second_difference(constant,0,h)==0
        assert calls==[h,0,-h]
    # Callback overflow is still rejected,after its actual first invocation.
    rejects(ValueError,second_difference,lambda z:z*z,0,1e200)
    calls=[]
    assert centered_difference(identity,0,1e308)==1
    assert calls==[1e308,-1e308]
    # h works at full scale but h/2 is too small at the selected base point.
    rejects(ValueError,richardson_first,lambda z:z,1,2.0**-52)

def check_normalized_sensitivity_range() -> None:
    assert discounted_price(1000,1,1000)==0
    rejects(ValueError,rate_sensitivity,1000,1,1000,0.01)
    rejects(ValueError,discounted_price,1e308,1,-1)
    assert discounted_price(1,2,1e308)==0
    rejects(ValueError,discounted_price,1,1,-1000)
    # Independent closed forms for the finite-difference ratios themselves.
    for cash in (1,1000,1e200):
        years,h=5,1e-3
        result=rate_sensitivity(cash,years,0.04,h)
        expected_duration=math.sinh(years*h)/h
        expected_convexity=4*(math.sinh(years*h/2)/h)**2
        close(result["duration"],expected_duration,rel_tol=1e-8)
        close(result["convexity"],expected_convexity,rel_tol=1e-8)
        assert result["analytic_duration"]==5
        assert result["analytic_convexity"]==25
        assert all(math.isfinite(value) for value in result.values())
    zero_time=rate_sensitivity(1000,0,0.04,0.001)
    assert zero_time["price"]==1000
    assert zero_time["duration"]==zero_time["convexity"]==0
    assert zero_time["analytic_duration"]==zero_time["analytic_convexity"]==0

def run() -> None:
    check_normalized_sensitivity_range()
    check_helper_guards()
    def f(x: float) -> float:
        return x*x*x
    close(forward_difference(f, 2, 0.1), 12.61)
    close(backward_difference(f, 2, 0.1), 11.41)
    close(centered_difference(f, 2, 0.1), 12.01)
    close(richardson_first(f, 2, 0.1), 12, rel_tol=1e-10)
    for x in (-3, -1, 0, 1, 3):
        close(second_difference(lambda z:z*z, x, 0.01), 2, rel_tol=1e-9)
        close(centered_difference(lambda z:3*z+4, x, 0.01), 3)
    for order in (1, 2):
        h = suggested_step(0.04, order)
        assert h > 0
        validated_step(0.04, h)
    assert suggested_step(0.04, 2) > suggested_step(0.04, 1)
    close(discounted_price(1000, 5, 0.04), 1000*math.exp(-0.2))
    result = rate_sensitivity(1000, 5, 0.04, 1e-3)
    close(result["duration"], 5, rel_tol=1e-5)
    close(result["convexity"], 25, rel_tol=1e-5)
    close(centered_difference(abs, 0, 0.1), 0)
    assert forward_difference(abs, 0, 0.1) == 1
    assert backward_difference(abs, 0, 0.1) == -1
    rejects(ValueError, validated_step, 1, 0)
    rejects(ValueError, validated_step, 1, 1e-20)
    rejects(ValueError, suggested_step, 1, 3)
    rejects(ValueError, suggested_step, 1, 1, -1)
    rejects(ValueError, discounted_price, 0, 5, 0.04)
    rejects(ValueError, discounted_price, 1000, -1, 0.04)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    # Exact binary samples isolate truncation from floating-point cancellation.
    for i in range(-4, 5):
        point = i/2
        for k in range(1, 7):
            step = 2.0**(-k)
            slope = 3*point**2
            assert forward_difference(f, point, step) == slope + 3*point*step + step**2
            assert backward_difference(f, point, step) == slope - 3*point*step + step**2
            assert centered_difference(f, point, step) == slope + step**2
            assert second_difference(lambda z:z**4, point, step) == 12*point**2 + 2*step**2
            assert richardson_first(lambda z:z**5, point, step) == 5*point**4 - step**4/4
    for k in range(1, 11):
        step = 2.0**(-k)
        # |x|^5 is C4 at zero. Its second-difference error is cubic.
        assert second_difference(lambda z:abs(z)**5, 0, step) == 2*step**3
    for years in (0, 1, 5, 10):
        for rate in (-.02, 0., .04):
            report = rate_sensitivity(1000, years, rate, .001)
            price = curvature.present_value(1000, rate, years)
            assert report["price"] == price
            close(report["analytic_duration"], -curvature.pv_rate_first(1000, rate, years)/price, 1e-15, 0)
            close(report["analytic_convexity"], curvature.pv_rate_second(1000, rate, years)/price, 1e-15, 0)
    print("PASS: Section 8.8 reference checks")

if __name__ == "__main__":
    run()
