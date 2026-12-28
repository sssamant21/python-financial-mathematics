"""Additional evidence for the historical coverage register. Run with Python 3.12."""

import csv
import json
import math
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal as D, localcontext
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
sys.path[:0] = [str(p) for p in sorted(BOOK.glob("chapter-*/code"))]
import section_1_14 as batch
import section_4_05 as inverse
import section_4_07 as logs
import section_4_08 as rates
import section_6_09 as series
import section_10_05 as streams
import section_10_07 as quad
import section_10_09 as engine

FIXTURE = BOOK / "chapter-01/data/section-1.14-cases.json"


class Evidence(unittest.TestCase):
    def test_inventory(self):
        def rows(name):
            with (HERE / name).open(encoding="utf-8") as f:
                return list(csv.DictReader(f))

        passed = {r["path"] for r in rows("runtime.csv") if r["passed"] == "True"}
        sections = {r["section"]: r["checker"] for r in rows("sections.csv")}
        reviews = (HERE.parent / "README.md").read_text(encoding="utf-8")
        self.assertEqual(len(sections), 215)
        for section, checker in sections.items():
            self.assertIn(checker, passed)
            self.assertTrue((BOOK / checker).is_file())
            self.assertIn("## Section " + section + "\n", reviews)
        register = rows("coverage.csv")
        self.assertEqual(
            [r["category"] for r in register], [f"COV-{i:02d}" for i in range(1, 91)]
        )
        for r in register:
            self.assertTrue((BOOK / "validation" / r["historical_map"]).is_file())
            self.assertIn(r["current_disposition"], {"new", "test", "scope", "gate"})
            self.assertTrue(r["assessment"].strip())
            self.assertTrue(set(r["sections"].split()) <= sections.keys())
            self.assertTrue(r["sections"].strip())
        sources = [r["url"] for r in rows("source-screen.csv")]
        self.assertEqual(
            sources, sorted({r["url"].split("#")[0] for r in rows("references.csv")})
        )

    def test_inversion(self):
        with localcontext() as ctx:
            ctx.prec = 100
            for f in (
                math.nextafter(1.0, 0.0),
                math.nextafter(1.0, 2.0),
                1 - 1e-12,
                1 + 1e-12,
            ):
                for n in (1, 12, 360, 10000):
                    r = D.from_float(f).ln() / n
                    for actual, ref in (
                        (
                            inverse.periodic_rate_from_values(1, f, n),
                            float(r.exp() - 1),
                        ),
                        (inverse.continuous_rate_from_values(1, f, n), float(r)),
                    ):
                        self.assertLessEqual(abs(actual - ref), 4 * math.ulp(ref))

    def test_timing_order(self):
        # Unit flow, T=1, continuous discount rate 1. Left and right have opposite bias.
        truth = -math.expm1(-1)
        for offset in (0, 0.5, 1):
            errors = []
            for n in (64, 128, 256):
                pv = engine.discrete_pv(
                    [((i + offset) / n, 1 / n) for i in range(n)], engine.Curve(1)
                )
                errors.append(pv - truth)
            for a, b in zip(errors, errors[1:]):
                self.assertAlmostEqual(a / b, 4 if offset == 0.5 else 2, delta=0.01)
            self.assertEqual(errors[-1] > 0, offset == 0)

    def test_engine_report(self):
        rep = engine.assessment()
        self.assertEqual(
            json.dumps(rep, allow_nan=False),
            json.dumps(engine.assessment(), allow_nan=False),
        )
        self.assertEqual(rep["units"], "currency; rates 1/year")
        self.assertEqual(rep["parallel_shift_derivative_units"], "currency*years")
        self.assertEqual(
            (rep["horizon_years"], rep["simpson_panels"], rep["parallel_shift_bump"]),
            (4, 512, 0.0001),
        )
        self.assertFalse(
            rep["runtime_certified"] or rep["independent_review_completed"]
        )
        self.assertEqual(len(rep["assumptions"]), 4)
        self.assertIn("no horizon filtering", rep["discrete_timing_policy"])
        flat = rep["flat_numeric"]
        diff = abs(flat["total"] - rep["flat_analytic_total"])
        self.assertEqual(rep["flat_absolute_reconciliation"], diff)
        self.assertEqual(rep["flat_reconciliation_tolerance"], 1e-6)
        self.assertTrue(diff < 1e-6 and rep["flat_reconciliation_within_tolerance"])
        a = rep["affine_refinement"]
        self.assertEqual((a["fine_panels"], a["coarse_panels"]), (512, 256))
        self.assertEqual(a["fine_total"], rep["affine_numeric"]["total"])
        self.assertEqual(
            a["absolute_difference"], abs(a["fine_total"] - a["coarse_total"])
        )
        self.assertEqual(a["estimated_fine_error"], a["absolute_difference"] / 15)
        self.assertIs(a["error_estimate_certified"], False)
        self.assertLess(rep["flat_parallel_rate_derivative"], 0)
        for t in (0, 4):
            result = engine.portfolio_pv(
                [engine.Stream("constant", -10)], [(5, 3)], engine.Curve(0), t
            )
            self.assertEqual(
                result,
                dict(continuous_components=[-10 * t], discrete=3, total=3 - 10 * t),
            )

    def test_file_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "input.json"
            payload = FIXTURE.read_bytes().ljust(1_000_000)
            p.write_bytes(payload)
            self.assertEqual(batch.load_document(p), batch.load_document(FIXTURE))
            p.write_bytes(payload + b" ")
            with self.assertRaisesRegex(ValueError, "1,000,000"):
                batch.load_document(p)

    def test_batch_contract(self):
        original = batch.load_document(FIXTURE)["cases"][0]
        cases = [
            dict(
                original,
                id=str(i),
                inputs=dict(original["inputs"], rate=0, periods=120),
                observed=100,
            )
            for i in range(100)
        ]
        checks = dict.fromkeys(
            (
                "formula_agreement",
                "recurrence_agreement",
                "round_trip",
                "nonnegative",
                "direction_bound",
            ),
            True,
        )
        for n in (1, 100):
            rows = [
                dict(
                    id=c["id"],
                    submitted=c,
                    status="PASS",
                    checks=checks,
                    error=None,
                    details=dict(
                        candidate="100",
                        reference="100",
                        discrepancy="0",
                        checks=checks,
                        passed=True,
                    ),
                )
                for c in cases[:n]
            ]
            self.assertEqual(
                batch.run_batch(dict(schema_version=1, cases=cases[:n])),
                dict(
                    schema_version=1,
                    comparison="exact rational",
                    scope="declared cases and registered models only",
                    counts=dict(PASS=n, FAIL=0, INVALID=0),
                    success=True,
                    cases=rows,
                ),
            )
        for bad in ([], cases + [original]):
            with self.assertRaisesRegex(ValueError, "1 to 100"):
                batch.run_batch(dict(schema_version=1, cases=bad))
        cases[0]["inputs"]["periods"] = 121
        self.assertEqual(batch.evaluate_case(cases[0])["status"], "INVALID")

    def test_walkthrough(self):
        doc = batch.load_document(FIXTURE)
        rows = doc["cases"]
        rows[1]["observed"] = 121
        self.assertEqual(
            batch.run_batch(doc)["counts"], dict(PASS=5, FAIL=1, INVALID=2)
        )
        rows[4]["inputs"]["convention"] = "ACT/365F"
        self.assertEqual(batch.evaluate_case(rows[4])["status"], "FAIL")
        rows[4]["observed"] = "3600/73"
        rows[6]["inputs"].update(target=700, transfer=500)
        rows[6]["observed"] = dict(fee=10, source_after=490, destination_after=700)
        rows[2]["inputs"]["rate"] = 10
        self.assertEqual(
            batch.run_batch(doc)["counts"], dict(PASS=8, FAIL=0, INVALID=0)
        )

    def test_log_range(self):
        self.assertTrue(math.isinf(1e200 * 1e200))
        with localcontext() as ctx:
            ctx.prec = 80
            ref = float(2 * (1 + D.from_float(1e200)).ln())
        self.assertLessEqual(
            abs(logs.cumulative_log_change([1e200] * 2) - ref), 2 * math.ulp(ref)
        )

    def test_joint_differential(self):
        # P=100+h, F=130-2h, T=3+h/4. Halving h quarters the linearization error.
        with localcontext() as ctx:
            ctx.prec = 80
            r = D("1.3").ln() / 3
            slope = (-D(2) / 130 - D(1) / 100 - r / 4) / 3
            errors = []
            for h in (D("0.125"), D("0.0625"), D("0.03125")):
                p, f, t = 100 + h, 130 - 2 * h, 3 + h / 4
                exact = (f / p).ln() / t
                computed = rates.implied_continuous_rate(float(p), float(f), float(t))
                self.assertLessEqual(
                    abs(computed - float(exact)), 4 * math.ulp(float(exact))
                )
                errors.append(abs(exact - r - h * slope))
            for a, b in zip(errors, errors[1:]):
                self.assertTrue(D("3.9") < a / b < D("4.1"))

    def test_failed_reconciliation(self):
        for kind in ("pv", "fv"):
            original = series.direct_sum

            def wrong(*args):
                return original(*args) + int(args[4] == kind)

            with patch.object(series, "direct_sum", wrong):
                with self.assertRaisesRegex(AssertionError, kind + " formula"):
                    series.verify(100, 0, 0, 3)
        with patch.object(series, "direct_sum", side_effect=[300, 301]), patch.object(
            series, "closed_form", side_effect=[300, 301]
        ):
            with self.assertRaisesRegex(AssertionError, "PV/FV"):
                series.verify(100, 0, 0, 3)

    def test_order(self):
        for method, ratio in (("simpson", 16), ("trapezoid", 4), ("midpoint", 4)):
            rows = quad.refinement(lambda x: x**4, 0, 1, method, [8, 16, 32, 48])
            self.assertEqual([r["n"] for r in rows], [8, 16, 32, 48])
            for row in (rows[0], rows[-1]):
                self.assertNotIn("estimated_fine_error", row)
            for old, new in zip(rows, rows[1:3]):
                a, b = old["estimate"], new["estimate"]
                self.assertAlmostEqual(abs((a - 0.2) / (b - 0.2)), ratio, delta=0.03)
                self.assertAlmostEqual(
                    new["estimated_fine_error"], abs(a - b) / (ratio - 1), delta=1e-16
                )
                self.assertAlmostEqual(
                    new["estimated_fine_error"] / abs(b - 0.2), 1, delta=0.005
                )

    def test_moments(self):
        # Integrate the exponential series term by term for the first two moments.
        with localcontext() as ctx:
            ctx.prec = 80
            for r in (-0.125, 0.0, 1e-12, 0.125):
                m0, m1 = [
                    (
                        sum(
                            (-D.from_float(r) * 3) ** k
                            * 3 ** (j + 1)
                            / (math.factorial(k) * (k + j + 1))
                            for k in range(60)
                        )
                        if r
                        else D(3 ** (j + 1)) / (j + 1)
                    )
                    for j in (0, 1)
                ]
                self.assertTrue(
                    math.isclose(
                        streams.linear_pv(5, -1, r, 3),
                        float(5 * m0 - m1),
                        rel_tol=2e-14,
                    )
                )
                self.assertTrue(
                    math.isclose(
                        streams.growing_pv_rate_derivative(5, 0, r, 3),
                        float(-5 * m1),
                        rel_tol=2e-14,
                    )
                )

    def test_artwork(self):
        root = ET.parse(BOOK / "chapter-03/graph-3-02.svg").getroot()
        for e in root.iter():
            self.assertFalse(any(k.endswith("href") for k in e.attrib))
        circles = root.findall(".//{*}circle[@r='9']")
        boxes = root.findall(".//{*}rect[@width='10']")
        diamonds = root.findall(".//{*}path[@fill='#006659']")
        # The first marker of each kind belongs to the legend.
        circles, boxes, diamonds = circles[1:], boxes[1:], diamonds[1:]
        self.assertEqual(list(map(len, (circles, boxes, diamonds))), [7] * 3)
        for q, (c, b, d) in enumerate(zip(circles, boxes, diamonds)):
            x = 100 * (q + 1)
            self.assertEqual(
                (float(c.get("cx")), float(c.get("cy"))), (x, 380 - 1.7 * 25 * q)
            )
            self.assertEqual(
                (float(b.get("x")) + 5, float(b.get("y")) + 5),
                (x, 380 - 1.7 * (40 + 15 * q)),
            )
            self.assertEqual(d.get("d"), f"M{x} {372-1.7*(10*q-40)} l8 8 -8 8 -8 -8Z")


if __name__ == "__main__":
    unittest.main()
