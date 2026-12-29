"""Run from Book 1 root after testing_review.py. Execute only trusted manuscript code."""

import csv
import math
import sys
import types
from collections import Counter
from fractions import Fraction
from pathlib import Path

import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row["section"].startswith("20."):
        i = int(row["section"][3:])
        p = Path(row["path"])
        if a.blob(p) != row["blob"]:
            raise RuntimeError(p)
        mod = types.ModuleType(f"testing{i}")
        sys.modules[mod.__name__] = mod
        exec(
            compile(
                (
                    a.blocks(p.read_text())[1]
                    if i == 15
                    else max(a.blocks(p.read_text()), key=len)
                ),
                str(p),
                "exec",
            ),
            mod.__dict__,
        )
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = (
        actual == expected
        if exact
        else math.isclose(actual, float(expected), rel_tol=2e-12, abs_tol=0.0)
    )
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f"20.{i}", label, actual, expected, "exact" if exact else "close"))


def rejected(i, label, func):
    try:
        func()
    except ValueError:
        check(i, label, "ValueError", "ValueError", True)
    else:
        raise ValueError(i, label)


def prior(section):
    row = next(r for r in rows if r["section"] == section)
    path = Path(row["path"])
    if a.blob(path) != row["blob"]:
        raise RuntimeError(path)
    mod = types.ModuleType("prior" + section)
    sys.modules[mod.__name__] = mod
    exec(
        compile(max(a.blocks(path.read_text()), key=len), str(path), "exec"),
        mod.__dict__,
    )
    return mod


import io, unittest
from decimal import Decimal as D, ROUND_HALF_EVEN, ROUND_HALF_UP

for i in (1, 2, 5, 7, 8, 9, 10, 11, 12, 13, 15):
    f = (
        m[i].calculate_npv
        if i == 10
        else (lambda c, r: m[13].run(c, r, "check")["npv"]) if i == 13 else m[i].npv
    )
    for rate in (-0.75, -0.05, 0.0, 0.08, 1.5):
        flows = [-99.0, 0.0, 23.0, 107.0]
        ref = sum(
            Fraction(c) / (1 + Fraction(str(rate))) ** t for t, c in enumerate(flows)
        )
        check(i, f"periodic {rate}", f(flows, rate), ref)
    rejected(i, "boundary", lambda: f([1.0], -1.0))
    rejected(i, "empty", lambda: f([], 0.0))
    if i == 15:
        rejected(i, "lost rate", lambda: f([-1e16, 1e16], 1e-16))
        continue
    for power, rate in [(1000, 3.0), (-1000, -0.75)]:
        check(
            i,
            f"scaled {power}",
            f([0.0] * 550 + [2.0**power], rate),
            2.0 ** (-power // 10),
            True,
        )
    check(i, "zero tail", f([5.0] + [0.0] * 550, -0.75), 5.0, True)
    for name, c, r in [("underflow", 1.0, 3.0), ("overflow", 1.0, -0.75)]:
        try:
            f([0.0] * 550 + [c], r)
        except (ArithmeticError, ValueError) as e:
            check(
                i,
                name,
                type(e).__name__,
                {9: "FinancialNumericalError", 10: "ArithmeticError"}.get(
                    i, "ValueError"
                ),
                True,
            )
        else:
            raise AssertionError(name)
for i in (3, 4, 14, 16):
    f = m[i].pv_one if i == 16 else m[i].present_value
    for r in [-0.5, 0.0, 0.125]:
        check(i, f"PV {r}", f(90.0, r, *([1] if i < 5 else [])), 90 / (1 + Fraction(r)))
    if i < 5:
        for power, r in [(1000, 3.0), (-1000, -0.75)]:
            check(
                i, f"scaled {power}", f(2.0**power, r, 550), 2.0 ** (-power // 10), True
            )
previous = prior("19.1")
for i in (2, 6, 11):
    for end in ("95", "105"):
        got = (
            m[i].simple_return("100", end)
            if i == 6
            else m[i].decimal_return(D(100), D(end))
        )
        check(i, "return " + end, got, (D(end) - 100) / 100, True)
        check(
            i, "19.1 return " + end, got, previous.simple_return(D(100), D(end)), True
        )
for mode, answer in [(ROUND_HALF_EVEN, "2.34"), (ROUND_HALF_UP, "2.35")]:
    check(6, mode, m[6].round_cents("2.345", mode), D(answer), True)
check(
    7,
    "weighted return",
    m[7].portfolio_return([0.25, 0.75], [-0.1, 0.2]),
    Fraction(1, 8),
)
check(5, "inclusive tolerance", m[5].close_to_reference(9, 8, 0, 0.125), True, True)
check(5, "asymmetric reference", m[5].close_to_reference(7, 6, 0, 0.15), False, True)


def exercise(i, src):
    mod = types.ModuleType("probe")
    exec(src, mod.__dict__)
    if i == 15:
        sys.modules["finlib"] = mod
        exec(a.code(20, 15)[3], mod.__dict__)
    return unittest.TextTestRunner(stream=io.StringIO()).run(
        unittest.defaultTestLoader.loadTestsFromModule(mod)
    )


for i, old, new, label in [
    (
        i,
        "-period * math.log1p(rate)",
        "period * math.log1p(rate)",
        "reverse discount sign",
    )
    for i in range(1, 14)
    if i != 6
] + [
    (6, "rounding=mode", "rounding=ROUND_HALF_EVEN", "ignore rounding policy"),
    (5, "at + rt * abs(b)", "at + rt * abs(a)", "wrong reference"),
    (15, "reversed(cashflows)", "cashflows", "reverse timing"),
    (15, "value / denominator", "value * denominator", "compound"),
    (
        15,
        "if rate and denominator",
        "if False and denominator",
        "drop small rate guard",
    ),
]:
    src = a.code(20, i)[1] if i == 15 else max(a.code(20, i), key=len)
    baseline = exercise(i, src)
    if not baseline.wasSuccessful() or not baseline.testsRun or old not in src:
        raise RuntimeError(i, label)
    trial = exercise(i, src.replace(old, new, 1))
    check(
        i, "mutation " + label, len(trial.failures) + len(trial.errors) > 0, True, True
    )
counts = Counter(r[0] for r in results)
for row in rows:
    if row["section"] in counts:
        row.update(
            benchmarks=counts[row["section"]],
            math_finance="selected testing checks only",
            sources="retrieved, see testing_sources.tsv",
        )
with (a.q / "testing_checks.csv").open("w", newline="") as out:
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["section", "case", "observed", "reference", "comparison"])
    writer.writerows(results)
with tracker.open("w", newline="") as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(
    len(results),
    sum(int(r["benchmarks"] or 0) for r in rows),
    Counter(r["strict"] for r in rows),
)
