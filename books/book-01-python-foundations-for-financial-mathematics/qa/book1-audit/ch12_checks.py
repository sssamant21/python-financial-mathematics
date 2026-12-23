"""Bond engine checks from the Book 1 directory. No market data required."""
import math
import sys
import types
from decimal import Decimal as D, getcontext
import audit as a

getcontext().prec = 80
def module(section):
    mod = types.ModuleType(f"fixed_income_{section}")
    sys.modules[mod.__name__] = mod
    exec(a.code(12, section)[0], mod.__dict__)
    return mod

rates, engine, lab = map(module, (14,16,17))
count = cases = 0
def check(actual, expected):
    global count
    if not math.isclose(actual, float(expected), rel_tol=1e-11, abs_tol=1e-12):
        raise AssertionError((actual, expected))
    count += 1

def reject(fn, *args):
    global count
    try:
        fn(*args)
    except ValueError:
        count += 1
    else:
        raise AssertionError("accepted a missing payment rate")

for m in [1,2,4]:
    for years in [1,3,10]:
        n = years*m
        for coupon in ["0",".035",".08"]:
            bond = engine.Bond(1000,float(coupon),n,m)
            def price(y):
                # Independently roll the terminal principal backward one coupon at a time.
                balance = D(1000)
                for _ in range(n):
                    balance = (balance + 1000*D(coupon)/m)/(1+y/m)
                return balance
            for y in map(D, ["-.01","0",".035",".09"]):
                cases += 1
                p = price(y)
                h = D("1e-12")
                up, down = price(y+h), price(y-h)
                slope = (up-down)/(2*h)
                curve = (up+down-2*p)/h**2
                result = engine.analytics(bond,float(y))
                check(result['price'],p)
                check(result['modified'],-slope/p)
                check(result['macaulay'],-slope*(1+y/m)/p)
                check(result['convexity'],curve/p)
                check(result['dv01'],-slope/10000)
                check(engine.solve_ytm(bond,float(p)),y)
                for bp in [-75,100]:
                    check(engine.scenario(bond,float(y),bp)['exact'],price(y+D(bp)/10000)-p)
print(cases,"bond cases and",count,"pricing, YTM, risk and shock checks passed")
for years in [1,3,10]:
    for spot in [-.01,0,.04]:
        b = engine.Bond(1000,0,years*2,2)
        nodes = {years: spot}
        target = 1000/(1+D(str(spot)))**years
        check(engine.spot_price(b,nodes),target)
        reject(engine.spot_price,engine.Bond(1000,.03,years*2,2),nodes)
        for fn in [rates.pv,lab.spot_pv]:
            check(fn(b.cashflows(),nodes),target)
            reject(fn,[(.5,1),(years,1000)],nodes)
            reject(fn,[(.5,1),(.5,-1),(years,1000)],nodes)
print(count,"total checks passed")
