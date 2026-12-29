"""Selected Section 21.1 acceptance examples against later implementations."""

import math
import unittest
from fractions import Fraction
from itertools import product
from section_21_03 import present_value
from section_21_06 import solve


class ContractChecks(unittest.TestCase):
    def test_known(self) -> None:
        self.assertEqual(present_value([(100, 1), (200, 2)], 0, "continuous"), 300)
        self.assertEqual(present_value([], 0, "continuous"), 0)
        self.assertEqual(present_value([(100, 1)], 0.25, "effective_annual"), 80)

    def test_independent_powers(self) -> None:
        for flow, n, sign in product(
            (-100.0, -1.0, 0.0, 1.0, 75.0, 100.0), range(12), (-1, 1)
        ):
            with self.subTest(flow=flow, n=n, sign=sign):
                rate = sign * math.log(2)
                expected = math.ldexp(flow, -sign * n)
                for pairs in ([(flow, n)], [(flow / 4, n), (3 * flow / 4, n)]):
                    actual = present_value(pairs, rate, "continuous")
                    self.assertTrue(
                        math.isclose(actual, expected, abs_tol=1e-9, rel_tol=1e-12)
                    )

    def test_rejection(self) -> None:
        tiny = Fraction(1, 2**1075)
        for c, t, r in (
            (100, -tiny, 0.05),
            (tiny, 1, -700),
            (1, 0, tiny),
            (0, -1, 0),
            (1, math.nan, 0),
            (math.inf, 1, 0),
        ):
            with self.assertRaises(ValueError):
                present_value([(c, t)], r, "continuous")
        with self.assertRaises(ValueError):
            present_value([], 0, "unknown")
        with self.assertRaises(OverflowError):
            present_value([(1, 1)], -1000, "continuous")

    def test_negative_payment(self) -> None:
        self.assertLess(
            present_value([(-100, 1)], 0, "continuous"),
            present_value([(-100, 1)], math.log(2), "continuous"),
        )

    def test_allocation(self) -> None:
        result = solve(0.75, 0.5)
        self.assertEqual(result["weights"], (0.625, 0.375))
        self.assertEqual(result["objective"], 1 / 32)
        self.assertTrue(result["diagnostics"]["feasible"])


if __name__ == "__main__":
    unittest.main()
