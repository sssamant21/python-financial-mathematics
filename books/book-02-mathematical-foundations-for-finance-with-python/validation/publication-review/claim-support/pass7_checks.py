"""Pass 7. Run with the Book 1 scientific stack. Optionally pass the Book 2 worker path."""

import csv, io, json, math, sys, random, subprocess, importlib, types, tempfile, inspect, re
from collections import Counter, deque
from datetime import date
from zoneinfo import ZoneInfo
from pathlib import Path
from fractions import Fraction
from decimal import Decimal
import numpy as np, pandas as pd, scipy, matplotlib
from scipy.linalg import lstsq as solve_fit

matplotlib.use("Agg")
import matplotlib.pyplot as plt

print(
    sys.version.split()[0],
    np.__version__,
    pd.__version__,
    scipy.__version__,
    matplotlib.__version__,
)
counts = Counter()


def check(name, x):
    if not x:
        raise AssertionError(name)
    counts[name] += 1


def rejects(name, kind, func, *args, **kw):
    try:
        func(*args, **kw)
    except kind:
        check(name, True)
    else:
        raise AssertionError(name)


for seed in [0, 1, 17, 42, 100]:
    for method, args in [("random", ()), ("normalvariate", (0, 1))]:

        def draws():
            rng = random.Random(seed)
            return [getattr(rng, method)(*args) for _ in range(64)]

        x = draws()
        check("draw", x == draws() and all(map(math.isfinite, x)) and len(set(x)) > 1)
        if not args:
            check("uniform", min(x) >= 0 and max(x) < 1)

    def workers():
        return [
            np.random.default_rng(child).random(16)
            for child in np.random.SeedSequence(seed).spawn(2)
        ]

    a, b = workers()
    check("spawn", np.array_equal(a, workers()[0]) and not np.array_equal(a, b))
for n in (1, 2, 4, 12, 100):
    x = np.arange(n, dtype=float)
    y = x + 1
    check("asarray", np.asarray(x) is x and np.asarray(x, dtype="i8") is not x)
    check("broadcast", np.broadcast_shapes((n, 1), (1, n)) == (n, n))
    check("axis", np.array_equal(np.stack([x, y]).sum(axis=0), x + y))
    check("axis", np.allclose(np.stack([x, y]).mean(axis=0), x + 0.5))
    check(
        "product", np.array_equal(x * y, np.multiply(x, y)) and x @ y == np.sum(x * y)
    )
    check("transpose", x.T.shape == (n,) and x[:, None].T.shape == (1, n))
    check("diff", np.array_equal(np.diff(x), np.ones(n - 1)))
    check("exp", np.allclose(np.log(np.exp(x)), x))
    check("views", np.shares_memory(x, x[:]) and not np.shares_memory(x, x[[0]]))
    check("cast", x.astype(int).dtype.kind == "i")
    check("linspace", np.array_equal(np.linspace(0, n, n + 1), np.arange(n + 1)))
    check("maximum", np.array_equal(np.maximum(y, x), y))
    check("spacing", np.spacing(float(n)) == math.ulp(float(n)))
    check("mesh", np.meshgrid(x, [1, 2])[0].shape == (2, n))
    check("ix", np.outer(y, y)[np.ix_([0], [0])].shape == (1, 1))
    check("fit", np.allclose(solve_fit(y[:, None], 3 * y)[0], [3]))
    check("diag", np.linalg.cond(np.diag([1.0, float(n)])) == n)
    if n > 1:
        check("corr", np.isclose(np.corrcoef(x, 2 * x + 1)[0, 1], 1))
check("diff", np.diff([0, 1, 3]).tolist() == [1, 2])
check("divide", np.allclose(np.divide([110, 45], [100, 50]), [1.1, 0.9]))
check("cumprod", np.allclose(np.cumprod([1.1, 0.9]), [1.1, 0.99]))
check(
    "tolerance",
    np.isclose(9, 10, rtol=0.1, atol=0) and not np.isclose(10, 9, rtol=0.1, atol=0),
)
check("tolerance", np.allclose([1, 1], [[1], [1]]))
check("finfo", np.finfo(float).eps == math.ulp(1.0))
s = pd.Series([100.0, 110.0, np.nan, 99.0]).pct_change(fill_method=None)
check(
    "fractional",
    s.isna().tolist() == [True, False, True, True] and np.isclose(s.iloc[1], 0.10),
)
check("histogram", np.histogram([0, 1, 2], bins=[0, 1, 2])[0].tolist() == [1, 2])
check("histogram", len(np.histogram_bin_edges([0, 1, 2], bins=2)) == 3)
with plt.rc_context({"lines.linewidth": 4}):
    fig, ax = plt.subplots()
    bars = ax.bar([0, 1], [3, 5])
    check("bars", len(ax.bar_label(bars)) == 2 and len(ax.barh([0], [1])) == 1)
    check("lines", ax.plot([0, 1], [2, 3])[0].get_linewidth() == 4)
    check(
        "lines",
        ax.step([0, 1], [2, 3], where="post")[0].get_drawstyle() == "steps-post",
    )
    check("scatter", len(ax.scatter([1, 2], [3, 4]).get_offsets()) == 2)
    check("stairs", len(ax.stairs([1, 2], [0, 1, 2]).get_data().edges) == 3)
    rejects("stairs", ValueError, ax.stairs, [1, 2], [1, 2])
    ax.set_yscale("log")
    check("scale", ax.get_yscale() == "log")
    ax.clear()
    m = ax.pcolormesh([[1, 2], [3, 4]])
    check("colorbar", fig.colorbar(m).mappable is m)
    ax.clear()
    wedges, _ = ax.pie([0.6, 0.2])
    check(
        "pie", np.allclose([(w.theta2 - w.theta1) / 360 for w in wedges], [0.75, 0.25])
    )
    for fmt in ["png", "svg"]:
        b = io.BytesIO()
        fig.savefig(b, format=fmt)
        check("save", len(b.getvalue()) > 100)
    plt.close(fig)
    check("close", not plt.fignum_exists(fig.number))
check(
    "csv",
    list(csv.reader(io.StringIO('a,"b,c"\r\n1,"two\nlines"\r\n', newline="")))
    == [["a", "b,c"], ["1", "two\nlines"]],
)
data = b'{"amount":100,"rate":0.05,"rate":0,"years":2}'
check(
    "json",
    json.loads(data)["rate"] == 0
    and len(json.loads(data, object_pairs_hook=list)) == 4,
)
if len(sys.argv) > 1:
    for payload, status in [(data, 2), (data.replace(b'"rate":0.05,', b""), 0)]:
        p = subprocess.run(
            [sys.executable, "-I", "-B", sys.argv[1], "--worker"],
            input=payload,
            capture_output=True,
        )
        check("worker", p.returncode == status)
check("sort", sorted([("b", 2), ("a", 2)], key=lambda t: t[1])[0][0] == "b")
rejects("hashable", TypeError, hash, ([],))
check("deque", deque([2, 3]).popleft() == 2)
check("date", date.fromisoformat("2024-02-29").day == 29)
check("zone", ZoneInfo("UTC").key == "UTC")
check("numeric", Fraction("0.1") == Fraction(1, 10) and Decimal("0.1") != Decimal(0.1))
check("numeric", round(2.5) == 2 and round(3.5) == 4 and -(2**2) == -4)
check("types", isinstance(True, int) and type(True) is not int)
check("regex", re.fullmatch("a", "ab") is None)
check("truth", not any([0, False, "", {}, []]))


def demo(a, /, b=1, *, c=3):
    """test"""
    return a + b + c


check("calls", demo(2, c=4) == 7 and inspect.getdoc(demo) == "test")
rejects("calls", TypeError, demo, a=1)
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "lab7_example.py"
    p.write_text("values=[1]\n")
    sys.path.insert(0, d)
    try:
        import lab7_example
        from lab7_example import values

        lab7_example.values.append(2)
        lab7_example.values = []
        check("import", values == [1, 2] and not lab7_example.values)
    finally:
        sys.path.pop(0)
for k, v in counts.items():
    print(k, v)
print(sum(counts.values()), "checks passed")
