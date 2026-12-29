"""Independent numerical comparisons for Pass 5. Run without -O."""

import sys, math, random, statistics as st
import numpy as np
import scipy
from scipy import optimize as opt, integrate as quad, stats

print(sys.version.split()[0], np.__version__, scipy.__version__)
count = 0


def check(tag, condition):
    global count
    if not condition:
        raise AssertionError(tag)
    print("PASS", tag)
    count += 1


for a, u, mu in [(0.13, 0.4, 0.076), (0.11, 0.6, 0.028)]:
    b = 0.16 if a == 0.11 else 0.18

    def v(x):
        return a * x * x - b * x + 0.09

    for explicit in (True, False):
        cons = [dict(type="eq", fun=lambda w: sum(w) - 1)]
        if explicit:
            cons.append(dict(type="ineq", fun=lambda w: u - w[0]))
        for start in (0.1, 0.3, u):
            result = opt.minimize(
                lambda w: 0.04 * w[0] ** 2
                + 0.09 * w[1] ** 2
                + (0.02 if a == 0.11 else 0) * w[0] * w[1],
                [start, 1 - start],
                bounds=[(0, 1 if explicit else u), (0, 1)],
                constraints=cons,
                method="SLSQP",
                options=dict(ftol=1e-12),
            )
            check(
                "slsqp",
                result.success
                and np.allclose(result.x, [u, 1 - u], atol=1e-9, rtol=0)
                and abs(result.fun - v(u)) < 1e-10,
            )
            check(
                "bounds",
                len(result.multipliers) == 1 + explicit
                and (not explicit or abs(result.multipliers[1] - mu) < 1e-6),
            )
    check("shadow", abs((v(u + 1e-5) - v(u - 1e-5)) / 2e-5 + mu) < 1e-10)
for n in (1, 10, 100, 1000):
    for alt, tail in [("less", 0.05), ("two-sided", 0.025)]:
        hi = (
            stats.binomtest(0, n, alternative=alt)
            .proportion_ci(0.95, method="exact")
            .high
        )
        check("zero_events", abs(hi + math.expm1(math.log(tail) / n)) < 1e-11)
rng = random.Random(42)
x = [rng.random() for _ in range(3)]
check(
    "seed",
    np.allclose(x, [0.6394, 0.0250, 0.2750], atol=0.00005)
    and sum(t < 0.25 for t in x) == 1,
)
check("reset", [random.Random(42).random() for _ in x] == [x[0]] * 3)
loss = [-10, 0, 20, 40]
for level, var, es in [
    (0.5, 0, 30),
    (0.625, 20, 100 / 3),
    (0.75, 20, 40),
    (0.95, 40, 40),
]:
    check("quantile", np.quantile(loss, level, method="inverted_cdf") == var)
    check(
        "shortfall",
        math.isclose(var + st.mean(max(t - var, 0) for t in loss) / (1 - level), es),
    )
for n in (2, 8, 32, 128):
    x = np.linspace(0, 2, n + 1)
    t = quad.trapezoid(x * x, x=x)
    check("orientation", t == -quad.trapezoid(x[::-1] ** 2, x=x[::-1]))
    check("error", math.isclose(t - 8 / 3, 4 / (3 * n * n), rel_tol=1e-10))
    check("simpson", math.isclose(quad.simpson(x * x, x=x), 8 / 3))
for n in (4, 16, 64, 256):
    x = list(range(n))
    check("stdev", np.isclose(st.stdev(x), np.std(x, ddof=1)))
    check("se", np.isclose(st.stdev(x) / math.sqrt(n), stats.sem(x)))
    check("cov", np.isclose(np.cov(x, x)[0, 1], st.variance(x)))
    check("clt", np.isclose(stats.norm(scale=2 / math.sqrt(n)).std(), 2 / math.sqrt(n)))
for seed in range(5):
    streams = np.random.SeedSequence(seed).spawn(2)
    check(
        "streams",
        not np.array_equal(*[np.random.default_rng(s).random(10) for s in streams]),
    )
    check(
        "repeat",
        np.array_equal(*[np.random.default_rng(seed).random(10) for _ in range(2)]),
    )
for eps in (1.0, 1e-6, 1e-12):
    A = np.diag([1.0, eps])
    check("svd", np.allclose(np.linalg.svd(A, compute_uv=False), [1.0, eps]))
    L = np.linalg.cholesky(A)
    check("cholesky", np.allclose(L @ L.T, A))
    check("solve", np.allclose(np.linalg.solve(A, [1, eps]), [1, 1]))
    check("lstsq", np.allclose(np.linalg.lstsq(A, [1, eps], rcond=None)[0], [1, 1]))
    check("root", opt.root_scalar(lambda x: x * x - eps, bracket=(0.0, 2.0)).converged)

from dataclasses import dataclass, FrozenInstanceError
import json, copy

check("truth", not any([0, 0.0, [], {}, set(), ()]))
check("range", list(range(1, 5, 2)) == [1, 3])
x = [i * i for i in range(3)]
x.append([3])
check("lists", x == [0, 1, 4, [3]])
y = copy.copy(x)
z = copy.deepcopy(x)
x[3].append(4)
check("copy", y[3] == [3, 4] and z[3] == [3])
a, b = (1, x)
check("tuples", a == 1 and b is x)
check("mapping", dict([("a", 1), ("a", 2)]) == {"a": 2})
check("sets", len(set([1, 1, 2])) == 2)
if a:
    status = 1
elif a:
    status = 2
check("branch", status == 1)
while a < 3:
    a += 1
check("while", a == 3)


def example(v=a):
    return v


a = 4
check("default", example() == 3)
check("return", example(9) == 9)


@dataclass(frozen=True)
class Record:
    values: list


r = Record([])
r.values.append(1)
try:
    r.values = []
except FrozenInstanceError:
    check("frozen", r.values == [1])
else:
    raise AssertionError
try:
    json.dumps([float("nan")], allow_nan=False)
except ValueError:
    check("json", True)
else:
    raise AssertionError
print(count, "checks passed")
