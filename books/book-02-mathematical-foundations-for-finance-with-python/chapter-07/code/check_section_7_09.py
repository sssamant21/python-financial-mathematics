"""Reference checks for Section 7.9 capstone."""
import math
from collections.abc import Callable
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_7_09 import (
    finite, removable_raw, removable_extension, threshold_fee,
    vertical_sample, annuity_accumulation, annuity_sum_reference,
    bond_residual, bisection)

def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(error: type[Exception], function: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        function(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def run() -> None:
    # A: removable singularity and continuous extension
    rejects(ValueError, removable_raw, 3)
    close(removable_extension(3), 6)
    for x in (0, 2, 2.9, 3.1, 4):
        close(removable_raw(x), removable_extension(x))
    # B: exact threshold contract
    assert threshold_fee(999.99) == 5
    assert threshold_fee(1000) == 10
    assert threshold_fee(1000.01) == 10
    rejects(ValueError, threshold_fee, -1)
    # C: asymptote sampling
    rejects(ValueError, vertical_sample, 2)
    previous = 0.0
    for d in (0.1, 0.01, 0.001):
        left, right = vertical_sample(2-d), vertical_sample(2+d)
        assert left < 0 < right
        assert abs(left) > previous
        previous = abs(left)
        close(abs(left), abs(right), rel_tol=1e-10)
    # D: independent finite-sum identity
    for n in (0, 1, 2, 12, 30):
        for rate in (-0.1, 0, 1e-10, 0.02, 0.1):
            close(annuity_accumulation(rate, n),
                  annuity_sum_reference(rate, n))
    assert annuity_accumulation(0, 12) == 12
    rejects(ValueError, annuity_accumulation, -1, 12)
    rejects(TypeError, annuity_accumulation, 0, True)
    # E: yield and audit record
    assert bond_residual(0) > 0 and bond_residual(0.1) < 0
    close(bond_residual(0.05), 0)
    result = bisection(bond_residual, 0, 0.1)
    close(result.estimate, 0.05)
    assert result.left <= 0.05 <= result.right
    assert result.iterations > 0
    assert result.right-result.left <= 2e-10
    close(result.residual, bond_residual(result.estimate))
    rejects(ValueError, bisection, bond_residual, 0.2, 0.3)
    rejects(ValueError, bisection, bond_residual, 0, 0.1, tolerance=0)
    rejects(RuntimeError, bisection, lambda x: x*x-2, 1, 2,
            tolerance=1e-20, max_iterations=1)
    rejects(ValueError, bond_residual, -1)
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    near = math.nextafter(3, math.inf)
    assert removable_extension(near) == float(Fraction(near)+3)
    rejects(OverflowError, removable_raw, 1e200)
    assert removable_extension(1e200) == 1e200
    assert threshold_fee(math.nextafter(1000, -math.inf)) == 5
    assert threshold_fee(math.nextafter(1000, math.inf)) == 10
    for k in range(1, 51):
        h = 2.0**(-k)
        assert vertical_sample(2-h) == -(2**k)
        assert vertical_sample(2+h) == 2**k
    comparisons = 0
    for i in range(-7, 9):
        total = Fraction(0)
        for count in range(33):
            for fn in (annuity_accumulation, annuity_sum_reference):
                close(fn(i/8, count), float(total), 2e-14, 0)
                comparisons += 1
            total += Fraction(8+i, 8)**count
    assert comparisons == 1056
    for shock in (-1e-16, 1e-16):
        expected = 1_000_000 + 499_999_500_000 * shock
        for fn in (annuity_accumulation, annuity_sum_reference):
            assert abs(fn(shock, 1_000_000)-expected) <= 2*math.ulp(expected)
    for tolerance in (1e-3, 1e-6, 1e-10, 1e-14):
        for lower in (-0.5, -0.1, 0.0, 0.04):
            for upper in (0.06, 0.1, 0.5, 1.0):
                audit = bisection(bond_residual, lower, upper, tolerance)
                assert audit.left <= Fraction(1, 20) <= audit.right
                assert abs(Fraction(audit.estimate)-Fraction(1, 20)) <= audit.tolerance
                assert audit.tolerance == tolerance
                assert bond_residual(audit.left) >= 0 >= bond_residual(audit.right)
                assert audit.residual == bond_residual(audit.estimate)
    assert bisection(lambda x: x, 0, 1).iterations == 0
    rejects(ValueError, bisection, bond_residual, 0, 0.1, max_iterations=0)
    rejects(ValueError, bisection, lambda x: math.nan, 0, 1)
    assert bond_residual(1e200) == -1000
    print("PASS: 1056 rational comparisons, 4 million-period checks, 50 offset pairs, 64 yield brackets")
    print("PASS: Section 7.9 capstone reference checks (A1-A8)")

if __name__ == "__main__":
    run()
