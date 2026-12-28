"""Reference checks for continuous-time scenario."""

from fractions import Fraction
from decimal import localcontext, Inexact
from itertools import product
import json
import math
import unittest
from section_21_07 import transition, scenario_report


class ScenarioChecks(unittest.TestCase):
    def test_zero_rate(self) -> None:
        self.assertEqual(transition(1000, 0, 200, 3), 1600)

    def test_subnormal_rate_limit(self) -> None:
        self.assertEqual(transition(0, 5e-324, 100, 0.5), 50)

    def test_zero_time(self) -> None:
        self.assertEqual(transition(100, 0.1, 10, 0), 100)

    def test_double(self) -> None:
        self.assertAlmostEqual(transition(1000, math.log(2), 0, 1), 2000)

    def test_withdrawal(self) -> None:
        self.assertEqual(transition(100, 0, -60, 2), -20)

    def test_zero_crossing(self) -> None:
        self.assertAlmostEqual(transition(120, 0, -40, 3), 0)

    def test_zero_flow_zero_rate(self) -> None:
        self.assertEqual(transition(100, 0, 0, 5), 100)

    def test_composition(self) -> None:
        first = transition(1000, 0.04, 200, 2)
        self.assertTrue(
            math.isclose(
                transition(first, 0.04, 200, 3),
                transition(1000, 0.04, 200, 5),
                rel_tol=1e-12,
            )
        )

    def test_negative_time(self) -> None:
        with self.assertRaises(ValueError):
            transition(1, 0, 0, -1)

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            transition(math.nan, 0, 0, 1)

    def test_boolean(self) -> None:
        with self.assertRaises(TypeError):
            transition(True, 0, 0, 1)

    def test_overflow(self) -> None:
        with self.assertRaises(OverflowError):
            transition(1, 1000, 0, 1)

    def test_pending(self) -> None:
        report = scenario_report(100, 0, 0, 1)
        self.assertEqual(report["model_version"], "section-21.7-v1")
        self.assertEqual(len(report["numerical_limitations"]), 3)
        self.assertEqual(report["validation_execution"], "not run")
        self.assertEqual(report["approval"], "pending")

    def test_ode_series(self) -> None:
        # Recursively obtain coefficients from the differential equation.
        for initial, rate, flow, years in product(
            (-100, 0, 1000), (-0.5, -0.03125, 0.0, 0.03125, 0.5), (-60, 200), (0.5, 2.0)
        ):
            r, t = Fraction(rate), Fraction(years)
            term = (r * initial + flow) * t
            total = Fraction(initial)
            for n in range(1, 49):
                total += term
                term *= r * t / (n + 1)
            # |rt| <= 1, so after term 49 each ratio is at most 1/50.
            bound = 2 * abs(term)
            self.assertEqual(float(total - bound), float(total + bound))
            self.assertEqual(
                transition(initial, rate, flow, years),
                float(total),
                (initial, rate, flow, years),
            )

    def test_tiny_inputs(self) -> None:
        tiny = Fraction(1, 2**1075)
        with self.assertRaises(ValueError):
            transition(100, 0, 10, -tiny)
        with self.assertRaises(ValueError):
            scenario_report(100, tiny, 0, 1)
        with self.assertRaises(ValueError):
            transition(0, 0, tiny, 1e308)

    def test_extreme_equilibrium(self) -> None:
        self.assertEqual(transition(2, 5000, -10000, 1), 2)
        self.assertEqual(transition(3, -5000, 10000, 1), 2)
        with self.assertRaises(OverflowError):
            transition(3, 5000, -10000, 1)

    def test_negative_limit_midpoint(self) -> None:
        tiny = math.ulp(0.0)
        self.assertEqual(transition(1, -2, tiny, 2500), tiny)
        self.assertEqual(transition(0, -2, tiny, 2500), 0)
        self.assertEqual(math.copysign(1, transition(-1, -5000, 0, 1)), -1)

    def test_context_isolation(self) -> None:
        expected = transition(1000, 0.04, 200, 3)
        with localcontext() as ctx:
            ctx.prec = 3
            ctx.traps[Inexact] = True
            self.assertEqual(transition(1000, 0.04, 200, 3), expected)

    def test_two_reports(self) -> None:
        base = scenario_report(1000, 0, 200, 3)
        growth = scenario_report(1000, 0.04, 200, 3)
        rows = json.loads(json.dumps([base, growth], allow_nan=False))
        self.assertEqual(rows[0]["ending_balance"], 1600)
        self.assertAlmostEqual(rows[1]["ending_balance"], 1764.981109476254, places=10)
        self.assertEqual([row["inputs"]["rate"] for row in rows], [0, 0.04])
        for row in rows:
            self.assertIn("continuously compounded", row["units"]["rate_convention"])
            self.assertIn("withdrawals", row["units"]["flow_convention"])
            self.assertEqual(row["units"]["flow"], "currency per year")
            self.assertIn("negative balances allowed", row["boundary_policy"])
            self.assertEqual(row["independent_review"], "pending")

    def test_converted_inputs(self) -> None:
        report = scenario_report(2**53 + 1, 0, Fraction(1, 3), 0)
        self.assertEqual(report["inputs"]["initial"], 2**53)
        self.assertEqual(report["inputs"]["flow"], 1 / 3)
        self.assertEqual(report["ending_balance"], 2**53)

    def test_large_exponent_finite_result(self) -> None:
        self.assertTrue(
            math.isclose(
                transition(math.ulp(0.0), 1000, 0, 1),
                math.exp(1000 - 1074 * math.log(2)),
                rel_tol=2e-13,
            )
        )


if __name__ == "__main__":
    unittest.main()
