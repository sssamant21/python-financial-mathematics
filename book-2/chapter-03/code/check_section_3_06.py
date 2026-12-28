"""Reference checks for Section 3.6."""
from collections.abc import Callable
from fractions import Fraction as F
from itertools import combinations, product
from typing import ParamSpec

from section_3_06 import rational, profit, all_units_revenue, analyze, bounded_profit

P = ParamSpec("P")


def raises(exc: type[Exception], fn: Callable[P, object],
           *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    # Compare the adjacent-difference implementation with every ordered pair.
    for length in range(1, 8):
        for seq in product((F(-1), F(0), F(1, 2)), repeat=length):
            result = analyze(iter(seq))
            pairs = tuple(combinations(seq, 2))
            assert result["nondecreasing"] == all(a <= b for a, b in pairs)
            assert result["nonincreasing"] == all(a >= b for a, b in pairs)
            assert result["strictly_increasing"] == all(a < b for a, b in pairs)
            assert result["strictly_decreasing"] == all(a > b for a, b in pairs)
            lo, hi = sorted(seq)[0], sorted(seq)[-1]
            assert result["minimum"] == lo and result["maximum"] == hi
            assert result["argmin"] == tuple(i for i in range(length) if seq[i] == lo)
            assert result["argmax"] == tuple(i for i in range(length) if seq[i] == hi)
            assert result["differences"] == tuple(seq[i]-seq[i-1] for i in range(1, length))

    assert analyze(["1/2", "0.5", "1"])["argmin"] == (0, 1)
    assert analyze([1, 2, 2, 4])["nondecreasing"]
    assert not analyze([1, 2, 2, 4])["strictly_increasing"]
    assert analyze([4, 3, 2])["strictly_decreasing"]
    assert analyze([3, 3, 3])["nonincreasing"]
    assert analyze([7])["minimum"] == 7
    assert analyze([6*n-25 for n in range(11)])["maximum"] == 35
    assert analyze([-2*n+15 for n in range(9)])["minimum"] == -1
    assert profit(6, 20, 12, 40) == 8
    assert bounded_profit(20, 12, 40, 6)["minimum"] == -40
    assert bounded_profit(5, 8, 40, 6)["minimum"] == -58
    assert bounded_profit(8, 8, 40, 6)["argmax"] == tuple(range(7))
    for p, v, f, cap in product(range(5), range(5), range(3), range(11)):
        summary = bounded_profit(p, v, f, cap)
        endpoints = (-f, p*cap - (v*cap+f))
        assert summary["minimum"] == min(endpoints)
        assert summary["maximum"] == max(endpoints)
        assert summary["strictly_increasing"] == (cap == 0 or p > v)
        assert summary["strictly_decreasing"] == (cap == 0 or p < v)

    assert all_units_revenue(9) == 108 and all_units_revenue(10) == 100
    assert not analyze(all_units_revenue(q) for q in range(12))["nondecreasing"]
    for t, first, second in product(range(1, 11), range(6), range(6)):
        report = analyze(all_units_revenue(n, t, first, second) for n in range(t+2))
        change = t*second - (t-1)*first
        assert report["differences"][t-1] == change
        assert report["nondecreasing"] == (change >= 0)

    for bad in ("120", b"12", bytearray(b"12"), memoryview(b"12"),
                {1: 10, 2: 0}, {1, 2}, frozenset([1, 2])):
        raises(TypeError, analyze, bad)
    raises(ValueError, analyze, [])
    raises(ValueError, analyze, iter(()))
    raises(TypeError, analyze, [1, True])
    raises(TypeError, analyze, [1, 0.1])
    for invalid in (-1, "1/2"):
        raises(ValueError, bounded_profit, 20, 12, 40, invalid)
        raises(ValueError, profit, invalid, 20, 12, 40)
        raises(ValueError, all_units_revenue, 10, threshold=invalid)
    raises(TypeError, rational, 0.1)
    raises(TypeError, rational, True)
    print("PASS: Section 3.6 reference checks")


if __name__ == "__main__":
    run()
