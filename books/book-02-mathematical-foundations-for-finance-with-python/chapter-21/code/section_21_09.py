"""Integrated synthetic teaching scenario; validation and approval pending."""
import math
from section_21_03 import present_value
from section_21_04 import derivatives, central_difference
from section_21_05 import solve_2x2
from section_21_06 import solve
from section_21_07 import scenario_report

_REPORT_VERSION = "section-21.9-v1"
_REQUIRED_ENVELOPE_FIELDS = ["purpose", "report_schema_version", "component_model_identity",
                             "serialization_contract", "cash_flow", "sensitivity", "replication",
                             "allocation", "account", "limitations", "validation_execution",
                             "independent_review", "approval"]
_STATUS_VALUES = {"validation_execution": ["not run", "passed", "failed"],
                  "independent_review": ["pending", "approved", "changes requested"],
                  "approval": ["pending", "approved", "rejected"]}
_COMPONENTS = ["cash_flow", "sensitivity", "replication", "allocation", "account"]


def validate_report_envelope(report, expected_version=_REPORT_VERSION):
    """Validate the versioned top-level teaching-report envelope."""
    if not isinstance(report, dict):
        raise TypeError("report must be a mapping")
    if report.get("report_schema_version") != expected_version:
        raise ValueError("report schema version mismatch")
    missing = [name for name in _REQUIRED_ENVELOPE_FIELDS if name not in report]
    if missing:
        raise ValueError("missing required report fields: " + ", ".join(missing))
    for field, allowed in _STATUS_VALUES.items():
        if report[field] not in allowed:
            raise ValueError(f"unsupported {field} value")
    return True


def validate_component_contracts(report):
    """Validate fixed component payloads against their declared I/O fields."""
    validate_report_envelope(report)
    contracts = report.get("component_io_contracts")
    if not isinstance(contracts, dict) or set(contracts) != set(_COMPONENTS):
        raise ValueError("component contract registry mismatch")
    for name in _COMPONENTS:
        payload = report.get(name)
        if not isinstance(payload, dict):
            raise ValueError(f"{name} payload must be a mapping")
        inputs = payload.get("inputs")
        if not isinstance(inputs, dict):
            raise ValueError(f"{name} inputs must be a mapping")
        missing_inputs = [field for field in contracts[name]["required_inputs"] if field not in inputs]
        missing_outputs = [field for field in contracts[name]["required_outputs"] if field not in payload]
        if missing_inputs:
            raise ValueError(f"{name} missing required inputs: " + ", ".join(missing_inputs))
        if missing_outputs:
            raise ValueError(f"{name} missing required outputs: " + ", ".join(missing_outputs))
    return True


def build_report():
    analytic = derivatives(100, 0, 2)
    step = 1e-5
    numeric = central_difference(100, 0, 2, step)
    error = numeric - analytic[0]
    replication = solve_2x2([[1, 1], [1, 2]], [3, 5])
    allocation = solve(.7, .2)
    return {
        "purpose": "educational synthetic scenario",
        "report_schema_version": _REPORT_VERSION,
        "component_conventions": {
            "cash_flow_rate": "continuous annual rate",
            "sensitivity_rate": "decimal continuous annual rate",
            "replication": "two-state linear payoff system",
            "allocation": "long-only two-weight quadratic projection",
            "account": "constant coefficients; unconstrained balance"},
        "component_model_identity": {
            "cash_flow": {"module": "section_21_03", "callables": ["present_value"],
                          "interface_version": "21.3-v1"},
            "sensitivity": {"module": "section_21_04", "callables": ["derivatives", "central_difference"],
                            "interface_version": "21.4-v1"},
            "replication": {"module": "section_21_05", "callables": ["solve_2x2"],
                            "interface_version": "21.5-v1"},
            "allocation": {"module": "section_21_06", "callables": ["solve"],
                           "interface_version": "21.6-v1"},
            "account": {"module": "section_21_07", "callables": ["scenario_report"],
                        "interface_version": "21.7-v1"}},
        "serialization_contract": {"format": "JSON", "encoding": "utf-8",
                                   "key_order": "lexicographic", "indent_spaces": 2,
                                   "allow_nonfinite": False, "stdout_documents": 1},
        "schema_compatibility_policy": {"consumer_rule": "exact report_schema_version match",
                                        "required_top_level_fields": list(_REQUIRED_ENVELOPE_FIELDS),
                                        "additional_fields": "allowed",
                                        "status_values": {name: list(values) for name, values in _STATUS_VALUES.items()}},
        "nested_contract_policy": {"components": list(_COMPONENTS),
                                   "required_input_source": "component_io_contracts.required_inputs",
                                   "required_output_source": "component_io_contracts.required_outputs",
                                   "additional_component_fields": "allowed"},
        "evidence_provenance": "external revision-linked validation artifact; not embedded self-attestation",
        "component_io_contracts": {
            "cash_flow": {"required_inputs": ["amount", "years", "continuous_rate"],
                          "required_outputs": ["value", "units"]},
            "sensitivity": {"required_inputs": ["amount", "rate", "years"],
                            "required_outputs": ["first_second", "finite_difference", "units"]},
            "replication": {"required_inputs": ["matrix", "target"],
                            "required_outputs": ["solution", "residual", "normalized_determinant",
                                                 "screening_threshold"]},
            "allocation": {"required_inputs": ["target_a", "target_b", "constraints"],
                           "required_outputs": ["weights", "objective", "diagnostics", "method"]},
            "account": {"required_inputs": ["initial", "rate", "flow", "years"],
                        "required_outputs": ["ending_balance", "units", "boundary_policy",
                                             "numerical_limitations"]}},
        "component_error_contracts": {
            "cash_flow": ["TypeError for boolean or non-real inputs",
                          "ValueError for nonfinite inputs, negative years or unsupported rate convention",
                          "OverflowError when the value exceeds binary64 range"],
            "sensitivity": ["TypeError for boolean or non-real inputs",
                            "ValueError for nonfinite inputs, negative years or invalid finite-difference step",
                            "OverflowError when a result exceeds binary64 range"],
            "replication": ["ValueError for invalid shape, singularity or determinant below threshold",
                            "TypeError or ValueError for invalid represented coefficients",
                            "OverflowError when solution or residual exceeds binary64 range"],
            "allocation": ["TypeError or ValueError for invalid represented inputs",
                           "ValueError for negative feasibility tolerance",
                           "OverflowError when objective or residual exceeds binary64 range"],
            "account": ["TypeError or ValueError for invalid represented inputs",
                        "ValueError for a negative horizon",
                        "OverflowError when the transition exceeds binary64 range"]},
        "component_benchmarks": {
            "cash_flow": {"derivation": "100 * exp(-ln(2) * 1)", "expected_value": 50},
            "sensitivity": {"derivation": ["-2 * 100", "2^2 * 100"],
                            "expected_first_second": [-200, 400]},
            "replication": {"derivation": "solve x1+x2=3 and x1+2*x2=5",
                            "expected_solution": [1, 2], "expected_residual": [0, 0]},
            "allocation": {"derivation": "project the stationary point onto w1+w2=1",
                           "expected_weights": [0.75, 0.25],
                           "expected_objective": {"numerator": 1, "denominator": 200}},
            "account": {"derivation": "1000 + 200 * 3 at zero rate",
                        "expected_ending_balance": 1600}},
        "benchmark_comparison_policy": {
            "cash_flow": {"method": "exact represented-value equality", "absolute_tolerance": 0},
            "sensitivity": {"analytic": "exact represented-value equality",
                            "finite_difference": {"method": "signed and absolute error reporting",
                                                  "acceptance_gate": None}},
            "replication": {"solution": "exact represented-value equality",
                            "residual": "componentwise exact zero for the selected integer system"},
            "allocation": {"weights": "exact represented-value equality for dyadic benchmark",
                           "objective": {"method": "absolute error against exact 1/200",
                                         "absolute_tolerance": 1e-15}},
            "account": {"method": "exact zero-rate represented-input branch",
                        "absolute_tolerance": 0}},
        "component_methods": {
            "cash_flow": "sum(amount * exp(-continuous_rate * years))",
            "sensitivity": {"analytic": ["-years * amount * exp(-rate * years)",
                                         "years^2 * amount * exp(-rate * years)"],
                            "numeric": "centered first difference"},
            "replication": "screened closed-form 2x2 linear solve",
            "allocation": "closed-form projection for the stated two-weight quadratic",
            "account": "exact constant-coefficient transition with zero-rate branch"},
        "component_exclusions": {
            "cash_flow": ["currency conversion", "dated calendar and day-count conventions"],
            "sensitivity": ["numerical second-derivative diagnostic",
                            "global approximation-error guarantee"],
            "replication": ["general-rank solver", "condition-number estimate"],
            "allocation": ["generic objective callback", "economic suitability conclusion"],
            "account": ["trajectory or event report", "jumps and depletion intervention"]},
        "component_assumptions": {
            "cash_flow": ["paired amount and nonnegative year inputs",
                          "single stated continuous annual rate"],
            "sensitivity": ["continuous discounting",
                            "local centered difference at the recorded step"],
            "replication": ["two-state linear payoff system",
                            "screened nonsingular 2x2 matrix"],
            "allocation": ["specific two-weight quadratic objective",
                           "long-only weights summing to one"],
            "account": ["constant rate and flow over the horizon",
                        "unconstrained balance with no intervening jumps"]},
        "component_units": {
            "cash_flow": {"amount": "currency", "time": "years", "rate": "per year", "value": "currency"},
            "sensitivity": {"first": "currency per decimal-rate unit",
                            "second": "currency per squared decimal-rate unit"},
            "replication": {"matrix": "state payoff units per position unit",
                            "target": "state payoff units", "solution": "position units",
                            "residual": "state payoff units", "normalized_determinant": "dimensionless"},
            "allocation": {"targets": "dimensionless weights", "weights": "dimensionless",
                           "objective": "squared dimensionless target distance",
                           "constraint_residuals": "dimensionless"},
            "account": {"balance": "currency", "rate": "per year",
                        "flow": "currency per year", "time": "years"}},
        "diagnostic_policy": {
            "sensitivity": {"method": "centered first derivative", "step": step,
                            "reference": "analytic first derivative", "acceptance_gate": None},
            "replication": {"residual": "componentwise A*x-b on reported solution",
                            "screening_threshold": replication["screening_threshold"]},
            "allocation": {"feasibility_tolerance": allocation["diagnostics"]["tolerance"],
                           "residuals": ["equality_residual", "long_only_violation"]},
            "account": {"selected_reference": "exact zero-rate represented-input branch",
                        "acceptance_gate": None}},
        "cash_flow": {"inputs": {"amount": 100, "years": 1, "continuous_rate": math.log(2)},
                      "value": present_value([(100, 1)], math.log(2), "continuous"),
                      "units": "currency"},
        "sensitivity": {"inputs": {"amount": 100, "rate": 0, "years": 2},
                        "first_second": analytic,
                        "finite_difference": {"method": "centered first derivative",
                                              "step": step, "estimate": numeric,
                                              "signed_error": error,
                                              "absolute_error": abs(error),
                                              "units": "currency per decimal-rate unit"},
                        "units": "currency per decimal-rate unit and its square"},
        "replication": {"inputs": {"matrix": [[1, 1], [1, 2]], "target": [3, 5]}, **replication},
        "allocation": {"inputs": {"target_a": .7, "target_b": .2,
                                  "constraints": "long-only; weights sum to one"}, **allocation},
        "account": scenario_report(1000, 0, 200, 3),
        "limitations": ["synthetic examples are separate, not one investable portfolio",
                        "numeric results use binary64 representations and selected tolerances",
                        "finite-difference evidence covers the first derivative at one step only",
                        "replication solver is limited to 2x2",
                        "allocation objective is a specific teaching example",
                        "account is unconstrained"],
        "validation_execution": "not run",
        "independent_review": "pending",
        "approval": "pending",
    }

if __name__ == "__main__":
    import json
    print(json.dumps(build_report(), sort_keys=True, indent=2, allow_nan=False))
