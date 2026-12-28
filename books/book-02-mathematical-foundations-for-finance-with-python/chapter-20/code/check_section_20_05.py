"""Known-value tests for section 20.5."""

import math
from decimal import Decimal, Context, localcontext
from fractions import Fraction
from itertools import product
from sys import float_info
import unittest
from section_20_05 import close_to_reference, errors


class ToleranceChecks(unittest.TestCase):
    def test_absolute_error_overflow(self) -> None:
        for a, b in ((1e308, -1e308), (-1e308, 1e308)):
            with self.subTest(a=a, b=b), self.assertRaisesRegex(
                OverflowError, "absolute error"
            ):
                errors(a, b)

    def test_relative_error_overflow(self) -> None:
        for reference in (5e-324, -5e-324):
            with self.subTest(reference=reference), self.assertRaisesRegex(
                OverflowError, "relative error"
            ):
                errors(1, reference)

    def test_finite_extreme_errors(self) -> None:
        maximum = float.fromhex("0x1.fffffffffffffp+1023")
        self.assertEqual(errors(maximum, 0), (maximum, None))
        self.assertEqual(errors(0, maximum), (maximum, 1))
        self.assertEqual(errors(maximum, maximum), (0, 0))
        self.assertEqual(errors(5e-324, 0), (5e-324, None))
        self.assertEqual(errors(0, 5e-324), (5e-324, 1))
        self.assertEqual(errors(-5e-324, 5e-324), (1e-323, 2))

    def test_negative_reference_scale(self) -> None:
        self.assertEqual(errors(-101, -100), (1, 0.01))
        self.assertEqual(errors(1, -1), (2, 2))

    def test_errors_invalid_inputs(self) -> None:
        for actual, reference in ((math.inf, 1), (1, math.nan), (1, -math.inf)):
            with self.subTest(actual=actual, reference=reference), self.assertRaises(
                ValueError
            ):
                errors(actual, reference)
        for actual, reference in ((True, 1), (1, False)):
            with self.subTest(actual=actual, reference=reference), self.assertRaises(
                TypeError
            ):
                errors(actual, reference)

    def test_comparison_independent_of_error_report_range(self) -> None:
        # Exact represented-float comparison remains available even when the
        # separately requested error magnitudes cannot be represented.
        self.assertTrue(close_to_reference(1e308, -1e308, atol=0, rtol=2))
        self.assertFalse(close_to_reference(1, -5e-324, atol=0, rtol=1))

    def test_errors(self) -> None:
        self.assertEqual(errors(101, 100), (1.0, 0.01))

    def test_zero_reference(self) -> None:
        self.assertEqual(errors(0.125, 0), (0.125, None))

    def test_exact(self) -> None:
        self.assertTrue(close_to_reference(1, 1, atol=0, rtol=0))

    def test_boundary(self) -> None:
        self.assertTrue(close_to_reference(1.125, 1, atol=0.0625, rtol=0.0625))

    def test_outside(self) -> None:
        self.assertFalse(close_to_reference(1.25, 1, atol=0.0625, rtol=0.0625))

    def test_absolute(self) -> None:
        self.assertTrue(close_to_reference(0.125, 0, atol=0.125, rtol=0))

    def test_relative(self) -> None:
        self.assertTrue(close_to_reference(101, 100, atol=0, rtol=0.011))

    def test_zero_tolerance(self) -> None:
        self.assertFalse(close_to_reference(0.125, 0, atol=0, rtol=0))

    def test_adjacent_values_with_zero_tolerance(self) -> None:
        self.assertFalse(
            close_to_reference(math.nextafter(1.0, math.inf), 1.0, atol=0, rtol=0)
        )

    def test_large_opposite_signs(self) -> None:
        self.assertFalse(close_to_reference(1e308, -1e308, atol=0, rtol=1))

    def test_negative_tolerance(self) -> None:
        with self.assertRaises(ValueError):
            close_to_reference(1, 1, atol=-1, rtol=0)

    def test_nonfinite(self) -> None:
        for x in (math.nan, math.inf, -math.inf):
            with self.subTest(x=x), self.assertRaises(ValueError):
                close_to_reference(x, 1, atol=0, rtol=0)

    def test_type(self) -> None:
        with self.assertRaises(TypeError):
            close_to_reference(True, 1, atol=0, rtol=0)

    def test_max_rule_differs(self) -> None:
        self.assertTrue(close_to_reference(1.125, 1, atol=0.0625, rtol=0.0625))
        self.assertFalse(math.isclose(1.125, 1, abs_tol=0.0625, rel_tol=0.0625))

    def test_decimal_grid(self) -> None:
        tiny = math.ulp(0.0)
        top = float_info.max
        values = (
            -top,
            -1.125,
            -1.0,
            -tiny,
            0.0,
            tiny,
            0.1,
            0.4,
            1.0,
            1.125,
            math.nextafter(1.125, math.inf),
            top,
        )
        budgets = (
            (0.0, 0.0),
            (tiny, 0.0),
            (0.0, tiny),
            (0.0625, 0.0625),
            (0.0, 0.75),
            (top, top),
        )
        with localcontext(Context(prec=2500)):
            for a, b in product(values, repeat=2):
                with self.subTest(actual=a, reference=b):
                    gap = abs(Decimal(a) - Decimal(b))
                    scale = abs(Decimal(b))
                    absolute = float(gap)
                    relative = float(gap / scale) if scale else None
                    if math.isinf(absolute) or (
                        relative is not None and math.isinf(relative)
                    ):
                        with self.assertRaises(OverflowError):
                            errors(a, b)
                    else:
                        self.assertEqual(errors(a, b), (absolute, relative))
                    for fixed, prop in budgets:
                        expected = gap <= Decimal(fixed) + Decimal(prop) * scale
                        self.assertEqual(
                            close_to_reference(a, b, atol=fixed, rtol=prop),
                            expected,
                            (fixed, prop),
                        )

    def test_round_once(self) -> None:
        self.assertEqual(errors(0.1, 0.4), (0.30000000000000004, 0.75))
        self.assertTrue(close_to_reference(0.1, 0.4, atol=0, rtol=0.75))
        self.assertFalse(close_to_reference(0.4, 0.1, atol=0, rtol=0.75))

    def test_conversion_and_tolerances(self) -> None:
        half = Fraction(1, 2**1075)
        for x in (half, -half, 10**400):
            with self.assertRaises(ValueError):
                errors(x, 0)
            with self.assertRaises(ValueError):
                close_to_reference(0, x, atol=0, rtol=0)
        for bad in (
            half,
            -half,
            -1.0,
            math.inf,
            -math.inf,
            math.nan,
            10**400,
            True,
            None,
            "0",
        ):
            exc = (
                TypeError if isinstance(bad, (bool, str)) or bad is None else ValueError
            )
            with self.assertRaises(exc):
                close_to_reference(1, 1, atol=bad, rtol=0)
            with self.assertRaises(exc):
                close_to_reference(1, 1, atol=0, rtol=bad)

    def test_adjacent_budgets(self) -> None:
        for value, expected in (
            (math.nextafter(0.0625, 0), False),
            (0.0625, True),
            (math.nextafter(0.0625, 1), True),
        ):
            self.assertEqual(
                close_to_reference(1.125, 1, atol=value, rtol=0.0625), expected
            )
        self.assertTrue(close_to_reference(101, 100, atol=0, rtol=0.01))
        self.assertFalse(
            close_to_reference(101, 100, atol=0, rtol=math.nextafter(0.01, 0))
        )

    def test_cancellation_and_discount(self) -> None:
        with localcontext(Context(prec=100)):
            x = 1e-12
            reference = float(Decimal(x).exp() - 1)
            self.assertLessEqual(abs(math.expm1(x) - reference), math.ulp(reference))
            self.assertGreater(abs((math.exp(x) - 1) - reference), math.ulp(reference))
            for years in (700, 744, 745, 746):
                discount = float(Decimal(-years).exp())
                actual = math.exp(-years)
                self.assertEqual(actual == 0, years == 746)
                self.assertLessEqual(abs(actual - discount), math.ulp(discount))


if __name__ == "__main__":
    unittest.main()
