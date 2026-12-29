"""Run against trusted Book 1 and Book 2 roots. Differentiate the annuity formula numerically."""

import math
import re
import sys
import types
from decimal import Decimal as D
from decimal import getcontext
from itertools import product
from pathlib import Path

a, b = map(Path, sys.argv[1:])
sys.dont_write_bytecode = True
sys.path.insert(0, str(b / "chapter-08/code"))
from section_8_07 import bond_price, bond_price_derivative

doc = next((a / "chapter-12").glob("12.11-*.md"))
(body,) = [
    x
    for x in re.findall(
        r"(?ms)^~~~python\s*\n(.*?)^~~~", doc.read_text().replace(chr(96) * 3, "~~~")
    )
    if "def analytics(" in x
]
lesson = types.ModuleType("lesson1211")
sys.modules[lesson.__name__] = lesson
exec(compile(body, str(doc), "exec"), vars(lesson))
getcontext().prec = 90
h = D("1e-20")
cases = checks = rejections = 0
for m, n, c, y in product(
    [1, 2, 4, 12],
    [1, 3, 20, 60],
    map(D, ["0", "0.025", "0.08"]),
    map(D, ["-0.025", "0", "0.025", "0.08", "0.2"]),
):

    def price(rate):
        j = rate / m
        v = (1 + j) ** (-n)
        return 1000 * (v + c / m * ((1 - v) / j if j else n))

    p = price(y)
    d1 = (price(y + h) - price(y - h)) / (2 * h)
    d2 = (price(y + h) - 2 * p + price(y - h)) / (h * h)
    r = lesson.analytics(1000, float(c), n, float(y), m)
    flows = [float(1000 * c / m)] * n
    flows[-1] += 1000
    results = [
        ("price", p, r["price"]),
        ("slope", d1, r["slope"]),
        ("curvature", d2, r["curvature"]),
        ("modified duration", -d1 / p, r["modified_duration"]),
        ("convexity", d2 / p, r["convexity"]),
    ]
    if min(flows) == 0:
        for fn in (bond_price, bond_price_derivative):
            try:
                fn(flows, float(y / m))
            except ValueError as exc:
                if "positive sequence" not in str(exc):
                    raise
                rejections += 1
            else:
                raise ValueError("zero flow accepted")
    else:
        results.extend(
            [
                ("period price", p, bond_price(flows, float(y / m))),
                ("annual slope", d1, bond_price_derivative(flows, float(y / m)) / m),
            ]
        )
    for name, want, got in results:
        if not math.isclose(float(want), got, rel_tol=2e-12, abs_tol=1e-10):
            raise ValueError(m, n, c, y, name, want, got)
        checks += 1
    cases += 1
print(rejections, "expected rejections of zero interim payments")
print(sys.version.split()[0], cases, "bonds", checks, "comparisons passed")
