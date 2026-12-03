from pathlib import Path
import importlib.util
import math
import sys

p = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("candidate", p)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.build_report()
policy = report.get("benchmark_comparison_policy")
rows = []


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name, repr(value))


def component(name):
    return policy.get(name, {}) if isinstance(policy, dict) else {}


check("five comparison policies", isinstance(policy, dict) and set(policy) == {"cash_flow", "sensitivity", "replication", "allocation", "account"})
check("cash-flow exact method", component("cash_flow").get("method") == "exact represented-value equality")
check("cash-flow zero tolerance", component("cash_flow").get("absolute_tolerance") == 0)
check("sensitivity analytic exact method", component("sensitivity").get("analytic") == "exact represented-value equality")
finite = component("sensitivity").get("finite_difference", {})
check("finite-difference error report", finite.get("method") == "signed and absolute error reporting")
check("finite-difference no gate", "acceptance_gate" in finite and finite["acceptance_gate"] is None)
check("replication exact solution", component("replication").get("solution") == "exact represented-value equality")
check("replication exact residual", component("replication").get("residual") == "componentwise exact zero for the selected integer system")
check("allocation exact dyadic weights", component("allocation").get("weights") == "exact represented-value equality for dyadic benchmark")
objective = component("allocation").get("objective", {})
check("allocation objective tolerance", objective.get("method") == "absolute error against exact 1/200" and objective.get("absolute_tolerance") == 1e-15)
check("results unchanged", report["cash_flow"]["value"] == 50.0 and math.isclose(report["allocation"]["objective"], 0.005, rel_tol=0.0, abs_tol=1e-15) and report["account"]["ending_balance"] == 1600.0)
check("pending unchanged", (report["validation_execution"], report["independent_review"], report["approval"]) == ("not run", "pending", "pending"))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
