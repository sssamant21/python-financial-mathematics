"""Reference checks for Section 4.3."""
import math
from decimal import Decimal as D, localcontext
from itertools import product
from typing import Callable, ParamSpec
from section_4_03 import (finite_positive, log_product, log_quotient,
                          log_power, log_return, cumulative_log_return,
                          simple_return_from_log)

P = ParamSpec("P")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-12, abs_tol=0.0), (
        actual, expected)


def rejects(error: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    close(log_product(4, 5), math.log(20))
    close(log_quotient(20, 2), math.log(10))
    close(log_power(5, 3), math.log(125))
    close(log_product(1.1, 1.05), math.log(1.1*1.05))
    close(log_return(100, 110), math.log(1.1))
    close(log_return(110, 105), math.log(105/110))
    close(cumulative_log_return([100, 110, 105]), math.log(1.05))
    close(simple_return_from_log(cumulative_log_return([100, 110, 105])), 0.05)
    close(log_return(100, 100), 0)
    end = 100*(1+1e-12)
    close(log_return(100, end), math.log1p((end-100)/100))
    close(simple_return_from_log(math.log1p(1e-12)), 1e-12)
    for prices in ([100, 110], [100, 110, 105], [20, 30, 15, 40]):
        close(cumulative_log_return(prices), log_return(prices[0], prices[-1]))
    assert not math.isclose(math.log(2+3), math.log(2)+math.log(3),
                            rel_tol=1e-12, abs_tol=0.0)
    rejects(ValueError, finite_positive, 0, "x")
    rejects(ValueError, finite_positive, -2, "x")
    rejects(ValueError, finite_positive, float("inf"), "x")
    rejects(ValueError, finite_positive, float("nan"), "x")
    rejects(TypeError, finite_positive, True, "x")
    rejects(ValueError, log_return, 100, 0)
    rejects(ValueError, cumulative_log_return, [100])
    rejects(ValueError, cumulative_log_return, [100, -1])
    rejects(TypeError, log_power, 2, True)
    # E1–E5: check the original arguments before rewriting.
    close(log_product(4, 5)-math.log(2), math.log(10))
    close(log_power(3, 3)-log_power(2, 2), math.log(27/4))
    close(log_power(2, -3), math.log(1/8))
    for x in (-3, -2, 0, 5, 6):
        if x > 5:
            close(math.log(x-5), 0)
        else:
            rejects(ValueError, math.log, x-5)
        if x == -2:
            rejects(ZeroDivisionError, lambda: (x-5)/(x+2))
        elif x < -2 or x > 5:
            close(math.log((x-5)/(x+2)), log_quotient(abs(x-5), abs(x+2)))
        else:
            rejects(ValueError, math.log, (x-5)/(x+2))
    for x in (-3, 3):
        close(math.log(x*x), log_power(abs(x), 2))
    rejects(ValueError, log_power, -3, 2)
    rejects(ValueError, log_product, -2, -3)
    rejects(ValueError, log_quotient, -2, -3)
    # E6–E8: independent 100-digit references on the represented inputs.
    with localcontext() as ctx:
        ctx.prec = 100
        grid = (5e-324, 1e-300, 1e-16, 0.1, 1.0, math.nextafter(1.0, 2.0),
                10.0, 1e200, math.nextafter(1e200, math.inf), 1e300)
        for a, b in product(grid, repeat=2):
            close(log_product(a, b), float((D(a)*D(b)).ln()))
            expected = float((D(a)/D(b)).ln())
            close(log_quotient(a, b), expected)
            close(log_return(b, a), expected)
            close(cumulative_log_return(iter((b, 1e-200, 1e200, a))), expected)
        for u in (1e-12, -1e-12, 1e-20, -1e-20):
            delta = float((1+D(u)).ln())
            close(math.log1p(u), delta)
            close(simple_return_from_log(delta), u)
    assert 1.0+1e-20 == 1.0 and math.log1p(1e-20) > 0
    close(math.fsum([log_return(100, 110), log_return(110, 105)]), math.log(1.05))
    assert math.log(5-2) != math.log(5)-math.log(2)
    for bad in ({1, 2}, {1: 2, 3: 4}, b"12", "12"):
        rejects(TypeError, cumulative_log_return, bad)
    rejects(ValueError, cumulative_log_return, [100, 0, 105])
    rejects(ValueError, cumulative_log_return, [])
    rejects(ValueError, log_power, 2, 10**400)
    rejects(ValueError, simple_return_from_log, 10**400)
    rejects(OverflowError, log_power, 10, 1e308)
    rejects(OverflowError, log_power, 1.1, 5e-324)
    rejects(OverflowError, simple_return_from_log, -40)
    rejects(OverflowError, simple_return_from_log, 1000)
    print("PASS: Section 4.3 reference checks")

if __name__ == "__main__":
    run()
