"""Interface catalog reference checks."""

import unittest
from itertools import product
from section_21_02 import (
    implemented_catalog,
    interface_catalog,
    missing_contract_fields,
)


class InterfaceChecks(unittest.TestCase):
    def test_module_count(self) -> None:
        self.assertEqual(len(interface_catalog()), 6)

    def test_cash_flow(self) -> None:
        self.assertIn("cash_flow", interface_catalog())

    def test_sensitivity(self) -> None:
        self.assertIn("sensitivity", interface_catalog())

    def test_linear_algebra(self) -> None:
        self.assertIn("linear_algebra", interface_catalog())

    def test_optimization(self) -> None:
        self.assertIn("optimization", interface_catalog())

    def test_continuous_time(self) -> None:
        self.assertIn("continuous_time", interface_catalog())

    def test_reporting(self) -> None:
        self.assertIn("reporting", interface_catalog())

    def test_complete_entries(self) -> None:
        for name, entry in interface_catalog().items():
            with self.subTest(name=name):
                self.assertEqual(missing_contract_fields(entry), [])

    def test_missing(self) -> None:
        self.assertEqual(missing_contract_fields({}), ["inputs", "output", "errors"])

    def test_blank(self) -> None:
        self.assertIn(
            "inputs",
            missing_contract_fields({"inputs": "  ", "output": "x", "errors": "y"}),
        )

    def test_type(self) -> None:
        with self.assertRaises(TypeError):
            missing_contract_fields([])

    def test_independent_copy(self) -> None:
        a, b = interface_catalog(), interface_catalog()
        a["cash_flow"]["output"] = "changed"
        self.assertNotEqual(a["cash_flow"]["output"], b["cash_flow"]["output"])

    def test_contract_combinations(self) -> None:
        fields = ("inputs", "output", "errors")
        for states in product(("absent", "blank", "wrong", "valid"), repeat=3):
            entry = {
                k: {"blank": "  ", "wrong": False, "valid": "description"}[v]
                for k, v in zip(fields, states)
                if v != "absent"
            }
            expected = [k for k, v in zip(fields, states) if v != "valid"]
            with self.subTest(states=states):
                self.assertEqual(missing_contract_fields(entry), expected)

    def test_inventory(self) -> None:
        areas = implemented_catalog()
        self.assertEqual(set(areas), set(interface_catalog()))
        keys = [
            (e["module"], e["name"]) for a in areas.values() for e in a["callables"]
        ]
        self.assertEqual(len(keys), 12)
        self.assertEqual(len(set(keys)), 12)
        for name, area in areas.items():
            self.assertTrue(area["limits"], name)
            self.assertTrue(area["callables"], name)
            for item in area["callables"]:
                self.assertEqual(len(item["fields"]), len(set(item["fields"])))

    def test_nested_copy(self) -> None:
        a = implemented_catalog()
        a["reporting"]["callables"][0]["fields"].clear()
        self.assertIn(
            "approval", implemented_catalog()["reporting"]["callables"][0]["fields"]
        )


if __name__ == "__main__":
    unittest.main()
