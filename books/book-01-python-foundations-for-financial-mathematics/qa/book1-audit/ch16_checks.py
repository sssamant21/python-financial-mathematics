"""Independent constrained optimization, risk and trading checks."""
import math, random, types
import numpy as np
from scipy.optimize import linprog, brentq
import audit as a

def listing(i):
    mod = types.ModuleType(f'portfolio{i}')
    exec(max(a.code(16,i),key=len),mod.__dict__)
    return mod
constraints, trades, engine = map(listing,(13,14,15))
count = feasible = 0
rng = random.Random(20261223)
def check(x,y):
    global count
    if not math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-11):
        raise AssertionError((x,y))
    count += 1

for j in range(400):
    n = rng.choice([2,3,4,5])
    lower = [rng.randint(0,45)/100 for _ in range(n)]
    upper = [rng.randint(round(100*l),80)/100 for l in lower]
    tol = rng.choice([0,.01,.025,.05])
    budget = rng.choice([0,.01])
    # The solver uses separate inequalities for mandate and budget.
    eye = np.eye(n)
    ones = np.ones(n)
    lp = linprog(np.arange(n), A_ub=np.vstack([eye,-eye,ones,-ones]),
                 b_ub=np.r_[np.array(upper)+tol,tol-np.array(lower),1+budget,budget-1],
                 bounds=(0,1),method='highs')
    if lp.status not in (0,2):
        raise RuntimeError(lp.message)
    check(constraints.necessary_budget_bounds(lower,upper,tol,budget),lp.success)
    if lp.success:
        feasible += 1
        w = np.round(lp.x,8).tolist()
        check(constraints.check_constraints(w,lower,upper,tolerance=tol,budget_tolerance=budget)['feasible'],True)
print(count,"checks across 400 LPs including",feasible,"feasible solutions")
for j in range(100):
    x = np.array([[rng.randint(-100,120)/1000 for _ in range(3)] for _ in range(20)])
    w = np.array([.5,.3,.2])
    b = np.array([.2,.4,.4])
    r = x@w
    C = engine.sample_covariance(x.T.tolist())
    result = engine.report(w.tolist(),x.mean(axis=0).tolist(),C)
    check(result['expected_return'],r.mean())
    check(result['variance'],r.var(ddof=1))
    check(result['volatility'],r.std(ddof=1))
    for i in range(3):
        component = w[i]*np.cov(x[:,i],r)[0,1]
        check(result['variance_contributions'][i],component)
        check(result['volatility_contributions'][i],component/r.std(ddof=1))
    stress = engine.stress(w.tolist(),x.mean(axis=0).tolist(),C,1.5)
    check(stress['variance'],2.25*r.var(ddof=1))
    cost = rng.randrange(1,2000)/10000
    post = brentq(lambda v:v+cost*np.abs(v*b-1000*w).sum()-1000,0,1000)
    plan = trades.net_after_proportional_cost(w.tolist(),b.tolist(),1000,cost)
    check(plan['post_cost_nav'],post)
    check(plan['cost'],1000-post)
    check(sum(plan['trade_dollars']),-plan['cost'])
print(count,"total checks passed")
