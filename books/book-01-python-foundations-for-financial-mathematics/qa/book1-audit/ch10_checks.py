"""Direct rational sums, quoted amounts and IRR bracket regressions."""
import math
import sys
import types
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
import audit as a

getcontext().prec = 60
m = {}
for i in range(4, 16):
    mod = types.ModuleType(f"ch10_{i}")
    sys.modules[mod.__name__] = mod
    exec(a.code(10, i)[0], mod.__dict__)
    m[i] = mod

count = 0
def check(x, y):
    global count
    if not math.isclose(x, float(y), rel_tol=1e-12, abs_tol=1e-9):
        raise ValueError((x, y))
    count += 1

for payment in (-500, 100):
    for r in (F(-1,8), F(0), F(1,16), F(1,10)):
        u = 1+r
        for n in (1, 2, 5, 24, 60):
            ordinary = sum(payment/u**t for t in range(1, n+1))
            check(m[4].pv(payment,float(r),n), ordinary)
            check(m[4].fv(payment,float(r),n), ordinary*u**n)
            check(m[5].due_pv(payment,float(r),n), ordinary*u)
            check(m[5].due_fv(payment,float(r),n), ordinary*u**(n+1))
            check(m[6].deferred_pv(payment,float(r),n,3), ordinary/u**3)
            for g in (r, r-F(1,32), r+F(1,32)):
                total = sum(payment*(1+g)**k/u**(k+1) for k in range(n))
                check(m[7].pv(payment,float(r),float(g),n),total)
                check(m[7].fv(payment,float(r),float(g),n),total*u**n)
                if g < r:
                    # Add a discounted continuation after n payments.
                    check(m[9].pv(payment,float(r),float(g)),total+payment*((1+g)/u)**n/(r-g))
print(count, "direct sums and perpetuity tail checks passed")

for exponent in (-1074,-1070,-1022,-500,-10,0,40,500):
    x = math.ldexp(1., exponent)
    for solver, flows in [(m[13].irr_bisect,[-x,2*x]),
                          (m[14].irr,[m[14].CashFlow(0,-x),m[14].CashFlow(1,2*x)]),
                          (m[15].bisect_irr,[(0,-x),(1,2*x)])]:
        try:
            solver(flows,0,.75)
        except ValueError:
            count += 1
        else:
            raise AssertionError("false root")
        check(solver(flows,0,1.5),1.)
print("48 scale and bracket checks passed")

def cents(x, expected):
    global count
    if f"{x:.2f}" != expected:
        raise ValueError((x, expected))
    count += 1

def stream(r, payments):
    return sum(D(c)/(1+D(r))**t for t,c in enumerate(payments))

cents(D(500)/D("1.06")**2,"445.00")
cents(D(500)*D("1.06")**3,"595.51")
cents(stream(".07",[0]+[1000]*5),"4100.20")
cents(sum(250*D("1.05")**k for k in range(4)),"1077.53")
cents(stream(".08",[500]*4),"1788.55")
cents(stream(".06",[0]*4+[300]*3),"673.29")
cents(stream(".10",[0,100,105,"110.25"]),"260.52")
cents(80/D(".08"),"1000.00")
cents(100/D(".06"),"1666.67")
cents(stream(".10",[-100,60,60]),"4.13")
cents(stream(".10",[-100,60,60])*D("1.1")**2,"5.00")
cents(stream(".10",[-500,300,300]),"20.66")
cents(stream(".08",[-4000]+[1200]*4),"-25.45")
cents(stream(".08",[-5000]+[1550]*4),"133.80")
cents(-2000+1300/D("1.08")**D(".25")+900/D("1.08")**D(".75"),"124.75")
for r, expected in zip([".05",".10",".15"],["221.03","111.19","16.85"],strict=True):
    cents(stream(r,[-1000,400,450,500]),expected)
print("18 exercise amounts passed")
print(count, "total checks passed")
