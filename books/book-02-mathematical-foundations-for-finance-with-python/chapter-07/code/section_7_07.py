"""Section 7.7: Intermediate Value Theorem and bracketed bisection."""
from collections.abc import Callable, Iterable
from fractions import Fraction
from section_7_02 import finite as finite


def _rounded(value: Fraction) -> float:
    result = float(value)
    if value and not result:
        raise OverflowError("nonzero result below float range")
    return result


def bisection(function: Callable[[float], float], left: float, right: float, *,
              tolerance: float = 1e-10, max_iterations: int = 200
              ) -> tuple[float, tuple[float, float], int]:
    """Return (midpoint, final_bracket, iterations) for a continuous sign-bracketed function.

    Continuity is a caller responsibility; endpoint sign checks cannot prove it.
    """
    a, b = finite(left, "left"), finite(right, "right")
    tol = finite(tolerance, "tolerance")
    if not callable(function):
        raise TypeError("function must be callable")
    if not a < b:
        raise ValueError("left must be smaller than right")
    if tol <= 0:
        raise ValueError("tolerance must be positive")
    if type(max_iterations) is not int or max_iterations < 1:
        raise ValueError("max_iterations must be a positive integer")
    fa = finite(function(a), "f(left)")
    fb = finite(function(b), "f(right)")
    if fa == 0:
        return a, (a, a), 0
    if fb == 0:
        return b, (b, b), 0
    if (fa > 0) == (fb > 0):
        raise ValueError("endpoints must have opposite signs")
    for count in range(max_iterations + 1):
        # Exact endpoint arithmetic prevents overflow and a rounded-down radius.
        lo, hi = Fraction(a), Fraction(b)
        midpoint = float((lo + hi) / 2)
        radius = max(Fraction(midpoint) - lo, hi - Fraction(midpoint))
        if radius <= tol:
            return midpoint, (a, b), count
        if midpoint == a or midpoint == b:
            raise ArithmeticError("floating-point bracket cannot be refined")
        if count == max_iterations:
            break
        fm = finite(function(midpoint), "f(midpoint)")
        if fm == 0:
            return midpoint, (midpoint, midpoint), count + 1
        if (fa > 0) == (fm > 0):
            a, fa = midpoint, fm
        else:
            b = midpoint
    raise RuntimeError("bisection did not converge within max_iterations")


def project_profit(units: float, unit_price: float = 20, variable_cost: float = 12,
                   fixed_cost: float = 1000) -> float:
    q = finite(units, "units")
    p = finite(unit_price, "unit_price")
    v = finite(variable_cost, "variable_cost")
    fixed = finite(fixed_cost, "fixed_cost")
    if q < 0 or p < 0 or v < 0 or fixed < 0:
        raise ValueError("volumes and costs must be nonnegative")
    return _rounded((Fraction(p)-Fraction(v))*Fraction(q)-Fraction(fixed))


def bond_yield_residual(yield_rate: float, payments: Iterable[float], price: float) -> float:
    y = finite(yield_rate, "yield_rate")
    p = finite(price, "price")
    if y <= -1:
        raise ValueError("yield_rate must exceed -1")
    if p <= 0:
        raise ValueError("price must be positive")
    flows = [finite(c, "payment") for c in payments]
    if not flows:
        raise ValueError("payments must be nonempty")
    if any(c <= 0 for c in flows):
        raise ValueError("all payments must be positive")
    # Discount backward from maturity. Subtract price before float conversion.
    factor = 1 + Fraction(y)
    pv = Fraction(0)
    for cash in reversed(flows):
        pv = (pv + Fraction(cash)) / factor
    return _rounded(pv - Fraction(p))


if __name__ == "__main__":
    def residual(y: float) -> float:
        return bond_yield_residual(y, (50, 1050), 1000)

    cases: list[tuple[str, Callable[[float], float], float, float]] = [
        ("sqrt(2)", lambda x: x*x-2, 1, 2),
        ("break-even units", project_profit, 100, 200),
        ("annual yield (decimal)", residual, 0, 0.1),
    ]
    tol = 1e-10
    for label, fn, left, right in cases:
        root, bracket, iterations = bisection(fn, left, right, tolerance=tol)
        print(f"{label}: {root:.12g} bracket={bracket} iterations={iterations} "
              f"residual={fn(root):.4g} tolerance={tol:g}")
