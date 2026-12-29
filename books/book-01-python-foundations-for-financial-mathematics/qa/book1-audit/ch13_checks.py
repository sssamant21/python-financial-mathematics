"""Independent performance checks from Book 1. Execute only reviewed listings."""
from datetime import date
from decimal import Decimal as D, getcontext
from itertools import permutations
import math
import random
import types
import audit as a

getcontext().prec = 70
def listing(i):
    m = types.ModuleType(f"performance{i}")
    exec(a.code(13,i)[-1],m.__dict__)
    return m

twr, money, analyzer, lab = map(listing,(9,10,14,15))
count = 0
def check(x,y):
    global count
    if not math.isclose(x,float(y),rel_tol=1e-11,abs_tol=1e-12):
        raise AssertionError((x,y))
    count += 1

rng = random.Random(20261223)
for case in range(100):
    n = rng.choice([6,12,24,36])
    rs = [D(rng.randint(-1800,2200))/10000 for _ in range(n)]
    mean = sum(rs)/n
    sd = ((sum(x*x for x in rs)-n*mean**2)/(n-1)).sqrt()
    value = peak = D(1)
    worst = D(0)
    for x in rs:
        value *= 1+x
        peak = max(peak,value)
        worst = min(worst,value/peak-1)
    expected = dict(arithmetic=mean,geometric=value**(D(1)/n)-1,cumulative=value-1,
                    sample_volatility=sd,maximum_drawdown=worst,
                    annualized_sharpe=(mean-D(".002"))/sd*D(12).sqrt(),
                    annualized_volatility=sd*D(12).sqrt())
    actual = analyzer.report(list(map(float,rs)),.002)
    for key,val in expected.items():
        check(actual[key],val)
    # Value one fund unit before each subscription or redemption.
    units = 100
    events = []
    for j in range(6):
        price = rng.randint(60,160)
        change = rng.randint(-9,12) if j<5 else 0
        events.append((price*units,price*change))
        units += change
    for fn in [twr.exact_twr,analyzer.twr,lab.twr]:
        check(fn(10000,events),D(price)/100-1)
print(count,"monthly metrics and unit-based TWR comparisons passed")
start,end = date(2025,1,1),date(2026,1,1)
for amounts in [(.1,.2,-.3),(1e308,1e308,-1e308,-1e308),(1e300,1e-300,-1e300,-1e-300)]:
    for group in sorted(set(permutations(amounts))):
        flat = [(start,x) for x in group]+[(end,-x) for x in group]
        check(money.xnpv(.05,flat),0)
        try:
            money.xirr_bisection(flat)
        except ValueError:
            count += 1
        else:
            raise AssertionError("indeterminate XIRR accepted")
        for terminal in (80,100,130):
            flows = [(start,-100)]+flat+[(end,terminal)]
            check(money.xnpv(.05,flows),D(terminal)/D("1.05")-100)
            check(money.xirr_bisection(flows),D(terminal)/100-1)
print(count,"total checks passed")
