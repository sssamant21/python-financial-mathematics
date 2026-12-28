"""Reference cases for section 20.4."""

import math
from decimal import Decimal
from fractions import Fraction
from itertools import product
import unittest
from section_20_04 import present_value, annuity_pv


class BoundaryChecks(unittest.TestCase):
    def test_zero_horizon(self) -> None:
        self.assertEqual(present_value(100, 0.05, 0), 100)

    def test_zero_rate(self) -> None:
        self.assertEqual(annuity_pv(100, 0, 3), 300)

    def test_empty_annuity(self) -> None:
        self.assertEqual(annuity_pv(100, 0.05, 0), 0)

    def test_negative_rate(self) -> None:
        self.assertAlmostEqual(present_value(100, -0.1, 2), 100 / 0.81)

    def test_one_period(self) -> None:
        self.assertAlmostEqual(annuity_pv(100, 0.25, 1), 80)

    def test_near_zero(self) -> None:
        actual = annuity_pv(100, 1e-12, 3)
        self.assertEqual(actual, 299.9999999994)
        self.assertLess(actual, 300)

    def test_subnormal_rate_small_payment(self) -> None:
        self.assertEqual(annuity_pv(0.1, 5e-324, 3), 0.3)

    def test_bad_rate(self) -> None:
        for r in (-1, -2):
            with self.subTest(rate=r), self.assertRaises(ValueError):
                present_value(100, r, 2)

    def test_nonfinite(self) -> None:
        for x in (float("nan"), float("inf"), -float("inf")):
            with self.subTest(x=x), self.assertRaises(ValueError):
                present_value(x, 0, 1)

    def test_wrong_types(self) -> None:
        for x in (True, "1", None):
            with self.subTest(x=x), self.assertRaises(TypeError):
                present_value(x, 0, 1)

    def test_periods(self) -> None:
        for n in (True, 1.5):
            with self.subTest(n=n), self.assertRaises(TypeError):
                annuity_pv(100, 0.1, n)
        with self.assertRaises(ValueError):
            annuity_pv(100, 0.1, -1)

    def test_signed_amount(self) -> None:
        self.assertAlmostEqual(present_value(-100, 0.25, 1), -80)

    def test_overflow(self) -> None:
        with self.assertRaises(OverflowError):
            present_value(100, -0.99, 1000)

    def test_grid(self) -> None:
        # Discount one step at a time using exact represented inputs.
        for c, r, n in product(
            (-100.0, 0.0, 0.1, 125.0),
            (-0.5, -1e-12, 0.0, 1e-12, 0.05, 1.0),
            (0, 1, 2, 3, 128, 129),
        ):
            with self.subTest(c=c, r=r, n=n):
                gross = 1 + Fraction(r)
                pv = Fraction(c)
                ann = Fraction(0)
                for _ in range(n):
                    pv /= gross
                    ann = (ann + Fraction(c)) / gross
                self.assertEqual(present_value(c, r, n), float(pv))
                self.assertEqual(annuity_pv(c, r, n), float(ann))

    def test_rate_neighbors(self) -> None:
        inside = math.nextafter(-1.0, math.inf)
        outside = math.nextafter(-1.0, -math.inf)
        for fn in (present_value, annuity_pv):
            self.assertEqual(fn(1, inside, 1), 2**53)
            with self.assertRaises(OverflowError):
                fn(1, inside, 20)
            for bad in (outside, -1):
                with self.assertRaises(ValueError):
                    fn(0, bad, 0)

    def test_input_range(self) -> None:
        for fn in (present_value, annuity_pv):
            for x in (
                Fraction(1, 2**1075),
                Fraction(-1, 2**1075),
                10**400,
                math.inf,
                -math.inf,
                math.nan,
            ):
                with self.assertRaises(ValueError):
                    fn(x, 0, 0)
                with self.assertRaises(ValueError):
                    fn(0, x, 0)
            self.assertEqual(fn(Fraction(1, 2**1074), -0.5, 1), 2 * math.ulp(0.0))
            self.assertEqual(fn(Fraction(5, 4), Fraction(1, 4), 1), 1)
            for bad in (True, None, "1", Decimal("1"), 1j):
                with self.assertRaises(TypeError):
                    fn(bad, 0, 0)
                with self.assertRaises(TypeError):
                    fn(0, bad, 0)
            for n in (False, 1.0, 1.5, None):
                with self.assertRaises(TypeError):
                    fn(0, 0, n)
            with self.assertRaises(ValueError):
                fn(0, 0, -1)

    def test_final_underflow_sign(self) -> None:
        for fn in (present_value, annuity_pv):
            for sign in (-1.0, 1.0):
                result = fn(sign * math.ulp(0.0), 1.0, 1)
                self.assertEqual(result, 0.0)
                self.assertEqual(math.copysign(1.0, result), sign)


if __name__ == "__main__":
    unittest.main()
