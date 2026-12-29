"""Reference checks for Section 4.1."""
from itertools import product
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_4_01 import (rational, future_value, cumulative_change,
                          linear_value, implied_rate, _integer_nth_root)

P = ParamSpec("P")


def rejects(error: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert future_value(100, "1/10", 0) == 100
    assert future_value(100, "1/10", 1) == 110
    assert future_value(100, "1/10", 2) == 121
    assert future_value(1000, "1/20", 3) == F(9261,8)
    assert future_value(500, "-1/5", 3) == 256
    assert cumulative_change("1/20", 3) == F(1261,8000)
    assert cumulative_change("-1/5", 3) == F(-61,125)
    assert linear_value(100, 10, 2) == 120
    assert future_value(0, "1/10", 3) == 0
    assert implied_rate(100, 121, 2) == {"kind": "exact", "rate": F(1,10)}
    assert implied_rate(100, 200, 2)["kind"] == "not_rational"
    assert implied_rate(100, 81, 2) == {"kind": "exact", "rate": F(-1,10)}
    assert implied_rate(100, 100, 7) == {"kind": "exact", "rate": F(0)}
    # Exercises 2–4 and 7. Keep currency amounts and rate units separate.
    assert future_value(200, "1/10", 4) == F("292.82")
    assert future_value(1000, "-1/10", 2) == 810
    assert cumulative_change("-1/10", 2) == F(-19, 100)
    assert linear_value(100, 5, 3) == 115
    assert future_value(100, "1/20", 3) == F("115.7625")
    monthly = F(1, 100)
    annual = cumulative_change(monthly, 12)
    assert future_value(100, monthly, 36) == future_value(100, annual, 3)
    assert future_value(100, monthly, 36) != future_value(100, monthly, 3)

    # Use repeated additions of interest as the independent forward calculation.
    for start, rate in product((F(0), F(1, 3), F(100), F(1000)),
                               (F(-1)+F(1, 10**40), F(-1, 2), F(-1, 10),
                                F(0), F(1, 10), F(2), F(1, 10**40))):
        balance = start
        for n in range(13):
            assert future_value(start, rate, n) == balance
            if start:
                assert cumulative_change(rate, n) == (balance-start)/start
                if n:
                    result = implied_rate(start, balance, n)
                    assert result["kind"] == "exact" and result["rate"] == rate
            balance += balance*rate

    for degree in range(1, 11):
        powers = {i**degree: i for i in range(257)}
        for value in range(257):
            assert _integer_nth_root(value, degree) == powers.get(value)
    assert implied_rate(2, 1, 2)["kind"] == "not_rational"
    assert implied_rate(1, 2, 10**30)["kind"] == "not_rational"
    assert implied_rate(1, 8, 3) == {"kind": "exact", "rate": F(1)}
    rejects(ValueError, implied_rate, 100, 0, 2)
    rejects(ValueError, implied_rate, 100, 100, "1/2")
    rejects(ValueError, future_value, 0, -1, 0)
    rejects(ValueError, cumulative_change, -1, 0)
    rejects(ValueError, cumulative_change, -2, 1)
    rejects(ValueError, linear_value, -1, 1, 3)
    rejects(ValueError, rational, "1/0")
    rejects(TypeError, future_value, 100, "1/10", True)
    rejects(ValueError, future_value, 100, -1, 2)
    rejects(ValueError, future_value, 100, 0, -1)
    rejects(ValueError, future_value, 100, 0, "1/2")
    rejects(ValueError, future_value, -1, 0, 2)
    rejects(ValueError, implied_rate, 0, 100, 2)
    rejects(ValueError, implied_rate, 100, 100, 0)
    rejects(TypeError, rational, 0.1)
    rejects(TypeError, rational, True)
    print("PASS: Section 4.1 reference checks")

if __name__ == "__main__":
    run()
