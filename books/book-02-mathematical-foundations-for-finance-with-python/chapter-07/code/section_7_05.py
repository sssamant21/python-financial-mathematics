"""Section 7.5: exponential limits and continuous compounding."""
import math

from decimal import Context, Decimal, localcontext
from section_7_02 import finite as finite


def _time(years: float) -> Decimal:
    t = finite(years, "years")
    if t < 0:
        raise ValueError("years must be nonnegative")
    return Decimal(t)


def _periodic(nominal_rate: float, periods_per_year: int, years: float
              ) -> tuple[Decimal, Decimal]:
    """Return log accumulation and the gap below continuous log accumulation."""
    j = Decimal(finite(nominal_rate, "nominal_rate"))
    t = _time(years)
    if type(periods_per_year) is not int:
        raise TypeError("periods_per_year must be an integer")
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive")
    m = Decimal(periods_per_year)
    if j <= m.copy_negate():
        raise ValueError("periodic base must be positive")
    if not j or not t:
        return Decimal(0), Decimal(0)
    u = j/m
    if abs(u) < Decimal("0.01"):
        # (u - ln(1+u))/u = u*(1/2 - u/3 + u**2/4 - ...).
        series = Decimal(0)
        for k in range(32, 1, -1):
            series = Decimal(1)/k - u*series
        gap = j*t*u*series
        return j*t - gap, gap
    log_factor = m*t*((m+j)/m).ln()
    return log_factor, j*t - log_factor


def _scaled_exp(exponent: Decimal, amount: float = 1.0) -> float:
    if not amount:
        return 0.0
    # Even the smallest/largest nonzero float cannot offset these exponents.
    if abs(exponent) > 2000:
        raise OverflowError("result outside float range")
    result = float(Decimal(amount)*exponent.exp())
    if not math.isfinite(result) or not result:
        raise OverflowError("result outside float range")
    return result


def periodic_factor(nominal_rate: float, periods_per_year: int, years: float) -> float:
    with localcontext(Context(prec=80)):
        exponent, _ = _periodic(nominal_rate, periods_per_year, years)
        return _scaled_exp(exponent)


def continuous_factor(continuous_rate: float, years: float) -> float:
    return present_value(1, -finite(continuous_rate, "continuous_rate"), years)


def effective_from_continuous(continuous_rate: float) -> float:
    result = math.expm1(finite(continuous_rate, "continuous_rate"))
    if result <= -1:
        raise OverflowError("effective rate rounds to -1")
    return result


def continuous_from_effective(effective_rate: float) -> float:
    rate = finite(effective_rate, "effective_rate")
    if rate <= -1:
        raise ValueError("effective rate must exceed -1")
    return math.log1p(rate)


def continuous_discount(continuous_rate: float, years: float) -> float:
    return present_value(1, continuous_rate, years)


def present_value(amount: float, continuous_rate: float, years: float) -> float:
    cash = finite(amount, "amount")
    delta = Decimal(finite(continuous_rate, "continuous_rate"))
    with localcontext(Context(prec=80)):
        return _scaled_exp(-delta*_time(years), cash)


def relative_error(nominal_rate: float, periods_per_year: int, years: float) -> float:
    with localcontext(Context(prec=80)):
        _, gap = _periodic(nominal_rate, periods_per_year, years)
        if not gap:
            if nominal_rate and years:
                raise OverflowError("relative error below float range")
            return 0.0
        result = -math.expm1(-float(gap))
        if not result:
            raise OverflowError("relative error below float range")
        return result


if __name__ == "__main__":
    for m in (1, 2, 4, 12, 365, 10000):
        print(f"m={m:5d} factor={periodic_factor(0.06,m,2):.12f} error={relative_error(0.06,m,2):.3e}")
    print("continuous value:", 1000*continuous_factor(0.06, 2))
    print("effective annual rate:", effective_from_continuous(0.06))
    print("discounted 500:", present_value(500, 0.03, 2))
