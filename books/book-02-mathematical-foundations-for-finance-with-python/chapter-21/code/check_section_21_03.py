"""Independent cash-flow reference checks."""

import math
from itertools import product, permutations
from fractions import Fraction
import unittest
from section_21_03 import discount_factor, present_value, to_continuous, to_effective


class CashFlowChecks(unittest.TestCase):
    def check_close(self, a: float, b: float) -> None:
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), (a, b))

    def test_zero_rate(self) -> None:
        self.assertEqual(present_value([(100, 1), (200, 2)], 0, "continuous"), 300)

    def test_zero_time(self) -> None:
        self.assertEqual(present_value([(-25, 0)], 0.1, "continuous"), -25)

    def test_half(self) -> None:
        self.check_close(present_value([(100, 1)], math.log(2), "continuous"), 50)

    def test_effective(self) -> None:
        self.check_close(present_value([(125, 1)], 0.25, "effective_annual"), 100)

    def test_equivalent_factor(self) -> None:
        self.check_close(
            discount_factor(to_continuous(0.25), 2, "continuous"), 1 / 1.25**2
        )

    def test_conversion_known(self) -> None:
        self.check_close(to_effective(math.log(2)), 1)

    def test_empty(self) -> None:
        self.assertEqual(present_value([], 0.05, "continuous"), 0)

    def test_rate_boundary(self) -> None:
        with self.assertRaises(ValueError):
            discount_factor(-1, 1, "effective_annual")

    def test_negative_time(self) -> None:
        with self.assertRaises(ValueError):
            discount_factor(0.05, -1, "continuous")

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            present_value([(math.nan, 1)], 0, "continuous")

    def test_boolean(self) -> None:
        with self.assertRaises(TypeError):
            discount_factor(True, 1, "continuous")

    def test_unknown_convention(self) -> None:
        with self.assertRaises(ValueError):
            present_value([], 0, "unknown")

    def test_split(self) -> None:
        self.assertTrue(
            math.isclose(
                present_value([(100, 2)], 0.05, "continuous"),
                present_value([(40, 2), (60, 2)], 0.05, "continuous"),
                rel_tol=1e-12,
                abs_tol=1e-9,
            )
        )

    def test_overflow(self) -> None:
        with self.assertRaises(OverflowError):
            discount_factor(-1000, 1, "continuous")

    def test_invalid_row_precedes_calculation_failure(self) -> None:
        # At rate -1, the first positive-dated term requires exp(1000).
        # A malformed domain anywhere in the stream must be reported first.
        overflowing = (1.0, 1000.0)
        invalid = (2.0, -1.0)
        for rows in ((overflowing, invalid), (invalid, overflowing)):
            with self.subTest(rows=rows):
                with self.assertRaisesRegex(ValueError, "years must be nonnegative"):
                    present_value(iter(rows), -1.0, "continuous")

    def test_one_shot_paired_stream(self) -> None:
        # Zero rate leaves the signed sum, independently of date.
        self.assertEqual(
            present_value(iter([(3.0, 2.0), (-1.0, 0.5)]), 0.0, "continuous"), 2.0
        )

    def test_halfway_rounding(self) -> None:
        tiny = math.ulp(0.0)
        for n, k, sign, rate in product(
            (1, 2, 3, 10, 53, 100, 500, 1000, 1075, 1500),
            (1, 3, 5, 7),
            (-1, 1),
            (1.0, 3.0),
        ):
            years = n if rate == 1 else n / 2
            amount = math.ldexp(sign * k * tiny, n - 1)
            with self.subTest(n=n, k=k, sign=sign, rate=rate):
                # k/2 smallest spacings rounds to an even multiple.
                expected = sign * round(k / 2) * tiny
                self.assertEqual(
                    present_value([(amount, years)], rate, "effective_annual"), expected
                )
                for direction in (-math.inf, math.inf):
                    neighbor = math.nextafter(amount, direction)
                    self.assertEqual(
                        present_value([(neighbor, years)], rate, "effective_annual"),
                        math.ldexp(neighbor, -n),
                    )

    def test_conventions(self) -> None:
        for i, n in product((-0.5, -0.125, 0.0, 0.05, 0.25, 1.0), (0, 1, 2, 8)):
            expected = float(Fraction(1) / (1 + Fraction(i)) ** n)
            self.assertEqual(discount_factor(i, n, "effective_annual"), expected)
            self.check_close(
                discount_factor(to_continuous(i), n, "continuous"), expected
            )
        self.assertFalse(
            math.isclose(
                discount_factor(0.05, 1, "continuous"),
                discount_factor(0.05, 1, "effective_annual"),
            )
        )

    def test_fractional_years(self) -> None:
        for i in (-0.75, -0.1, 0.05, 0.25, 3.0):
            self.check_close(
                discount_factor(i, 0.5, "effective_annual"), 1 / math.sqrt(1 + i)
            )

    def test_rate_neighbors(self) -> None:
        self.assertEqual(
            discount_factor(math.nextafter(-1.0, 0.0), 1, "effective_annual"), 2**53
        )
        for rate in (-1.0, math.nextafter(-1.0, -math.inf)):
            with self.assertRaises(ValueError):
                present_value([], rate, "effective_annual")
        with self.assertRaises(OverflowError):
            to_effective(-1000.0)

    def test_permutations(self) -> None:
        for order in permutations([(100.0, 1.0), (-40.0, 2.0), (80.0, 3.0)]):
            self.assertEqual(present_value(order, 1.0, "effective_annual"), 50.0)
            self.check_close(present_value(order, math.log(2), "continuous"), 50.0)

    def test_bad_pairs(self) -> None:
        for malformed in ((100,), (100, 2, 3)):
            with self.assertRaises(ValueError):
                present_value([malformed], 0, "continuous")


if __name__ == "__main__":
    unittest.main()
