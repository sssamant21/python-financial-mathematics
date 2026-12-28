"""Integrated synthetic teaching scenario; validation and approval pending."""

import math
import sys
from typing import Any
from fractions import Fraction
from copy import deepcopy
from section_21_03 import present_value
from section_21_04 import derivatives, central_difference
from section_21_05 import solve_2x2
from section_21_06 import solve
from section_21_07 import scenario_report, transition

# Heterogeneous dictionaries form the JSON boundary. Validate nested values at runtime.
Report = dict[str, Any]

_REPORT_VERSION = "section-21.9-v1"
_REQUIRED_ENVELOPE_FIELDS = [
    "purpose",
    "report_schema_version",
    "component_model_identity",
    "serialization_contract",
    "cash_flow",
    "sensitivity",
    "replication",
    "allocation",
    "account",
    "limitations",
    "validation_execution",
    "independent_review",
    "approval",
]
_STATUS_VALUES = {
    "validation_execution": ["not run", "passed", "failed"],
    "independent_review": ["pending", "approved", "changes requested"],
    "approval": ["pending", "approved", "rejected"],
}
_COMPONENTS = ["cash_flow", "sensitivity", "replication", "allocation", "account"]


def _io_contracts() -> Report:
    return {
        "cash_flow": {
            "required_inputs": ["amount", "years", "continuous_rate"],
            "required_outputs": ["value", "units"],
        },
        "sensitivity": {
            "required_inputs": ["amount", "rate", "years"],
            "required_outputs": ["first_second", "finite_difference", "units"],
        },
        "replication": {
            "required_inputs": ["matrix", "target"],
            "required_outputs": [
                "solution",
                "residual",
                "normalized_determinant",
                "screening_threshold",
            ],
        },
        "allocation": {
            "required_inputs": ["target_a", "target_b", "constraints"],
            "required_outputs": ["weights", "objective", "diagnostics", "method"],
        },
        "account": {
            "required_inputs": ["initial", "rate", "flow", "years"],
            "required_outputs": [
                "ending_balance",
                "units",
                "boundary_policy",
                "numerical_limitations",
            ],
        },
    }


def _value_contracts() -> Report:
    return {
        "cash_flow": {
            "inputs.amount": {"kind": "finite-number"},
            "inputs.years": {"kind": "finite-number", "minimum": 0},
            "inputs.continuous_rate": {"kind": "finite-number"},
            "value": {"kind": "finite-number"},
            "units": {"kind": "nonempty-string"},
        },
        "sensitivity": {
            "inputs.amount": {"kind": "finite-number"},
            "inputs.rate": {"kind": "finite-number"},
            "inputs.years": {"kind": "finite-number", "minimum": 0},
            "first_second": {"kind": "finite-pair"},
            "finite_difference": {"kind": "mapping"},
            "finite_difference.estimate": {"kind": "finite-number"},
            "finite_difference.step": {"kind": "finite-number", "minimum": 0},
            "units": {"kind": "nonempty-string"},
        },
        "replication": {
            "inputs.matrix": {"kind": "finite-2x2"},
            "inputs.target": {"kind": "finite-pair"},
            "solution": {"kind": "finite-pair"},
            "residual": {"kind": "finite-pair"},
            "normalized_determinant": {"kind": "finite-number"},
            "screening_threshold": {"kind": "finite-number", "minimum": 0},
        },
        "allocation": {
            "inputs.target_a": {"kind": "finite-number"},
            "inputs.target_b": {"kind": "finite-number"},
            "inputs.constraints": {"kind": "nonempty-string"},
            "weights": {"kind": "finite-pair"},
            "objective": {"kind": "finite-number", "minimum": 0},
            "diagnostics": {"kind": "mapping"},
            "method": {"kind": "nonempty-string"},
        },
        "account": {
            "inputs.initial": {"kind": "finite-number"},
            "inputs.rate": {"kind": "finite-number"},
            "inputs.flow": {"kind": "finite-number"},
            "inputs.years": {"kind": "finite-number", "minimum": 0},
            "ending_balance": {"kind": "finite-number"},
            "units": {"kind": "mapping"},
            "boundary_policy": {"kind": "nonempty-string"},
            "numerical_limitations": {"kind": "nonempty-string-list"},
        },
    }


def validate_report_envelope(
    report: Report, expected_version: str = _REPORT_VERSION
) -> bool:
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


def validate_component_contracts(report: Report) -> bool:
    """Validate fixed component payloads against their declared I/O fields."""
    validate_report_envelope(report)
    contracts = report.get("component_io_contracts")
    if not isinstance(contracts, dict) or contracts != _io_contracts():
        raise ValueError("component contract registry mismatch")
    for name in _COMPONENTS:
        payload = report.get(name)
        if not isinstance(payload, dict):
            raise ValueError(f"{name} payload must be a mapping")
        inputs = payload.get("inputs")
        if not isinstance(inputs, dict):
            raise ValueError(f"{name} inputs must be a mapping")
        missing_inputs = [
            field for field in contracts[name]["required_inputs"] if field not in inputs
        ]
        missing_outputs = [
            field
            for field in contracts[name]["required_outputs"]
            if field not in payload
        ]
        if missing_inputs:
            raise ValueError(
                f"{name} missing required inputs: " + ", ".join(missing_inputs)
            )
        if missing_outputs:
            raise ValueError(
                f"{name} missing required outputs: " + ", ".join(missing_outputs)
            )
    return True


def _nested_value(payload: Report, path: str) -> Any:
    value: Any = payload
    for field in path.split("."):
        if not isinstance(value, dict) or field not in value:
            raise ValueError(f"missing nested value: {path}")
        value = value[field]
    return value


def _finite_number(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _matches_value_rule(value: Any, rule: Report) -> bool:
    kind = rule["kind"]
    if kind == "finite-number":
        valid = _finite_number(value)
        if valid and rule.get("minimum") is not None:
            valid = bool(value >= rule["minimum"])
        return valid
    if kind == "nonempty-string":
        return isinstance(value, str) and bool(value.strip())
    if kind == "mapping":
        return isinstance(value, dict)
    if kind == "finite-pair":
        return (
            isinstance(value, (list, tuple))
            and len(value) == 2
            and all(_finite_number(item) for item in value)
        )
    if kind == "finite-2x2":
        return (
            isinstance(value, (list, tuple))
            and len(value) == 2
            and all(
                isinstance(row, (list, tuple))
                and len(row) == 2
                and all(_finite_number(item) for item in row)
                for row in value
            )
        )
    if kind == "nonempty-string-list":
        return (
            isinstance(value, list)
            and bool(value)
            and all(isinstance(item, str) and item.strip() for item in value)
        )
    raise ValueError(f"unsupported nested value rule: {kind}")


def validate_component_values(report: Report) -> bool:
    """Validate selected nested types, shapes, finiteness and domain bounds."""
    validate_component_contracts(report)
    canonical = _value_contracts()
    rules = report.get("component_value_contracts")
    if not isinstance(rules, dict) or rules != canonical:
        raise ValueError("component value-contract registry mismatch")
    for component in _COMPONENTS:
        if not isinstance(rules[component], dict) or not rules[component]:
            raise ValueError(f"{component} value contracts must be a nonempty mapping")
        for path, rule in canonical[component].items():
            if not isinstance(rule, dict) or "kind" not in rule:
                raise ValueError(f"invalid value contract: {component}.{path}")
            value = _nested_value(report[component], path)
            if not _matches_value_rule(value, rule):
                raise ValueError(f"invalid nested value: {component}.{path}")
    diagnostic = report["sensitivity"]["finite_difference"]
    if diagnostic["step"] <= 0:
        raise ValueError("sensitivity step must be positive")
    for name in ("signed_error", "absolute_error"):
        if not _finite_number(diagnostic.get(name)):
            raise ValueError(f"invalid sensitivity diagnostic: {name}")
    return True


def _require_match(component: str, label: str, actual: float, expected: float) -> None:
    if actual != expected:
        raise ValueError(f"{component} cross-field mismatch: {label}")


def validate_component_semantics(report: Report) -> bool:
    """Recompute fixed cross-field identities from the recorded represented inputs."""
    validate_component_values(report)
    cash = report["cash_flow"]
    cash_inputs = cash["inputs"]
    expected_cash = present_value(
        [(cash_inputs["amount"], cash_inputs["years"])],
        cash_inputs["continuous_rate"],
        "continuous",
    )
    _require_match("cash_flow", "discounted value", cash["value"], expected_cash)
    sensitivity = report["sensitivity"]
    inputs = sensitivity["inputs"]
    args = (inputs["amount"], inputs["rate"], inputs["years"])
    first_derivative, second_derivative = derivatives(*args)
    _require_match(
        "sensitivity",
        "analytic first derivative",
        sensitivity["first_second"][0],
        first_derivative,
    )
    _require_match(
        "sensitivity",
        "analytic second derivative",
        sensitivity["first_second"][1],
        second_derivative,
    )
    diagnostic = sensitivity["finite_difference"]
    step = diagnostic["step"]
    if step != _nested_value(report, "diagnostic_policy.sensitivity.step"):
        raise ValueError("sensitivity step differs from diagnostic policy")
    estimate = central_difference(*args, step)
    _require_match("sensitivity", "estimate", diagnostic["estimate"], estimate)
    _require_match(
        "sensitivity",
        "signed error",
        diagnostic["signed_error"],
        estimate - first_derivative,
    )
    _require_match(
        "sensitivity",
        "absolute error",
        diagnostic["absolute_error"],
        abs(estimate - first_derivative),
    )

    replication = report["replication"]
    matrix = replication["inputs"]["matrix"]
    target = replication["inputs"]["target"]
    solution = replication["solution"]
    expected_solution = solve_2x2(
        matrix, target, threshold=replication["screening_threshold"]
    )["solution"]
    if tuple(solution) != expected_solution:
        raise ValueError("replication cross-field mismatch: solution")
    # Match the solver: exact arithmetic on represented values, then round once.
    matrix = [[Fraction(float(x)) for x in row] for row in matrix]
    expected_residual = [
        float(
            sum(a * Fraction(float(x)) for a, x in zip(row, solution))
            - Fraction(float(y))
        )
        for row, y in zip(matrix, target)
    ]
    for row in range(2):
        _require_match(
            "replication",
            f"residual {row}",
            replication["residual"][row],
            expected_residual[row],
        )
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    scale = max(abs(value) for row in matrix for value in row)
    policy_threshold = _nested_value(
        report, "diagnostic_policy.replication.screening_threshold"
    )
    if (
        not _finite_number(policy_threshold)
        or policy_threshold != replication["screening_threshold"]
    ):
        raise ValueError(
            "replication screening threshold differs from diagnostic policy"
        )
    if (
        scale == 0
        or abs(determinant) <= Fraction(replication["screening_threshold"]) * scale**2
    ):
        raise ValueError("replication determinant fails screening threshold")
    _require_match(
        "replication",
        "normalized determinant",
        replication["normalized_determinant"],
        float(determinant / scale**2),
    )

    allocation = report["allocation"]
    allocation_inputs = allocation["inputs"]
    tolerance = _nested_value(allocation, "diagnostics.tolerance")
    policy = _nested_value(report, "diagnostic_policy.allocation.feasibility_tolerance")
    if not (
        _finite_number(tolerance)
        and tolerance >= 0
        and _finite_number(policy)
        and policy == tolerance
    ):
        raise ValueError(
            "allocation feasibility tolerance invalid or inconsistent with diagnostic policy"
        )
    a, b = (
        Fraction(float(allocation_inputs[name])) for name in ("target_a", "target_b")
    )
    first = min(Fraction(1), max(Fraction(0), (1 + a - b) / 2))
    _require_match("allocation", "first weight", allocation["weights"][0], float(first))
    _require_match(
        "allocation", "second weight", allocation["weights"][1], float(1 - first)
    )
    q1, q2 = map(Fraction, allocation["weights"])
    objective = float((q1 - a) ** 2 + (q2 - b) ** 2)
    _require_match("allocation", "objective", allocation["objective"], objective)
    w1, w2 = allocation["weights"]
    residual = Fraction(w1) + Fraction(w2) - 1
    violation = max(0, -w1, -w2)
    for label, value in (
        ("equality_residual", float(residual)),
        ("long_only_violation", violation),
    ):
        observed = _nested_value(allocation, "diagnostics." + label)
        if not _finite_number(observed) or observed != value:
            raise ValueError(f"allocation cross-field mismatch: {label}")
    expected_feasible = abs(residual) <= Fraction(tolerance) and violation <= tolerance
    if _nested_value(allocation, "diagnostics.feasible") is not expected_feasible:
        raise ValueError("allocation cross-field mismatch: feasible")

    account = report["account"]
    account_inputs = account["inputs"]
    expected_balance = transition(
        *(account_inputs[name] for name in ("initial", "rate", "flow", "years"))
    )
    actual_balance = account["ending_balance"]
    if (
        0 < abs(expected_balance) < sys.float_info.min
        and actual_balance != expected_balance
    ):
        raise ValueError("account cross-field mismatch: subnormal ending balance")
    if expected_balance == 0 and (
        actual_balance != 0
        or math.copysign(1, actual_balance) != math.copysign(1, expected_balance)
    ):
        raise ValueError("account cross-field mismatch: signed zero ending balance")
    _require_match(
        "account", "ending balance", account["ending_balance"], expected_balance
    )
    return True


def migrate_report(report: Report, target_version: str = _REPORT_VERSION) -> Report:
    """Migrate the bounded v0 teaching envelope to v1 without mutating input."""
    if not isinstance(report, dict):
        raise TypeError("report must be a mapping")
    source_version = report.get("report_schema_version")
    if target_version != _REPORT_VERSION:
        raise ValueError("unsupported migration target")
    if source_version == target_version:
        return deepcopy(report)
    if source_version != "section-21.9-v0":
        raise ValueError("unsupported migration source version")
    if "migration_provenance" in report:
        raise ValueError("migration_provenance already present; refusing to overwrite")
    renames = {"review_status": "independent_review", "release_approval": "approval"}
    for old, new in renames.items():
        if old not in report:
            raise ValueError(f"missing legacy migration field: {old}")
        if new in report:
            raise ValueError(f"ambiguous migration fields: {old} and {new}")
    migrated = deepcopy(report)
    migrated["report_schema_version"] = target_version
    for old, new in renames.items():
        migrated[new] = migrated.pop(old)
    migrated["migration_provenance"] = {
        "source_version": source_version,
        "target_version": target_version,
        "field_renames": dict(renames),
        "preserves_additional_fields": True,
    }
    validate_component_semantics(migrated)
    return migrated


def build_report() -> Report:
    analytic = derivatives(100, 0, 2)
    step = 1e-5
    numeric = central_difference(100, 0, 2, step)
    error = numeric - analytic[0]
    replication = solve_2x2([[1, 1], [1, 2]], [3, 5])
    allocation = solve(0.7, 0.2)
    return {
        "purpose": "educational synthetic scenario",
        "report_schema_version": _REPORT_VERSION,
        "component_conventions": {
            "cash_flow_rate": "continuous annual rate",
            "sensitivity_rate": "decimal continuous annual rate",
            "replication": "two-state linear payoff system",
            "allocation": "long-only two-weight quadratic projection",
            "account": "constant coefficients; unconstrained balance",
        },
        "component_model_identity": {
            "cash_flow": {
                "module": "section_21_03",
                "callables": ["present_value"],
                "interface_version": "21.3-v1",
            },
            "sensitivity": {
                "module": "section_21_04",
                "callables": ["derivatives", "central_difference"],
                "interface_version": "21.4-v1",
            },
            "replication": {
                "module": "section_21_05",
                "callables": ["solve_2x2"],
                "interface_version": "21.5-v1",
            },
            "allocation": {
                "module": "section_21_06",
                "callables": ["solve"],
                "interface_version": "21.6-v1",
            },
            "account": {
                "module": "section_21_07",
                "callables": ["scenario_report"],
                "interface_version": "21.7-v1",
            },
        },
        "serialization_contract": {
            "format": "JSON",
            "encoding": "utf-8",
            "key_order": "lexicographic",
            "indent_spaces": 2,
            "allow_nonfinite": False,
            "stdout_documents": 1,
        },
        "schema_compatibility_policy": {
            "consumer_rule": "exact report_schema_version match",
            "required_top_level_fields": list(_REQUIRED_ENVELOPE_FIELDS),
            "additional_fields": "allowed",
            "status_values": {
                name: list(values) for name, values in _STATUS_VALUES.items()
            },
        },
        "nested_contract_policy": {
            "components": list(_COMPONENTS),
            "required_input_source": "component_io_contracts.required_inputs",
            "required_output_source": "component_io_contracts.required_outputs",
            "additional_component_fields": "allowed",
        },
        "nested_value_policy": {
            "components": list(_COMPONENTS),
            "number_policy": "finite real; booleans excluded",
            "shape_policy": "declared fixed teaching shapes",
            "additional_component_fields": "allowed",
        },
        "cross_field_policy": {
            "components": list(_COMPONENTS),
            "oracle_basis": "recompute from recorded represented inputs",
            "comparison": "exact agreement with represented recomputations, separate from analytic benchmark tolerances",
        },
        "schema_migration_policy": {
            "supported_paths": ["section-21.9-v0 -> section-21.9-v1"],
            "v0_field_renames": {
                "review_status": "independent_review",
                "release_approval": "approval",
            },
            "additional_fields": "preserved",
            "ambiguous_old_and_new_fields": "rejected",
        },
        "evidence_provenance": "external revision-linked validation artifact; not embedded self-attestation",
        "component_io_contracts": _io_contracts(),
        "component_value_contracts": _value_contracts(),
        "component_error_contracts": {
            "cash_flow": [
                "TypeError for boolean or non-real inputs",
                "ValueError for nonfinite inputs, negative years or unsupported rate convention",
                "OverflowError when the value exceeds binary64 range",
            ],
            "sensitivity": [
                "TypeError for boolean or non-real inputs",
                "ValueError for nonfinite inputs, negative years or invalid finite-difference step",
                "OverflowError when a result exceeds binary64 range",
            ],
            "replication": [
                "ValueError for invalid shape, singularity or normalized absolute determinant below threshold or equal to it",
                "TypeError or ValueError for invalid represented coefficients",
                "OverflowError when solution or residual exceeds binary64 range or a nonzero holding rounds to zero",
            ],
            "allocation": [
                "TypeError or ValueError for invalid represented inputs",
                "ValueError for negative feasibility tolerance",
                "OverflowError when objective or residual exceeds binary64 range or a positive weight or objective rounds to zero",
            ],
            "account": [
                "TypeError or ValueError for invalid represented inputs",
                "ValueError for a negative horizon",
                "OverflowError when the transition exceeds binary64 range",
            ],
        },
        "component_benchmarks": {
            "cash_flow": {"derivation": "100 * exp(-ln(2) * 1)", "expected_value": 50},
            "sensitivity": {
                "derivation": ["-2 * 100", "2^2 * 100"],
                "expected_first_second": [-200, 400],
            },
            "replication": {
                "derivation": "solve x1+x2=3 and x1+2*x2=5",
                "expected_solution": [1, 2],
                "expected_residual": [0, 0],
            },
            "allocation": {
                "derivation": "project target onto the long-only unit simplex",
                "expected_weights": [0.75, 0.25],
                "expected_objective": {"numerator": 1, "denominator": 200},
            },
            "account": {
                "derivation": "1000 + 200 * 3 at zero rate",
                "expected_ending_balance": 1600,
            },
        },
        "benchmark_comparison_policy": {
            "cash_flow": {
                "method": "exact represented-value equality",
                "absolute_tolerance": 0,
            },
            "sensitivity": {
                "analytic": "exact represented-value equality",
                "finite_difference": {
                    "method": "signed and absolute error reporting",
                    "acceptance_gate": None,
                },
            },
            "replication": {
                "solution": "exact represented-value equality",
                "residual": "componentwise exact zero for the selected integer system",
            },
            "allocation": {
                "weights": "exact represented-value equality for dyadic benchmark",
                "objective": {
                    "method": "absolute error against exact 1/200",
                    "absolute_tolerance": 1e-15,
                },
            },
            "account": {
                "method": "exact zero-rate represented-input branch",
                "absolute_tolerance": 0,
            },
        },
        "component_methods": {
            "cash_flow": "sum(amount * exp(-continuous_rate * years))",
            "sensitivity": {
                "analytic": [
                    "-years * amount * exp(-rate * years)",
                    "years^2 * amount * exp(-rate * years)",
                ],
                "numeric": "centered first difference",
            },
            "replication": "screened closed-form 2x2 linear solve",
            "allocation": "closed-form projection for the stated two-weight quadratic",
            "account": "exact constant-coefficient transition with zero-rate branch",
        },
        "component_exclusions": {
            "cash_flow": [
                "currency conversion",
                "dated calendar and day-count conventions",
            ],
            "sensitivity": [
                "numerical second-derivative diagnostic",
                "global approximation-error guarantee",
            ],
            "replication": ["general-rank solver", "condition-number estimate"],
            "allocation": [
                "generic objective callback",
                "economic suitability conclusion",
            ],
            "account": [
                "trajectory or event report",
                "jumps and depletion intervention",
            ],
        },
        "component_assumptions": {
            "cash_flow": [
                "paired amount and nonnegative year inputs",
                "single stated continuous annual rate",
            ],
            "sensitivity": [
                "continuous discounting",
                "local centered difference at the recorded step",
            ],
            "replication": [
                "two-state linear payoff system",
                "screened nonsingular 2x2 matrix",
            ],
            "allocation": [
                "specific two-weight quadratic objective",
                "long-only weights summing to one",
            ],
            "account": [
                "constant rate and flow over the horizon",
                "unconstrained balance with no intervening jumps",
            ],
        },
        "component_units": {
            "cash_flow": {
                "amount": "currency",
                "time": "years",
                "rate": "per year",
                "value": "currency",
            },
            "sensitivity": {
                "first": "currency per decimal-rate unit",
                "second": "currency per squared decimal-rate unit",
            },
            "replication": {
                "matrix": "state payoff units per position unit",
                "target": "state payoff units",
                "solution": "position units",
                "residual": "state payoff units",
                "normalized_determinant": "dimensionless",
            },
            "allocation": {
                "targets": "dimensionless weights",
                "weights": "dimensionless",
                "objective": "squared dimensionless target distance",
                "constraint_residuals": "dimensionless",
            },
            "account": {
                "balance": "currency",
                "rate": "per year",
                "flow": "currency per year",
                "time": "years",
            },
        },
        "diagnostic_policy": {
            "sensitivity": {
                "method": "centered first derivative",
                "step": step,
                "reference": "analytic first derivative",
                "acceptance_gate": None,
            },
            "replication": {
                "residual": "componentwise A*x-b on reported solution",
                "screening_threshold": replication["screening_threshold"],
            },
            "allocation": {
                "feasibility_tolerance": allocation["diagnostics"]["tolerance"],
                "residuals": ["equality_residual", "long_only_violation"],
            },
            "account": {
                "selected_reference": "exact zero-rate represented-input branch",
                "acceptance_gate": None,
            },
        },
        "cash_flow": {
            "inputs": {"amount": 100, "years": 1, "continuous_rate": math.log(2)},
            "value": present_value([(100, 1)], math.log(2), "continuous"),
            "units": "currency",
        },
        "sensitivity": {
            "inputs": {"amount": 100, "rate": 0, "years": 2},
            "first_second": analytic,
            "finite_difference": {
                "method": "centered first derivative",
                "step": step,
                "estimate": numeric,
                "signed_error": error,
                "absolute_error": abs(error),
                "units": "currency per decimal-rate unit",
            },
            "units": "currency per decimal-rate unit and its square",
        },
        "replication": {
            "inputs": {"matrix": [[1, 1], [1, 2]], "target": [3, 5]},
            **replication,
        },
        "allocation": {
            "inputs": {
                "target_a": 0.7,
                "target_b": 0.2,
                "constraints": "long-only; weights sum to one",
            },
            **allocation,
        },
        "account": scenario_report(1000, 0, 200, 3),
        "limitations": [
            "synthetic examples are separate, not one investable portfolio",
            "numeric results use binary64 representations and selected tolerances",
            "finite-difference evidence covers the first derivative at one step only",
            "replication solver is limited to 2x2",
            "allocation objective is a specific teaching example",
            "account is unconstrained",
        ],
        "validation_execution": "not run",
        "independent_review": "pending",
        "approval": "pending",
    }


if __name__ == "__main__":
    import json

    print(json.dumps(build_report(), sort_keys=True, indent=2, allow_nan=False))
