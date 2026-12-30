"""Run with assertions enabled from a checkout of this revision."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[5]
lesson = (root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.03-if-elif-and-else.md").read_text(encoding="utf-8")
project = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-01/1.14-chapter-project-financial-formula-validation-toolkit.md"
chapter = project.parent
sys.path.insert(0, str(chapter / "code"))
from section_1_14 import load_document, run_batch

blocks = re.findall(r"```python\n(.*?)\n```", lesson, re.S)


def output(n, old="", new=""):
    code = blocks[n-1]
    if old:
        assert old in code
        code = code.replace(old, new, 1)
    result = StringIO()
    with redirect_stdout(result):
        exec(code, {})
    return result.getvalue().strip()


expected = [
    "The investment is profitable.", "Loss", "Minimum balance satisfied.",
    "Minimum balance satisfied.", "Requirement Not Satisfied", "At minimum",
    "Break-even", "High", "Exceptional", "True True",
    "Scenario meets the model requirements.", "Meets Model Requirements",
    "Balance is nonzero.", "Balance is nonzero.", "Rate is unavailable.",
    "None", "Rejected", "Requirements satisfied."
]
assert len(blocks) == len(expected)
for i, value in enumerate(expected, 1):
    assert output(i) == value, i
for rate, label in [('0.0499','Below Target'),('0.05','Target'),('0.0999','Target'),
                    ('0.10','High'),('0.1499','High'),('0.15','Exceptional'),('0.20','Exceptional')]:
    assert output(9, "0.15", rate) == label
for amount in ("10000.00", "10000.01"):
    assert output(5, "9999.99", amount) == "Requirement Satisfied"
assert output(10, "0.12", "0.05") == "True False"
assert output(11, "0.05", "0.07") == ""
assert output(12, "0.05", "0.07") == "Does Not Meet Model Requirements"
assert output(15, "rate = None", "rate = 0") == ""
assert output(16, '("0.00")', '("10000.00")') == '0.05'

original = load_document(chapter / "data/section-1.14-cases.json")
doc = deepcopy(original)
cases = doc["cases"]
cases[1]["observed"] = 121
assert run_batch(doc)["counts"] == {"PASS":5,"FAIL":1,"INVALID":2}


def status(i):
    return run_batch(doc)["cases"][i]["status"]


cases[4]["inputs"]["convention"] = "ACT/365F"
assert status(4) == "FAIL"
cases[4]["observed"] = "3600/73"
assert status(4) == "PASS"
transfer = cases[6]
transfer["inputs"]["target"] = 700
assert status(6) == "FAIL"
transfer["inputs"]["transfer"] = 500
transfer["observed"] = dict(fee=10, source_after=490, destination_after=700)
assert status(6) == "PASS"
transfer["inputs"].update(source=300, target=200, transfer=0)
transfer["observed"] = dict(fee=0, source_after=300, destination_after=200)
assert status(6) == "PASS"
for rate, unit in (("0.10","decimal"),(10,"percent"),(1000,"basis_points")):
    cases[0]["inputs"].update(rate=rate, representation=unit)
    assert status(0) == "PASS"
cases[0]["inputs"]["periods"] = True
assert status(0) == "INVALID"
cases[0]["id"] = cases[1]["id"]
try:
    run_batch(doc)
except ValueError as exc:
    assert "unique" in str(exc)
else:
    raise AssertionError("Duplicate case identifier accepted")

cli = subprocess.run([sys.executable, "-B", "code/section_1_14.py"], cwd=chapter,
                     capture_output=True, text=True)
assert cli.returncode == 1 and "\n" + cli.stdout + "```" in project.read_text(encoding="utf-8")
subprocess.run([sys.executable, "-B", "code/check_section_1_14.py"], cwd=chapter, check=True)
print("PASS: 18 examples, boundary tests, six challenges and sample output")
