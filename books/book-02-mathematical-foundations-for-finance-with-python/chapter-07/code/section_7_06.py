"""Section 7.6: stable small-change limits and financial approximations."""
import math

from decimal import Context, Decimal, localcontext
from section_7_01 import annuity_factor as annuity_factor
from section_7_02 import finite as finite


def _checked(value: float) -> float:
    if not math.isfinite(value) or value == 0:
        raise OverflowError("nonzero result outside usable float range")
    return value


def _large_ratio(h: float, exponent: float | None = None) -> float:
    """Delay conversion until after division, even when exp overflows float."""
    with localcontext(Context(prec=400)):
        x = Decimal(h)
        z = x if exponent is None else Decimal(exponent)*(1+x).ln()
        if z > 1500:
            raise OverflowError("quotient exceeds float range")
        numerator = Decimal(-1) if z < -1000 else z.exp()-1
        return _checked(float(numerator/x))


def log_quotient(h: float) -> float:
    h = finite(h, "h")
    if h <= -1:
        raise ValueError("h must exceed -1")
    return 1.0 if h == 0 else math.log1p(h)/h

def exp_quotient(h: float) -> float:
    h = finite(h, "h")
    if h == 0:
        return 1.0
    if h > 700:
        return _large_ratio(h)
    value = math.expm1(h)/h
    if not math.isfinite(value):
        raise OverflowError("exponential quotient overflow")
    return value

def power_quotient(h: float, exponent: float) -> float:
    h = finite(h, "h")
    a = finite(exponent, "exponent")
    if h <= -1:
        raise ValueError("h must exceed -1")
    if h == 0 or a == 0:
        return a
    logarithm = math.log1p(h)
    argument = a*logarithm
    if abs(argument) > 0.5:
        return _large_ratio(h, a)
    # Factor the quotient into continuous near-zero ratios so a*h rounding
    # to zero does not erase a nonzero limiting exponent.
    exponential_ratio = 1.0 if argument == 0 else math.expm1(argument)/argument
    return _checked(a*((logarithm/h)*exponential_ratio))

def sin_quotient(h: float) -> float:
    h = finite(h, "h")
    return 1.0 if h == 0 else math.sin(h)/h

def cos_quotient(h: float) -> float:
    """Continuous extension of (1-cos(h))/h, in radians."""
    h = finite(h, "h")
    return math.sin(h/2)*sin_quotient(h/2)


def log_return(simple_return: float) -> float:
    r = finite(simple_return, "simple_return")
    if r <= -1:
        raise ValueError("simple return must exceed -1")
    return math.log1p(r)

def discount_relative_change(rate_shock: float, years: float) -> float:
    h = finite(rate_shock, "rate_shock")
    t = finite(years, "years")
    if t < 0:
        raise ValueError("years must be nonnegative")
    if not h or not t:
        return 0.0
    return _checked(math.expm1(-h*t))

def discount_linear_approximation(rate_shock: float, years: float) -> float:
    h = finite(rate_shock, "rate_shock")
    t = finite(years, "years")
    if t < 0:
        raise ValueError("years must be nonnegative")
    return _checked(-h*t) if h and t else 0.0

if __name__ == "__main__":
    for h in (0.1, 0.01, 1e-4, 1e-8, 0):
        print(f"h={h:.8g} log/h={log_quotient(h):.12f} exp/h={exp_quotient(h):.12f} power7/h={power_quotient(h,7):.12f}")
    print("cosine quotient at 1e-12:", cos_quotient(1e-12))
    print("log return at -2%:", log_return(-0.02))
    print("discount exact:", discount_relative_change(0.001, 5))
    print("discount linear:", discount_linear_approximation(0.001, 5))
    print("annuity zero-rate limit:", annuity_factor(0, 12))
