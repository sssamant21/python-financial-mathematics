"""Run from Book 1 root after simulation_review.py. Execute only trusted manuscript code."""

import csv
import math
import sys
import types
from collections import Counter
import numpy as np
import random
from scipy.stats import norm, binomtest
from fractions import Fraction
from pathlib import Path

import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row["section"].startswith("18."):
        i = int(row["section"][3:])
        p = Path(row["path"])
        if a.blob(p) != row["blob"]:
            raise RuntimeError(p)
        mod = types.ModuleType(f"simulation{i}")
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
    results.append((f"18.{i}", label, actual, expected, "exact" if exact else "close"))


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


def series(i, label, actual, expected):
    check(i, label + " length", len(actual), len(expected), True)
    for j, (x, y) in enumerate(zip(actual, expected)):
        check(i, f"{label} {j}", x, y)


for move in [-1e-18, 1e-18]:
    rejected(
        1, f"direction {move}", lambda: m[1].simulate_values(100, move, 0, 1, 3, 42)
    )
    rejected(2, f"direction {move}", lambda: m[2].terminal_values(100, move, 0, [1, 1]))
    rejected(5, f"direction {move}", lambda: m[5].terminal_values(100, [move, 0]))
check(
    1,
    "impossible branch",
    m[1].simulate_values(100, 1e-18, 0, 0, 3, 42),
    [100] * 3,
    True,
)
check(
    2, "unused outcome", m[2].terminal_values(100, -1e-18, 0, [0, 0]), [100] * 2, True
)
check(5, "zero growth", m[5].terminal_values(100, [0, 0]), [100] * 2, True)

for seed in [0, 42, 2026]:
    rng = random.Random(seed)
    u = np.array([rng.random() for _ in range(10000)])
    hits = u < 0.6
    binary = np.where(hits, 110, 90)
    payoffs = np.array([80, 100, 120])[np.searchsorted([0.25, 0.75], u, side="right")]
    label = f"seed {seed} "
    check(
        1,
        label + "binary path",
        m[1].simulate_values(100, 0.1, -0.1, 0.6, len(u), seed) == binary.tolist(),
        True,
        True,
    )
    summary = m[1].summarize(binary.tolist(), 100)
    check(1, label + "loss", summary["loss_frequency"], np.mean(~hits))
    check(1, label + "SE", summary["standard_error"], binary.std(ddof=1) / 100)
    check(
        2,
        label + "draws",
        m[2].bernoulli_draws(0.6, len(u), seed) == hits.astype(int).tolist(),
        True,
        True,
    )
    check(
        2,
        label + "variance",
        m[2].summary(binary.tolist())["sample_variance"],
        binary.var(ddof=1),
    )
    manifest = m[3].run(seed, len(u), 0.6)
    check(3, label + "up", manifest["up_count"], int(hits.sum()), True)
    check(3, label + "mean", manifest["mean"], binary.mean())
    check(3, label + "replay", manifest == m[3].run(seed, len(u), 0.6), True, True)
    check(
        3,
        label + "key order",
        m[3].manifest_digest(manifest)
        == m[3].manifest_digest(dict(reversed(list(manifest.items())))),
        True,
        True,
    )
    for i, drawn in [
        (4, m[4].simulate(len(u), seed)),
        (8, m[8].draw_payoffs(len(u), seed)),
        (9, m[9].sample_payoffs(len(u), seed)),
        (14, m[14].sample_values(len(u), seed)),
    ]:
        check(i, label + "full draw order", drawn == payoffs.tolist(), True, True)
    net = m[4].simulate(len(u), seed, 2)
    check(4, label + "fee", net == (payoffs - 2).tolist(), True, True)
    after = m[4].summarize(net, 100)
    check(4, label + "net profit", after["mean_profit"], payoffs.mean() - 102)
    check(4, label + "strict loss", after["loss_frequency"], np.mean(payoffs < 102))
    values = payoffs.tolist()
    avg = payoffs.mean()
    sd = payoffs.std(ddof=1)
    se = sd / 100
    for i, stats in [
        (8, m[8].estimate_mean(values)),
        (10, m[10].mean_interval(values)),
    ]:
        check(i, label + "mean", stats["mean"], avg)
        check(i, label + "SE", stats["standard_error"], se)
        series(
            i,
            label + "95%",
            stats["normal_95_interval" if i == 8 else "interval"],
            [avg - 1.96 * se, avg + 1.96 * se],
        )
    for stat in m[9].prefix_study(values, [10, 100, 1000, 10000], 100):
        k = stat["count"]
        check(
            9,
            label + f"error {k}",
            stat["absolute_error"],
            abs(payoffs[:k].mean() - 100),
        )
        check(
            9,
            label + f"SE {k}",
            stat["estimated_se"],
            payoffs[:k].std(ddof=1) / math.sqrt(k),
        )
    stream = m[13].streaming_run(len(u), seed)
    check(13, label + "mean", stream.mean, avg)
    check(13, label + "sample variance", stream.sample_variance(), sd**2)
    check(13, label + "SE", stream.standard_error(), se)
    for size in [1, 127, 20000]:
        check(
            13,
            label + f"batch {size}",
            stream == m[13].run_batches(len(u), size, seed),
            True,
            True,
        )
    proj = m[14].report(values, 100, 0.75)
    losses = 100 - payoffs
    for key, value in dict(
        count=len(values),
        mean_terminal=avg,
        sample_sd=sd,
        standard_error_mean=se,
        loss_frequency=np.mean(losses > 0),
        var_nearest_rank=np.quantile(losses, 0.75, method="inverted_cdf"),
        es_fractional_tail=np.sort(losses)[-2500:].mean(),
    ).items():
        check(14, label + key, proj[key], value)
    if seed == 42:
        check(15, "order", values == m[15].values, True, True)
        check(15, "mean", m[15].mean, avg)
        check(15, "SE", m[15].se, se)
        check(
            15,
            "three-state model variance",
            np.average(
                (np.array([80, 100, 120]) - 100) ** 2, weights=[0.25, 0.5, 0.25]
            ),
            200,
        )
for mu, sd_log in [(0, 0), (0.04, 0.2), (-0.03, 0.1)]:
    rng = random.Random(42)
    z = np.array([rng.normalvariate(0, 1) for _ in range(8)])
    expected = mu + sd_log * z
    logs = m[5].simulate_log_returns(mu, sd_log, 8, 42)
    series(5, f"logs {mu}", logs, expected)
    series(5, f"terminal {mu}", m[5].terminal_values(100, logs), 100 * np.exp(expected))
    check(
        5,
        f"E[V] {mu}",
        m[5].expected_terminal(100, mu, sd_log),
        100 * math.exp(mu + 0.5 * sd_log**2),
    )
    paths = m[6].simulate_paths(100, mu, sd_log, 1, 4, 2, 42)
    increments = (mu - 0.5 * sd_log**2) / 4 + sd_log * z.reshape((2, 4)) / 2
    series(
        6,
        f"GBM {mu}",
        np.ravel(paths),
        np.ravel(
            100 * np.exp(np.cumsum(np.column_stack((np.zeros(2), increments)), axis=1))
        ),
    )
    check(6, f"E[S] {mu}", m[6].expected_terminal(100, mu, 1), 100 * math.exp(mu))
check(6, "touch", m[6].observed_barrier_hit([100, 90, 120], 90), True, True)
check(6, "discrete miss", m[6].observed_barrier_hit([100, 120], 90), False, True)
shocks = np.array([[0.05, 0.02], [-0.2, -0.1], [0.15, 0.08]])
results7 = [m[7].value_scenario([60, 40], row, 1) for row in shocks.tolist()]
profits = shocks @ np.array([60, 40]) - 1
series(7, "pnl", [r["pnl"] for r in results7], profits)
prob = [0.5, 0.3, 0.2]
case = m[7].weighted_summary(results7, prob)
check(7, "expected profit", case["expected_pnl"], prob @ profits)
check(7, "expected terminal", case["expected_terminal"], 100 + prob @ profits)
check(7, "loss probability", case["loss_probability"], prob @ (profits < 0))
check(9, "theory", m[9].theoretical_se(math.sqrt(200), 10000), math.sqrt(0.02))
for count in [0, 1, 5, 9, 10]:
    series(
        10,
        f"Wilson {count}",
        m[10].wilson_interval(count, 10, float(norm.ppf(0.975))),
        binomtest(count, 10).proportion_ci(method="wilson"),
    )
check(10, "sample size", m[10].planned_count(2, 0.1), 1537, True)
asset = prior("16.9")
for rho in [-1, 0, 0.25, 1]:
    params = (0.08, 0.04, 0.2, 0.1, rho, 0.6, 0.4)
    model = m[11].analytical(*params)
    w = np.array([0.6, 0.4])
    C = np.outer([0.2, 0.1], [0.2, 0.1]) * np.array([[1, rho], [rho, 1]])
    check(11, f"mean {rho}", model[0], w @ np.array([0.08, 0.04]))
    check(11, f"variance {rho}", model[1], w @ C @ w)
    check(
        11,
        f"16.9 {rho}",
        model[1],
        asset.portfolio(0.6, 0.08, 0.04, 0.2, 0.1, rho)["variance"],
    )
    rng = random.Random(42)
    z = np.array([rng.normalvariate(0, 1) for _ in range(12)]).reshape(6, 2)
    rets = z @ np.array([[0.2, rho * 0.1], [0, 0.1 * math.sqrt(1 - rho**2)]]) + [
        0.08,
        0.04,
    ]
    draws = m[11].simulate(6, 42, *params)
    series(
        11,
        f"portfolio {rho}",
        np.ravel(draws),
        np.ravel(np.column_stack((rets, rets @ w))),
    )
    check(
        11,
        f"terminal mean {rho}",
        m[11].summarize(draws, 100)["mean_terminal"],
        100 * (1 + (rets @ w).mean()),
    )
loss = [-10, 0, 20, 40]
historic = prior("15.11")
check(
    12,
    "15.11 VaR in currency",
    100 * historic.historical_var([0.1, 0, -0.2, -0.4], 0.25),
    40,
)
check(
    12,
    "15.11 ES in currency",
    100 * historic.historical_expected_shortfall([0.1, 0, -0.2, -0.4], 0.375),
    30,
)
for data in [loss, [0, 0, 0, 20, 40], [-20, -10, -10, 0, 0, 20]]:
    for alpha in [0.25, 0.5, 0.625, 0.75, 0.8, 0.95]:
        mass = 1 - Fraction(str(alpha))
        ranked = sorted(data, reverse=True)
        # Integrate the empirical quantile by partitioning the upper tail.
        es = (
            sum(
                min(max(mass - Fraction(j, len(data)), 0), Fraction(1, len(data))) * v
                for j, v in enumerate(ranked)
            )
            / mass
        )
        for i in [12, 14]:
            check(
                i,
                f"VaR n={len(data)} {alpha}",
                m[i].nearest_rank_var(data, alpha),
                int(np.quantile(data, alpha, method="inverted_cdf")),
                True,
            )
            check(
                i,
                f"ES n={len(data)} {alpha}",
                m[i].empirical_es(data, alpha),
                float(es),
            )
s = m[13].RunningStats()
s.update(0)
for bad in [1e-180, 2**53 + 1]:
    rejected(13, f"reject {bad}", lambda: s.update(bad))
    check(13, f"state {bad}", (s.count, s.mean, s.m2), (1, 0, 0), True)
check(
    14,
    "positive small SE",
    m[14].report([0, 1e-180], 100, 0.75)["standard_error_mean"],
    5e-181,
    True,
)
check(15, "memory", m[13].array_bytes(100000, 253, 8), 202400000, True)
check(
    12,
    "strict loss before terminal rounding",
    m[12].losses_from_returns(100, [-1e-18]),
    [1e-16],
    True,
)
rejected(
    12,
    "integer policy flag",
    lambda: m[12].losses_from_values(100, [90], allow_negative_terminal=1),
)
signed = m[11].simulate(2, 42, -1.2, 0.03, 0, 0, 0, 1, 0)
signed_returns = [v[2] for v in signed]
check(11, "signed terminal", m[11].summarize(signed, 100)["mean_terminal"], -20, True)
rejected(
    12, "limited liability", lambda: m[12].losses_from_returns(100, signed_returns)
)
check(
    12,
    "explicit signed model",
    m[12].losses_from_returns(100, signed_returns, allow_signed_model=True),
    [120, 120],
    True,
)
rejected(14, "negative terminal", lambda: m[14].report([-20, -20], 100, 0.75))
rejected(14, "over path limit", lambda: m[14].sample_values(100001, 42))
rejected(13, "over path limit", lambda: m[13].run_batches(100001, 1024, 42))
check(
    14,
    "three state population mean",
    np.dot([0.25, 0.5, 0.25], [80, 100, 120]),
    100,
    True,
)
check(
    14,
    "75 percent population VaR",
    m[14].nearest_rank_var([-20, 0, 0, 20], 0.75),
    0,
    True,
)
check(
    14, "75 percent population ES", m[14].empirical_es([-20, 0, 0, 20], 0.75), 20, True
)

counts = Counter(r[0] for r in results)
for row in rows:
    if row["section"] in counts:
        row.update(
            benchmarks=counts[row["section"]],
            math_finance="selected simulation checks only",
            sources="retrieved, see simulation_sources.tsv",
        )
with (a.q / "simulation_checks.csv").open("w", newline="") as out:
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
