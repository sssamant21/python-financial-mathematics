"""Boundary cases for the cited contracts and worked examples. No live inputs."""

from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from datetime import date
from math import comb, isclose, sqrt
import statistics as st
import numpy as np
import pandas as pd
import scipy
from scipy import optimize, stats
import statsmodels
from statsmodels.regression.linear_model import OLS
import sys

print(
    sys.version.split()[0],
    pd.__version__,
    np.__version__,
    scipy.__version__,
    statsmodels.__version__,
)
done = set()


def check(name, condition):
    if name in done or not condition:
        raise AssertionError(name)
    done.add(name)
    print("PASS", name)


space = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]


def prob(indices):
    return F(sum(all(s[i] for i in indices) for s in space), len(space))


check("marginals", all(prob([i]) == F(1, 2) for i in range(3)))
check("pairs", all(prob(pair) == F(1, 4) for pair in combinations(range(3), 2)))
check(
    "triple",
    prob(range(3)) == 0 and prob(range(3)) != prob([0]) * prob([1]) * prob([2]),
)
check("union", prob([0]) + prob([1]) - prob([0, 1]) == F(3, 4))
check("conditional", prob([0, 1]) / prob([1]) == prob([0]))
check(
    "bayes",
    F(9, 10) * F(1, 10) / (F(9, 10) * F(1, 10) + F(1, 10) * F(9, 10)) == F(1, 2),
)
check("binomial", sum(F(comb(8, k), 256) for k in range(9)) == 1)
check("nonlinear", st.covariance([-1, 0, 1], [1, 0, 1]) == 0)
check("family_error", 1 - 0.95**20 > 0.64 and 0.05 / 20 == 0.0025)
check("median", st.median([100, 0, 2, 1]) == 1.5)
check("sample", st.variance([1, 2, 3]) == 1 and st.pvariance([1, 2, 3]) == 2 / 3)
check("quantiles", st.quantiles([1, 2, 3, 4, 5], method="inclusive") == [2, 3, 4])
check("t_critical", isclose(stats.t.ppf(0.975, 9), 2.262157, abs_tol=1e-6))
check(
    "t_test",
    np.isclose(stats.ttest_1samp([1, 2, 3], 0).pvalue, 2 * stats.t.sf(2 * sqrt(3), 2)),
)
check(
    "excess",
    np.isclose(stats.kurtosis([1, 2, 3], fisher=False) - stats.kurtosis([1, 2, 3]), 3),
)
x = np.arange(1.0, 5.0)
y = 1 + 2 * x
X = np.column_stack([np.ones(4), x])
fit = OLS(y, X).fit()
check(
    "intercept",
    np.allclose(fit.params, [1, 2]) and np.isclose(fit.predict([1, 5])[0], 11),
)
check("origin", np.isclose(OLS(y, x).fit().params[0], 7 / 3))
check("lstsq", np.allclose(np.linalg.lstsq(X, y, rcond=None)[0], fit.params))
check("sse", fit.ssr < 1e-25 and fit.rsquared == 1)
R = np.array([[1, 2], [2, 4], [3, 6]])
check("cov_shape", np.cov(R).shape == (3, 3))
check("cov_values", np.allclose(np.cov(R, rowvar=False, ddof=1), [[1, 2], [2, 4]]))
check("corr", np.allclose(np.corrcoef(R, rowvar=False), 1))
check("psd", np.linalg.eigvalsh(np.cov(R.T))[0] == 0)
check("singular", np.linalg.matrix_rank(np.cov(R.T)) == 1)
S = np.array([[0.04, 0.01], [0.01, 0.09]])
w = np.array([0.6, 0.4])
check("variance", np.isclose(w @ S @ w, 0.0336))
check("return", np.isclose(w @ [0.08, 0.05], 0.068))
check("volatility", np.isclose(np.sqrt(w @ S @ w), 0.1833030278))
u = np.linalg.solve(S, [1, 1])
u /= u.sum()
check("gmv", np.allclose(u, [8 / 11, 3 / 11]) and np.isclose(u @ S @ u, 7 / 220))
check("gmv_slope", np.allclose(2 * S @ u, 7 / 110))
check(
    "shadow",
    np.isclose(
        ((1.001 * u) @ S @ (1.001 * u) - (0.999 * u) @ S @ (0.999 * u)) / 0.002, 7 / 110
    ),
)
check("cap_kkt", np.allclose(2 * S @ w + np.array([0.028, 0]) - 0.084, 0))
opt = optimize.minimize(
    lambda z: z @ S @ z,
    [0.5, 0.5],
    method="SLSQP",
    constraints={"type": "eq", "fun": lambda z: z.sum() - 1},
    bounds=[(0, 0.6), (0, 1)],
)
check("cap_solver", opt.success and np.allclose(opt.x, w))
check(
    "infeasible",
    optimize.linprog([0, 0], A_eq=[[1, 1]], b_eq=[1], bounds=(0, 0.4)).status == 2,
)
check("turnover", np.isclose(np.abs(w - 0.5).sum(), 0.2))
check("liquidity", min(0.1 * 800000, 0.1 * 1200000) == 80000)
cost = F(1, 1000)
purchase = 100000
sale = purchase * (1 + cost) / (1 - cost)
fee = cost * (sale + purchase)
check("budget", sale - purchase == fee and round(float(fee), 2) == 200.20)
remaining = 1000000 - fee
check(
    "denominator",
    round(float(remaining), 2) == 999799.80
    and round(float(600000 / remaining * 100), 3) == 60.012,
)
check("cap_after_cost", 600000 / remaining > F(3, 5))
check(
    "direction",
    np.isclose((np.array([0.58, 0.42]) @ S @ np.array([0.58, 0.42])), 0.034204),
)
check(
    "descent", np.allclose(np.array([1.0, 2.0]) - 0.25 * np.array([2.0, 4.0]), [0.5, 1])
)
check("newton", np.allclose(np.linalg.solve(S, -S @ w), -w))
check("constraint", np.isclose(opt.x.sum(), 1) and opt.x[0] <= 0.600000001)
check("indefinite", np.linalg.eigvalsh([[1, 2], [2, 1]])[0] < 0)
check("projection", np.allclose(np.clip([-1, 0.4, 2], 0, 1), [0, 0.4, 1]))
quotes = pd.DataFrame(
    {"time": [1, 2, 2], "asset": ["A", "A", "B"], "px": [100.0, 105.0, 900.0]}
)
orders = pd.DataFrame({"time": [2, 2], "asset": ["A", "B"]})


def asof(equal, tol=1):
    return pd.merge_asof(
        orders,
        quotes,
        on="time",
        by="asset",
        direction="backward",
        allow_exact_matches=equal,
        tolerance=tol,
    ).px


check("exact", asof(True).tolist() == [105.0, 900.0])
check("strict", asof(False)[0] == 100 and pd.isna(asof(False)[1]))
check("stale", asof(False, 0).isna().all())
d = pd.read_csv(StringIO("id,v\n001,2\n002,NA\n"), dtype={"id": "string", "v": "Int64"})
check("csv", d.id[0] == "001" and pd.isna(d.v[1]))
check("dtype", str(d.v.dtype) == "Int64" and d.v.astype("Float64").isna()[1])
check("assign", "x" not in d.columns and d.assign(x=d.v * 3).x[0] == 6)
check("selection", d.loc[0:1].shape[0] == 2 and d.iloc[0:1].shape[0] == 1)
check("query", d.query("id == '001'").index.tolist() == [0])
check("coerce", pd.isna(pd.to_numeric("invalid", errors="coerce")))
check("strip", pd.Series([" X "]).str.strip()[0] == "X")
check("duplicates", pd.Series(["a", "a"]).duplicated(keep=False).all())
check("missing", pd.isna(d.v.iloc[1]))
check("empty_sum", pd.isna(d.v.iloc[1:].sum(min_count=1)) and d.v.iloc[1:].sum() == 0)
check("all", pd.Series([], dtype=bool).all())
check("membership", d.id.isin(["001"]).tolist() == [True, False])
check("group", d.groupby("id").v.sum(min_count=1).isna().sum() == 1)
a = pd.Series([100.0, 110.0, np.nan, 120.0])
check("fraction", np.isclose(a.pct_change(fill_method=None)[1], 0.1))
check("gaps", a.pct_change(fill_method=None).iloc[2:].isna().all())
check("shift", a.shift(1).iloc[1] == 100.0)
check("reindex", pd.isna(a.reindex([8]).iloc[0]))
check("copy", not np.shares_memory(a.to_numpy(), a.copy().to_numpy()))
check("expanding", a.expanding().mean()[1] == 105.0)
check("rolling", np.isclose(a.rolling(2).std()[1], sqrt(50)))
check("warmup", pd.isna(a.rolling(2).mean()[0]))
check("ewm", pd.Series([1.0, 3.0]).ewm(alpha=0.5, adjust=False).mean()[1] == 2.0)
t = pd.to_datetime(["2024-01-01", "2024-01-03"], utc=True)
check("zone", t.tz_convert("America/New_York")[0].hour == 19)
check(
    "resample",
    pd.isna(pd.Series([1, 2], index=t).resample("D").sum(min_count=1).iloc[1]),
)
check("sort", d.sort_values("id", ascending=False).id.iloc[0] == "002")
b = pd.DataFrame({"k": [1, 1, None], "v": [1, 2, 3]})
check("join", len(b.merge(b, on="k")) == 5)


def raises(f, exc):
    try:
        f()
    except exc:
        return True
    return False


check(
    "validate",
    raises(lambda: b.merge(b, on="k", validate="one_to_one"), pd.errors.MergeError),
)
check(
    "pivot",
    raises(
        lambda: pd.DataFrame({"d": [1, 1], "a": ["A", "A"], "v": [1, 2]}).pivot(
            index="d", columns="a", values="v"
        ),
        ValueError,
    ),
)
print(len(done), "checks passed")
