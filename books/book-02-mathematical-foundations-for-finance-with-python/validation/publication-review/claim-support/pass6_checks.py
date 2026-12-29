"""Run with the Python standard library. Values are synthetic."""

from fractions import Fraction as F
from collections import Counter
import math

results = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    results[name] += 1


check("dates", 1000 * F(105, 100) ** 2 == F("1102.50") and 1000 * F(105, 100) == 1050)
for i in map(F, ["-0.10", "0", ".01", ".05", ".15"]):
    q = 1 + i
    for n in (1, 2, 12, 60):
        b = d = 0
        for _ in range(n):
            b = q * b + 100
            d = q * (d + 100)
        check("timing", d == b * q and (d > b) == (i > 0) and (d < b) == (i < 0))
        check("accumulation", b == sum(100 * q**k for k in range(n)))
        a = sum(q ** (-k) for k in range(1, n + 1))
        check("discount", a * q**n == b / 100)
        for g in [F(0), i, F(3, 100)]:
            pv = sum(105 * (1 + g) ** (k - 1) / q**k for k in range(1, n + 1))
            check(
                "growth",
                pv
                == (
                    105 * n / q if i == g else 105 * (1 - ((1 + g) / q) ** n) / (i - g)
                ),
            )
        payment = 12000 / a
        balance = F(12000)
        for k in range(1, n + 1):
            balance = balance * q - payment
            if k == 1 or k == n or k == n // 2:
                check(
                    "balance",
                    balance == payment * sum(q ** (-m) for m in range(1, n - k + 1)),
                )
        check("amortization", balance == 0)
        coupon = F(30)
        price = coupon * a + 1000 / q**n
        check("par", (price > 1000) == (i < F(".03")))
        check(
            "coupon",
            price == sum((coupon + 1000 * (k == n)) / q**k for k in range(1, n + 1)),
        )
        check(
            "duration",
            sum(k * (coupon + 1000 * (k == n)) / q**k for k in range(1, n + 1)) / price
            <= n,
        )
check(
    "annuity examples",
    round(100 + 100 / F("1.05"), 2) == F("195.24")
    and F("110.25") / F("1.05") ** 2 == 100,
)
check("deposits", 100 * F(".90") + 100 == 190 and 190 * F(".90") == 171)
check("forward", F(".96") / F(".90") - 1 == F(1, 15))
check("fee basis", [(10800 - c) / 10000 for c in (0, 50, 150)] == [1.08, 1.075, 1.065])
check("payment components", 3600 / 12 + 1200 / 12 == 400)
check("prepayment", F(".005") * (100000 - 10000) == 450)
check("nominal", math.isclose((1 + 0.12 / 12) ** 12 - 1, 0.12682503013196977))
check("linked return", F("1.1") * F(".9") - 1 == F("-.01"))
print(*[f"{k} {v}" for k, v in results.items()], sep="\n")
print(sum(results.values()), "checks passed")
