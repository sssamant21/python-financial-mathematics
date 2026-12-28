"""Run from the Book 2 root with Python -B. Synthetic cases only."""

import math, sys, importlib, json
from collections import Counter
from pathlib import Path
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q

sys.path[:0] = [str(p.resolve()) for p in sorted(Path(".").glob("chapter-*/code"))]


def section(n):
    return importlib.import_module("section_" + n)


counts = Counter()


def compare(n, x, y):
    # Absolute floor for the ordinary-scale fixtures, relative allowance for growth.
    if not math.isclose(x, float(y), rel_tol=3e-14, abs_tol=1e-13):
        raise AssertionError((n, x, y))
    counts[n] += 1


def run():
    for rate in [-0.125, 0.0, 0.05, 0.25]:
        for t in [0, 1, 3, 10]:
            amount = 125
            v = D(amount) * (-D(rate) * t).exp()
            for n in (
                "7_05",
                "8_01",
                "8_05",
                "8_06",
                "8_10",
                "15_01",
                "15_02",
                "20_01",
                "20_02",
                "20_03",
            ):
                compare(n, section(n).present_value(amount, rate, t), v)
            compare("9_01", section("9_01").discounted_value(amount, rate, t), v)
            compare(
                "21_03",
                section("21_03").present_value([(amount, t)], rate, "continuous"),
                v,
            )
            compare(
                "8_01",
                section("8_01").present_value_derivative(amount, rate, t),
                -t * v,
            )
            for z, y in zip(
                section("21_04").derivatives(amount, rate, t),
                (-t * v, t * t * v),
                strict=True,
            ):
                compare("21_04", z, y)
            gross = (1 + Q(rate)) ** t
            compare(
                "1_01", section("1_01").compound_value(amount, rate, t), amount * gross
            )
            compare("6_01", section("6_01").accumulation_factor([rate] * t), gross)
            for n in ("18_01", "20_04"):
                compare(n, section(n).present_value(amount, rate, t), amount / gross)
            compare(
                "21_03",
                section("21_03").present_value([(amount, t)], rate, "effective_annual"),
                amount / gross,
            )
            if t:
                compare(
                    "5_01",
                    section("5_01").present_value_end_payments(
                        [0] * (t - 1) + [amount], rate
                    ),
                    amount / gross,
                )
        compare(
            "3_04",
            section("3_04").present_value(amount, Q(rate)),
            amount / (1 + Q(rate)),
        )
        for n, f in [("4_02", "effective_rate"), ("21_03", "to_effective")]:
            compare(n, getattr(section(n), f)(rate), D(rate).exp() - 1)
        for flow in (-60, 200):
            g = (D(rate) * 2).exp()
            expected = 1000 * g + flow * ((g - 1) / D(rate) if rate else 2)
            for n, f in [
                ("19_09", "transition"),
                ("20_03", "account_transition"),
                ("21_07", "transition"),
            ]:
                compare(n, getattr(section(n), f)(1000, rate, flow, 2), expected)
    compare("10_01", section("10_01").riemann_sum(lambda t: 200, [0, 1, 2, 3]), 600)
    labels = ["A", "B"]
    a = section("11_01")
    prices = a.LabeledVector(labels, [10, 20], "USD/share")
    holdings = a.LabeledVector(labels[::-1], [2, 1], "shares")
    compare("11_01", sum(a.market_values(prices, holdings).values), 50)
    m = [[1, 1], [1, 2]]
    b = section("12_01")
    weights = b.Vector(labels[::-1], [0.25, 0.75], "weight")
    factors = b.aggregate_factors(
        weights, b.Matrix(labels, ["X", "Y"], m, "standardized_sensitivity")
    )
    for x, y in zip(factors.values, (1, 1.25), strict=True):
        compare("12_01", x, y)
    pos = section("13_01").classify(["X", "Y"], labels, m, ["Y", "X"], [5, 3])[
        "positions"
    ]
    for name, w in zip(labels, (1, 2)):
        compare("13_01", pos[name], w)
    for n in ("14_05", "21_05"):
        for x, y in zip(
            section(n).solve_2x2(m, [3, 5])["solution"], (1, 2), strict=True
        ):
            compare(n, x, y)
    for target in (900, 1000, 1100):
        expected = Q(target - 1000, 2000)
        compare(
            "2_02",
            section("2_02").solve_linear(
                coefficient=2000, constant=1000, target=target
            )["solution"],
            expected,
        )
        compare("16_01", section("16_01").analytic_minimizer(target), expected)
    compare("17_02", section("17_02").optimal_portfolio()["variance"], Q(7, 220))
    compare("21_06", section("21_06").solve(0.7, 0.2)["objective"], Q(1, 200))
    if {int(n.split("_")[0]) for n in counts} != set(range(1, 22)):
        raise AssertionError("missing chapter")
    print(
        json.dumps(
            dict(comparisons=sum(counts.values()), by_module=dict(counts)), indent=2
        )
    )


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 90
        run()
