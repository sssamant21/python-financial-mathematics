"""Chapter 20 assessment against the Section 20.9 valuation function."""

import math
import unittest
from itertools import permutations, product

from section_20_09 import value


class ExerciseChecks(unittest.TestCase):
    def check_pv(self, actual: float, expected: float) -> None:
        self.assertTrue(math.isfinite(actual))
        self.assertTrue(
            math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-9),
            (actual, expected),
        )

    def test_zero_rate(self) -> None:
        self.assertEqual(value([(100, 2)], 0), 100)
        self.assertEqual(value([(100, 1), (-40, 2)], 0), 60)

    def test_zero_time(self) -> None:
        for rate in (-0.05, 0.0, 0.1):
            self.assertEqual(value([(75, 0)], rate), 75)
            # At the first binary64 time above zero the change rounds away.
            self.assertEqual(value([(75, math.nextafter(0.0, math.inf))], rate), 75)

    def test_half(self) -> None:
        self.check_pv(value([(100, 1)], math.log(2)), 50)
        # Rates of +/- log(2) give dyadic factors for integer times.
        for c, n, sign in product(
            (-100.0, -1.0, 0.0, 1.0, 75.0, 100.0), range(12), (-1, 1)
        ):
            with self.subTest(amount=c, years=n, sign=sign):
                self.check_pv(
                    value([(c, n)], sign * math.log(2)), math.ldexp(c, -sign * n)
                )

    def test_empty(self) -> None:
        self.assertEqual(value([], 0.05), 0)
        with self.assertRaises(ValueError):
            value([], math.nan)

    def test_negative_time(self) -> None:
        for t in (-1.0, math.nextafter(0.0, -math.inf)):
            with self.assertRaises(ValueError):
                value([(1, t)], 0)

    def test_nan(self) -> None:
        for bad in (math.nan, math.inf, -math.inf):
            with self.assertRaises(ValueError):
                value([(bad, 1)], 0.05)
            with self.assertRaises(ValueError):
                value([(1, bad)], 0.05)
            with self.assertRaises(ValueError):
                value([(1, 0)], bad)

    def test_split(self) -> None:
        self.check_pv(value([(40, 2), (60, 2)], 0.05), value([(100, 2)], 0.05))
        r = math.log(2)
        self.check_pv(value([(40, 2), (60, 2)], r), 25)
        self.check_pv(value([(40, 1), (60, 2)], r), 35)

    def test_permutation(self) -> None:
        for order in permutations([(100, 1), (-40, 2), (80, 3)]):
            self.check_pv(value(order, math.log(2)), 50)

    def test_scaling(self) -> None:
        flows = [(100, 1), (-40, 2)]
        source = value(flows, 0.05)
        for factor in (-2.0, 0.0, 3.0):
            self.check_pv(
                value([(factor * c, t) for c, t in flows], 0.05), factor * source
            )

    def test_positive_monotonic(self) -> None:
        self.assertLess(value([(100, 1)], 0.1), value([(100, 1)], 0.05))
        self.assertEqual(value([(0, 1)], 0.1), 0)

    def test_negative_monotonic(self) -> None:
        self.assertGreater(value([(-100, 1)], 0.1), value([(-100, 1)], 0.05))

    def test_known_effective_discount(self) -> None:
        # The project expects a continuous rate. The oracle discounts by 5/4.
        self.check_pv(value([(100, 1)], math.log1p(0.25)), 80)


if __name__ == "__main__":
    unittest.main()
