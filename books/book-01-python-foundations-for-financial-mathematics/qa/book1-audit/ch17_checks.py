"""Independent comparisons for the solver and assessment. Run from Book 1."""
import math, sys, types
from decimal import Decimal as D, getcontext
import audit as a

getcontext().prec = 80
def listing(i):
    mod = types.ModuleType(f"solver{i}")
    sys.modules[mod.__name__] = mod
    exec(max(a.code(17,i),key=len),mod.__dict__)
    return mod

risk, integration, solver, lab = map(listing,(7,8,14,15))
count = 0
def check(x,y):
    global count
    if not math.isclose(x,float(y),rel_tol=2e-11,abs_tol=2e-12):
        raise AssertionError((x,y))
    count += 1

def value(flows,rate):
    total = D(0)
    for amount in reversed(flows):
        total = D(amount)+total/(1+rate)
    return total

for term in [1,2,3,5,10,20]:
    for initial in [1,100,1000000]:
        for gain in [-40,-10,0,10,25,100]:
            final = initial*(100+gain)
            flows = [-100*initial]+[0]*(term-1)+[final]
            root = (D(final)/(-flows[0]))**(D(1)/term)-1
            res = solver.solve_rate(flows,-.5,1.5)
            check(res.rate,root)
            residual = value(flows,D(str(res.rate)))
            check(res.residual,residual)
            check(res.residual_accepted,abs(residual)<=D("1e-8"))
            check(solver.one_bp_change(flows,res.rate),value(flows,D(str(res.rate))+D(".0001"))-residual)
            check(lab.solve(flows,-.5,1.5,limit=.01),root)
print(count,"root, residual, acceptance and sensitivity comparisons passed")
for scale in [1,10**6,10**12]:
    flows = [-100*scale,60*scale,60*scale]
    result = solver.solve_rate(flows,0,.3,rate_xtol=.01,residual_tolerance=1e-8)
    check(result.converged,True)
    check(result.residual_accepted,False)
    try:
        lab.check_residual(result.residual,1e-8)
    except RuntimeError:
        count += 1
    else:
        raise AssertionError("accepted excessive residual")
for cov in [0,.03]:
    check(risk.portfolio_stats(.5,[.08,.04],[[.04,cov],[cov,.09]])["variance"],.0325+cov/2)
for panels in [2,4,8,16,32,64]:
    check(integration.trapezoid(lambda x:x*x,0,1,panels),D(1)/3+D(1)/(6*panels**2))
    check(integration.simpson(lambda x:x*x,0,1,panels),D(1)/3)
for r in [-.01,0,.01,.05,.10]:
    rate = D(str(r))
    check(solver.npv([-100,5,105],r),5/(1+rate)+105/(1+rate)**2-100)
print(count,"total comparisons passed")
