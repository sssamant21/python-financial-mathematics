from pathlib import Path
import importlib.util
import sys

p = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("candidate", p)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
report = module.build_report()
identities = report.get("component_model_identity")
rows = []


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name, repr(value))


def component(name):
    return identities.get(name, {}) if isinstance(identities, dict) else {}


check("five component identities", isinstance(identities, dict) and set(identities) == {"cash_flow", "sensitivity", "replication", "allocation", "account"})
check("cash-flow identity", component("cash_flow") == {"module": "section_21_03", "callables": ["present_value"], "interface_version": "21.3-v1"})
check("sensitivity module", component("sensitivity").get("module") == "section_21_04")
check("sensitivity callables", component("sensitivity").get("callables") == ["derivatives", "central_difference"])
check("replication identity", component("replication") == {"module": "section_21_05", "callables": ["solve_2x2"], "interface_version": "21.5-v1"})
check("allocation identity", component("allocation") == {"module": "section_21_06", "callables": ["solve"], "interface_version": "21.6-v1"})
check("account identity", component("account") == {"module": "section_21_07", "callables": ["scenario_report"], "interface_version": "21.7-v1"})
check("all versions explicit", isinstance(identities, dict) and all(component(name).get("interface_version") for name in identities))
check("module names distinct", isinstance(identities, dict) and len({component(name).get("module") for name in identities}) == 5)
check("callable names nonempty", isinstance(identities, dict) and all(component(name).get("callables") and all(isinstance(value, str) and value for value in component(name)["callables"]) for name in identities))
check("results unchanged", (report["cash_flow"]["value"], report["replication"]["solution"], report["account"]["ending_balance"]) == (50.0, (1.0, 2.0), 1600.0))
check("pending unchanged", (report["validation_execution"], report["independent_review"], report["approval"]) == ("not run", "pending", "pending"))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
