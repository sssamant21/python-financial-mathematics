from pathlib import Path
import json
import subprocess
import sys

candidate = Path(sys.argv[1]).resolve()
completed = subprocess.run([sys.executable, "-B", str(candidate)], text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
try:
    report = json.loads(completed.stdout)
except json.JSONDecodeError:
    report = {}
contract = report.get("serialization_contract")
rows = []


def check(name, value):
    ok = bool(value)
    rows.append(ok)
    print("PASS" if ok else "FAIL", name, repr(value))


def field(name):
    return contract.get(name) if isinstance(contract, dict) else None


check("six-field serialization contract", isinstance(contract, dict) and set(contract) == {"format", "encoding", "key_order", "indent_spaces", "allow_nonfinite", "stdout_documents"})
check("JSON format", field("format") == "JSON")
check("UTF-8 encoding", field("encoding") == "utf-8")
check("lexicographic key order", field("key_order") == "lexicographic")
check("two-space indentation", field("indent_spaces") == 2)
check("nonfinite disabled", isinstance(contract, dict) and field("allow_nonfinite") is False)
check("single stdout document", field("stdout_documents") == 1)
check("CLI exit zero", completed.returncode == 0)
check("CLI stderr empty", completed.stderr == "")
check("CLI JSON parses to mapping", isinstance(report, dict) and bool(report))
canonical = json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n" if report else ""
check("CLI output is exact canonical JSON", completed.stdout == canonical)
check("pending states unchanged", (report.get("validation_execution"), report.get("independent_review"), report.get("approval")) == ("not run", "pending", "pending"))

failures = sum(not row for row in rows)
print("SUMMARY", len(rows) - failures, "pass", failures, "fail")
raise SystemExit(bool(failures))
