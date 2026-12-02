from fractions import Fraction
from pathlib import Path
import importlib.util, math, sys

p = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("candidate", p)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.build_report()
benchmarks = report.get("component_benchmarks")
rows = []

def check(name, value):
    ok = bool(value); rows.append(ok); print("PASS" if ok else "FAIL", name, repr(value))

def component(name):
    return benchmarks.get(name, {}) if isinstance(benchmarks, dict) else {}

check("five benchmark registries", isinstance(benchmarks, dict) and set(benchmarks) == {"cash_flow", "sensitivity", "replication", "allocation", "account"})
check("cash-flow expected value", component("cash_flow").get("expected_value") == 50)
check("cash-flow derivation", component("cash_flow").get("derivation") == "100 * exp(-ln(2) * 1)")
check("sensitivity expected pair", component("sensitivity").get("expected_first_second") == [-200, 400])
check("replication expected solution", component("replication").get("expected_solution") == [1, 2])
check("replication expected residual", component("replication").get("expected_residual") == [0, 0])
check("allocation expected weights", component("allocation").get("expected_weights") == [0.75, 0.25])
objective = component("allocation").get("expected_objective", {})
check("allocation exact objective", objective.get("denominator") and Fraction(objective.get("numerator", 0), objective["denominator"]) == Fraction(1, 200))
check("account expected balance", component("account").get("expected_ending_balance") == 1600)
check("computed results match benchmarks", isinstance(benchmarks, dict) and
      report["cash_flow"]["value"] == component("cash_flow")["expected_value"] and
      report["sensitivity"]["first_second"] == tuple(component("sensitivity")["expected_first_second"]) and
      report["replication"]["solution"] == tuple(component("replication")["expected_solution"]) and
      report["allocation"]["weights"] == tuple(component("allocation")["expected_weights"]) and
      math.isclose(report["allocation"]["objective"], float(Fraction(1, 200)), abs_tol=1e-15) and
      report["account"]["ending_balance"] == component("account")["expected_ending_balance"])
check("results unchanged", (report["cash_flow"]["value"], report["account"]["ending_balance"]) == (50.0, 1600.0))
check("pending unchanged", (report["validation_execution"], report["independent_review"], report["approval"]) == ("not run", "pending", "pending"))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
