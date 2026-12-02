from pathlib import Path
import importlib.util, sys

p = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("candidate", p)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.build_report()
contracts = report.get("component_io_contracts")
rows = []

def check(name, wanted, got):
    ok = wanted == got
    rows.append(ok)
    print("PASS" if ok else "FAIL", name, repr(got))

check("five component contracts", 5, len(contracts) if isinstance(contracts, dict) else None)
check("cash-flow fields",
      (["amount", "years", "continuous_rate"], ["value", "units"]),
      (contracts.get("cash_flow", {}).get("required_inputs"), contracts.get("cash_flow", {}).get("required_outputs")) if isinstance(contracts, dict) else (None, None))
check("sensitivity inputs", ["amount", "rate", "years"], contracts.get("sensitivity", {}).get("required_inputs") if isinstance(contracts, dict) else None)
check("sensitivity outputs", ["first_second", "finite_difference", "units"], contracts.get("sensitivity", {}).get("required_outputs") if isinstance(contracts, dict) else None)
check("replication inputs", ["matrix", "target"], contracts.get("replication", {}).get("required_inputs") if isinstance(contracts, dict) else None)
check("replication outputs", ["solution", "residual", "normalized_determinant", "screening_threshold"], contracts.get("replication", {}).get("required_outputs") if isinstance(contracts, dict) else None)
check("allocation inputs", ["target_a", "target_b", "constraints"], contracts.get("allocation", {}).get("required_inputs") if isinstance(contracts, dict) else None)
check("allocation outputs", ["weights", "objective", "diagnostics", "method"], contracts.get("allocation", {}).get("required_outputs") if isinstance(contracts, dict) else None)
check("account inputs", ["initial", "rate", "flow", "years"], contracts.get("account", {}).get("required_inputs") if isinstance(contracts, dict) else None)
check("account outputs", ["ending_balance", "units", "boundary_policy", "numerical_limitations"], contracts.get("account", {}).get("required_outputs") if isinstance(contracts, dict) else None)
check("results unchanged", (50.0, 1600.0), (report["cash_flow"]["value"], report["account"]["ending_balance"]))
check("pending unchanged", ("not run", "pending", "pending"),
      (report["validation_execution"], report["independent_review"], report["approval"]))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
