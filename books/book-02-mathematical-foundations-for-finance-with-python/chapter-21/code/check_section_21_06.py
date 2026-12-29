"""Reference checks for the constrained example."""

from fractions import Fraction
import math
import unittest
from section_21_06 import solve, diagnostics, objective


class OptimizationChecks(unittest.TestCase):
    def test_interior(self) -> None:
        w = solve(0.7, 0.2)["weights"]
        self.assertAlmostEqual(w[0], 0.75)
        self.assertAlmostEqual(w[1], 0.25)

    def test_objective(self) -> None:
        self.assertAlmostEqual(solve(0.7, 0.2)["objective"], 0.005)

    def test_upper_boundary(self) -> None:
        self.assertEqual(solve(2, 0)["weights"], (1, 0))

    def test_lower_boundary(self) -> None:
        self.assertEqual(solve(0, 2)["weights"], (0, 1))

    def test_target_feasible(self) -> None:
        self.assertAlmostEqual(solve(0.4, 0.6)["objective"], 0)

    def test_feasible(self) -> None:
        self.assertTrue(diagnostics(0.5, 0.5)["feasible"])

    def test_equality_violation(self) -> None:
        self.assertFalse(diagnostics(0.4, 0.5)["feasible"])

    def test_long_only_violation(self) -> None:
        self.assertAlmostEqual(diagnostics(1.2, -0.2)["long_only_violation"], 0.2)

    def test_nonoptimal(self) -> None:
        self.assertGreater(objective(0.5, 0.5, 0.7, 0.2), solve(0.7, 0.2)["objective"])

    def test_negative_tolerance(self) -> None:
        with self.assertRaises(ValueError):
            diagnostics(0.5, 0.5, -1)

    def test_nonfinite(self) -> None:
        with self.assertRaises(ValueError):
            solve(math.nan, 0.2)

    def test_boolean(self) -> None:
        with self.assertRaises(TypeError):
            solve(True, 0.2)

    def test_overflow(self) -> None:
        with self.assertRaises(OverflowError):
            objective(0, 1, 1e308, 0)

    def test_exhaustive_grid(self) -> None:
        # Eighth-unit targets put every continuous optimum on the sixteenth grid.
        # Compare integer costs in units of 1/256 without calling objective().
        for i in range(-8, 17):
            for j in range(-8, 17):
                costs = [(k - 2 * i) ** 2 + (16 - k - 2 * j) ** 2 for k in range(17)]
                best = min(costs)
                k = costs.index(best)
                result = solve(i / 8, j / 8, 0)
                self.assertEqual(result["weights"], (k / 16, 1 - k / 16), (i, j))
                self.assertEqual(result["objective"], best / 256, (i, j))
                self.assertTrue(result["diagnostics"]["feasible"])

    def test_exact_residual(self) -> None:
        result = solve(0.1, 0.2, 0)
        self.assertEqual(result["diagnostics"]["equality_residual"], 2.0**-54)
        self.assertFalse(result["diagnostics"]["feasible"])
        self.assertTrue(solve(0.1, 0.2, 2.0**-54)["diagnostics"]["feasible"])
        r = diagnostics(2, 2.0**-54, 1)
        self.assertEqual(r["equality_residual"], 1)
        self.assertFalse(r["feasible"])

    def test_long_only_boundary(self) -> None:
        t = 2.0**-40
        self.assertTrue(diagnostics(-t, 1 + t, t)["feasible"])
        self.assertFalse(diagnostics(-t, 1 + t, math.nextafter(t, 0))["feasible"])

    def test_invalid_tolerances(self) -> None:
        for t in (math.inf, -math.inf, math.nan, -Fraction(1, 2**1075)):
            with self.assertRaises(ValueError):
                solve(0.5, 0.5, t)
            with self.assertRaises(ValueError):
                diagnostics(0.5, 0.5, t)
        with self.assertRaises(TypeError):
            solve(0.5, 0.5, False)

    def test_tiny_target(self) -> None:
        with self.assertRaises(ValueError):
            solve(Fraction(1, 2**1075), 1)

    def test_weight_underflow(self) -> None:
        for a, b in [(math.ulp(0.0), 1.0), (1.0, math.ulp(0.0))]:
            with self.assertRaisesRegex(OverflowError, "weight"):
                solve(a, b)

    def test_objective_range(self) -> None:
        with self.assertRaisesRegex(OverflowError, "objective"):
            objective(0, 1, 1e-200, 1)
        self.assertEqual(objective(0, 1, 2.0**-537, 1), math.ulp(0.0))
        with self.assertRaises(OverflowError):
            diagnostics(1e308, 1e308)

    def test_common_shift(self) -> None:
        self.assertEqual(solve(1e100, 1e100)["weights"], (0.5, 0.5))
        self.assertEqual(solve(2.75, 2.25)["weights"], solve(0.75, 0.25)["weights"])


if __name__ == "__main__":
    unittest.main()
