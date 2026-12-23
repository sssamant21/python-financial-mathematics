"""Run from Book 1 root after numerics_review.py. Execute only trusted manuscript code."""

import csv
import math
import sys
import types
from collections import Counter
import numpy as np
from datetime import date, timedelta
from scipy.stats import norm
import mpmath as mp
from pathlib import Path

import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row["section"].startswith("17."):
        i = int(row["section"][3:])
        p = Path(row["path"])
        if a.blob(p) != row["blob"]:
            raise RuntimeError(p)
        mod = types.ModuleType(f"numerics{i}")
        sys.modules[mod.__name__] = mod
        exec(
            compile(max(a.blocks(p.read_text()), key=len), str(p), "exec"), mod.__dict__
        )
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = (
        actual == expected
        if exact
        else math.isclose(actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    )
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f"17.{i}", label, actual, expected, "exact" if exact else "close"))


def rejected(i, label, func):
    try:
        func()
    except ValueError:
        check(i, label, "ValueError", "ValueError", True)
    else:
        raise ValueError(i, label)


def relative(i, label, observed, reference):
    if not math.isclose(observed, reference, abs_tol=0, rel_tol=1e-12):
        raise ValueError(i, label, observed, reference)
    results.append((f"17.{i}", label, observed, reference, "relative only"))


mp.mp.dps = 450
flows = [-100.0, 60.0, 60.0]
root = (math.sqrt(27600) + 60) / 200 - 1
for rate in [-0.5, -0.02, 0, 0.05, 0.1, 0.25, 2.0]:
    x = mp.mpf(str(rate))
    val = mp.polyval([60, 60, -100], 1 / (1 + x))
    for i in [1, 2, 3, 4, 11, 13, 14, 15]:
        fn = m[i].pv if i == 4 else m[i].npv
        observed = fn(flows, rate) if i in (11, 13, 14) else fn(rate, flows)
        check(i, f"NPV {rate}", observed, float(val))
    check(2, f"FV {rate}", m[2].future_value(100, rate, 5), float(100 * (1 + x) ** 5))
    payment = float(sum(10 / (1 + x) ** i for i in range(1, 6)))
    check(2, f"annuity {rate}", m[2].annuity_pv(10, rate, 5), payment)
    check(2, f"annuity sum {rate}", m[2].annuity_pv_sum(10, rate, 5), payment)
    price = payment + float(100 / (1 + x) ** 5)
    check(4, f"coupon {rate}", m[4].bond_dirty_price(100, 0.1, 5, rate), price)
    check(4, f"yield {rate}", m[4].bond_ytm(100, 0.1, 5, price, -0.8, 3)["root"], rate)
    check(
        14,
        f"basis point {rate}",
        m[14].one_bp_change(flows, rate),
        float(mp.polyval([60, 60, -100], 1 / (1 + x + mp.mpf(".0001"))) - val),
    )
    check(11, f"discount {rate}", m[11].stable_discount(rate, 3), math.exp(-rate * 3))
    check(
        10, f"discount {rate}", m[10].discount_from_zero(3, rate), math.exp(-rate * 3)
    )
for i, observed in [
    (1, m[1].irr(flows)["root"]),
    (2, m[2].irr(flows)),
    (3, m[3].irr_bracketed(flows)["root"]),
    (4, m[4].periodic_irr(flows)["root"]),
    (14, m[14].solve_rate(flows, 0, 0.3).rate),
    (15, m[15].solve(flows, 0, 0.3)),
]:
    check(i, "quadratic IRR", observed, root)
for lo, hi, target in [(0, 0.15, 0.1), (0.15, 0.3, 0.2)]:
    for i in [3, 4, 14]:
        vals = [-100, 230, -132]
        observed = (
            m[3].irr_bracketed(vals, lo, hi)["root"]
            if i == 3
            else (
                m[4].periodic_irr(vals, lo, hi)["root"]
                if i == 4
                else m[14].solve_rate(vals, lo, hi).rate
            )
        )
        check(i, f"multiple roots {lo}", observed, target)
for i in [1, 3, 4]:
    out = m[i].bisection(lambda t: t * t - 2, 1, 2)
    check(i, "sqrt2", out["root"], math.sqrt(2))
    check(
        i,
        "bounds enclose root",
        out["bracket"][0] <= math.sqrt(2) <= out["bracket"][1],
        True,
        True,
    )
    rejected(i, "no sign change", lambda: m[i].bisection(lambda t: t * t + 1, -1, 1))
check(
    3,
    "Newton",
    m[3].newton(lambda t: t * t - 2, lambda t: 2 * t, 1, ftol=1e-14)["root"],
    math.sqrt(2),
)
check(
    3,
    "secant",
    m[3].secant(lambda t: t * t - 2, 1, 2, ftol=1e-14)["root"],
    math.sqrt(2),
)
start = date(2024, 1, 1)
for d in [100, 365, 366, 800]:
    dated = [
        (start, -100),
        (start + timedelta(days=d), 70),
        (start + timedelta(days=d), 40),
    ]
    check(4, f"ACT365 {d}", m[4].xirr(start, dated)["root"], 1.1 ** (365 / d) - 1)
    check(
        4,
        f"dated PV {d}",
        m[4].dated_xnpv(0.05, start, dated),
        110 / 1.05 ** (d / 365) - 100,
    )
mu = [0.08, 0.04]
cov = [[0.04, 0], [0, 0.09]]
for t in [0, 0.25, 0.4, 0.5, 0.75, 1]:
    variance = 0.04 * t * t + 0.09 * (1 - t) ** 2
    for i, val in [
        (5, m[5].portfolio_variance([t, 1 - t], cov)),
        (6, m[6].variance(t, 0.04, 0.09, 0)),
        (7, m[7].portfolio_stats(t, mu, cov)["variance"]),
        (13, m[13].two_asset_variance(t, 1 - t, 0.04, 0.09, 0)),
    ]:
        check(i, f"weight {t}", val, variance)
for t in [0, 0.3, 0.7, 1]:
    for i in [1, 5, 6]:
        func = m[i].grid_minimize if i != 6 else m[i].grid_solve
        check(i, f"grid {t}", func(lambda x: (x - t) ** 2, 0, 1, 10)["x"], t)
    check(
        5,
        f"golden {t}",
        m[5].golden_minimize(lambda x: (x - t) ** 2, 0, 1, tol=1e-13)["x"],
        t,
    )
for cap in [0.4, 0.7, 1.0]:
    check(
        6,
        f"capped GMV {cap}",
        m[6].constrained_two_asset_gmv(0.04, 0.09, 0, cap_a=cap)["weight_a"],
        min(cap, 9 / 13),
    )
    check(
        7,
        f"capped GMV {cap}",
        m[7].gmv(mu, cov, cap_a=cap)["weights"][0],
        min(cap, 9 / 13),
    )
for floor in [0.05, 0.06, 0.07, 0.08]:
    check(
        7,
        f"floor {floor}",
        m[7].efficient_target(mu, cov, floor)["weights"][0],
        max(9 / 13, (floor - 0.04) / 0.04),
    )
rejected(
    7,
    "conflicting floor and cap",
    lambda: m[7].efficient_target(mu, cov, 0.07, cap_a=0.4),
)
rejected(6, "infeasible bounds", lambda: m[6].feasible_interval(0.4, 0.5))
for n in [2, 4, 8, 32, 128]:
    for i in [1, 2, 8, 12]:
        check(
            i,
            f"trapezoid {n}",
            m[i].trapezoid(lambda x: x * x, 0, 1, n),
            1 / 3 + 1 / (6 * n * n),
        )
    check(
        8,
        f"midpoint {n}",
        m[8].midpoint(lambda x: x * x, 0, 1, n),
        1 / 3 - 1 / (12 * n * n),
    )
    check(8, f"Simpson {n}", m[8].simpson(lambda x: x**3, 0, 1, n), 0.25)
    check(
        12,
        f"fine error {n}",
        m[12].fine_error_estimate(1 / 3 + 4 / (6 * n * n), 1 / 3 + 1 / (6 * n * n), 2),
        1 / (6 * n * n),
    )
for z in [0, 1, 3, 6, 8, 12, 20]:
    relative(8, f"tail {z}", m[8].normal_tail_probability(z), float(norm.sf(z)))
    if z <= 6:
        check(8, f"CDF {-z}", m[8].normal_cdf_integrated(-z, 4000), norm.cdf(-z))
times = [1.0, 2.0, 4.0]
zeros = [0.01, 0.04, 0.05]
logd = -np.array(times) * zeros
df = np.exp(logd).tolist()
for t in [1.0, 1.5, 2.0, 2.25, 3.0, 4.0]:
    ref = np.exp(np.interp(t, times, logd))
    check(
        9,
        f"linear {t}",
        m[9].linear_interpolate(times, zeros, t),
        np.interp(t, times, zeros),
    )
    check(9, f"log DF {t}", m[9].log_discount_interpolate(times, df, t), ref)
    check(10, f"curve {t}", m[10].log_discount_curve(times, zeros, t), ref)
    check(10, f"zero {t}", m[10].zero_from_discount(t, float(ref)), -math.log(ref) / t)
check(9, "forward", m[9].piecewise_forward(times, df, 1.5, 3), (0.14 - 0.045) / 1.5)
check(
    10,
    "bootstrap",
    m[10].bootstrap_two_year_df(100, 5, 100, 0.95),
    np.linalg.solve([[100, 0], [5, 105]], [95, 100])[1],
)
for case, logs in enumerate(
    [
        [0, -745.1],
        [0] + [-746] * 10,
        [-0.6931471805599453] * 2,
        [0, -40],
        [1000, 1001],
        [-1000, -1001],
    ]
):
    ref = float(mp.log(mp.fsum(mp.exp(str(x)) for x in logs)))
    check(11, f"logsumexp {case}", m[11].log_sum_exp(logs), ref, True)
rejected(11, "unreportable correction", lambda: m[11].log_sum_exp([0, -1000]))
for rate in [0, 1e-16, -0.01, 0.05]:
    r = mp.mpf(str(rate))
    ref = float(-100 * mp.expm1(-2 * r) / r) if r else 200
    check(
        8,
        f"continuous PV {rate}",
        m[8].discounted_continuous_cashflow(rate, 2, 100),
        ref,
    )
    check(11, f"annuity {rate}", m[11].continuous_annuity(rate, 2, 100), ref)
check(12, "derivative", m[12].central_difference(lambda x: x * x, 2, 0.125), 4)
check(
    13,
    "mixed threshold",
    m[13].close_to_reference(100.02, 100, 0.01, 0.00005),
    False,
    True,
)
check(14, "endpoint", m[14].solve_rate([-100, 100], 0, 0.2).rate, 0, True)
rejected(14, "undetermined rate", lambda: m[14].solve_rate([0, 0], 0, 0.2))
check(15, "exercise residual", round(m[15].npv(0.1, flows), 5), 4.13223, True)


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


bond, returns, assets = prior("12.3"), prior("13.4"), prior("16.9")
for rate in [0, 0.02, 0.05, 0.11]:
    check(
        4,
        f"12.3 annual coupon {rate}",
        m[4].bond_dirty_price(100, 0.05, 5, rate),
        bond.price(100, 0.05, 5, rate, 1),
    )
for end in [60, 100, 100.000000001, 110]:
    check(
        11,
        f"13.4 log return {end}",
        m[11].stable_log_return(100, end),
        returns.log_from_prices(100, end),
        True,
    )
for rho in [-1, -0.5, 0, 0.5, 1]:
    risk = [[0.04, 0.06 * rho], [0.06 * rho, 0.09]]
    check(
        7,
        f"16.9 GMV {rho}",
        m[7].gmv(mu, risk)["weights"][0],
        assets.minimum_variance_weight(0.2, 0.3, rho)["w1"],
    )
grid = m[7].grid_max_sharpe(mu, cov, 0.02, 1000)
x = np.linspace(0, 1, 1001)
scores = (0.02 + 0.04 * x) / np.sqrt(0.04 * x * x + 0.09 * (1 - x) ** 2)
check(7, "discrete tangency weight", grid["weights"][0], float(x[np.argmax(scores)]))
check(7, "grid evaluations", grid["evaluations"], 1001, True)
check(7, "zero volatility skipped", grid["zero_volatility_skipped"], 0, True)
check(
    7,
    "tangency analytic",
    np.linalg.solve(cov, np.array(mu) - 0.02)[0]
    / np.linalg.solve(cov, np.array(mu) - 0.02).sum(),
    27 / 31,
)

counts = Counter(r[0] for r in results)
for row in rows:
    if row["section"] in counts:
        row.update(
            benchmarks=counts[row["section"]],
            math_finance="selected numerical checks only",
            sources="retrieved, see numerics_sources.tsv",
        )
with (a.q / "numerics_checks.csv").open("w", newline="") as out:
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
