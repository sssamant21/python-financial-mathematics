"""Independent analytic reference checks for Book 02 Section 16.3."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_03 import (assessment,quadratic_minimum,quadratic_maximum,
                           saddle,quartic_minimum,quartic_saddle,
                           classify_hessian_2x2,financial_loss,
                           financial_gradient,financial_hessian,
                           centered_second_difference)

def close(a: float, b: float, rel: float = 1e-7, abs_: float = 1e-5) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_grid() -> None:
    with localcontext() as ctx:
        ctx.prec = 80
        for x, y, z in product(range(-4, 5), repeat=3):
            root = Decimal((x-z)**2 + 4*y*y).sqrt()
            hi, lo = (x+z+root)/2, (x+z-root)/2
            for t in (0, 1, 2):
                result = classify_hessian_2x2(x, y, z, t)
                assert result["determinant"] == x*z-y*y
                for actual, expected in zip(result["eigenvalues"], (hi, lo)):
                    close(actual, float(expected), 1e-14, 1e-15)
                if lo > t:
                    label = "positive definite"
                elif hi < -t:
                    label = "negative definite"
                elif hi > t and lo < -t:
                    label = "indefinite"
                elif hi > t:
                    label = "positive semidefinite or numerically inconclusive"
                elif lo < -t:
                    label = "negative semidefinite or numerically inconclusive"
                else:
                    label = "numerically inconclusive"
                assert result["category"] == label, (x,y,z,t)

def run() -> None:
    check_grid()
    tiny = 2.0**-600
    assert classify_hessian_2x2(1,tiny,0)["category"] == "indefinite"
    assert "inconclusive" in classify_hessian_2x2(1,tiny,0,math.ulp(0.0))["category"]
    assert classify_hessian_2x2(1,tiny,1,1)["category"].startswith("positive semi")
    assert quartic_saddle(1e100,1e100) == saddle(1e200,1e200) == 0
    rejects(ValueError, quartic_minimum, 1e100, 0)
    err = 2000*Fraction(0.05)-100
    assert financial_loss(0.05) == float(err*err)
    assert financial_gradient(0.05) == float(4000*err)
    assert financial_hessian() * 1e-8 == 0.08
    a=assessment()
    assert a["minimum"]["category"]=="positive definite"
    assert a["maximum"]["category"]=="negative definite"
    assert a["saddle"]["category"]=="indefinite"
    assert "inconclusive" in a["zero_hessian"]["category"]
    close(a["minimum"]["determinant"],24)
    close(a["maximum"]["determinant"],24)
    close(a["saddle"]["determinant"],-4)
    close(a["minimum"]["eigenvalues"][0],6)
    close(a["minimum"]["eigenvalues"][1],4)
    close(quadratic_minimum(1,-2),0)
    close(quadratic_maximum(1,-2),0)
    close(saddle(1,0),1)
    close(saddle(0,1),-1)
    close(quartic_minimum(1,0),1)
    close(quartic_minimum(0,1),1)
    close(quartic_saddle(1,0),1)
    close(quartic_saddle(0,1),-1)
    close(a["financial_optimum"],0.05)
    close(a["financial_loss_at_optimum"],0)
    close(a["financial_gradient_at_optimum"],0)
    close(a["financial_hessian"],8_000_000)
    close(a["financial_hessian_finite_difference"],8_000_000)
    close(centered_second_difference(lambda x:x*x,0),2)
    rejects(TypeError,quadratic_minimum,True,0)
    rejects(ValueError,classify_hessian_2x2,1,float("nan"),1)
    rejects(ValueError,classify_hessian_2x2,1,0,1,-1)
    rejects(ValueError,centered_second_difference,financial_loss,0.05,0)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.3 independent reference checks")

if __name__=="__main__":
    run()
