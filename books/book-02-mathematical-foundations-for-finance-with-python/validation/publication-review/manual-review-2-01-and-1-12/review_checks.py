"""Run from a trusted checkout with Python 3.10+ and assertions enabled."""
import contextlib
import io
import re
import sys
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parents[5]
book1 = root / 'books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.01-boolean-expressions-and-financial-conditions.md'
book2 = root / 'books/book-02-mathematical-foundations-for-finance-with-python/chapter-01/1.12-translating-mathematical-expressions-into-python.md'
sys.path.insert(0, str(book2.parent / 'code'))
from section_1_12 import compound_balance, present_value

fence = chr(96) * 3
blocks = re.findall(fence + "python\n(.*?)\n" + fence, book1.read_text(encoding="utf-8"), re.S)
expected = [
    "", "<class 'bool'>\n<class 'str'>", "True", "True", "True", "1200.00 True",
    "True", "True", "750.00 True", "False False True", "0.006 True", "True",
    "True", "True False", "False\nTrue\nFalse\nTrue\nTrue",
    "False\nTrue\nFalse\nTrue\nTrue", "False", "True",
]
for number, (code, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    env = {}
    with localcontext(), contextlib.redirect_stdout(io.StringIO()) as out:
        exec(code, env)
    assert out.getvalue().strip() == answer, number
    if number == 1:
        assert env["is_reconciled"] is True and env["is_profitable"] is False

for value in ["0.000", "0.009", "0.010", "0.011"]:
    amount = Decimal(value)
    assert (amount <= Decimal("0.010")) == (value != "0.011")
    if amount:
        assert format(amount, ".2f") == "0.01"
for amount, passes in [("9999.99", False), ("10000", True), ("10000.01", True)]:
    assert (Decimal(amount) >= 10000) is passes
for amount in ["-100", "-0.01", "0", "0.01", "100"]:
    x = Decimal(amount)
    assert sum((x > 0, x < 0, x == 0)) == 1
with localcontext() as ctx:
    ctx.traps[InvalidOperation] = True
    try:
        Decimal("NaN") >= 0
    except InvalidOperation:
        pass
    else:
        raise AssertionError("Expected InvalidOperation")

assert -3 // 2 == -2 and Decimal("-3") // Decimal("2") == -1
assert (-3 ** 2, (-3) ** 2, 3 ^ 2, 2 ** 3 ** 2) == (-9, 9, 1, 512)
assert compound_balance(principal=200, period_rate="-0.10", periods=2) == 162
for flows, total in [((0, 0, 121), 100), ((0, 121), 110), ((-50, 55), 0)]:
    assert present_value(cash_flows=flows, period_rate="0.10")["total"] == total
original = present_value(cash_flows=(-100, 55, "60.5"), period_rate="0.10")
shifted = present_value(cash_flows=(0, -100, 55, "60.5"), period_rate="0.10")
assert original["total"] == shifted["total"] == 0
assert original["discounted_terms"] == (-100, 50, 50)
assert shifted["discounted_terms"][1] == Fraction(-1000, 11)
print("PASS", len(blocks), "independent Book 1 blocks and additional checks", sys.version)
