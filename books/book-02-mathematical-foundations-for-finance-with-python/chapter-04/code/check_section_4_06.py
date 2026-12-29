"""Reference checks for Section 4.6."""
import math
from decimal import Decimal, localcontext
from typing import Callable, ParamSpec
from section_4_06 import (finite, period_log_return, cumulative_log_return,
    cumulative_simple_return, price_path_log_return, portfolio_simple_return,
    portfolio_log_return)

P = ParamSpec("P")


def close(actual: float, expected: float) -> None:
    assert math.isclose(actual, expected, rel_tol=1e-11, abs_tol=0), (
        actual, expected)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    changes = (0.10, -0.05, 0.08)
    close(cumulative_simple_return(changes), 0.1286)
    close(cumulative_log_return(changes), math.log(1.1286))
    close(period_log_return(0), 0)
    close(cumulative_log_return(()), 0)
    close(cumulative_simple_return(()), 0)
    close(cumulative_simple_return((-0.2, 0.2)), -0.04)
    # Decimal 0.2 is inexact in binary. Bound that input error explicitly.
    assert abs(cumulative_simple_return((-0.2, 0.25))) < 2e-17
    close(cumulative_simple_return((-.5, 1)), 0)
    close(price_path_log_return((100, 110, 105)), math.log(1.05))
    close(portfolio_simple_return((0.2, -0.1), (0.5, 0.5)), 0.05)
    close(portfolio_log_return((0.2, -0.1), (0.5, 0.5)), math.log1p(0.05))
    assert not math.isclose(
        portfolio_log_return((0.2, -0.1), (0.5, 0.5)),
        0.5*math.log1p(0.2)+0.5*math.log1p(-0.1),
        rel_tol=1e-12, abs_tol=1e-12)
    with localcontext() as ctx:
        ctx.prec = 100
        for size in (1e-8, 1e-12, 1e-16, 1e-20):
            for x in (size, -size):
                d = Decimal.from_float(x)
                close(period_log_return(x), float((1 + d).ln()))
                close(cumulative_simple_return((x, x)), float(2*d + d*d))
                close(cumulative_simple_return((x, -x)), float(-d*d))
                close(cumulative_log_return((x, -x)), float((1 - d*d).ln()))
        a = 1e200
        b = math.nextafter(a, math.inf)
        close(price_path_log_return((a, 1, b)), float((Decimal(b) / Decimal(a)).ln()))
    close(price_path_log_return((100, 150)), math.log(1.5))
    close(price_path_log_return((100, 150 - 50)), 0)
    close(cumulative_simple_return((110/100 - 1, 152/160 - 1)), .045)
    close(cumulative_log_return([-.5]*60), -60*math.log(2))
    rejects(OverflowError, cumulative_simple_return, [-.5]*60)
    rejects(OverflowError, cumulative_simple_return, [1e200, 1e200])
    close(cumulative_simple_return([1.0]*1100 + [-.5]*1100), 0)
    close(portfolio_simple_return((.2, -.1), (.75, .25)), .125)
    close(portfolio_simple_return((.2, -.1), (0, 1)), -.1)
    close(portfolio_log_return((.2, .2), (.3, .7)), math.log1p(.2))
    worst = math.nextafter(-1., 0.)
    close(portfolio_simple_return([worst], [1 + 5e-13]), worst)
    rejects(ValueError, portfolio_simple_return, (.2, -.1), (1.1, -.1))
    rejects(ValueError, portfolio_simple_return, (), ())
    rejects(TypeError, portfolio_simple_return, {.2, -.1}, (.2, .8))
    rejects(TypeError, cumulative_log_return, "0")
    rejects(ValueError, price_path_log_return, (1, -1, 1))
    rejects(TypeError, price_path_log_return, {1, 2})
    rejects(ValueError, period_log_return, -1)
    rejects(ValueError, period_log_return, -1.2)
    rejects(ValueError, price_path_log_return, (100,))
    rejects(ValueError, price_path_log_return, (100, 0))
    rejects(ValueError, portfolio_simple_return, (0.1,), (0.4,))
    rejects(ValueError, portfolio_simple_return, (0.1, 0.2), (1,))
    rejects(ValueError, portfolio_simple_return, (-1,), (1,))
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("inf"), "x")
    print("PASS: Section 4.6 reference checks")

if __name__ == "__main__":
    run()
