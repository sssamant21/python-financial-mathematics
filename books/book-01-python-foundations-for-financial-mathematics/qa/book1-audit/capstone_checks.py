"""Execute trusted examples from the Book 1 root after capstone_review.py."""

import csv, math, sys, tempfile, types, os
from collections import Counter
from fractions import Fraction as F
from datetime import datetime, timedelta, timezone
from decimal import Decimal as D, localcontext
from pathlib import Path
import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader((a.q / "sections.csv").open()))
results = []


def check(i, label, actual, expected):
    if isinstance(expected, (F, float)):
        ok = math.isclose(actual, float(expected), rel_tol=2e-14, abs_tol=0)
        mode = "relative 2e-14"
    else:
        ok = actual == expected
        mode = "exact"
    if not ok:
        raise ValueError(i, label, actual, expected)
    if isinstance(expected, F) and len(str(expected)) > 80:
        expected = float(expected)
    results.append((f"21.{i}", label, actual, expected, mode))


def reject(i, label, fn):
    try:
        fn()
    except ValueError:
        check(i, label, "ValueError", "ValueError")
    else:
        raise ValueError(i, label)


def load(i, j=0):
    mod = types.ModuleType(f"section{i}")
    sys.modules[mod.__name__] = mod
    exec(a.code(21, i)[j], mod.__dict__)
    return mod


for row in rows:
    if row["section"].startswith("21.") and a.blob(Path(row["path"])) != row["blob"]:
        raise ValueError(row)
with tempfile.TemporaryDirectory() as tmp:
    wd = Path(tmp)
    os.environ.update(MPLCONFIGDIR=tmp, MPLBACKEND="Agg")
    for name, src in a.files_for(21, 17, False, "", a.code(21, 17)).items():
        path = wd / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(src)
    sys.path.insert(0, tmp)
    import financial_toolkit as t

    if not Path(t.__file__).is_relative_to(wd):
        raise RuntimeError("import mismatch")
    for i, fn in [
        (1, load(1).present_value_one_period),
        (3, load(3, 1).present_value_one_period),
        (5, t.present_value_one_period),
    ]:
        for rate in [-0.875, 0.0, 0.25, 1e-16, 1e100]:
            check(i, f"PV {rate}", fn(125.0, rate), F(125) / (1 + F(rate)))
        reject(i, "total underflow", lambda: fn(5e-324, 1.0))
    q = load(2)
    for status in ("passed", "failed", "blocked", "not_run"):
        check(
            2,
            status,
            q.ready_for_review(
                [q.Requirement("R", "PV", "100", "oracle", status, "ref")]
            ),
            status == "passed",
        )
    with localcontext() as ctx:
        ctx.prec = 3
        for x, y in [("1.225", "1.22"), ("-1.235", "-1.24"), ("12345.675", "12345.68")]:
            check(4, x, load(4).round_to_example_cents(D(x)), D(y))
        check(4, "caller precision", ctx.prec, 3)
    for r in [-0.25, 0.0, 1e-16, 0.075, 0.25]:
        for n in [1, 2, 12, 60]:
            discount = [1 / (1 + F(r)) ** j for j in range(1, n + 1)]
            label = f"{r} for {n}"
            check(5, "FV " + label, t.future_value(125.0, r, n), 125 / discount[-1])
            check(5, "PV " + label, t.present_value(125.0, r, n), 125 * discount[-1])
            check(
                6,
                label,
                t.net_present_value([-100.0] + [5.0] * n, r),
                -100 + 5 * sum(discount),
            )
            if r >= 0:
                check(7, label, t.level_payment(500.0, r, n), 500 / sum(discount))
            check(
                8,
                label,
                t.fixed_coupon_bond_price(100.0, 0.0625, r, n),
                F(25, 4) * sum(discount) + 100 * discount[-1],
            )
    check(
        6, "lost denominator in 20.15", t.net_present_value([-1e16, 1e16], 1e-16), -1.0
    )
    for i in [5, 6]:
        fn = (
            t.present_value
            if i == 5
            else lambda v, r, n: t.net_present_value([0.0] * n + [v], r)
        )
        for p, r in [(1000, 3.0), (-1000, -0.75)]:
            check(i, f"chapter 20 scaling {p}", fn(2.0**p, r, 550), 2.0 ** (-p // 10))
    for start, end in [(100.0, 0.0), (100.0, 101.5), (32.0, 36.0)]:
        check(9, str(end), t.simple_price_return(start, end), F(end) / F(start) - 1)
    check(
        9,
        "path via 100 to 125 to 100",
        t.linked_return([0.25, -0.2]),
        (1 + F(0.25)) * (1 + F(-0.2)) - 1,
    )
    reject(9, "false total loss", lambda: t.simple_price_return(1e200, 1.0))
    for w in [0.0, 0.25, 0.5, 1.0]:
        check(
            10, str(w), t.portfolio_return([w, 1 - w], [0.25, -0.125]), (3 * w - 1) / 8
        )
    reject(10, "unbalanced", lambda: t.portfolio_return([0.5, 0.4], [0.0, 0.0]))
    reject(10, "weight excess below loss floor",
           lambda: t.portfolio_return([0.5, 0.5000000000005], [-1.0, -1.0]))
    reject(10, "rounded false loss",
           lambda: t.portfolio_return([0.75, 0.25], [-1.0, math.nextafter(-1.0, 0.0)]))
    check(10, "linked true loss", t.linked_return([t.portfolio_return([0.5, 0.5], [-1.0, -1.0])]), -1.0)
    reject(10, "linked return boundary", lambda: t.linked_return([-1.0000000000005]))
    for shift in [0.0, 1e12]:
        summary = t.summarize_sample([shift + x for x in (1, 2, 3, 4)])
        check(11, str(shift), summary.sample_variance, F(5, 3))
        check(11, "sd " + str(shift), summary.sample_stddev, math.sqrt(5 / 3))
    for p, count in [(0.0, 0), (0.5, 11), (1.0, 20)]:
        data = t.simulate_two_outcome(100.0, 0.1, -0.1, p, 20, 42).terminal_values
        check(12, f"up count seed 42 {p}", data.count(110.0), count)
        check(12, f"mean {p}", sum(data) / 20, 90 + count)
    now = datetime(2025, 1, 1, tzinfo=timezone.utc)
    later = now + timedelta(hours=1)
    x = dict(
        instrument="A",
        currency="USD",
        price=80.0,
        observed_at=now,
        available_at=now,
        source="example",
    )
    y = dict(x, price=90.0, observed_at=later, available_at=later)
    check(13, "cutoff inclusive", t.validated_price_return(x, y, later), F(1, 8))
    reject(13, "lookahead", lambda: t.validated_price_return(x, y, now))
    reject(
        13,
        "currency",
        lambda: t.validated_price_return(x, dict(y, currency="EUR"), later),
    )
    import matplotlib.pyplot as plt

    fig, ax = t.plot_price_series([now, later], [80.0, 90.0], "A", "USD", "Close")
    try:
        fig.canvas.draw()
        check(
            14,
            "UTC hour label",
            "01:00:00" in ax.get_xticklabels()[-1].get_text(),
            True,
        )
        check(14, "series", list(ax.lines[0].get_ydata()), [80.0, 90.0])
    finally:
        plt.close(fig)
    check(
        15,
        "loan as cash flow",
        t.net_present_value([0.0] + [t.level_payment(500.0, 0.125, 12)] * 12, 0.125),
        500.0,
    )
    check(
        15,
        "bond replication",
        t.fixed_coupon_bond_price(100.0, 0.0625, 0.125, 3),
        t.net_present_value([0.0, 6.25, 6.25, 106.25], 0.125),
    )
    meta = load(16)
    record = dict(status="passed", python="3", revision="x", command="test")
    check(
        16,
        "canonical bytes",
        meta.metadata_bytes(record),
        b'{"command":"test","python":"3","revision":"x","status":"passed"}',
    )
    reject(16, "status", lambda: meta.metadata_bytes(dict(record, status="done")))
    case = load(17).build_case()
    for key, ref in dict(
        portfolio_return=0.04,
        cross_section_variance=0.01125,
        simulation_mean=101.0,
        bond_price=100.0,
        loan_payment=1100.0,
        cashflow_npv=F(110) / (1 + F(0.1)) - 100,
    ).items():
        check(17, key, case[key], ref)
    check(
        18,
        "expected terminal",
        sum(
            t.simulate_two_outcome(100.0, 0.1, -0.1, p, 2, 1).terminal_values[0]
            for p in (0.0, 1.0)
        )
        / 2,
        100.0,
    )
    check(
        18,
        "sensitivity",
        t.present_value(110.0, 0.11, 1) < t.present_value(110.0, 0.10, 1),
        True,
    )
counts = Counter(r[0] for r in results)
for row in rows:
    if row["section"] in counts:
        row.update(
            benchmarks=counts[row["section"]],
            math_finance="selected capstone checks only",
            sources="retrieved, see capstone_sources.tsv",
        )
with (a.q / "capstone_checks.csv").open("w", newline="") as out:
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
