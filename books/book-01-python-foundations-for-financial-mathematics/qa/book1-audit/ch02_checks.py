"""From Book 1 root after ch01_checks.py. Execute only trusted manuscript text."""

import ast, csv, io, re
from collections import Counter
from contextlib import redirect_stdout
from decimal import Decimal as D, localcontext, Context
from fractions import Fraction as F
from pathlib import Path
import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
docs = {}
s = "2.13-solutions"
project = "2.12"
for row in rows:
    k = row["section"]
    if k.startswith("2."):
        p = Path(row["path"])
        if a.blob(p) != row["blob"]:
            raise ValueError(k)
        docs[k] = p.read_text()
results = []


def check(k, label, got, want, tol=0):
    if abs(F(got) - want) > tol if tol else got != want:
        raise AssertionError((k, label, got, want))
    results.append([k, label, got, want, tol])


def run(k, n, ns=None, **changes):
    if ns is None:
        ns = {"Decimal": D}
    tree = ast.parse(a.blocks(docs[k])[n - 1])
    # Substitute named example assignments only. Other inputs are prior fragment context.
    ns.update(changes)
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ):
            name = node.targets[0].id
            if name in changes:
                node.value = ast.Name(id=name, ctx=ast.Load())
    with redirect_stdout(io.StringIO()) as f, localcontext(Context(prec=28)):
        exec(compile(ast.fix_missing_locations(tree), k, "exec"), ns)
    ns["_output"] = f.getvalue().splitlines()
    return ns


def pv(flows, r):
    return sum(F(c) / (1 + r) ** i for i, c in enumerate(flows, 1))


def fv(b, c, r, t):
    q = (1 + r) ** t
    return b * q + c * ((q - 1) / r if r else t)


tiny = F(1, 10**20)
for x in [".009", ".010", ".011"]:
    for k, n, args in [
        ("2.1", 8, dict(difference=D(x), tolerance=D(".01"))),
        ("2.2", 14, dict(system_a=D(1), system_b=D(1) + D(x))),
        ("2.4", 18, dict(difference=D(x), tolerance=D(".01"))),
    ]:
        check(
            k, "reconcile " + x, run(k, n, **args)["is_reconciled"], F(x) <= F(1, 100)
        )
check("2.1", "NaN balance", run("2.1", 17)["is_valid_balance"], False)
for exposure in (10, 11):
    for diff in (0, 1, 2, 3):
        check(
            "2.2",
            f"exposure {exposure} gap {diff}",
            run(
                "2.2",
                16,
                exposure=exposure,
                exposure_limit=10,
                difference=diff,
                tolerance=1,
                materiality_threshold=3,
            )["requires_review"],
            exposure == 11 or diff == 3,
        )
for r, y in [
    (".0499", "Below Target"),
    (".05", "Target"),
    (".0999", "Target"),
    (".10", "High"),
]:
    check("2.3", "band " + r, run("2.3", 8, return_rate=D(r))["classification"], y)
ns = run("2.4", 25)
check("2.4", "holding return", run("2.4", 26, ns)["return_rate"], F(12, 100))
check("2.4", "band", run("2.4", 27, ns)["classification"], "High")
ns = run("2.5", 12)
for name, v in [("positive_total", 1150), ("negative_total", -1000)]:
    check("2.5", name, ns[name], v)
check("2.5", "fee", run("2.5", 17)["raw_fee"], F(75, 2))
for n, key, y in [
    (5, "balance", 10000),
    (7, "periods", 4),
    (7, "balance", F("12155.0625")),
    (8, "balance", 10400),
]:
    check("2.6", f"{n} {key}", run("2.6", n)[key], y)
ns = run("2.7", 14)
check("2.7", "trace end", ns["balance"], 1450)
check("2.7", "ledger", run("2.7", 15, ns)["differences"], [0] * 3)
for flows, y in [([100, 0, 100], 16604), ([100, 100], 17355)]:
    check("2.7", str(flows), round(pv(flows, F(1, 10)) * 100), y)
check(
    "2.8",
    "discounted receipts",
    run("2.8", 24)["present_value"],
    pv([200, 300, 500], F(1, 20)),
    tiny,
)
for i, line in enumerate(run("2.8", 45)["_output"], 1):
    check("2.8", f"discount {i}", D(line.split()[1]), F(50, 53) ** i, tiny)
check(
    "2.9",
    "monthly labels",
    [int(l.split()[-1]) for l in run("2.9", 10)["_output"]],
    list(range(1, 37)),
)
for i, line in enumerate(run("2.9", 12)["_output"]):
    g, r = 2 + i // 3, 7 + i % 3
    check(
        "2.9",
        f"TV {g} {r}",
        D(line.split("$")[1].replace(",", "")),
        F(100000 * (100 + g), r - g),
        F(1, 200),
    )
for i, line in enumerate(run("2.9", 18)["_output"]):
    r, t = (4, 7, 10)[i // 5], 1 + i % 5
    check(
        "2.9",
        f"{r}% year {t}",
        D(line.split("$")[1].replace(",", "")),
        50000 * F(100 + r, 100) ** t,
        F(1, 200),
    )
ns = run("2.10", 6)
check("2.10", "payoff month", ns["month"], 12)
check(
    "2.10",
    "partial payment",
    ns["payment"],
    fv(10000, -900, F(1, 100), 11) * F(101, 100),
    tiny,
)
for n, key, v in [
    (23, "target_year", 11),
    (24, "evaluated", 8),
    (24, "skipped", 1),
    (25, "period", 4),
]:
    check("2.10", key, run("2.10", n)[key], v)
for r, y in [
    (".08", 2060000),
    (".07", 2575000),
    (".03", None),
    (".02", None),
    ("NaN", None),
]:
    check("2.11", "TV " + r, run("2.11", 15, discount_rate=D(r))["terminal_value"], y)
check("2.11", "text rate", run("2.11", 17)["annual_rate"], F(75, 1000))
for label, b, c, target, horizon, rates in [
    ("project", 25000, 5000, 100000, 20, [3, 5, 7, 9]),
    ("39", 15000, 6000, 75000, 20, [4]),
    ("40", 15000, 6000, 75000, 20, [2, 4, 6, 8]),
    ("59", 30000, 6000, 150000, 25, [2, 4, 6, 8]),
    ("zero", 100, 1, 100, 5, [1, -2]),
    ("last", 100, 5, 125, 5, [0, 0, -1]),
    ("miss", 100, 0, 120, 5, [-2, 0]),
    ("ties", 100, 0, 108, 2, [8, 8, 4]),
]:
    args = dict(
        initial_investment=D(b),
        annual_contribution=D(c),
        target_balance=D(target),
        maximum_years=horizon,
        return_scenarios=[D(r) / 100 for r in rates],
    )
    if label in ("39", "40", "59"):
        data = run(s, 12 if label == "59" else 36)
        if label == "40":
            run(s, 37, data)
        args = {k: data[k] for k in args}
    ns = run(project, 1, **({} if label == "project" else args))
    k = s if label.isdigit() else project
    check(
        k,
        label + " counts",
        (len(ns["results"]), len(ns["rejections"])),
        (len(rates), 2 if label == "59" else 0),
    )
    years = []
    for j, r in enumerate(rates):
        path = [fv(b, c, F(r, 100), t) for t in range(horizon + 1)]
        year = next((t for t, v in enumerate(path) if v >= target), None)
        years.append(year)
        row = ns["results"][j]
        check(
            k,
            f"{label} position {j+1}",
            (row["scenario_number"], row["annual_return"], row["target_year"]),
            (j + 1, F(r, 100), year),
        )
        end = path[horizon if year is None else year]
        check(k, f"{label} balance {j+1}", row["ending_balance"], end, tiny)
        if label in ("project", "40", "59"):
            amount = f"${round(end*100)//100:,}.{round(end*100)%100:02d}"
            check(
                k,
                f"{label} printed {r}",
                any(
                    l.startswith(f"| {r}% |") and f"| {year} | {amount} |" in l
                    for l in docs[k].splitlines()
                ),
                True,
            )
    best = min((x for x in years if x is not None), default=None)
    run(s, 43, ns)
    check(
        s,
        label + " earliest",
        (ns["earliest_year"], ns["earliest_scenarios"]),
        (best, [i for i, x in enumerate(years, 1) if x is not None and x == best]),
    )
for bad in [True, 0, 101]:
    ns = run(project, 1, return_scenarios=[D(".05"), D("NaN")])
    run(s, 43, ns)
    run(project, 1, ns, maximum_years=bad)
    check(
        project,
        f"rerun {bad}",
        (
            bool(ns["errors"]),
            ns["results"],
            ns["rejections"],
            ns["total_scenarios"],
            ns["evaluated_scenarios"],
            ns["rejected_scenarios"],
            ns["target_reached_scenarios"],
            ns["target_not_reached_scenarios"],
        ),
        (True, [], [], 0, 0, 0, 0, 0),
    )
    try:
        run(s, 43, ns)
    except ValueError as e:
        check(
            s,
            f"blocked {bad}",
            str(e),
            "Resolve shared validation errors before ranking scenarios.",
        )
    else:
        raise AssertionError(bad)
check(project, "empty", run(project, 1, return_scenarios=[])["errors"], [])
rate = D("0." + "9" * 29)
ns = run(
    project,
    1,
    initial_investment=D(1),
    annual_contribution=D(0),
    target_balance=D(2),
    maximum_years=1,
    return_scenarios=[rate],
)
check(
    project,
    "documented rounding divergence (internal year, exact reached)",
    (ns["results"][0]["target_year"], 1 + F(rate) >= 2),
    (1, False),
)
for k, pattern in [
    ("2.13", r"^### Exercise 2\.13\.(\d+) —"),
    (s, r"^#{2,3} (?:Solution )?2\.13\.(\d+) —"),
]:
    check(
        k,
        "exercise identifiers",
        list(
            map(
                int,
                re.findall(
                    pattern, docs[k].split("## Reference-Solution Principles")[0], re.M
                ),
            )
        ),
        list(range(1, 61)),
    )
for n, key, want in [
    (1, "target_reached", False),
    (2, "is_negative", True),
    (3, "is_valid", True),
    (4, "passes_screen", True),
    (5, "valid_relationship", True),
    (8, "classification", "positive"),
    (9, "classification", "Moderate liquidity"),
    (13, "supported_chained", True),
    (14, "classification", "Above target"),
    (15, "passes_screen", True),
    (16, "status", "Target already funded"),
    (17, "balance", 22500),
    (18, "balance", 10000 * F(21, 20) ** 10),
    (20, "first_year", 6),
    (21, "first_year", 23),
    (22, "total", 500),
    (23, "positive", 3),
    (27, "period", 20),
    (29, "period", 12),
    (31, "target_year", 16),
    (32, "processed", 3),
    (33, "rejected", 2),
    (34, "target_year", 16),
    (35, "finite_rates", [True, False, False, False]),
    (38, "_output", ["4 2 1 2 1 1"]),
    (41, "internal_reached", False),
    (41, "business_reached", True),
]:
    check(s, f"block {n} {key}", run(s, n)[key], want)
check(s, "PV 22", run(s, 24)["total_pv"], pv([5000, 6000, 7000], F(2, 25)), tiny)
for r, v in run(s, 39)["results"]:
    check(s, "PV 42 " + str(r), v, pv([10000, 12000, 15000], F(r)), tiny)
for n in [19, 40]:
    ns = run(s, n)
    for key in ["end_balance", "begin_balance" if n == 19 else "beginning_balance"]:
        check(
            s,
            f"{n} {key}",
            ns[key],
            fv(10000, 2000 if key == "end_balance" else 2100, F(1, 20), 5),
        )
counts = Counter(x[0] for x in results)
base = Counter(
    x["section"]
    for f in ("foundation_checks.csv", "input_checks.csv")
    for x in csv.DictReader((a.q / f).open())
)
for row in rows:
    k = row["section"]
    if k in docs:
        row.update(
            benchmarks=base[k] + counts[k],
            math_finance="scoped Ch2 checks",
            explanation="scoped Ch2 review",
            sources="pages retrieved and selected claims checked",
        )
with (a.q / "ch02_checks.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["section", "case", "observed", "reference", "absolute tolerance"])
    w.writerows(results)
with tracker.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
print(counts, len(results), sum(int(r["benchmarks"]) for r in rows))
