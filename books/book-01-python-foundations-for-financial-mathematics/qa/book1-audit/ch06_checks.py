"""From Book 1, run after reviewing the extracted code."""
import itertools, math, random, re, sys, types
from pathlib import Path
from fractions import Fraction
import numpy as np
import audit as a

if not __debug__:
    raise RuntimeError('Run without -O')
m = {}
for n in range(1,17):
    mod = types.ModuleType(f'lesson{n}')
    sys.modules[mod.__name__] = m[n] = mod
    exec(a.code(6,n)[0], mod.__dict__)

def check(actual, expected):
    assert np.shape(actual) == np.shape(expected)
    np.testing.assert_allclose(actual, expected, atol=1e-14, rtol=2e-14)

ids = ('A','B')
start = np.array([20.,40.])
end = np.array([25.,30.])
q = np.array([3.,-2.])
check(m[1].price_returns(start,end), [.25,-.25])
p = np.stack([start,end])
copy = m[2].price_snapshot(p,('t0','t1'),ids)
assert not np.shares_memory(copy,p)
check(m[3].rate_vector(('-1','0.000001','1')),[-1.,1e-6,1.])
out,names = m[4].select_instruments(p,ids,ids[::-1])
assert names == ids[::-1] and not np.shares_memory(out,p)
check(out,[[40.,20.],[30.,25.]])
check(m[5].position_changes(q,start,end)['pnl'],[15.,20.])
check(m[6].scenario_pnl(q,start,np.array([-.25,0.,.5])),[[-15.,20.],[0.,0.],[30.,-40.]])
check(m[7].summarize(np.array([[3.,2.],[4.,6.],[9.,6.]]),ddof=1)['std'],5.)
check(m[8].cashflow_schedule(np.array([0,2,5]),np.array([-100.,5.,105.]))['cumulative'],[-100.,-95.,10.])
check(m[9].return_path(np.arange(3),np.array([100.,120.,90.]))['growth'],[1.2,.9])
w = m[10].weights_from_values(np.array([60.,40.]),ids)
check(m[10].contributions(w,ids,np.array([.1,-.2]),ids)['portfolio_return'],-.02)
args = m[11].inputs()
check(m[11].allocation_scenarios(*args)['returns'],
      [[math.fsum(float(x)*float(y) for x,y in zip(row,wt)) for wt in args[3]] for row in args[0]])
check(m[12].solve_payoffs(np.array([[2.,1.],[1.,3.]]),np.array([5.,0.]))['units'],[3.,-1.])
rng = m[13].make_rng(123)
first = m[13].innovations(rng,3,2)
assert first.shape == (3,2) and np.array_equal(first,m[13].innovations(m[13].make_rng(123),3,2))
assert not np.array_equal(first,m[13].innovations(rng,3,2))
assert math.isclose(m[14].linked_return(np.array([1e-17]*100)),float((1+Fraction(1,10**17))**100-1),rel_tol=1e-14)
for f in (m[15].numpy_resident,m[15].numpy_lists,m[15].python_lists):
    args15 = (q,start,end) if f is m[15].numpy_resident else (q.tolist(),start.tolist(),end.tolist())
    check(f(*args15),[15.,20.])
print('6.1–6.15 checks passed')
gen = random.Random(616)
for i in range(250):
    qty = [gen.randint(1,100) for _ in ids]
    opening = [gen.randint(1,500) for _ in ids]
    closing = [gen.randint(0,500) for _ in ids]
    report = m[16].calculate(ids,qty,opening,ids,('case',),[closing])
    v0 = sum(x*y for x,y in zip(qty,opening))
    v1 = sum(x*y for x,y in zip(qty,closing))
    assert report.opening_value == v0 and report.ending_values[0] == v1
    assert report.pnl[0] == v1-v0
    assert report.portfolio_returns[0] == float(Fraction(v1-v0,v0))
    check(report.contributions[0],[float(Fraction(x*(z-y),v0)) for x,y,z in zip(qty,opening,closing)])
print('6.16 passed 250 integer portfolios with rational return references')
def headings(kind):
    src = next(Path('chapter-06').glob('6.17-'+kind+'*.md')).read_text()
    return re.findall(r'^### (?:Problem|Solution) (\d+) — (.*)$',src,re.M)
assert len(headings('ex'))==20 and headings('ex')==headings('sol')
print('6.17 matched 20 prompt and solution headings')
