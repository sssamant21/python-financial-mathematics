"""Independent reference cases for section 20.6."""

import math
from fractions import Fraction
from itertools import permutations, product
from unittest.mock import patch
import section_20_06 as lab
import unittest
from section_20_06 import pv, portfolio, cases, close


class Checks(unittest.TestCase):
    def test_boolean_inputs(self) -> None:
        for index in range(3):
            args = [100, 0.05, 1]
            args[index] = True
            with self.subTest(index=index), self.assertRaises(TypeError):
                pv(*args)

    def test_invalid_numeric_types(self) -> None:
        for value in ("100", None, 1 + 0j):
            with self.subTest(value=value), self.assertRaises(TypeError):
                pv(value, 0.05, 1)
        with self.assertRaises(ValueError):
            pv(10**1000, 0.05, 1)

    def test_nonfinite_each_input(self) -> None:
        for index in range(3):
            for value in (math.nan, math.inf, -math.inf):
                args = [100, 0.05, 1]
                args[index] = value
                with self.subTest(index=index, value=value), self.assertRaises(
                    ValueError
                ):
                    pv(*args)

    def test_output_and_exponent_overflow(self) -> None:
        for args in ((1e308, -1, 1), (1, -1000, 1), (1, 1e308, 2), (1, -1e308, 2)):
            with self.subTest(args=args), self.assertRaises(OverflowError):
                pv(*args)

    def test_underflow_policy(self) -> None:
        self.assertEqual(pv(1, 1000, 1), 0)
        self.assertEqual(pv(0, 0, 1), 0)

    def test_empty_portfolio_validates_rate(self) -> None:
        self.assertEqual(portfolio([], 0), 0)
        for value, exc in ((True, TypeError), (math.nan, ValueError), ("0", TypeError)):
            with self.subTest(value=value), self.assertRaises(exc):
                portfolio([], value)

    def test_portfolio_range_and_generator(self) -> None:
        self.assertEqual(portfolio(((a, 0) for a in (100, -25)), 0), 75)
        with self.assertRaises(OverflowError):
            portfolio([(1e308, 0), (1e308, 0)], 0)
        with self.assertRaises(TypeError):
            portfolio([(True, 0)], 0)

    def test_zero_rate(self) -> None:
        self.assertEqual(pv(100, 0, 2), 100)

    def test_known_value(self) -> None:
        self.assertAlmostEqual(pv(100, math.log(2), 1), 50)

    def test_zero_time(self) -> None:
        self.assertEqual(pv(-40, 0.2, 0), -40)

    def test_split(self) -> None:
        self.assertTrue(close(portfolio([(40, 2), (60, 2)], 0.05), pv(100, 0.05, 2)))

    def test_permutation(self) -> None:
        flows = [(100, 1), (-20, 2), (75, 3)]
        self.assertTrue(close(portfolio(flows, 0.04), portfolio(flows[::-1], 0.04)))

    def test_scaling(self) -> None:
        for amount, rate, years, factor in cases():
            with self.subTest(amount=amount, rate=rate, years=years, factor=factor):
                self.assertTrue(
                    close(
                        pv(factor * amount, rate, years),
                        factor * pv(amount, rate, years),
                    )
                )

    def test_monotonic_positive(self) -> None:
        self.assertLess(pv(100, 0.1, 2), pv(100, 0.05, 2))

    def test_monotonic_negative(self) -> None:
        self.assertGreater(pv(-100, 0.1, 2), pv(-100, 0.05, 2))

    def test_composition(self) -> None:
        self.assertTrue(close(pv(1, 0.04, 5), pv(1, 0.04, 2) * pv(1, 0.04, 3)))

    def test_repeatable_cases(self) -> None:
        self.assertEqual(list(cases()), list(cases()))

    def test_invalid_time(self) -> None:
        with self.assertRaises(ValueError):
            pv(100, 0.05, -1)

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            pv(math.nan, 0.05, 1)

    def test_scaled_finite_results(self) -> None:
        for sign in (-1.0, 1.0):
            for f, r in ((1e300, 800.0), (1e-300, -800.0)):
                # Two half-interval factors stay finite.
                half = math.exp(-r / 2)
                expected = (sign * f * half) * half
                self.assertTrue(
                    math.isclose(pv(sign * f, r, 1), expected, rel_tol=5e-16, abs_tol=0)
                )
        self.assertEqual(pv(0, -800, 1), 0)
        self.assertEqual(math.copysign(1.0, pv(-1, 800, 1)), -1)

    def test_small_inputs_and_comparison(self) -> None:
        tiny = Fraction(1, 2**1075)
        for args in ((tiny, 0, 1), (1, tiny, 1), (1, 0, -tiny)):
            with self.assertRaises(ValueError):
                pv(*args)
        for value in (math.inf, -math.inf, math.nan):
            self.assertFalse(close(value, value))

    def test_generator_contract(self) -> None:
        self.assertEqual(len(list(cases())), 20)
        for n in (0, -1):
            with self.assertRaises(ValueError):
                list(cases(count=n))
        with self.assertRaises(TypeError):
            list(cases(seed=True))
        with self.assertRaises(TypeError):
            list(cases(count=True))

    def test_property_grid(self) -> None:
        for amount, rate, years in product(
            (-1000.0, -1.0, 0.0, 1.0, 1000.0),
            (-0.05, 0.0, 0.04, 0.15),
            (0.0, 0.25, 2.0, 10.0),
        ):
            with self.subTest(amount=amount, rate=rate, years=years):
                source = pv(amount, rate, years)
                self.assertTrue(close(source, amount / math.exp(rate * years)))
                self.assertTrue(
                    close(
                        portfolio([(amount / 4, years), (3 * amount / 4, years)], rate),
                        source,
                    )
                )
                self.assertTrue(close(pv(source, rate, 1), pv(amount, rate, years + 1)))
                higher = pv(amount, rate + 0.01, years)
                if years == 0 or amount == 0:
                    self.assertEqual(higher, source)
                elif amount > 0:
                    self.assertLess(higher, source)
                else:
                    self.assertGreater(higher, source)
                for factor in (-2.0, 0.0, 3.0):
                    self.assertTrue(
                        close(pv(amount * factor, rate, years), factor * source)
                    )

    def test_paired_dates(self) -> None:
        flows = [(100, 1), (200, 2), (-80, 3)]
        rate = math.log(2)
        for order in permutations(flows):
            self.assertTrue(close(portfolio(order, rate), 90))
        self.assertTrue(close(portfolio([(200, 1), (100, 2), (-80, 3)], rate), 115))

    def test_piecewise_curve(self) -> None:
        self.assertTrue(close(pv(pv(100, 0.06, 2), 0.02, 1), 100 * math.exp(-0.14)))

    def test_defect_detection(self) -> None:
        # Each replacement is confined to this context.
        with patch.object(lab, "pv", return_value=0.0):
            self.assertTrue(close(lab.pv(200, 0, 1), 2 * lab.pv(100, 0, 1)))
            with self.assertRaisesRegex(AssertionError, "zero-rate"):
                lab.demonstrate()
        with patch.object(
            lab,
            "portfolio",
            side_effect=lambda flows, r: portfolio(list(flows)[:-1], r),
        ):
            with self.assertRaisesRegex(AssertionError, "permutation"):
                lab.demonstrate()


if __name__ == "__main__":
    unittest.main()
