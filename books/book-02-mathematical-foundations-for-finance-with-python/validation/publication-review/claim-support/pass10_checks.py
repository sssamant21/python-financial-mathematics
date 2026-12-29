"""Pass 10. Synthetic examples, independent of the teaching implementations."""

from fractions import Fraction as F
from math import sqrt, log
from statistics import mean
from itertools import product
import sys


def check(label, *conditions):
    if not conditions or not all(conditions):
        raise AssertionError(label)
    print(label, "PASS", len(conditions))


print(sys.version.split()[0])
check(
    "discount",
    100 * (1 + F(1, 10)) == 110,
    110 / (1 + F(1, 10)) == 100,
    1 - 100 / F(110) == F(1, 11),
)
try:
    log(0)
except ValueError:
    check("returns", F(0, 50) - 1 == -1)
else:
    raise AssertionError
error = abs(F("99.8") - 100)
check("error", error == F(1, 5), error / 100 == F(1, 500))
check("break_even", [n for n in range(51) if 12 * n == 8 * n + 100] == [25])
check("growth", F("1.01") ** 2 == F("1.0201"), 100 * F("1.01") ** 2 == F("102.01"))
a = F(".99")


def equilibrium(a):
    return 1 / (1 - a)


h = F(1, 10**9)
elasticity = a * (equilibrium(a + h) - equilibrium(a - h)) / (2 * h * equilibrium(a))
check(
    "conditioning",
    abs(elasticity - 99) < F(1, 10**10),
    a * equilibrium(a) + 1 == equilibrium(a),
)
d = F(20, 21)


def annuity(n):
    return sum(100 * d**k for k in range(1, n + 1))


check(
    "geometric",
    annuity(30) + 2000 * d**30 == 2000,
    annuity(30) < 2000,
    100 * d / (1 - d) == 2000,
)
check("annuity", sum(100 * d**k for k in range(30)) == annuity(30) * F("1.05"))


def midpoint(x, y):
    return F(2 * (y - x), x + y)


check(
    "midpoint",
    midpoint(100, 120) == F(2, 11),
    midpoint(120, 100) == -F(2, 11),
    F(20, 100) == F(1, 5),
    F(-20, 120) == -F(1, 6),
)
check("revenue", 11 * 95 == 1045, abs(midpoint(100, 95)) < midpoint(10, 11))
check("cone", min(2, 1) >= 0, 2 + 1 != 1)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


A = [[2, 1], [1, 2]]
u, v = [1, 1], [1, -1]
check(
    "spectral",
    dot(u, v) == 0,
    dot(u, u) == dot(v, v) == 2,
    [dot(row, u) for row in A] == [3, 3],
    [dot(row, v) for row in A] == v,
)
check("expectation", mean([0, 100]) == 50)
w = [F(".6"), F(".4")]
rp = dot(w, [F(".05"), F("-.02")])
check("portfolio", rp == F(".022"), 1000 * (1 + rp) == 1022)
check("call", [max(s - 100, 0) for s in [115, 90]] == [15, 0])
check("return_income", F(102 + 3 - 100, 100) == F(".05"))
check("basis", F(25, 10000) == F(".0025"), 10 - 25 == -15)
r, g = F(".08"), F(".03")
ratio = (1 + g) / (1 + r)
check(
    "terminal",
    105 / (1 + r) / (1 - ratio) == 2100,
    ratio < 1,
    (1 + g) / (1 + g) == 1,
    (1 + r) / (1 + g) > 1,
)
balance = F(100)
for _ in range(12):
    balance += balance / 100
check("ear", balance == 100 * F("1.01") ** 12, round(balance - 100, 4) == F("12.6825"))
check(
    "bond",
    1000 * F(".06") / 2 == 30,
    105 / F("1.05") == 100,
    round(105 / F("1.06"), 2) == F("99.06"),
)
check("spot", round((sqrt(100 / 96) - 1) * 100, 4) == 2.0621)
f = F(96, 91) - 1
check("forward", round(f * 100, 4) == F("5.4945"), F(".91") * (1 + f) == F(".96"))
check("uniform", F(3 - 1, 10) == F(8 - 6, 10) == F(".2"))
xs = [-1, 0, 1]
check(
    "dependence",
    mean(x**3 for x in xs) == mean(xs) == 0,
    [x for x in xs if x * x == 0] == [0],
)
C = [[F(".04"), F(".01")], [F(".01"), F(".09")]]
weights = [F(1, 2)] * 2
check(
    "variance",
    sum(weights[i] * C[i][j] * weights[j] for i, j in product(range(2), repeat=2))
    == F(".0375"),
    dot(weights, [F(".04"), F(".08")]) == F(".06"),
)
check("short", sum([F("-.2"), F("1.2")]) == 1)
check("drift", round(F(6600, 106), 2) == F("62.26"), F(66 + 40, 100) - 1 == F(".06"))
check(
    "convex",
    all(
        t * t + (1 - t) ** 2 == 2 * (t - F(1, 2)) ** 2 + F(1, 2)
        for t in (F(i, 100) for i in range(101))
    ),
)
xs = [-5, 2, 9]
check("monte", mean(xs) == 2)
check("scenario", dot(xs, [F(".2"), F(".3"), F(".5")]) == F("4.1"))
check("convergence", 12 / sqrt(100) == 1.2, 12 / sqrt(400) == 0.6)
