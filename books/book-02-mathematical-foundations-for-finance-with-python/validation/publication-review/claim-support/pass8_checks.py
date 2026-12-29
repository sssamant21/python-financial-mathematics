"""Pass 8. Synthetic exact, symbolic and numerical examples, grouped by claim."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import math, sys
import numpy as np
import scipy
from scipy.integrate import solve_ivp
import sympy as sp

print(sys.version.split()[0], np.__version__, scipy.__version__, sp.__version__)
counts = Counter()


def check(group, value):
    if not value:
        raise AssertionError(group)
    counts[group] += 1


for p, q in product([False, True], repeat=2):
    check("logic", ((not p) or q) == (not ((not q) and p)))
    check("logic", (not (p and q)) == ((not p) or (not q)))
x, y, t, r = sp.symbols("x y t r", real=True)
f = (x**2 - 1) / (x - 1)
check(
    "domain",
    sp.cancel(f) == x + 1 and sp.solveset(f - 2, x, domain=sp.S.Reals) == sp.EmptySet,
)
check("domain", sp.limit(f, x, 1) == 2 and f.subs(x, 1) == sp.nan)
for i in range(-8, 9):
    if i != 1:
        check("domain", F(i * i - 1, i - 1) == i + 1 and i + 1 != 2)
for i in range(7):
    check("counterexample", (F(100, 1) / (1 + F(i, 100)) < 100) == (i > 0))
for eps in (F(1, 10000), F(1, 10), F(1), F(5)):
    for j in [-9, -5, -1, 1, 5, 9]:
        u = j * eps / 50
        check("limit", 0 < abs(u) < eps / 5 and abs((2 if u < 0 else 5) * u) < eps)
for q in [F(-1, 2), F(0), F(1, 2), F(1), F(11, 10)]:
    for n in (1, 2, 5, 10):
        check(
            "geometric",
            sum(q**j for j in range(n)) == (n if q == 1 else (1 - q**n) / (1 - q)),
        )
p = 3 * x * x + 2 * x * y + 5 * y * y
H = sp.hessian(p, (x, y))
check("hessian", H == sp.Matrix([[6, 2], [2, 10]]))
for a, b in product(range(-2, 3), repeat=2):
    h = sp.Matrix([a, b])
    check(
        "hessian",
        sp.expand(p.subs({x: a * t, y: b * t}) - (h.T * H * h)[0] * t**2 / 2) == 0,
    )
check(
    "chain",
    sp.simplify(sp.diff((1 + 3 * x * x) ** -4, x) + 24 * x / (1 + 3 * x * x) ** 5) == 0,
)
check(
    "chain", sp.diff(x * sp.exp(-x * t), x) == sp.exp(-x * t) - t * x * sp.exp(-x * t)
)
check("integral", sp.integrate(sp.exp(-2 * x), (x, 0, sp.oo)) == sp.Rational(1, 2))
A = sp.Matrix([[1, 2], [2, 4]])
check("rank", A.rank() == 1 and A.row_join(sp.Matrix([3, 7])).rank() == 2)
for m in range(-6, 7):
    check("rank", A * sp.Matrix([3 - 2 * m, m]) == sp.Matrix([3, 6]))
for arr in (
    np.eye(2),
    np.array([[1.0, 2], [2, 4]]),
    np.array([[1.0, 2], [0.0, 3], [4.0, -2]]),
):
    u, s, vt = np.linalg.svd(arr, full_matrices=False)
    for signs in product([-1, 1], repeat=2):
        D = np.diag(signs)
        check("svd", np.allclose(u @ D @ np.diag(s) @ D @ vt, arr, rtol=0, atol=1e-13))
    q, b = np.linalg.qr(arr)
    check("qr", np.allclose(q.T @ q, np.eye(2)) and np.allclose(q @ b, arr))
for k in [2, 4, 8, 12]:
    delta = 10.0**-k
    a = np.diag([1.0, delta])
    b = np.array([1.0, delta])
    z = np.array([1.0, 0.0])
    check(
        "condition",
        np.linalg.norm(a @ z - b, np.inf) == delta
        and np.linalg.norm(z - np.linalg.solve(a, b), np.inf) == 1,
    )
    check("condition", math.isclose(np.linalg.cond(a), 1 / delta))
check(
    "cancellation", (1 + 1e-16) - 1 == 0 and (F(1) + F(1, 10**16)) - 1 == F(1, 10**16)
)
npv = -100 + 230 / (1 + r) - 132 / (1 + r) ** 2
check("bracket", sp.factor(npv * (1 + r) ** 2 + (10 * r - 1) * (10 * r - 2)) == 0)
for rate, sign in [(0, -1), (10, 0), (15, 1), (20, 0), (30, -1)]:
    check("bracket", sp.sign(npv.subs(r, sp.Rational(rate, 100))) == sign)


def event(t, y):
    return (t - 1) * (t - 2)


for step, expected in [(3, []), (0.41, [1, 2]), (0.4, [1, 2])]:
    sol = solve_ivp(
        lambda t, y: [0.0], (0, 3), [0.0], events=event, first_step=step, max_step=step
    )
    times = sol.t_events[0]
    print("step", step, "events", times.tolist())
    check("events", sol.success and np.allclose(np.unique(times), expected))
    if scipy.__version__ == "1.17.0" and step == 0.4:
        check("endpoint", times.tolist() == [1.0, 2.0, 2.0])
u = 2500 - 1500 * sp.exp(t / 25)
check("ode", sp.simplify(sp.diff(u, t) - u / 25 + 100) == 0 and u.subs(t, 0) == 1000)
check("ode", u.subs(t, 25 * sp.log(sp.Rational(5, 3))) == 0)
for h in [F(1, 2), F(1, 4), F(1, 8)]:
    a = F(1)
    b = 1 + h * a / 2
    c = 1 + h * b / 2
    d = 1 + h * c
    check(
        "rk4",
        1 + h * (a + 2 * b + 2 * c + d) / 6
        == sum(h**k / math.factorial(k) for k in range(5)),
    )
partial = sum(F(1, 10) ** k / math.factorial(k) for k in range(6))
bound = F(1, 10) ** 6 / math.factorial(6) * F(70, 69)
check(
    "series",
    bound < F(141, 10**11)
    and 0
    < sp.N(sp.exp(sp.Rational(1, 10)) - sp.Rational(partial), 60)
    < sp.Rational(bound),
)
for group, count in counts.items():
    print(group, count)
print(sum(counts.values()), "checks passed")
