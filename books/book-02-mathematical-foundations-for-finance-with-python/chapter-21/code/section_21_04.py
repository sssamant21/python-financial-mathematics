"""Educational continuous-discount sensitivity calculations."""

import math
from decimal import (
    Context,
    Decimal,
    localcontext,
    ROUND_HALF_EVEN,
    InvalidOperation,
    DivisionByZero,
    Overflow,
)
from fractions import Fraction
from numbers import Real


def finite(x: object, name: str) -> float:
    if isinstance(x, bool) or not isinstance(x, Real):
        raise TypeError(f"{name} must be real, excluding bool")
    try:
        result = float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    if result == 0 and x != 0:
        raise ValueError(f"{name} underflows during float conversion")
    return result


def inputs(amount: object, rate: object, years: object) -> tuple[float, float, float]:
    amount, rate, years = (
        finite(amount, "amount"),
        finite(rate, "rate"),
        finite(years, "years"),
    )
    if years < 0:
        raise ValueError("years must be nonnegative")
    return amount, rate, years


def checked(x: float) -> float:
    if not math.isfinite(x):
        raise OverflowError("result exceeds float range")
    return x


def _scaled_terms(
    coefficients: tuple[Fraction, ...], exponent: Fraction
) -> tuple[float, ...]:
    if not exponent or not any(coefficients):
        return tuple(checked(float(c)) for c in coefficients)
    # The finite binary64 inputs give dyadic coefficients with magnitude
    # below 2**5120 and nonzero magnitude at least 2**-5371, even for
    # amount * (1 - years*change + (years*change)**2/2).
    if exponent > 5000:
        raise OverflowError("result exceeds float range")
    if exponent < -5000:
        return tuple(-0.0 if c < 0 else 0.0 for c in coefficients)
    with localcontext(
        Context(
            prec=1800,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow],
        )
    ):
        factor = (Decimal(exponent.numerator) / Decimal(exponent.denominator)).exp()
        return tuple(
            checked(float(Decimal(c.numerator) * factor / Decimal(c.denominator)))
            for c in coefficients
        )


def pv(amount: object, rate: object, years: object) -> float:
    amount, rate, years = inputs(amount, rate, years)
    if not amount or not rate or not years:
        return amount
    return _scaled_terms((Fraction(amount),), -Fraction(rate) * Fraction(years))[0]


def derivatives(amount: object, rate: object, years: object) -> tuple[float, float]:
    amount, rate, years = inputs(amount, rate, years)
    a, r, t = map(Fraction, (amount, rate, years))
    first, second = _scaled_terms((-a * t, a * t * t), -r * t)
    return first, second


def central_difference(
    amount: object, rate: object, years: object, step: object
) -> float:
    amount, rate, years = inputs(amount, rate, years)
    step = finite(step, "step")
    if step <= 0:
        raise ValueError("step must be positive")
    up, down = rate + step, rate - step
    if not math.isfinite(up) or not math.isfinite(down) or up == rate or down == rate:
        raise ValueError("step does not produce finite distinct perturbations")
    if amount == 0 or years == 0:
        return 0.0
    a, t, h = map(Fraction, (amount, years, step))
    # Use the rounded perturbations of the public stencil, but evaluate the
    # complete difference before requiring any intermediate PV to fit a float.
    exponent = -Fraction(down) * t
    gap = (Fraction(up) - Fraction(down)) * t
    # Nonzero dyadic inputs bound the prefactor and the cancellation gap:
    # neither can offset an exponent with magnitude above this coarse cutoff.
    if exponent > 10000:
        raise OverflowError("result exceeds float range")
    if exponent < -10000:
        return math.copysign(0.0, -amount)
    with localcontext(
        Context(
            prec=1800,
            rounding=ROUND_HALF_EVEN,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[InvalidOperation, DivisionByZero, Overflow],
        )
    ):

        def dec(q: Fraction) -> Decimal:
            return Decimal(q.numerator) / Decimal(q.denominator)

        difference = Decimal(1) if gap > 10000 else 1 - (-dec(gap)).exp()
        result = -dec(a / (2 * h)) * dec(exponent).exp() * difference
        return checked(float(result))


def approximations(
    amount: object, rate: object, years: object, change: object
) -> tuple[float, float]:
    change = finite(change, "change")
    a, r, t = map(Fraction, inputs(amount, rate, years))
    z = t * Fraction(change)
    first, second = _scaled_terms((a * (1 - z), a * (1 - z + z * z / 2)), -r * t)
    return first, second


def sweep() -> list[tuple[float, float, float]]:
    """Step, direct binary64 difference and full-stencil estimate."""
    rows = []
    for h in (1e-2, 1e-4, 1e-6, 1e-8, 1e-12, 1e-16):
        direct = (100 * math.exp(-2 * h) - 100 * math.exp(2 * h)) / (2 * h)
        rows.append((h, direct, central_difference(100, 0, 2, h)))
    return rows


if __name__ == "__main__":
    print("First and second derivatives:", derivatives(100, 0, 2))
    print("Approximations:", approximations(100, 0, 2, 0.01))
    print("Central difference:", central_difference(100, 0, 2, 1e-5))

    print("Step, direct difference, complete difference")
    for row in sweep():
        print(*row)
    print("Rate change, revalued PV, first and second absolute errors")
    for change in (-0.05, 0.01, 0.05, 0.5, 2.0):
        exact = pv(100, change, 2)
        linear, quadratic = approximations(100, 0, 2, change)
        print(change, exact, abs(linear - exact), abs(quadratic - exact))
