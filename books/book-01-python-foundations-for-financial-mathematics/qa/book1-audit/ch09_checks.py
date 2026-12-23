"""Independent exact-rational checks. Run from the Book 1 root."""
import math
import random
import sys
import types
from fractions import Fraction as F
import audit as a

def listing(n):
    mod = types.ModuleType(f"section9_{n}")
    sys.modules[mod.__name__] = mod
    exec(a.code(9, n)[0], mod.__dict__)
    return mod

api, project = listing(15), listing(16)
rng = random.Random(20261223)
count = 0

def compare(x, y):
    global count
    if not math.isclose(x, float(y), rel_tol=1e-12, abs_tol=1e-9):
        raise AssertionError((x, y))
    count += 1

for i in range(100):
    m = rng.choice([1, 2, 4, 12])
    r = F(rng.randint(-15, 25), 100)
    convention = project.Convention(float(r), m)
    events = [(rng.randrange(10), rng.randint(-5000, 5000)) for _ in range(12)]
    base = 1 + r / m
    expected = sum(a / base**(m*t) for t, a in events)
    compare(api.net_present_value(events, float(r), m), expected)
    rows, total = project.cashflow_audit(reversed(events), convention)
    compare(total, expected)
    for row, (t, amount) in zip(rows, reversed(events), strict=True):
        compare(row["present_value"], amount / base**(m*t))
    balance = -1000 * base**(5*m)
    compare(api.solve_nominal_rate(-1000, float(balance), 5, m), r)
    compare(project.solve_rate(-1000, float(balance), 5, m), r)
print(count, "comparisons passed on 100 signed schedules and inverse-rate cases")
