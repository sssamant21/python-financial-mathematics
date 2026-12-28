"""Independent reference checks for project."""

import math
from decimal import Decimal, Context, localcontext
from fractions import Fraction
from itertools import product, permutations
import unittest
from section_20_09 import value, pending_dossier


def reference(amount: float, rate: float, years: float) -> float:
    """Independent series on the grid, with |rate * years| <= 2."""
    with localcontext(Context(prec=100)):
        x = -Decimal(rate) * Decimal(years)
        if abs(x) > 2:
            raise ValueError("outside the reference grid")
        term = total = Decimal(1)
        for k in range(1, 101):
            term *= x / k
            total += term
        return float(Decimal(amount) * total)


class ProjectChecks(unittest.TestCase):
    def test_zero_rate(self) -> None:
        self.assertEqual(value([(100, 1), (200, 2)], 0), 300)

    def test_known_value(self) -> None:
        self.assertTrue(
            math.isclose(
                value([(100, 1)], math.log(2)), 50, rel_tol=1e-12, abs_tol=1e-9
            )
        )

    def test_time_zero(self) -> None:
        self.assertEqual(value([(75, 0)], 0.2), 75)

    def test_empty(self) -> None:
        self.assertEqual(value([], 0.05), 0)

    def test_signed(self) -> None:
        self.assertEqual(value([(100, 1), (-40, 2)], 0), 60)

    def test_negative_time(self) -> None:
        with self.assertRaises(ValueError):
            value([(100, -1)], 0.05)

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            value([(math.nan, 1)], 0.05)

    def test_bool(self) -> None:
        with self.assertRaises(TypeError):
            value([(True, 1)], 0.05)

    def test_split(self) -> None:
        self.assertTrue(
            math.isclose(
                value([(100, 2)], 0.05),
                value([(40, 2), (60, 2)], 0.05),
                rel_tol=1e-12,
                abs_tol=1e-9,
            )
        )

    def test_permutation(self) -> None:
        flows = [(100, 1), (-40, 2), (75, 3)]
        self.assertTrue(
            math.isclose(
                value(flows, 0.04),
                value(flows[::-1], 0.04),
                rel_tol=1e-12,
                abs_tol=1e-9,
            )
        )

    def test_scaling(self) -> None:
        self.assertTrue(
            math.isclose(
                value([(-200, 1)], 0.05),
                -2 * value([(100, 1)], 0.05),
                rel_tol=1e-12,
                abs_tol=1e-9,
            )
        )

    def test_pending(self) -> None:
        dossier = pending_dossier()
        self.assertEqual(dossier["execution"], "not run")
        self.assertEqual(dossier["approval"], "pending")

    def test_independent_grid(self) -> None:
        for c, r, t in product(
            (-1000.0, -40.0, 0.0, 75.0, 100.0, 1000.0),
            (-0.125, -0.01, 0.0, 0.05, 0.125, 0.25),
            (0.0, 0.5, 2.0, 8.0),
        ):
            with self.subTest(amount=c, rate=r, time=t):
                flows = [(c, t), (-40.0, 2.0), (75.0, 0.0)]
                expected = math.fsum(reference(f, r, y) for f, y in flows)
                self.assertEqual(value(iter(flows), r), expected)
                self.assertEqual(value(reversed(flows), r), expected)

    def test_conditional_monotonicity(self) -> None:
        for amount in (-100.0, 0.0, 100.0):
            for time in (0.0, 1.0, 5.0):
                flows = [(amount, time)]
                low = value(flows, -0.05)
                high = value(flows, 0.05)
                if amount == 0 or time == 0:
                    self.assertEqual(low, high)
                elif amount > 0:
                    self.assertLess(high, low)
                else:
                    self.assertGreater(high, low)
        mixed = [(100.0, 1.0), (-100.0, 2.0)]
        self.assertLess(value(mixed, 0), value(mixed, 0.1))
        self.assertGreater(value(mixed, 1), value(mixed, 2))

    def test_conversion_loss(self) -> None:
        tiny = Fraction(1, 2**1075)
        for f, t, r in (
            (tiny, 1, -700),
            (1, -tiny, 0.05),
            (1, tiny, 0.05),
            (1, 0, tiny),
        ):
            with self.assertRaises(ValueError):
                value([(f, t)], r)
        self.assertEqual(value([(Fraction(1, 2**1074), 0)], 0), math.ulp(0.0))
        self.assertEqual(value([(1, 1)], 1000), 0.0)

    def test_all_fields(self) -> None:
        for bad in (math.nan, math.inf, -math.inf, True, None, "1", 10**400):
            exc = (
                TypeError if isinstance(bad, (bool, str)) or bad is None else ValueError
            )
            with self.assertRaises(exc):
                value([], bad)
            with self.assertRaises(exc):
                value([(bad, 0)], 0)
            with self.assertRaises(exc):
                value([(0, bad)], 0)

    def test_aggregate_and_pairing(self) -> None:
        for order in permutations([(100, 1), (-40, 2), (80, 3)]):
            self.assertTrue(
                math.isclose(value(order, math.log(2)), 50, rel_tol=1e-12, abs_tol=1e-9)
            )
        with self.assertRaises(OverflowError):
            value([(1e308, 0), (1e308, 0)], 0)
        self.assertEqual(value([(1e308, 0), (1e308, 0), (-1e308, 0)], 0), 1e308)

    def test_fresh_template(self) -> None:
        draft = pending_dossier()
        draft["findings"].append("test only")
        fresh = pending_dossier()
        self.assertEqual(fresh["findings"], [])
        self.assertIsNone(fresh["source_commit"])
        self.assertIsNone(fresh["environment"])
        self.assertEqual(fresh["independent_review"], "pending")


if __name__ == "__main__":
    unittest.main()
