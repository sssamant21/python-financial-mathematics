"""Run against the trusted Book 1 and Book 2 roots, in that order."""

import sys, types, re, math, collections
from decimal import Decimal as D, getcontext
from pathlib import Path
from importlib import import_module

first, second = map(Path, sys.argv[1:])
sys.dont_write_bytecode = True
getcontext().prec = 70


def read(ch, n, fn):
    (f,) = (first / f"chapter-{ch:02}").glob(f"{ch}.{n:02}-*.md")
    (code,) = [
        body
        for _, body in re.findall(
            r"(?ms)^(`{3,}|~{3,})(?:python|py)\s*\n(.*?)^\1\s*$", f.read_text()
        )
        if "def " + fn + "(" in body
    ]
    key = f"lesson{ch}_{n}"
    mod = types.ModuleType(key)
    sys.modules[key] = mod
    exec(compile(code, str(f), "exec"), mod.__dict__)
    return mod


def module(ch, n):
    sys.path.insert(0, str((second / f"chapter-{ch:02}/code").resolve()))
    return import_module(f"section_{ch}_{n:02}")


p = read(9, 5, "present_value")
f = read(9, 6, "future_value")
r = read(9, 10, "nominal_to_effective")
c = read(9, 12, "continuous_from_nominal")
n = read(10, 13, "npv")
a = read(10, 15, "annuity")
w = read(16, 9, "portfolio")
irr = module(18, 5)
b = module(20, 2)
v = module(20, 3)
t = module(21, 3)
counts = collections.Counter()


def check(category, expected, *observed):
    for value in observed:
        if not math.isclose(value, float(expected), abs_tol=1e-10, rel_tol=2e-12):
            raise ValueError(category, expected, observed)
    counts[category] += 1


for rate in [-0.25, -0.01, 0, 1e-10, 0.05, 0.25]:
    x = D.from_float(rate)
    factor = 1 + x
    check(
        "continuous rate",
        factor.ln(),
        c.continuous_from_effective(rate),
        t.to_continuous(rate),
    )
    check("effective rate", x.exp() - 1, c.effective_annual(rate), t.to_effective(rate))
    for m in [1, 2, 4, 12, 365]:
        y = 1 + x / m
        check(
            "nominal to force",
            m * y.ln(),
            c.continuous_from_nominal(rate, m),
            b.nominal_to_continuous(rate, m),
        )
        check(
            "nominal to effective",
            y**m - 1,
            r.nominal_to_effective(rate, m),
            t.to_effective(b.nominal_to_continuous(rate, m)),
        )
    for k in [0, 1, 2, 12, 30]:
        check(
            "annuity",
            sum(D(100) / factor**i for i in range(1, k + 1)),
            a.annuity(100, k, rate),
            b.annuity_explicit(100, rate, k),
        )
        for amount in (1, 100, 10000):
            check(
                "effective PV",
                D(amount) / factor**k,
                p.present_value(amount, rate, k),
                amount * t.discount_factor(rate, k, "effective_annual"),
            )
            check(
                "effective FV",
                D(amount) * factor**k,
                f.future_value(amount, rate, k),
                v.future_value(amount, t.to_continuous(rate), k),
            )
            check(
                "continuous PV",
                D(amount) * (-x * k).exp(),
                c.present_value(amount, rate, k),
                v.present_value(amount, rate, k),
            )
            check(
                "continuous FV",
                D(amount) * (x * k).exp(),
                c.future_value(amount, rate, k),
                v.future_value(amount, rate, k),
            )
    for flows in [[-100, 230, -132], [-100, 0, 121], [1, 2, 3, 4], [-500, 40, 540]]:
        check(
            "NPV",
            sum(D(y) / factor**i for i, y in enumerate(flows)),
            n.npv(rate, flows),
            irr.npv(rate, flows),
        )
for rate in [0.1, 0.2]:
    check(
        "two roots", 0, n.npv(rate, [-100, 230, -132]), irr.npv(rate, [-100, 230, -132])
    )
for x in [0, 0.25, 0.5, 0.75, 1]:
    for rho in [-1, -0.5, 0, 0.5, 1]:
        y = 1 - x
        target = (0.2 * x + rho * 0.3 * y) ** 2 + (1 - rho * rho) * (0.3 * y) ** 2
        check(
            "variance",
            target,
            w.portfolio(x, 0.1, 0.05, 0.2, 0.3, rho)["variance"],
            v.covariance_quadratic_2x2(0.04, 0.06 * rho, 0.06 * rho, 0.09, x, y),
        )
print(sys.version.split()[0], dict(counts), counts.total())
