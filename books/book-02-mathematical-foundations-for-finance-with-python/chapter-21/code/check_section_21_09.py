"""Independent scenario benchmarks; runtime validation pending."""
import unittest
import math
import json
from copy import deepcopy
from unittest.mock import patch
from section_21_09 import (build_report, validate_report_envelope,
                           validate_component_contracts, validate_component_values,
                           validate_component_semantics, migrate_report)

class IntegratedChecks(unittest.TestCase):
    def test_finite_difference(self):
        sensitivity=build_report()["sensitivity"]
        self.assertEqual(sensitivity["inputs"],{"amount":100,"rate":0,"years":2})
        diagnostic=sensitivity["finite_difference"]
        self.assertEqual(diagnostic["method"],"centered first derivative")
        self.assertEqual(diagnostic["step"],1e-5)
        # Independent exponential quotient: -100*sinh(2h)/h.
        expected=-100*math.sinh(2e-5)/1e-5
        self.assertAlmostEqual(diagnostic["estimate"],expected,places=8)
        self.assertAlmostEqual(diagnostic["estimate"],-200,places=6)
        self.assertAlmostEqual(diagnostic["signed_error"],expected+200,places=8)
        self.assertEqual(diagnostic["absolute_error"],abs(diagnostic["signed_error"]))
        self.assertEqual(diagnostic["units"],"currency per decimal-rate unit")

    def test_json_contract(self):
        report=build_report()
        required={"purpose","report_schema_version","component_conventions","component_model_identity","serialization_contract","schema_compatibility_policy","nested_contract_policy","nested_value_policy","cross_field_policy","schema_migration_policy","evidence_provenance","component_io_contracts","component_value_contracts","component_error_contracts","component_benchmarks","benchmark_comparison_policy","component_methods","component_exclusions","component_assumptions","component_units","diagnostic_policy",
                  "cash_flow","sensitivity","replication","allocation",
                  "account","limitations","validation_execution","independent_review","approval"}
        self.assertTrue(required.issubset(report))
        encoded=json.dumps(report,sort_keys=True,allow_nan=False)
        self.assertEqual(encoded,json.dumps(build_report(),sort_keys=True,allow_nan=False))
        decoded=json.loads(encoded)
        self.assertEqual(decoded["sensitivity"]["first_second"],[-200,400])
        self.assertEqual(decoded["replication"]["inputs"]["target"],[3,5])
        self.assertEqual(decoded["report_schema_version"],"section-21.9-v1")
        self.assertEqual(decoded["component_conventions"]["cash_flow_rate"],"continuous annual rate")
        self.assertIn("external revision-linked",decoded["evidence_provenance"])
        contracts=decoded["component_io_contracts"]
        self.assertEqual(set(contracts),{"cash_flow","sensitivity","replication","allocation","account"})
        for component in contracts.values():
            self.assertTrue(component["required_inputs"])
            self.assertTrue(component["required_outputs"])
        self.assertEqual(contracts["replication"]["required_outputs"],
                         ["solution","residual","normalized_determinant","screening_threshold"])
        errors=decoded["component_error_contracts"]
        self.assertEqual(set(errors),{"cash_flow","sensitivity","replication","allocation","account"})
        self.assertTrue(all(errors[name] for name in errors))
        self.assertTrue(any("unsupported rate convention" in item for item in errors["cash_flow"]))
        self.assertTrue(any("determinant below threshold" in item for item in errors["replication"]))
        self.assertTrue(any("negative horizon" in item for item in errors["account"]))
        benchmarks=decoded["component_benchmarks"]
        self.assertEqual(set(benchmarks),{"cash_flow","sensitivity","replication","allocation","account"})
        self.assertEqual(benchmarks["cash_flow"]["expected_value"],50)
        self.assertEqual(benchmarks["sensitivity"]["expected_first_second"],[-200,400])
        self.assertEqual(benchmarks["replication"]["expected_solution"],[1,2])
        self.assertEqual(benchmarks["allocation"]["expected_objective"],{"numerator":1,"denominator":200})
        self.assertEqual(benchmarks["account"]["expected_ending_balance"],1600)
        comparisons=decoded["benchmark_comparison_policy"]
        self.assertEqual(set(comparisons),{"cash_flow","sensitivity","replication","allocation","account"})
        self.assertEqual(comparisons["cash_flow"]["absolute_tolerance"],0)
        self.assertIsNone(comparisons["sensitivity"]["finite_difference"]["acceptance_gate"])
        self.assertEqual(comparisons["allocation"]["objective"]["absolute_tolerance"],1e-15)
        self.assertIn("exact zero",comparisons["replication"]["residual"])
        identities=decoded["component_model_identity"]
        self.assertEqual(set(identities),{"cash_flow","sensitivity","replication","allocation","account"})
        self.assertEqual(identities["cash_flow"]["module"],"section_21_03")
        self.assertEqual(identities["sensitivity"]["callables"],["derivatives","central_difference"])
        self.assertEqual(identities["account"]["interface_version"],"21.7-v1")
        serialization=decoded["serialization_contract"]
        self.assertEqual(serialization["format"],"JSON")
        self.assertEqual(serialization["key_order"],"lexicographic")
        self.assertFalse(serialization["allow_nonfinite"])
        self.assertEqual(serialization["stdout_documents"],1)
        compatibility=decoded["schema_compatibility_policy"]
        self.assertEqual(compatibility["consumer_rule"],"exact report_schema_version match")
        self.assertEqual(compatibility["additional_fields"],"allowed")
        self.assertTrue(validate_report_envelope(report))
        missing=dict(report);missing.pop("cash_flow")
        with self.assertRaisesRegex(ValueError,"missing required"):
            validate_report_envelope(missing)
        wrong=dict(report,report_schema_version="section-21.9-v2")
        with self.assertRaisesRegex(ValueError,"version mismatch"):
            validate_report_envelope(wrong)
        invalid=dict(report,approval="self-approved")
        with self.assertRaisesRegex(ValueError,"unsupported approval"):
            validate_report_envelope(invalid)
        additive=dict(report,new_optional_field=True)
        self.assertTrue(validate_report_envelope(additive))
        nested=decoded["nested_contract_policy"]
        self.assertEqual(nested["components"],["cash_flow","sensitivity","replication","allocation","account"])
        self.assertEqual(nested["additional_component_fields"],"allowed")
        self.assertTrue(validate_component_contracts(report))
        missing_output=deepcopy(report);missing_output["cash_flow"].pop("value")
        with self.assertRaisesRegex(ValueError,"cash_flow missing required outputs"):
            validate_component_contracts(missing_output)
        missing_input=deepcopy(report);missing_input["account"]["inputs"].pop("flow")
        with self.assertRaisesRegex(ValueError,"account missing required inputs"):
            validate_component_contracts(missing_input)
        nested_additive=deepcopy(report);nested_additive["allocation"]["optional_diagnostic"]=True
        self.assertTrue(validate_component_contracts(nested_additive))
        value_policy=decoded["nested_value_policy"]
        self.assertEqual(value_policy["number_policy"],"finite real; booleans excluded")
        self.assertEqual(set(decoded["component_value_contracts"]),
                         {"cash_flow","sensitivity","replication","allocation","account"})
        self.assertTrue(validate_component_values(report))
        invalid_value=deepcopy(report);invalid_value["cash_flow"]["inputs"]["amount"]=True
        with self.assertRaisesRegex(ValueError,"cash_flow.inputs.amount"):
            validate_component_values(invalid_value)
        self.assertEqual(decoded["cross_field_policy"]["oracle_basis"],
                         "recompute from recorded represented inputs")
        self.assertTrue(validate_component_semantics(report))
        inconsistent=deepcopy(report);inconsistent["replication"]["residual"]=(1.0,0.0)
        with self.assertRaisesRegex(ValueError,"replication cross-field mismatch"):
            validate_component_semantics(inconsistent)
        legacy=deepcopy(report);legacy["report_schema_version"]="section-21.9-v0"
        legacy["review_status"]=legacy.pop("independent_review")
        legacy["release_approval"]=legacy.pop("approval")
        migrated=migrate_report(legacy)
        self.assertEqual(migrated["report_schema_version"],"section-21.9-v1")
        self.assertEqual(migrated["migration_provenance"]["source_version"],"section-21.9-v0")
        self.assertEqual(migrated["independent_review"],"pending")
        methods=decoded["component_methods"]
        self.assertEqual(len(methods),5)
        self.assertIn("exp(-continuous_rate",methods["cash_flow"])
        self.assertEqual(len(methods["sensitivity"]["analytic"]),2)
        self.assertIn("2x2",methods["replication"])
        self.assertIn("closed-form projection",methods["allocation"])
        self.assertIn("zero-rate branch",methods["account"])
        exclusions=decoded["component_exclusions"]
        self.assertEqual(len(exclusions),5)
        self.assertIn("currency conversion",exclusions["cash_flow"])
        self.assertIn("numerical second-derivative diagnostic",exclusions["sensitivity"])
        self.assertIn("general-rank solver",exclusions["replication"])
        self.assertIn("economic suitability conclusion",exclusions["allocation"])
        self.assertIn("jumps and depletion intervention",exclusions["account"])
        assumptions=decoded["component_assumptions"]
        self.assertEqual(len(assumptions),5)
        self.assertIn("continuous annual rate",assumptions["cash_flow"][1])
        self.assertIn("nonsingular",assumptions["replication"][1])
        self.assertIn("long-only",assumptions["allocation"][1])
        self.assertIn("no intervening jumps",assumptions["account"][1])
        units=decoded["component_units"]
        self.assertEqual(units["cash_flow"]["value"],"currency")
        self.assertEqual(units["sensitivity"]["second"],"currency per squared decimal-rate unit")
        self.assertEqual(units["replication"]["solution"],"position units")
        self.assertEqual(units["allocation"]["weights"],"dimensionless")
        self.assertEqual(units["account"]["flow"],"currency per year")
        policy=decoded["diagnostic_policy"]
        self.assertEqual(policy["sensitivity"]["step"],1e-5)
        self.assertIsNone(policy["sensitivity"]["acceptance_gate"])
        self.assertEqual(policy["replication"]["screening_threshold"],1e-12)
        self.assertEqual(policy["allocation"]["feasibility_tolerance"],1e-12)
        self.assertIsNone(policy["account"]["acceptance_gate"])

    def test_numerical_failure_propagates(self):
        with patch("section_21_09.present_value",side_effect=OverflowError("reference failure")):
            with self.assertRaisesRegex(OverflowError,"reference failure"):
                build_report()

    def test_sensitivity_failure_propagates(self):
        with patch("section_21_09.central_difference",side_effect=ValueError("invalid step")):
            with self.assertRaisesRegex(ValueError,"invalid step"):
                build_report()

    def test_cash_flow(self): self.assertAlmostEqual(build_report()["cash_flow"]["value"], 50)
    def test_first_derivative(self): self.assertAlmostEqual(build_report()["sensitivity"]["first_second"][0], -200)
    def test_second_derivative(self): self.assertAlmostEqual(build_report()["sensitivity"]["first_second"][1], 400)
    def test_replication_x1(self): self.assertAlmostEqual(build_report()["replication"]["solution"][0], 1)
    def test_replication_x2(self): self.assertAlmostEqual(build_report()["replication"]["solution"][1], 2)
    def test_replication_residual(self):
        for r in build_report()["replication"]["residual"]: self.assertAlmostEqual(r, 0)
    def test_allocation(self):
        weights = build_report()["allocation"]["weights"]
        self.assertAlmostEqual(weights[0], .75); self.assertAlmostEqual(weights[1], .25)
    def test_allocation_objective(self): self.assertAlmostEqual(build_report()["allocation"]["objective"], .005)
    def test_allocation_feasible(self): self.assertTrue(build_report()["allocation"]["diagnostics"]["feasible"])
    def test_account(self): self.assertEqual(build_report()["account"]["ending_balance"], 1600)
    def test_evidence_pending(self):
        report = build_report()
        self.assertEqual(report["validation_execution"], "not run")
        self.assertEqual(report["independent_review"], "pending")
        self.assertEqual(report["approval"], "pending")
    def test_limitations(self): self.assertTrue(build_report()["limitations"])
    def test_replication_inputs_recorded(self):
        self.assertEqual(build_report()["replication"]["inputs"]["target"], [3, 5])
    def test_allocation_inputs_recorded(self):
        self.assertEqual(build_report()["allocation"]["inputs"]["target_a"], .7)

if __name__ == "__main__": unittest.main()
