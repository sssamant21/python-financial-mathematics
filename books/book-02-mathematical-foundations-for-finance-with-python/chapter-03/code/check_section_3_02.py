"""Reference checks for Section 3.2."""
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_02 import (rational, coordinates, break_even, slope_between,
                          render_ascii, whole_break_even)


P = ParamSpec("P")


def rejects(exception: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exception:
        return
    raise AssertionError(f"Expected {exception.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    rows = coordinates(25, 15, 40, 6)
    assert len(rows) == 7
    assert rows[0] == (0, F(0), F(40), F(-40))
    assert rows[4] == (4, F(100), F(100), F(0))
    assert rows[6] == (6, F(150), F(130), F(20))
    assert all(revenue-cost == profit for _, revenue, cost, profit in rows)
    assert all(rows[i+1][1]-rows[i][1] == 25 for i in range(6))
    assert all(rows[i+1][2]-rows[i][2] == 15 for i in range(6))
    assert all(rows[i+1][3]-rows[i][3] == 10 for i in range(6))
    assert break_even(25, 15, 40) == ("unique", F(4))
    assert break_even(10, 10, 0) == ("all", None)
    assert break_even(10, 10, 40) == ("none", None)
    assert break_even(5, 10, 40) == ("outside_domain", F(-8))
    assert break_even(10, 15, 0) == ("unique", F(0))
    assert slope_between((0, -40), (4, 0)) == 10
    assert slope_between((0, 40), (4, 100)) == 15
    assert "4 | 100 | 100 | 0" in render_ascii(25, 15, 40, 6)
    rejects(ValueError, coordinates, 25, 15, 40, "5/2")
    rejects(ValueError, coordinates, 25, 15, 40, -1)
    rejects(ValueError, coordinates, -1, 15, 40, 4)
    rejects(ValueError, slope_between, (2, 3), (2, 7))
    rejects(TypeError, rational, 0.1)
    rejects(TypeError, rational, True)
    for malformed in ("12", {1, 2}, {1: 2, 3: 4}, None):
        rejects(TypeError, slope_between, malformed, (3, 4))
    rejects(ValueError, slope_between, (1,), (2, 3))
    rejects(ValueError, slope_between, (1, 1), (1, 1))
    assert slope_between(["1/2", "1/3"], (0, 0)) == F(2, 3)
    assert slope_between((0, "-9/100"), (8, "3/500")) == F(12, 1000)
    assert break_even(30, 18, 90) == ("unique", F(15, 2))
    assert whole_break_even(30, 18, 90, 10) == ()
    assert whole_break_even(25, 15, 40, 3) == ()
    assert whole_break_even(25, 15, 40, 4) == (4,)
    assert whole_break_even(20, 20, 50, 6) == ()
    exercise = coordinates(30, 18, 90, 10)
    for n, r, cost, value in ((0, 0, 90, -90), (7, 210, 216, -6), (8, 240, 234, 6)):
        assert exercise[n] == (n, F(r), F(cost), F(value))
    assert next(n for n, _, _, value in exercise if value >= 0) == 8
    # Independently compare a classified real root with the finite graph.
    for i in range(6):
        for j in range(6):
            for k in range(6):
                p, v, f = F(i, 2), F(j, 2), F(k, 3)
                kind, root = break_even(p, v, f)
                if root is None:
                    assert p == v and kind == ("all" if f == 0 else "none")
                else:
                    assert p != v and p*root == f + v*root
                    assert kind == ("unique" if root >= 0 else "outside_domain")
                for cap in range(7):
                    hits = whole_break_even(p, v, f, cap)
                    if kind == "all":
                        assert hits == tuple(range(cap+1))
                    elif root is not None and root.denominator == 1 and 0 <= root <= cap:
                        assert hits == (int(root),)
                    else:
                        assert hits == ()
                    for n, rev, total, gain in coordinates(p, v, f, cap):
                        assert rev == p*n and total == v*n+f and gain == rev-total
    print("PASS: Section 3.2 reference checks")


if __name__ == "__main__":
    run()
