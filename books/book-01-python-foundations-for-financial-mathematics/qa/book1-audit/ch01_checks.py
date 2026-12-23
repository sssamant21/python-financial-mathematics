"""Run after input_checks.py. Only execute reviewed, trusted manuscript blocks."""

from collections import Counter
from fractions import Fraction as F
from decimal import localcontext, Decimal as D
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import csv, re, io, math
import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
docs = {}
for r in rows:
    k = r["section"]
    if k.startswith("1."):
        p = Path(r["path"])
        if a.blob(p) != r["blob"]:
            raise ValueError(k)
        docs[k] = p.read_text()
s = "1.13-solutions"
out = []


def run(k, n, data="", env=None):
    ns = {"__name__": "__main__", **(env or {})}
    with localcontext(), patch(
        "builtins.input", side_effect=data.split()
    ), redirect_stdout(io.StringIO()) as f:
        exec(a.blocks(docs[k])[n - 1], ns)
    return ns, " ".join(f.getvalue().split())


def check(k, label, x, y, tol=0):
    if not (math.isclose(x, y, rel_tol=0, abs_tol=tol) if tol else x == y):
        raise AssertionError((k, label, x, y))
    out.append([k, label, x, y, tol])


def money(x):
    c = int(abs(F(x)) * 100 + F(1, 2))
    return ("-" if x < 0 else "") + f"${c//100:,}.{c%100:02d}"


def replay(k, n, data, expected):
    result = run(k, n, data)[1]
    check(k, f"block {n} / {data}", result[-len(expected) :], expected)


def field(k, n, name):
    return run(k, n)[0][name]


for i, n in [(1, 1), (2, 1), (3, 1), (5, 3)]:
    check(
        f"1.{i}",
        "FV 1000 @ 5% x 3",
        field(f"1.{i}", n, "future_value"),
        F(9261, 8),
        3e-13,
    )
d = F(20, 21)
check("1.1", "NPV cents", money(-1000 + 300 * d + 400 * d**2 + 500 * d**3), "$80.44")
check("1.1", "bond at par", 5 * d + 105 * d * d, 100)
check("1.1", "higher yield", 5 * F(50, 53) + 105 * F(50, 53) ** 2 < 100, True)
for k in ["1.2", "1.3"]:
    for r in [0, 3, 5, 7, -2]:
        check(
            k,
            f"5 years {r}%",
            field(k, 2, "future_value")(1000, r / 100, 5),
            1000 * F(100 + r, 100) ** 5,
            2e-12,
        )
check(
    "1.4",
    "weighted vs dollar gain",
    field("1.4", 1, "portfolio_return"),
    F(245, 10000),
    1e-16,
)
check("1.5", "cash flows", field("1.5", 4, "cash_flows").sum(), 370)
replay("1.6", 15, "", "Future value: $1,157.63")
check("1.6", "wrong rate example", field("1.6", 23, "future_value"), 216000)
check("1.7", "tax before posting", field("1.7", 8, "tax"), F(13993, 10000))
check("1.7", "cash flows", sum(field("1.7", 18, "cash_flows")), 700)
for k, n in [("1.8", 25), ("1.9", 27)]:
    check(k, "spread", field(k, n, "total_rate"), F(525, 10000), 1e-16)
check("1.8", "sequential returns", field("1.8", 28, "value"), 99, 2e-14)
check("1.8", "weights", field("1.8", 30, "portfolio_return"), F(6, 100), 1e-16)
for scale in [1, 100]:
    for n, y in [(34, 0.15), (35, 575 * scale - 1)]:
        check(
            "1.9",
            f"block {n} scale {scale}",
            run("1.9", n, env=dict(initial_value=500 * scale, final_value=575 * scale))[
                0
            ]["return_rate"],
            y,
        )
for data, y in [
    ("10000 5 3", "Future value: $11,576.25"),
    ("1e300 -75 550", "Result is outside the supported numerical range."),
    ("NaN 5 1", "Principal and rate must be finite."),
    ("10 5 -1", "Years cannot be negative for this model."),
    ("100 -100 1", "Growth factor must be positive for this model."),
    ("100 5 1.5", "Please enter valid numeric values."),
]:
    replay("1.10", 25, data, y)
check("1.11", "monthly interest", field("1.11", 31, "monthly_interest"), F(525, 12))
replay("1.11", 32, "", "Return calculation validated")
check(
    "1.11",
    "relative vs hard cent",
    (math.isclose(1e6, 1000000.50, abs_tol=0.01, rel_tol=1e-6), F(1, 2) <= F(1, 100)),
    (True, False),
)
for m in (1, 2, 4, 12, 365):
    replay(
        "1.12",
        15,
        f"2 15000 5 10 {m}",
        money(15000 * F(20 * m + 1, 20 * m) ** (10 * m)),
    )
for label, answer, count in [
    ("Exercise", "Solution", 48),
    ("Applied Problem", "Applied Problem", 4),
    ("Challenge", "Challenge", 3),
]:
    for k, pattern in [("1.13", r"1\.13\.\d+ " + label), (s, answer)]:
        check(
            k,
            label + " numbering",
            re.findall(r"^### " + pattern + r" (\d+) —", docs[k], re.M),
            list(map(str, range(1, count + 1))),
        )
for n, v in [
    (12, 5000 * F(26, 25) ** 8),
    (20, 12500 * F(45, 1000) * 3),
    (21, 0),
    (23, 15000 * F(21, 20) ** 10),
    (24, 15000 * F(241, 240) ** 120),
    (30, 250 * F(53, 10)),
    (31, -7 * 150),
    (32, 0),
    (33, F(67, 10) * F(11, 4)),
    (34, 4250 * F(175, 10000)),
    (35, 4250 - F(7438, 100)),
]:
    paragraph = docs[s].split(f"### Solution {n} —")[1].split("###")[0]
    check(s, f"Solution {n} amount", money(v) in paragraph, True)
bad = "Invalid financial input."
for n, data, y in [
    (18, "100 12 1.5 12", money(100 * F(101, 100) ** 18 - 100)),
    (18, "100 12 1.1 12", bad),
    (19, "100 110 2 0", "10.00%"),
    (20, "100 100.011 0.01", "Status: RECONCILIATION EXCEPTION"),
    (21, "", money(10000 * F(106, 100) ** 10 - 10000)),
    (22, "", "Interest: $1,687.50"),
]:
    replay(s, n, data, y)
for data, y in [
    ("1 125 4 3", "Interest: $15.00 Ending balance: $140.00"),
    ("2 750 4 4", "Future value: " + money(750 * F(26, 25) ** 4)),
    ("1 125 0 3", "Interest: $0.00 Ending balance: $125.00"),
    ("1 xyz", bad),
    ("1 NaN", bad),
    ("3 0 3", bad),
    ("5 100.04 12.5", "Fee: $12.51 Total paid: $112.55"),
    ("3 80 92", "Percentage change: 15.00%"),
    ("3 120 102", "Percentage change: -15.00%"),
    ("4 125.40 132.10 2.75", "Profit/Loss: $18.43 Return: 5.34%"),
    ("4 0 10 1", "Return: undefined"),
    ("7 110.25 5 2", "Present value: $100.00"),
    ("7 95 -5 1", "Present value: $100.00"),
    ("7 73 50 0", "Present value: $73.00"),
    ("7 0 3 2", "Present value: $0.00"),
    ("7 1 0 10000", "Present value: $1.00"),
    ("8 80 68.5", "Discount amount: $11.50"),
    ("8 1 1", "Discount amount: $0.00"),
    ("9 -25", "Decimal rate: -0.0025"),
    ("9 125", "Decimal rate: 0.0125"),
    ("9 0", "Decimal rate: 0"),
    ("10", "Invalid menu option."),
]:
    replay(s, 23, data, y)
for x in ["000", "006", "010", "011"]:
    replay(
        s,
        23,
        "6 100 100." + x + " 0.01",
        "Status: " + ("RECONCILED" if int(x) <= 10 else "RECONCILIATION EXCEPTION"),
    )
for data in [
    "6 1 1 -0.01",
    "7 1 -100 1",
    "7 -1 0 1",
    "7 1 0 -1",
    "7 1 0 1.5",
    "7 1 0 10001",
    "8 10 11",
    "8 10 -1",
    "9 NaN",
    "7 1 0 " + "0" * 257,
]:
    replay(s, 23, data, bad)
for raw, expected in [
    ("125.75", "125.75"),
    (" 125.75 ", "125.75"),
    ("abc", "Enter a decimal number."),
    ("NaN", "Enter a finite amount."),
    ("Infinity", "Enter a finite amount."),
    ("-Infinity", "Enter a finite amount."),
]:
    with localcontext(), patch("builtins.input", return_value=raw), redirect_stdout(
        io.StringIO()
    ) as f:
        run(s, 16)[0]["demonstrate_input"]()
    check(s, "input " + repr(raw), f.getvalue().strip(), expected)
for data, expected in [
    ("3 0 50", bad),
    ("4 40 40 500", "Profit/Loss: $0.00 Return: 0.00%"),
    ("4 75 68 150", "Profit/Loss: $-1,050.00 Return: -9.33%"),
    ("4 32.5 37.8 250", "Profit/Loss: $1,325.00 Return: 16.31%"),
    ("3 -100 -50", "Percentage change: -50.00%"),
    ("5 4250 1.75", "Fee: $74.38 Total paid: $4,324.38"),
]:
    replay(s, 23, data, expected)
for n, raw, expected in [
    (6, 10000 + 1250 - 450, 10800),
    (7, F("42.75") * 125, F("5343.75")),
    (11, F("6.5") / 100, F(".065")),
]:
    ns = run(s, n, env={"Decimal": D})[0]
    key = {6: "new_balance", 7: "transaction_value", 11: "rate"}[n]
    check(s, "block " + str(n), ns[key], expected)
counts = Counter(x[0] for x in out)
base = Counter(
    x["section"] for x in csv.DictReader((a.q / "foundation_checks.csv").open())
)
for r in rows:
    k = r["section"]
    if k in docs:
        r.update(
            benchmarks=counts[k] + base[k],
            math_finance="scoped Ch1 review and selected checks",
            explanation="scoped Ch1 review",
            sources="pages retrieved and selected claims checked",
        )
with (a.q / "ch01_checks.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["section", "case", "observed", "expected", "absolute tolerance"])
    w.writerows(out)
with tracker.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
print(counts, len(out), sum(int(r["benchmarks"]) for r in rows))
