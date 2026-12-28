"""Section 6.7: geometric truncation error and horizon selection."""
import math

from decimal import Context, Decimal, localcontext
from fractions import Fraction

from section_6_02 import finite as finite, periods as periods, _closed
from section_6_03 import geometric_infinite, geometric_remainder, _scaled_power
from section_6_03 import perpetuity_tail as _level_tail


def validate_ratio(ratio: float) -> float:
    q = finite(ratio, "ratio")
    if abs(q) >= 1:
        raise ValueError("convergent geometric series requires |ratio| < 1")
    return q


def infinite_value(first: float, ratio: float) -> float:
    return geometric_infinite(ratio, first)


def partial_value(first: float, ratio: float, n: int) -> float:
    """Finite sums exist even when the infinite series diverges."""
    q = Fraction(finite(ratio, "ratio"))
    return _closed(Fraction(0), q, Fraction(finite(first, "first")), periods(n))


def exact_tail(first: float, ratio: float, n: int) -> float:
    return geometric_remainder(ratio, n, first)


def relative_error(ratio: float, n: int) -> float:
    """Relative truncation error for a nonzero first term."""
    return _scaled_power(Fraction(1), abs(Fraction(validate_ratio(ratio))), periods(n))


def _horizon(q: Fraction, target: Fraction) -> int:
    """Least N with q**N <= target, for 0 <= q < 1 and target > 0."""
    if target >= 1:
        return 0
    if not q:
        return 1
    # Small discount rates can require hundreds of digits just to resolve 1-q.
    for precision in (80, 240, 800, 1600):
        with localcontext(Context(prec=precision)):
            factor = Decimal(q.numerator) / Decimal(q.denominator)
            bound = Decimal(target.numerator) / Decimal(target.denominator)
            if factor == 1 or bound == 1:
                continue
            estimate = bound.ln() / factor.ln()
            if estimate.adjusted() * 2 + 20 >= precision:
                continue
            n = max(1, math.ceil(estimate))
            if n * q.denominator.bit_length() <= 200_000:
                previous = q**(n-1)
                if previous <= target:
                    n -= 1
                    previous /= q
                elif previous*q > target:
                    n += 1
                    previous *= q
                if previous*q <= target < previous:
                    return n
            else:
                # Require neighboring powers to bracket the target even
                # after widening the rounded factor and bound by one ulp.
                if (factor.next_plus()**n < bound.next_minus()
                        and factor.next_minus()**(n-1) > bound.next_plus()):
                    return n
    raise ArithmeticError("could not resolve the tolerance boundary")


def _relative_target(tolerance: float) -> Fraction:
    eps = Fraction(finite(tolerance, "tolerance"))
    if not 0 < eps < 1:
        raise ValueError("relative tolerance must lie strictly between 0 and 1")
    return eps


def minimum_terms_relative(ratio: float, tolerance: float) -> int:
    return _horizon(abs(Fraction(validate_ratio(ratio))), _relative_target(tolerance))


def minimum_terms_absolute(first: float, ratio: float, tolerance: float) -> int:
    a = Fraction(finite(first, "first"))
    q = Fraction(finite(ratio, "ratio"))
    budget = Fraction(finite(tolerance, "tolerance"))
    if budget <= 0:
        raise ValueError("absolute tolerance must be positive")
    if not a:
        return 0
    validate_ratio(ratio)
    return _horizon(abs(q), budget*(1-q)/abs(a))


def perpetuity_tail(payment: float, rate: float, n: int) -> float:
    return _level_tail(payment, rate, n)


def minimum_perpetuity_terms(rate: float, tolerance: float) -> int:
    return minimum_growing_terms(0, rate, tolerance)


def minimum_growing_terms(growth: float, rate: float, tolerance: float) -> int:
    g = Fraction(finite(growth, "growth"))
    r = Fraction(finite(rate, "rate"))
    if not r > g > -1:
        raise ValueError("nonzero growing perpetuity requires rate > growth > -1")
    return _horizon((1+g)/(1+r), _relative_target(tolerance))


if __name__ == "__main__":
    print("Infinite geometric sum:", infinite_value(1, 0.8))
    print("Four-term partial sum:", partial_value(1, 0.8, 4))
    print("Exact remainder:", exact_tail(1, 0.8, 4))
    print("Absolute budget of 0.25:", minimum_terms_absolute(1, 0.5, 0.25))
    print("1% horizon with 2% growth at 5%:", minimum_growing_terms(0.02, 0.05, 0.01))
    print("1% horizon at 5%:", minimum_perpetuity_terms(0.05, 0.01))
