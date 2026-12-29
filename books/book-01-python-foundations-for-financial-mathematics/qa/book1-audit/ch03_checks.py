"""Run after ch03_suites.py, from the root of a trusted Book 1 checkout."""

import csv, re, io
from collections import Counter
from contextlib import redirect_stdout
from decimal import localcontext, Decimal as D, Context, Inexact, ROUND_DOWN
from fractions import Fraction as F
from pathlib import Path
import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
docs = {}
for r in rows:
    k = r["section"]
    if k.startswith("3."):
        p = Path(r["path"])
        if a.blob(p) != r["blob"]:
            raise ValueError(p)
        docs[k] = p.read_text()
results = []


def check(k, name, x, y, tol=0):
    if abs(F(x) - y) > tol if tol else x != y:
        raise AssertionError(k, name, x, y)
    results.append([k, name, x, y, tol])


def rejected(k, name, exc, fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except Exception as e:
        check(k, name, type(e).__name__, exc.__name__)
    else:
        raise AssertionError(name)


def block(i, j):
    ns = {"__name__": "lesson"}
    with redirect_stdout(io.StringIO()), localcontext(Context(prec=28)):
        exec(a.code(3, i)[j - 1], ns)
    return ns


check("3.1", "ten years", block(1, 1)["value"], 10000 * F(21, 20) ** 10)
check("3.1", "single payment", block(1, 5)["present_value"](D(125), D(".25"), 1), 100)
for i, n in [(1, 3), (3, 17)]:
    check(
        f"3.{i}",
        "year end",
        block(i, n)["next_balance"](D(1000), D(".05"), D(100)),
        1150,
    )
classify = block(2, 20)["classify_cash_flow"]
for x, y in [("-1", "negative"), ("-0", "zero"), ("1", "positive")]:
    check("3.2", x, classify(D(x)), y)
rejected("3.2", "nonfinite", ValueError, classify, D("NaN"))
check(
    "3.2",
    "simple interest",
    block(2, 22)["simple_interest_value"](D(1000), D(".05"), 2),
    1100,
)
for v in [200, -200]:
    check(
        "3.3",
        f"outflow {v}",
        block(3, 16)["calculate_net_cash_flow"](D(500), D(v)),
        500 - v,
    )
for i, n in [(4, 15), (7, 10)]:
    ns = block(i, n)
    for target, answer in [(100, 0), (110, 1), (130, None)]:
        check(
            f"3.{i}",
            f"target {target}",
            ns["first_target_period"]([D(100), D(110), D(121)], D(target)),
            answer,
        )
check("3.4", "loss", block(4, 12)["investment_summary"](D(100), D(90)), (90, -10))
advance = block(5, 14)["advance_balance"]
for timing, y in [("beginning", 1155), ("end", 1150)]:
    check(
        "3.5",
        timing,
        advance(D(1000), D(".05"), contribution=D(100), contribution_timing=timing),
        y,
    )
rejected(
    "3.5",
    "unknown timing",
    ValueError,
    advance,
    D(1),
    D(0),
    contribution_timing="other",
)
append = block(5, 12)["append_cash_flow"]
check("3.5", "fresh lists", (append(D(1)), append(D(2))), ([1], [2]))
make = block(6, 19)["make_projector"]
projections = {r: make(D(r) / 100) for r in [3, 7]}
for j, r in enumerate((3, 7, 7, 3)):
    check(
        "3.6", f"closure {j}", projections[r](D(1000), 5), 1000 * F(100 + r, 100) ** 5
    )
for i, n in [(4, 15), (7, 10), (8, 4), (9, 1)]:
    fn = block(i, n)["future_value"]
    for r in [-10, 0, 5]:
        check(
            f"3.{i}",
            f"{r}% compound",
            fn(D(1000), periodic_rate=D(r) / 100, periods=2),
            1000 * F(100 + r, 100) ** 2,
        )
    rejected(
        f"3.{i}", "Boolean", TypeError, fn, D(100), periodic_rate=D(0), periods=True
    )
lib = block(14, 1)
k = "3.14"
for x in ["-0.9", "-0.01", "0", ".037", ".25"]:
    for n in [0, 1, 17, 1000]:
        q = (1 + F(x)) ** n
        for name, want in [
            ("accumulation_factor", q),
            ("discount_factor", 1 / q),
            ("future_value", 125 * q),
            ("present_value", 125 / q),
        ]:
            got = (
                lib[name](D(x), periods=n)
                if "factor" in name
                else lib[name](D(125), periodic_rate=D(x), periods=n)
            )
            check(k, f"{name} {x} {n}", got, want, abs(want) * F(2, 10**38))
for freq in [1, 4, 12, 365, 366]:
    for j in ["-.1", "0", ".12"]:
        r = F(j) / freq
        for i, n in [(10, 1), (14, 1)]:
            m = block(i, n)
            rate = m["periodic_rate_from_nominal"](D(j), periods_per_year=freq)
            tol = F(1, 10 ** (23 if i == 10 else 35))
            check(f"3.{i}", f"converted {j}/{freq}", rate, r, tol)
            check(
                f"3.{i}",
                f"EAR {j}/{freq}",
                m["effective_annual_rate"](rate, periods_per_year=freq),
                (1 + r) ** freq - 1,
                tol,
            )
        for i, n in [(11, 4), (14, 1)]:
            val = block(i, n)["present_value_from_nominal"](
                D(100), nominal_annual_rate=D(j), periods_per_year=freq, periods=freq
            )
            check(
                f"3.{i}",
                f"annual PV {j}/{freq}",
                val,
                100 / (1 + r) ** freq,
                F(1, 10**21),
            )
fixed = block(12, 2)["fixed_present_value"]
for amount, rate, n, y in [
    (125, ".25", 1, 100),
    (121, ".10", 2, 100),
    (900, "-.10", 1, 1000),
]:
    check(
        "3.13", f"known {amount}", fixed(D(amount), periodic_rate=D(rate), periods=n), y
    )
for prec in [3, 6, 28, 60]:
    with localcontext() as ctx:
        ctx.prec = prec
        ctx.rounding = ROUND_DOWN
        ctx.traps[Inexact] = True
        ctx.clear_flags()
        for i, fn in [(12, fixed), (14, lib["present_value"])]:
            got = fn(D(1000), periodic_rate=D(".037"), periods=17)
            check(
                f"3.{i}",
                f"caller {prec}",
                got,
                1000 * F(1000, 1037) ** 17,
                F(1, 10**35),
            )
            check(f"3.{i}", f"flags {prec}", any(ctx.flags.values()), False)
tiny = D("1e-1000038")
for sign in ["", "-"]:
    x = D(sign + "1e-45")
    check(
        k, "one period " + sign, lib["effective_annual_rate"](x, periods_per_year=1), x
    )
    rejected(
        k,
        "lost increment " + sign,
        ArithmeticError,
        lib["accumulation_factor"],
        x,
        periods=2,
    )
    rejected(
        k,
        "lost nominal " + sign,
        ArithmeticError,
        lib["periodic_rate_from_nominal"],
        D(sign + "1e-1000038"),
        periods_per_year=12,
    )
for name, r in [("present_value", "9"), ("future_value", "-.9")]:
    fn = lib[name]
    rejected(
        k, "underflow " + name, ArithmeticError, fn, tiny, periodic_rate=D(r), periods=1
    )
    for x, n in [(D(0), 1), (tiny, 0), (tiny, 1)]:
        check(k, f"{name} identity {x} {n}", fn(x, periodic_rate=D(0), periods=n), x)
s = "3.15-solutions"
for key, pat in [("3.15", r"^### Exercise (\d+) —"), (s, r"^\*\*(\d+)\.\*\*")]:
    check(
        key,
        "identifiers",
        list(map(int, re.findall(pat, docs[key], re.M))),
        list(range(1, 21)),
    )
for num, amt, rate, n, y in [
    (1, 1000, ".05", 2, F("1102.5")),
    (11, 2000, ".04", 3, F("2249.728")),
    (15, 1000, "-.10", 1, 900),
    (20, 1000, ".01", 12, 1000 * F(101, 100) ** 12),
]:
    check(
        s, f"FV {num}", lib["future_value"](D(amt), periodic_rate=D(rate), periods=n), y
    )
check(s, "PV 12", lib["present_value"](D(144), periodic_rate=D(".20"), periods=2), 100)
check(
    s,
    "EAR 13",
    lib["effective_annual_rate"](D(".02"), periods_per_year=4),
    F(51, 50) ** 4 - 1,
)
check(
    s,
    "PV 14",
    lib["present_value_from_nominal"](
        D("104.04"), nominal_annual_rate=D(".08"), periods_per_year=4, periods=2
    ),
    100,
)
counts = Counter(t[0] for t in results)
prior = Counter(
    r["section"] for r in csv.DictReader((a.q / "foundation_checks.csv").open())
)
for r in rows:
    key = r["section"]
    if key in docs:
        if not counts[key]:
            raise ValueError(key)
        r.update(
            benchmarks=counts[key] + prior[key],
            math_finance="scoped Ch3 checks",
            explanation="scoped Ch3 review",
            sources="pages retrieved and selected claims checked",
        )
with (a.q / "ch03_checks.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["section", "case", "observed", "reference", "absolute tolerance"])
    w.writerows(results)
with tracker.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
print(counts, len(results), sum(int(r["benchmarks"]) for r in rows))
