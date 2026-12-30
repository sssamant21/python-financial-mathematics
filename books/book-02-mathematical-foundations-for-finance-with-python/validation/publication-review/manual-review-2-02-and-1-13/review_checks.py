"""Run with assertions enabled from a trusted checkout using Python 3.10+."""
from contextlib import redirect_stdout
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
from io import StringIO
from itertools import product
from pathlib import Path
import operator
import re
import sys

root = Path(__file__).resolve().parents[5]
book1 = root / 'books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.02-comparison-and-logical-operators.md'
book2 = root / 'books/book-02-mathematical-foundations-for-finance-with-python/chapter-01/1.13-checking-mathematical-and-computational-results.md'
sys.path.insert(0, str(book2.parent / 'code'))
from section_1_13 import audit_growth, compare_finite

text = book1.read_text(encoding="utf-8")
fence = chr(96) * 3
blocks = re.findall(fence + "python\n(.*?)\n" + fence, text, re.S)
expected = [
    "True", "True", "False True", "True True False", "True", "100\n100",
    "False", "False", "True", "True\nFalse", "True", "False", "True",
    "True", "True", "True"
]

def execute(code):
    env = {}
    with localcontext(), redirect_stdout(StringIO()) as out:
        exec(code, env)
    return env, out.getvalue().strip()

for i, (code, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    assert execute(code)[1] == answer, i

assert not execute(blocks[4].replace("0.05", "0.09"))[0]["meets_model_requirements"]
table = text.split("## Scenario-Based Verification")[1].split("## Common Mistakes")[0]
rows = re.findall(r"^\| .*", table, re.M)[1:]
expression = blocks[7][blocks[7].index("requires_review ="):].split("print")[0]
for flags, row in zip(product([False, True], repeat=3), rows, strict=True):
    env = dict(zip(("exceeds_limit", "is_unreconciled", "is_material"), flags))
    exec(expression, env)
    answer = flags[0] or all(flags[1:])
    assert env["requires_review"] is answer
    assert re.findall("True|False", row) == list(map(str, (*flags, answer)))

for exposure, gap, expected_review in [
    ("50000", "0.02", False), ("50000.01", "0", True),
    ("50000", "99.99", False), ("50000", "100", True)
]:
    code = blocks[-1].replace('exposure = Decimal("50000.00")', f'exposure = Decimal("{exposure}")')
    code = code.replace('difference = Decimal("100.00")', f'difference = Decimal("{gap}")')
    assert execute(code)[0]["requires_review"] is expected_review

for kind, trap, op in product(["NaN", "sNaN"], [False, True],
                              [operator.eq, operator.ne, operator.lt, operator.le, operator.gt, operator.ge]):
    signal = kind == "sNaN" or op not in (operator.eq, operator.ne)
    with localcontext() as ctx:
        ctx.clear_flags()
        ctx.traps[InvalidOperation] = trap
        try:
            answer = op(Decimal(kind), Decimal("1"))
        except InvalidOperation:
            assert trap and signal
        else:
            assert not (trap and signal)
            assert answer is (op == operator.ne)
        assert ctx.flags[InvalidOperation] is signal

report = audit_growth(principal=200, period_rate="0.05", periods=2, candidate=210)
assert report["discrepancy"] == Fraction(-21, 2)
assert not report["passed"] and report["checks"]["direction_bound"]
assert compare_finite(7, 8, rel_tol=0.125, abs_tol=0)
assert compare_finite(8, 7, rel_tol=0.125, abs_tol=0)
assert not compare_finite(1e-8, 0, rel_tol=1e-6, abs_tol=0)
assert compare_finite(1e-8, 0, rel_tol=1e-6, abs_tol=1e-8)
print("PASS", len(blocks), "standalone blocks, scenario table, decimal signals and worked cases", sys.version)
