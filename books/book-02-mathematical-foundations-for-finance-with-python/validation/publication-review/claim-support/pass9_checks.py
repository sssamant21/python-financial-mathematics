"""Run without -O. All calculations use synthetic data."""

import sys, math, random, statistics, inspect, json, hashlib, csv, io
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
from fractions import Fraction
from datetime import date
import numpy as np
import scipy
from scipy import optimize as opt, stats
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as dates
import pandas as pd

if not __debug__:
    raise RuntimeError("Enable assertions")
print(
    sys.version.split()[0],
    np.__version__,
    scipy.__version__,
    matplotlib.__version__,
    pd.__version__,
)
count = 0


def check(label, condition):
    global count
    assert condition, label
    print(label, "PASS")
    count += 1


def fails(kind, fn):
    try:
        fn()
    except kind:
        return True
    return False


x = 1e-20
check("expm1", math.expm1(x) == x and math.exp(x) - 1 == 0)
check("log1p", math.log1p(x) == x and math.log(1 + x) == 0)
check("log-domain", fails(ValueError, lambda: math.log1p(-1)))
check("near-zero", not math.isclose(1e-13, 0) and math.isclose(1e-13, 0, abs_tol=1e-12))
check("relative", math.isclose(100, 100.00000001) and math.isclose(100.00000001, 100))
check("finite", all(not math.isfinite(v) for v in [math.nan, math.inf, -math.inf]))
check("nextafter", math.nextafter(-1, math.inf) > -1)
check("summation", math.fsum([1e20, 1, -1e20]) == 1)
check("product", math.prod([]) == 1 and math.prod([2, 3]) == 6)
check("hypot", math.hypot(3, 4) == 5)
check("tail", math.erfc(8) > 0 and 1 - math.erf(8) == 0)
check(
    "fractions",
    Fraction("0.1") * 3 == Fraction(3, 10) and Fraction(0.1) != Fraction(1, 10),
)
check(
    "money",
    Decimal("1.005").quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
    == Decimal("1.01"),
)
check("ties", Decimal("1.005").quantize(Decimal(".01"), rounding=ROUND_HALF_EVEN) == 1)
check("decimal-input", Decimal("0.1") != Decimal(0.1))
check(
    "sample",
    statistics.variance([1, 2, 3]) == 1 and statistics.pvariance([1, 2, 3]) == 2 / 3,
)
check("degrees", fails(statistics.StatisticsError, lambda: statistics.variance([1])))


def draws():
    g = random.Random(17)
    return [g.random() for _ in range(2)]


check("replay", draws() == draws() and draws()[0] != draws()[1])
check("reset", [random.Random(17).random() for _ in range(2)] == [draws()[0]] * 2)
check("signature", list(inspect.signature(fails).parameters) == ["kind", "fn"])
check(
    "json",
    json.dumps(None) == "null"
    and fails(ValueError, lambda: json.dumps(math.nan, allow_nan=False)),
)
check("bytes", hashlib.sha256(b"a").digest() != hashlib.sha256(b"a\n").digest())
check("csv", next(csv.reader(io.StringIO("1,,3"))) == ["1", "", "3"])
check("iso", date.fromisoformat("2024-02-29").day == 29)
A = np.array([[1.0, 0], [0, 1], [1, 1]])
check(
    "span",
    [
        np.linalg.matrix_rank(np.column_stack([A, b]), tol=1e-10)
        for b in [[1, 1, 2], [1, 1, 3]]
    ]
    == [2, 3],
)
Q, T = np.linalg.qr(A, mode="reduced")
check("qr", np.allclose(Q @ T, A) and np.allclose(Q.T @ Q, np.eye(2)))
R = np.array([[1.0, 3.0], [2.0, 2.0], [3.0, 1.0]])
C = np.cov(R, rowvar=False, ddof=1)
check("cov", np.allclose(C, [[1, -1], [-1, 1]]))
check("diagonal", np.allclose(np.diag(C), R.var(0, ddof=1)))
w = np.array([0.5, 0.5])
check("dot", np.dot(R[0], w) == 2 and np.allclose(np.matmul(C, w), 0))
check("average", np.average(R[0], weights=w * 2) == 2)
check("eigenvalues", np.allclose(np.linalg.eigvalsh(C), [0, 2]))
check("solve", np.allclose(np.linalg.solve([[2, 1], [1, 2]], [3, 3]), 1))
check(
    "invalid-cov",
    fails(
        ValueError,
        lambda: np.random.default_rng(17).multivariate_normal(
            [0, 0], [[1, 2], [2, 1]], check_valid="raise"
        ),
    ),
)
check(
    "fdr",
    np.allclose(stats.false_discovery_control([0.01, 0.1, 0.3]), [0.03, 0.15, 0.3]),
)


def f(z):
    return z @ z


def grad(z):
    return 2 * z


z = np.array([2.0, 1.0])
step = opt.line_search(f, grad, z, -grad(z))[0]
check("descent", step > 0 and f(z - step * grad(z)) < f(z))
for method in ["BFGS", "Newton-CG"]:
    res = opt.minimize(f, z, jac=grad, method=method)
    check(method, res.success and res.fun < 1e-10)
fit = opt.least_squares(lambda z: z - [1, 2], z)
check("residual", fit.success and np.linalg.norm(fit.fun) < 1e-9)
lp = opt.linprog([1, 2], A_eq=[[1, 1]], b_eq=[1])
check("linear", lp.success and np.allclose(lp.x, [1, 0]))
res = opt.minimize(
    f,
    [0.2, 0.8],
    method="SLSQP",
    bounds=opt.Bounds(0, 1),
    constraints=[opt.LinearConstraint([[1, 1]], 1, 1)],
)
check("budget", res.success and np.allclose(res.x, w) and abs(res.x.sum() - 1) < 1e-12)


def residual(t):
    return 110 / (1 + t) - 100


check("bisect", abs(residual(opt.bisect(residual, 0, 0.3))) < 1e-9)
root = opt.root_scalar(residual, bracket=(0, 0.3))
check("scalar", root.converged and abs(root.root - 0.1) < 1e-10)
table = pd.DataFrame(R, index=pd.date_range("2024-01-01", periods=3))
fig, ax = plt.subplots()
(line,) = ax.plot(table.index, table[0])
check(
    "plot",
    np.allclose(line.get_ydata(), R[:, 0])
    and np.allclose(np.diff(dates.date2num(table.index)), 1),
)
plt.close(fig)
check("close", not plt.fignum_exists(fig.number))
import unittest
from copy import copy

check("set", len({1, 1, 2}) == 2)
row = {"ids": ["A"]}
check("shallow", copy(row)["ids"] is row["ids"])
check("leap", (date(2024, 3, 1) - date(2024, 2, 28)).days == 2)
check("blank", next(csv.reader(["1,,0"])) == ["1", "", "0"])
check("invalid-date", fails(ValueError, lambda: date.fromisoformat("2025-02-29")))
check("ordering", date.fromisoformat("2025-03-01") > date.fromisoformat("2025-02-28"))
with unittest.TestCase().assertRaises(ValueError) as caught:
    date.fromisoformat("2023-02-29")
check("raises", isinstance(caught.exception, ValueError))
print(count, "checks passed")
