"""Reference checks for Section 3.3."""
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_03 import (q, gross_after_fee, discount, net_present_value,
                          discounted_gross_minus_fee, compose, affine)


P = ParamSpec("P")


def must_raise(error: type[Exception], function: Callable[P, object],
               *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert gross_after_fee(110, 10) == 100
    assert discount(100, "0.10") == F(1000, 11)
    assert net_present_value(110, 10, "0.10") == F(1000, 11)
    assert discounted_gross_minus_fee(110, 10, "0.10") == 90
    assert net_present_value(110, 10, 0) == 100
    assert discounted_gross_minus_fee(110, 10, 0) == 100
    assert net_present_value(110, 0, "0.10") == 100
    f, g = affine(2, 3), affine(4, 5)
    assert compose(f, g)(1) == 21
    assert compose(g, f)(1) == 25
    assert compose(f, g)(F(1, 2)) == 17
    h = affine(3, -1)
    for x in (0, 1, F(5, 2)):
        assert compose(f, compose(g, h))(x) == compose(compose(f, g), h)(x)
    must_raise(ValueError, gross_after_fee, 10, 11)
    must_raise(ValueError, gross_after_fee, -1, 0)
    must_raise(ValueError, net_present_value, 100, 20, -1)
    must_raise(ValueError, net_present_value, 100, 20, -2)
    must_raise(TypeError, q, True)
    must_raise(TypeError, q, 0.1)
    assert net_present_value(220, 20, "0.10") == F(2000, 11)
    assert discounted_gross_minus_fee(220, 20, "0.10") == 180
    assert compose(f, compose(g, h))(1) == compose(compose(f, g), h)(1) == 29
    assert net_present_value(110, 10, "-1/2") == 200
    assert discounted_gross_minus_fee(110, 10, "-1/2") == 210
    assert discounted_gross_minus_fee(10, 11, 0) == -1
    assert discounted_gross_minus_fee(10, 10, 1) == -5
    for pipeline in (net_present_value, discounted_gross_minus_fee):
        must_raise(ValueError, pipeline, 0, -1, 0)
        must_raise(ValueError, pipeline, -1, 0, 0)
        must_raise(ValueError, pipeline, 10, 0, -1)
        must_raise(ValueError, pipeline, 10, 0, -1-F(1, 10**30))
        must_raise(TypeError, pipeline, 10, False, 0)
        must_raise(TypeError, pipeline, 10, 0, 0.1)
    # Move both present values back to the future date for an independent check.
    for gross in range(11):
        for fee in range(11):
            for factor in (F(1, 10**30), F(1, 2), F(1), F(11, 10), F(3)):
                r = factor - 1
                now = discounted_gross_minus_fee(gross, fee, r)
                assert (now + fee) * factor == gross
                if fee > gross:
                    must_raise(ValueError, net_present_value, gross, fee, r)
                    continue
                later = net_present_value(gross, fee, r)
                assert later * factor == gross - fee
                assert (later - now) * factor == fee * r
                assert (later > now) == (fee * r > 0)
                assert (later == now) == (fee * r == 0)

    def reciprocal(x: F) -> F:
        return F(1) / x

    def square_plus_one(x: F) -> F:
        return x*x + 1

    identity = affine(1, 0)
    for i in range(-10, 11):
        t = F(i, 2)
        assert compose(affine(3, -2), square_plus_one)(t) == 3*t*t + 1
        assert compose(square_plus_one, affine(3, -2))(t) == 9*t*t - 12*t + 5
        assert compose(identity, f)(t) == compose(f, identity)(t) == f(t)
        assert compose(f, compose(g, h))(t) == compose(compose(f, g), h)(t) == 24*t + 5
        assert (9-t*t >= 0) == (-3 <= t <= 3)
        if t != 2:
            assert compose(reciprocal, compose(reciprocal, affine(1, -2)))(t) == t-2
    must_raise(ZeroDivisionError, compose(reciprocal, affine(1, -4)), 4)
    must_raise(ZeroDivisionError, compose(reciprocal, compose(reciprocal, affine(1, -2))), 2)
    print("PASS: Section 3.3 reference checks")


if __name__ == "__main__":
    run()
