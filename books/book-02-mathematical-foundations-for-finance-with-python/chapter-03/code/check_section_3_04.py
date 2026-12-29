"""Reference checks for Section 3.4."""
from typing import Callable, ParamSpec
from fractions import Fraction as F
from section_3_04 import (rational, affine_inverse, profit, quantity_from_profit,
                          present_value, rate_from_present_value,
                          restricted_square, inverse_restricted_square)


P = ParamSpec("P")


def rejects(error: type[Exception], function: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    assert affine_inverse(13, slope=2, intercept=3) == {"kind": "unique", "x": F(5)}
    assert affine_inverse(5, slope=0, intercept=5)["kind"] == "all"
    assert affine_inverse(4, slope=0, intercept=5)["kind"] == "none"
    m = dict(price=20, unit_cost=10, fixed_cost=100)
    assert quantity_from_profit(80, **m) == {"kind": "unique", "quantity": F(18)}
    assert quantity_from_profit(85, **m)["kind"] == "not_in_range"
    assert quantity_from_profit(85, whole_units=False, **m)["quantity"] == F(37, 2)
    assert quantity_from_profit(-110, **m)["kind"] == "outside_domain"
    assert quantity_from_profit(0, price=10, unit_cost=10,
                                fixed_cost=100)["kind"] == "none"
    assert quantity_from_profit(-100, price=10, unit_cost=10,
                                fixed_cost=100)["kind"] == "all"
    for n in (0, 1, 5, 18, 100):
        assert quantity_from_profit(profit(n, **m), **m)["quantity"] == n
    assert present_value(110, "1/10") == 100
    assert rate_from_present_value(110, 100) == F(1, 10)
    for rate in ("-1/2", "0", "1/10", "2"):
        assert rate_from_present_value(110, present_value(110, rate)) == F(rate)
    assert inverse_restricted_square("9/4") == {"kind": "unique", "x": F(3, 2)}
    assert inverse_restricted_square(2)["kind"] == "irrational_or_unrepresented"
    assert restricted_square(inverse_restricted_square("9/4")["x"]) == F(9, 4)
    rejects(ValueError, present_value, 110, -1)
    rejects(ValueError, rate_from_present_value, 110, 0)
    rejects(ValueError, inverse_restricted_square, -1)
    rejects(ValueError, restricted_square, -2)
    rejects(TypeError, rational, True)
    rejects(TypeError, rational, 0.1)
    for flag in (None, 0, 1, "", "False"):
        rejects(TypeError, quantity_from_profit, 85, whole_units=flag, **m)
    for bad in (-1, 0):
        rejects(ValueError, rate_from_present_value, bad, 1)
        rejects(ValueError, rate_from_present_value, 1, bad)
        rejects(ValueError, present_value, bad, 0)
    rejects(ValueError, present_value, 1, -1-F(1, 10**50))
    rejects(ValueError, profit, -1, **m)
    rejects(ValueError, quantity_from_profit, 0, price=-1, unit_cost=0, fixed_cost=0)

    # With integer margins, any unique whole solution is at most 8+4.
    for p in range(5):
        for v in range(5):
            for f in range(5):
                for t in range(-8, 9):
                    hits = [n for n in range(13) if p*n - v*n - f == t]
                    whole = quantity_from_profit(t, price=p, unit_cost=v, fixed_cost=f)
                    real = quantity_from_profit(t, price=p, unit_cost=v, fixed_cost=f,
                                                whole_units=False)
                    if p == v:
                        assert whole == real
                        assert whole["kind"] == ("all" if hits else "none")
                    elif hits:
                        assert whole == real == {"kind": "unique", "quantity": F(hits[0])}
                    elif (t+f)*(p-v) < 0:
                        assert whole == real and real["kind"] == "outside_domain"
                    else:
                        assert whole["kind"] == "not_in_range" and real["kind"] == "unique"
                        candidate = real["quantity"]
                        assert candidate == whole["algebraic_quantity"]
                        assert candidate.denominator > 1 and p*candidate-v*candidate-f == t

    for cash in (F(1, 3), F(100), F(240), F(10**50)):
        for factor in (F(1, 10**50), F(1, 2), F(1), F(6, 5), F(10**50)):
            pv = present_value(cash, factor-1)
            assert rate_from_present_value(cash, pv) == factor-1
            assert present_value(cash, rate_from_present_value(cash, factor)) == factor
            assert (pv <= cash) == (factor >= 1)

    for i in range(21):
        for j in range(1, 11):
            x = F(i, j)
            assert inverse_restricted_square(restricted_square(x))["x"] == x
            if x:
                assert inverse_restricted_square(2*x*x)["kind"] == "irrational_or_unrepresented"
    for k in range(-10, 11):
        assert affine_inverse(5*k-7, slope=5, intercept=-7)["x"] == k
        assert 5*affine_inverse(k, slope=5, intercept=-7)["x"]-7 == k
    assert quantity_from_profit(40, price=8, unit_cost=0, fixed_cost=120)["quantity"] == 20
    assert quantity_from_profit(44, price=8, unit_cost=0, fixed_cost=120)["kind"] == "not_in_range"
    assert rate_from_present_value(240, 200) == F(1, 5)
    assert inverse_restricted_square(9)["x"] == 3
    print("PASS: Section 3.4 reference checks")


if __name__ == "__main__":
    run()
