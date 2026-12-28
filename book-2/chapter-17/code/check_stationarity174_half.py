from fractions import Fraction
from section_17_04 import optimal_portfolio, kkt_report

# At equal weights, gradients are exactly 1/20 and 1/10.
s = optimal_portfolio(.5)
err = Fraction(1,10) - Fraction(s["lambda"] * -1)
expected = (float(err/2), float(err))
for tol, passes in [(0, False), (2**-57, True)]:
    r = kkt_report(s, tol)
    print(tol, r["stationarity"], r["passes"])
    assert r["stationarity"] == expected and r["passes"] == passes
