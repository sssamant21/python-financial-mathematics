"""Section 8.2: polynomial differentiation and financial marginal analysis."""
import math
from collections.abc import Callable, Iterable
from fractions import Fraction
from section_8_01 import centered_difference as _centered_difference

def finite(value: float, name: str) -> float:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside finite float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def coefficients(values: Iterable[float]) -> tuple[float, ...]:
    try:
        data = tuple(values)
    except TypeError as exc:
        raise TypeError("coefficients must be iterable") from exc
    if not data:
        raise ValueError("coefficients must not be empty")
    return tuple(finite(value, "coefficient") for value in data)

def _rounded_polynomial(coeffs: tuple[Fraction, ...], x: float) -> float:
    """Round the complete exact polynomial in represented binary64 inputs."""
    result = Fraction(0)
    point = Fraction(x)
    for coefficient in reversed(coeffs):
        result = result*point+coefficient
    try:
        value = float(result)
    except OverflowError as exc:
        raise OverflowError("polynomial overflow") from exc
    if not math.isfinite(value):
        raise OverflowError("polynomial overflow")
    return value

def polynomial(values: Iterable[float], x: float) -> float:
    coeffs = coefficients(values)
    x = finite(x, "x")
    return _rounded_polynomial(tuple(map(Fraction, coeffs)), x)

def derivative_coefficients(values: Iterable[float]) -> tuple[float, ...]:
    coeffs = coefficients(values)
    result = tuple(i*coeffs[i] for i in range(1, len(coeffs))) or (0.0,)
    if not all(math.isfinite(value) for value in result):
        raise OverflowError("derivative coefficient overflow")
    return result

def polynomial_derivative(values: Iterable[float], x: float) -> float:
    # Evaluate the derivative at the point without rounding its coefficients.
    coeffs = coefficients(values)
    x = finite(x, "x")
    derived = tuple(i*Fraction(coeffs[i]) for i in range(1, len(coeffs)))
    return _rounded_polynomial(derived, x)

def centered_difference(function: Callable[[float], float], x: float, step: float) -> float:
    return _centered_difference(function, x, step)

def revenue(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0 or q > 500:
        raise ValueError("quantity must lie in [0,500]")
    # The price schedule has its exact zero at 500.
    return float(Fraction(q)*(500-Fraction(q))/5)

def marginal_revenue(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0 or q > 500:
        raise ValueError("quantity must lie in [0,500]")
    return float((500-2*Fraction(q))/5)

def cost(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    return polynomial((1000, 20, 0.05), q)

def marginal_cost(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0:
        raise ValueError("quantity must be nonnegative")
    return polynomial((20, 0.1), q)

def profit(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0 or q > 500:
        raise ValueError("quantity must lie in [0,500]")
    return revenue(q)-cost(q)

def marginal_profit(quantity: float) -> float:
    q = finite(quantity, "quantity")
    if q < 0 or q > 500:
        raise ValueError("quantity must lie in [0,500]")
    return marginal_revenue(q)-marginal_cost(q)

if __name__ == "__main__":
    p = (12, -9, 5, -3, 7)
    print("Polynomial derivative coefficients:", derivative_coefficients(p))
    print("Derivative at x=2:", polynomial_derivative(p, 2))
    for q in (50, 100, 150):
        print("q=", q, "MR=", marginal_revenue(q), "MC=", marginal_cost(q),
              "marginal profit=", marginal_profit(q))
    print("Finite profit change from 100 to 101:", profit(101)-profit(100))
    print("One-unit revenue change:", revenue(101)-revenue(100))
    print("One-unit cost change:", cost(101)-cost(100))
    print("Centered profit slope:", centered_difference(profit, 100, 0.5))
