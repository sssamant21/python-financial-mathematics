"""Exercise trusted 2.12 and 20.8 source, with the bounded teaching adapters."""

import ast, csv, io, contextlib
from pathlib import Path
from collections import Counter
from array import array
from decimal import Decimal as D, localcontext, Inexact, ROUND_DOWN
import audit as a
from input_boundary import MAX_BYTES, read_schedule, read_scenarios

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))


def source(k):
    row = next(r for r in rows if r["section"] == k)
    p = Path(row["path"])
    if a.blob(p) != row["blob"]:
        raise RuntimeError(k)
    return a.blocks(p.read_text())[0]


scenario = ast.parse(source("2.12"))
fields = (
    "initial_investment",
    "annual_contribution",
    "target_balance",
    "maximum_years",
    "return_scenarios",
)
# Substitute only the five literal input assignments. All guards, arithmetic and
# reporting statements execute as printed, including the local Decimal context.
seen = []
for node in scenario.body:
    if (
        isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in fields
    ):
        key = node.targets[0].id
        seen.append(key)
        node.value = ast.parse(f"provided[{key!r}]", mode="eval").body
if tuple(seen) != fields:
    raise ValueError(seen)
model = compile(ast.fix_missing_locations(scenario), "scenario", "exec")


def project(inputs):
    ns = {"provided": inputs}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(model, ns)
    return ns


scope = {"__name__": "inputs"}
exec(source("20.8"), scope)
npv = scope["npv"]
tests = []


def check(k, label, actual, expected):
    if actual != expected:
        raise AssertionError(k, label, actual, expected)
    tests.append((k, label, actual, expected))


def rejected(k, label, fn):
    try:
        fn()
    except ValueError:
        check(k, label, "ValueError", "ValueError")
    else:
        raise AssertionError(label)


k = "2.12"
s = b"USD 25000 USD 5000 USD 100000 20\nannual-fraction 0.05"
valid = read_scenarios(io.BytesIO(s))._asdict()
for precision in (2, 28, 60):
    with localcontext() as ctx:
        ctx.prec = precision
        ctx.rounding = ROUND_DOWN
        ctx.traps[Inexact] = True
        ctx.clear_flags()
        result = project(valid)["results"][0]
        check(
            k, "year at caller precision " + str(precision), result["target_year"], 10
        )
        check(
            k,
            "balance at caller precision " + str(precision),
            result["ending_balance"],
            D("103611.82834718017578125"),
        )
        check(k, "caller flags " + str(precision), any(ctx.flags.values()), False)
for field in fields[:3]:
    for j, bad in enumerate(
        ("123", 1, 0.1, True, None, D("sNaN"), D("Infinity"), D("1e101"), D("9" * 101))
    ):
        run = project(dict(valid, **{field: bad}))
        check(
            k,
            f"{field} invalid fixture {j}",
            bool(run["errors"])
            and run["results"] == []
            and run["rejections"] == []
            and run["evaluated_scenarios"] == run["rejected_scenarios"] == 0,
            True,
        )
for label, old, new in [
    ("mixed currency", b"USD 5000", b"EUR 5000"),
    ("rate units", b"annual-fraction", b"percent"),
    ("float syntax", b"0.05", b"5e-2"),
    ("horizon", b"20\n", b"101\n"),
    ("negative deposit", b"5000 ", b"-1 "),
    ("NaN", b"25000", b"NaN"),
    ("too many digits", b"25000", b"9" * 101),
    ("boundary", b"0.05", b"-1"),
]:
    rejected(k, label, lambda: read_scenarios(io.BytesIO(s.replace(old, new))))
for count in (1000, 1001):
    case = s + b"\nannual-fraction 0" * (count - 1)
    if count == 1000:
        check(
            k,
            "limit",
            len(project(read_scenarios(io.BytesIO(case))._asdict())["results"]),
            count,
        )
    else:
        rejected(k, "scenario excess", lambda: read_scenarios(io.BytesIO(case)))
k = "20.8"
for i, x in enumerate(
    (
        array("B", [1, 2]),
        array("d", [1.0, 2.0]),
        memoryview(b"ab"),
        bytearray(b"ab"),
        b"ab",
        "123",
        {1: 2},
        {1.0, 2.0},
        frozenset([1.0]),
    )
):
    rejected(k, "direct input " + str(i), lambda: npv(x, 0.0))


class Guarded(array):
    def __iter__(self):
        raise AssertionError("buffer was iterated")


rejected(k, "buffer before iteration", lambda: npv(Guarded("d", [1.0]), 0.0))


class Broken:
    def __iter__(self):
        raise AssertionError("iterator requested")


rejected(k, "invalid rate before iter", lambda: npv(Broken(), -1.0))
seen = []


def stream():
    for i in range(1002):
        seen.append(i)
        yield 1.0


rejected(k, "excess generator", lambda: npv(stream(), 0.0))
check(k, "read count", len(seen), 1001)
check(k, "count boundary", npv([1.0] * 1000, 0.0), 1000.0)
error = TypeError("source failure")


def late():
    yield 1.0
    raise error


try:
    npv(late(), 0.0)
except TypeError as e:
    check(k, "late exception identity", e is error, True)
else:
    raise AssertionError("late exception")
base = b"annual-fraction 0.25\n0 USD -100\n1 USD 150"
check(k, "USD annual NPV", npv(*read_schedule(io.BytesIO(base))), 20.0)
for label, data in [
    ("duplicate", base + b"\n1 USD 5"),
    ("reverse", b"annual-fraction 0\n1 USD 10\n0 USD 1"),
    ("gap", base.replace(b"1 USD", b"2 USD")),
    ("currency", base.replace(b"USD", b"JPY")),
    ("unit", base.replace(b"annual", b"monthly")),
    ("boundary", base.replace(b"0.25", b"-0.9999999999999999999")),
    ("byte limit", b"a" * (MAX_BYTES + 1)),
    ("non ASCII", base + b"\xff"),
    ("short header", b"0 USD 10"),
    ("excess count", base + b"".join(f"\n{i} USD 1".encode() for i in range(2, 1001))),
]:
    rejected(k, label, lambda: read_schedule(io.BytesIO(data)))
counts = Counter(x[0] for x in tests)
for r in rows:
    if r["section"] in counts:
        original = "foundation" if r["section"] == "2.12" else "testing"
        prior = sum(
            x["section"] == r["section"]
            for x in csv.DictReader((a.q / (original + "_checks.csv")).open())
        )
        r.update(
            benchmarks=prior + counts[r["section"]],
            math_finance="selected " + original + " and input checks only",
        )
with (a.q / "input_checks.csv").open("w") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["section", "case", "actual", "expected"])
    w.writerows(tests)
with tracker.open("w") as out:
    w = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(counts, sum(int(r["benchmarks"] or 0) for r in rows))
