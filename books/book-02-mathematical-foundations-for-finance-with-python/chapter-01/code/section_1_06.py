from fractions import Fraction
from typing import Literal

Solution = tuple[Literal["unique"], Fraction] | tuple[Literal["all", "none"], None]


def rational(value: object) -> Fraction:
    """Exact rational input policy; numeric strings are parsed explicitly."""
    if type(value) is int or isinstance(value, Fraction):
        return Fraction(value)
    if type(value) is str:
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("invalid rational text") from exc
    raise TypeError("use int, Fraction, or rational text; bool/float are excluded")


def solve_linear_equation(*, a: object, b: object, c: object, d: object) -> Solution:
    """Classify a*x+b=c*x+d over the reals, with rational coefficients.

    Return ('unique', rational_solution), ('all', None), or ('none', None).
    Financial domains must be applied separately.
    """
    a, b, c, d = (rational(value) for value in (a, b, c, d))
    coefficient, target = a - c, d - b
    if coefficient == 0:
        return ("all", None) if target == 0 else ("none", None)
    return "unique", target / coefficient


def solve_growth_rate(*, principal: object, target: object) -> Solution:
    """Solve P(1+r)=V over r > -1. Here 'all' means all admissible rates."""
    amount = rational(principal)
    if amount < 0:
        raise ValueError("principal must be nonnegative")
    result = solve_linear_equation(a=amount, b=amount, c=0, d=target)
    if result[0] == "unique" and result[1] <= -1:
        return "none", None
    return result


def equation_residual(
    *, a: object, b: object, c: object, d: object, x: object
) -> Fraction:
    a, b, c, d, x = (rational(value) for value in (a, b, c, d, x))
    return (a * x + b) - (c * x + d)


def original_quotient(x: object) -> Fraction:
    """Evaluate (x*x-1)/(x-1) without removing the original exclusion."""
    x = rational(x)
    if x == 1:
        raise ValueError("original quotient excludes x=1")
    return (x * x - 1) / (x - 1)


def main() -> None:
    principal, rate = Fraction(1000), Fraction("0.05")
    value = principal * (1 + rate) ** 2
    print(f"Evaluated two-period expression: {float(value):.2f}")
    kind, solution = solve_linear_equation(a=100, b=100, c=0, d=110)
    assert kind == "unique" and solution == Fraction(1, 10)
    residual = equation_residual(a=100, b=100, c=0, d=110, x=solution)
    assert residual == 0 and solution > -1
    print(f"One-period rate solution: {solution}")
    print(f"Original-equation residual: {residual}")
    identity = solve_linear_equation(a=3, b=6, c=3, d=6)
    inconsistent = solve_linear_equation(a=3, b=6, c=3, d=7)
    print(f"Identical linear expressions: {identity[0]}")
    print(f"Inconsistent linear equation: {inconsistent[0]}")
    near_residual = equation_residual(a=100, b=100, c=0, d=110, x="0.0999")
    print(f"Residual at rate 0.0999: {near_residual}")
    assert near_residual == Fraction(-1, 100)
    for r in (Fraction(-1, 10), Fraction(0), Fraction(1, 20)):
        assert (1 + r) ** 2 == 1 + 2 * r + r * r
    assert original_quotient(2) == 3
    assert solve_growth_rate(principal=100, target=0) == ("none", None)
    assert solve_growth_rate(principal=0, target=0) == ("all", None)


if __name__ == "__main__":
    main()
