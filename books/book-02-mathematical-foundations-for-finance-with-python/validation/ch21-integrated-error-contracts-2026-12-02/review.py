from pathlib import Path
import importlib.util, sys

p = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("candidate", p)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.build_report()
errors = report.get("component_error_contracts")
rows = []

def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name, repr(value))

def text(component):
    return " | ".join(errors.get(component, [])) if isinstance(errors, dict) else ""

check("five error contracts", isinstance(errors, dict) and set(errors) == {"cash_flow", "sensitivity", "replication", "allocation", "account"})
check("cash-flow invalid input contract", "boolean or non-real" in text("cash_flow"))
check("cash-flow convention and range contract", "unsupported rate convention" in text("cash_flow") and "binary64 range" in text("cash_flow"))
check("sensitivity step and range contract", "finite-difference step" in text("sensitivity") and "binary64 range" in text("sensitivity"))
check("replication shape and screen contract", "invalid shape" in text("replication") and "determinant below threshold" in text("replication"))
check("replication numerical range contract", "solution or residual" in text("replication") and "binary64 range" in text("replication"))
check("allocation input and tolerance contract", "invalid represented inputs" in text("allocation") and "negative feasibility tolerance" in text("allocation"))
check("allocation numerical range contract", "objective or residual" in text("allocation") and "binary64 range" in text("allocation"))
check("account horizon contract", "negative horizon" in text("account"))
check("account numerical range contract", "transition exceeds binary64 range" in text("account"))
check("results unchanged", (report["cash_flow"]["value"], report["account"]["ending_balance"]) == (50.0, 1600.0))
check("pending unchanged", (report["validation_execution"], report["independent_review"], report["approval"]) == ("not run", "pending", "pending"))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
