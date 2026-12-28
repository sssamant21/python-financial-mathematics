"""Reference checks for sensitivity module."""

import math
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from itertools import product
import unittest
from section_21_04 import pv, derivatives, central_difference, approximations, sweep


class SensitivityChecks(unittest.TestCase):
    def check_close(self, actual: float, expected: float) -> None:
        self.assertTrue(
            math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12),
            (actual, expected),
        )

    def test_pv_zero_rate(self) -> None:
        self.assertEqual(pv(100, 0, 2), 100)

    def test_derivatives(self) -> None:
        self.assertEqual(derivatives(100, 0, 2), (-200, 400))

    def test_zero_time(self) -> None:
        self.assertEqual(derivatives(100, 0.1, 0), (0, 0))

    def test_negative_amount(self) -> None:
        self.assertEqual(derivatives(-100, 0, 1), (100, -100))

    def test_known_value(self) -> None:
        self.check_close(pv(100, math.log(2), 1), 50)

    def test_basis_point(self) -> None:
        self.check_close(derivatives(100, 0, 1)[0] * 0.0001, -0.01)

    def test_approximations(self) -> None:
        first, second = approximations(100, 0, 2, 0.01)
        self.check_close(first, 98)
        self.check_close(second, 98.02)

    def test_central(self) -> None:
        self.assertTrue(
            math.isclose(
                central_difference(100, 0, 2, 1e-5), -200, rel_tol=0, abs_tol=1.4e-8
            )
        )

    def test_zero_step(self) -> None:
        with self.assertRaises(ValueError):
            central_difference(100, 0, 2, 0)

    def test_tiny_step(self) -> None:
        with self.assertRaises(ValueError):
            central_difference(100, 1, 2, 1e-30)

    def test_finite_stencil_with_large_denominator(self) -> None:
        from decimal import Decimal as D, localcontext

        with localcontext() as context:
            context.prec = 90
            z = D(1e-308) * D(1e308)
            expected = float(D(100) * ((-z).exp() - z.exp()) / (2 * D(1e308)))
        actual = central_difference(100, 0, 1e-308, 1e308)
        self.assertTrue(math.isclose(actual, expected, rel_tol=1e-14, abs_tol=0.0))

    def test_bad_time(self) -> None:
        with self.assertRaises(ValueError):
            pv(100, 0, -1)

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            pv(math.nan, 0, 1)

    def test_overflow(self) -> None:
        with self.assertRaises(OverflowError):
            pv(100, -1000, 1)

    def test_input_loss(self) -> None:
        tiny = Fraction(1, 2**1075)
        for args in ((tiny, -700, 1), (100, tiny, 1), (100, 0, -tiny)):
            for fn in (pv, derivatives):
                with self.assertRaises(ValueError):
                    fn(*args)
            with self.assertRaises(ValueError):
                central_difference(args[0], args[1], args[2], 0.01)
            with self.assertRaises(ValueError):
                approximations(args[0], args[1], args[2], 0.01)
        with self.assertRaises(ValueError):
            approximations(100, 0, 1, tiny)
        with self.assertRaises(ValueError):
            central_difference(100, 0, 1, tiny)

    def test_series_grid(self) -> None:
        # Sum exp(-rT) independently, then form the expanded polynomials.
        with localcontext(Context(prec=100)):
            for f, r, t, h in product(
                (-100.0, 100.0),
                (-0.125, 0.0, 0.125),
                (0.0, 0.5, 2.0, 4.0),
                (-0.01, 0.01),
            ):
                with self.subTest(amount=f, rate=r, time=t, change=h):
                    x = -Decimal(r) * Decimal(t)
                    term = total = Decimal(1)
                    for k in range(1, 61):
                        term *= x / k
                        total += term
                    price = Decimal(f) * total
                    d1 = -Decimal(t) * price
                    d2 = -Decimal(t) * d1
                    first = price + Decimal(h) * d1
                    second = first + Decimal(h) ** 2 * d2 / 2
                    expected = (price, d1, d2, first, second)
                    actual = (
                        pv(f, r, t),
                        *derivatives(f, r, t),
                        *approximations(f, r, t, h),
                    )
                    for a, b in zip(actual, expected, strict=True):
                        self.assertLessEqual(abs(a - float(b)), math.ulp(float(b)))

    def test_stencil_sweep(self) -> None:
        for h, _, estimate in sweep():
            # Series for sinh(2h)/(2h). The next term is below 1e-18.
            z = 2 * h
            target = -200 * (1 + z * z / 6 + z**4 / 120 + z**6 / 5040)
            self.assertLessEqual(abs(estimate - target), 2 * math.ulp(target))

    def test_taylor_revaluation(self) -> None:
        for h in (-0.05, 0.01, 0.05, 0.5, 2.0):
            exact = 100 * math.exp(-2 * h)
            linear, quad = approximations(100, 0, 2, h)
            self.check_close(pv(100, h, 2), exact)
            self.assertEqual(abs(quad - exact) < abs(linear - exact), h != 2.0)


if __name__ == "__main__":
    unittest.main()
