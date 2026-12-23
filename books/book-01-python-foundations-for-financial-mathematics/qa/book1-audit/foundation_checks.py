"""Run after foundation_review.py from the Book 1 root."""

import csv, contextlib, io, re, subprocess, sys, tempfile
from collections import Counter
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from pathlib import Path
import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
results = []


def block(k, n):
    r = next(r for r in rows if r["section"] == k)
    p = Path(r["path"])
    if a.blob(p) != r["blob"]:
        raise RuntimeError(k)
    return a.blocks(p.read_text())[n - 1]


def check(k, label, value, expected):
    if isinstance(expected, F):
        delta = abs(F(value) - expected)
        if delta > max(abs(expected), 1) * F(1, 10**24):
            raise AssertionError((k, label, value, expected))
        how = "error <= 1e-24 times max(1,abs(reference))"
    else:
        if value != expected:
            raise AssertionError((k, label, value, expected))
        how = "exact"
    results.append((k, label, value, expected, how))


def console(k, n, args, patterns):
    with tempfile.TemporaryDirectory() as wd:
        proc = subprocess.run(
            [sys.executable, "-c", block(k, n)],
            input="\n".join(args) + "\n",
            text=True,
            capture_output=True,
            cwd=wd,
            check=True,
            timeout=15,
        )
        for pattern in patterns:
            found = re.search(pattern, proc.stdout, re.I)
            if not found:
                raise AssertionError((k, args, pattern, proc.stdout[-220:]))
            check(k, "menu " + ",".join(args) + " matches " + pattern, True, True)


for k, n in [("1.12", 15), ("1.13-solutions", 23)]:
    for value, fee, total in [
        ("0.004999999999999999999999999999999", "0.00", "0.00"),
        ("0.005", "0.01", "0.02"),
        ("0.005000000000000000000000000000001", "0.01", "0.02"),
    ]:
        console(
            k,
            n,
            ["5", value, "100"],
            [r"Fee:\s*\$" + re.escape(fee), r"Total paid:\s*\$" + re.escape(total)],
        )
    for rate, interest, ending in [
        ("0.49999999999999999999999999999999", "0.00", "1.00"),
        ("0.5", "0.01", "1.01"),
    ]:
        console(
            k,
            n,
            ["1", "1", rate, "1"],
            [
                r"Interest:\s*\$" + re.escape(interest),
                r"Ending balance:\s*\$" + re.escape(ending),
            ],
        )
    console(
        k,
        n,
        ["2", "100", "10", "2"] + (["1"] if k == "1.12" else []),
        [r"Future value:\s*\$121\.00"],
    )
    console(k, n, ["3", "80", "60"], [r"Percentage change:\s*-25\.00%"])
    console(
        k, n, ["4", "10", "12", "3"], [r"Profit/Loss:\s*\$6\.00", r"Return:\s*20\.00%"]
    )
    console(
        k,
        n,
        ["6", "5.0001", "5", "0.0001"],
        ["WITHIN TOLERANCE" if k == "1.12" else "RECONCILED"],
    )
    console(k, n, ["6", "5.0001", "5", "0.00009"], ["RECONCILIATION EXCEPTION"])
    console(k, n, ["1", "NaN", "10", "1"], ["Invalid"])
    console(
        k, n, ["3", "0", "1"], ["cannot be calculated" if k == "1.12" else "Invalid"]
    )
    console(k, n, ["5", "-1", "100"], ["Invalid"])
console(
    "1.13-solutions",
    19,
    ["0.004999999999999999999999999999999", "1", "1", "100"],
    [r"Purchase fee:\s*\$0\.00", r"Sale fee:\s*\$1\.00"],
)


def module(k, n):
    scope = {"__name__": "review"}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(block(k, n), scope)
    return scope


runs = module("2.12", 1)["results"]
check("2.12", "scenario count", len(runs), 4)
for rate, run in zip([3, 5, 7, 9], runs):
    r = F(rate, 100)
    for year in range(21):
        balance = 25000 * (1 + r) ** year + 5000 * ((1 + r) ** year - 1) / r
        if balance >= 100000:
            break
    check("2.12", f"first target year at {rate}%", run["target_year"], year)
    check(
        "2.12",
        f"ordinary annuity with year-end payments {rate}%",
        run["ending_balance"],
        balance,
    )
fv7 = module("3.7", 10)["future_value"]
fv8 = module("3.8", 4)["future_value"]
tv = module("3.9", 1)
rates = module("3.10", 1)
compose = module("3.11", 4)["present_value_from_nominal"]
fixed = module("3.12", 2)["fixed_present_value"]
for rate in ["-0.125", "0", "0.05", "0.25"]:
    r = D(rate)
    for n in [1, 2, 12]:
        label = f"{r}, {n} periods"
        growth = (1 + F(r)) ** n
        for k, fn in [("3.7", fv7), ("3.8", fv8)]:
            check(k, label, fn(D(100), r, n), 100 * growth)
        check(
            "3.9",
            "FV " + label,
            tv["future_value"](D(100), periodic_rate=r, periods=n),
            100 * growth,
        )
        check(
            "3.9",
            "PV " + label,
            tv["present_value"](D(100), periodic_rate=r, periods=n),
            100 / growth,
        )
        check("3.10", label, rates["discount_factor"](r, periods=n), 1 / growth)
        check(
            "3.11",
            label,
            compose(D(100), nominal_annual_rate=r * 4, periods_per_year=4, periods=n),
            100 / growth,
        )
        with localcontext() as ctx:
            ctx.prec = 5
            check(
                "3.12",
                "low caller precision " + label,
                fixed(D(100), periodic_rate=r, periods=n),
                100 / growth,
            )
counts = Counter(x[0] for x in results)
for r in rows:
    if r["section"] in counts:
        r.update(
            benchmarks=counts[r["section"]],
            math_finance="selected foundation checks only",
        )
with (a.q / "foundation_checks.csv").open("w") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(["section", "case", "observed", "reference", "comparison"])
    w.writerows(results)
with tracker.open("w") as h:
    w = csv.DictWriter(h, fieldnames=rows[0], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(counts, len(results), sum(int(r["benchmarks"] or 0) for r in rows))
