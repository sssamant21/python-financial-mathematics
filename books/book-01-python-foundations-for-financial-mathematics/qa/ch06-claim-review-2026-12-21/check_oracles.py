"""Independent scalar arithmetic and representation probes against extracted listings.
Usage: python check_oracles.py EXTRACTED_DIR
No random distribution acceptance or speed claim.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
import importlib.util, sys, math, statistics
import numpy as np

root = Path(sys.argv[1]).resolve()
counts = [0, 0]
def load(n, name):
    spec = importlib.util.spec_from_file_location(name, root/f'{n:02d}'/f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

def check(name, fn):
    try:
        fn()
        counts[0] += 1
        print('PASS', name)
    except Exception as exc:
        counts[1] += 1
        print('FAIL', name, type(exc).__name__, str(exc))

def compare(actual, expected, atol=1e-12, rtol=1e-12):
    a, e = np.asarray(actual), np.asarray(expected, dtype=float)
    assert a.shape == e.shape, (a.shape, e.shape)
    for x,y in zip(a.flat,e.flat):
        assert math.isclose(float(x),float(y),rel_tol=rtol,abs_tol=atol), (float(x),float(y))

def equal(actual, expected):
    assert actual == expected, (actual, expected)

def reject(fn):
    try:
        fn()
    except (ValueError,TypeError,FloatingPointError):
        return
    raise AssertionError('unsupported input accepted')

def a(x): return np.array(x,dtype='float64')
def ints(x): return np.array(x,dtype='int64')
def f(x): return F(float(x))
def relative(x,y): return (f(y)-f(x))/f(x)

m=load(1,'numpy_motivation')
for start,end in [(100,105),(80,76),(50,50),(2,0),(0.125,2.),(2.,0.125)]:
    check(f'6.1 ratio {start} {end}',lambda:compare(m.price_returns(a([start]),a([end])),[relative(start,end)]))
for bad in (a([0]),a([-1]),a([math.nan]),np.array([1]),a([[1]])):
    check(f'6.1 invalid start {bad!r}',lambda:reject(lambda:m.price_returns(bad,a([1]))))
# The expected value is an exact fraction of the two represented binary floats.
near_pairs=[(x,math.nextafter(x,d)) for x in (0.1, 3., 100., 1e20) for d in (0.,math.inf)]
for start,end in near_pairs:
    check(f'6.1 near balance {start!r} {end!r}',lambda:compare(m.price_returns(a([start]),a([end])),[relative(start,end)],atol=0,rtol=2e-15))

m=load(2,'array_contracts')
original=a([[100,80],[105,76]])
snap=m.price_snapshot(original,('T0','T1'),('A','B'))
check('6.2 values',lambda:compare(snap,[[100,80],[105,76]]))
original[0,0]=999
check('6.2 snapshot independent',lambda:equal(float(snap[0,0]),100.))
check('6.2 duplicate date',lambda:reject(lambda:m.price_snapshot(original,('T0','T0'),('A','B'))))

m=load(3,'creation_types')
for s in ('0','-0.125','1','-1','0.000001','0.999999'):
    check(f'6.3 decimal text {s}',lambda:compare(m.rate_vector((s,)),[F(s)],atol=0))
for s in ('1.000001','0.0000001','3%','1e-2',' 0.5',True,0.5):
    check(f'6.3 reject {s!r}',lambda:reject(lambda:m.rate_vector((s,))))
v=m.scenario_inputs()
check('6.3 periods',lambda:compare(v['periods'],[1,2,3,4]))
check('6.3 shifts',lambda:compare(v['shifts'],[F(k,200) for k in range(-2,3)]))
check('6.3 incomplete matrix',lambda:equal((v['results'].shape,bool(np.isnan(v['results']).all()),bool(v['completed'].any())),((5,3),True,False)))

m=load(4,'indexing_lab')
src=a([[1,2,3],[11,12,13]])
for req in (('C','A'),('B',),()):
    output,ids=m.select_instruments(src,('A','B','C'),req)
    check(f'6.4 selected {req}',lambda:compare(output,[[row['ABC'.index(k)] for k in req] for row in src.tolist()]))
    check(f'6.4 labels {req}',lambda:equal(ids,req))
check('6.4 unknown',lambda:reject(lambda:m.select_instruments(src,('A','B','C'),('D',))))

m=load(5,'vectorized_marks')
q=[10,-5,0,0.125]; p0=[100,80,50,2]; p1=[105,76,52,4]
v=m.position_changes(a(q),a(p0),a(p1))
for key,expected in [('opening',[f(x)*f(y) for x,y in zip(q,p0)]),('closing',[f(x)*f(y) for x,y in zip(q,p1)]),('pnl',[f(x)*(f(z)-f(y)) for x,y,z in zip(q,p0,p1)])]:
    check(f'6.5 {key}',lambda:compare(v[key],expected))

m=load(6,'broadcasting_lab')
shocks=[-1,-.125,0,.25,.5]
v=m.scenario_pnl(a(q),a(p0),a(shocks))
check('6.6 non-square shocks',lambda:compare(v,[[f(s)*f(x)*f(y) for x,y in zip(q,p0)] for s in shocks]))
check('6.6 budget',lambda:reject(lambda:m.scenario_pnl(a(q),a(p0),a(shocks),max_cells=19)))

m=load(7,'aggregation_lab')
mat=[[1,2,-5],[4,5,6],[0,-1,2],[9,-2,1]]
tot=[sum(row) for row in mat]
for ddof in (0,1):
    v=m.summarize(a(mat),ddof=ddof)
    avg=F(sum(tot),len(tot)); variance=sum((F(x)-avg)**2 for x in tot)/(len(tot)-ddof)
    for k,e in [('totals',tot),('position_means',[F(sum(col),len(col)) for col in zip(*mat)]),('minimum',min(tot)),('maximum',max(tot)),('mean',avg),('std',math.sqrt(variance))]:
        check(f'6.7 {ddof} {k}',lambda:compare(v[k],e))

m=load(8,'cashflow_vectors')
for amounts in ([-1000,20,100,1100],[.125,-.25,0,1]):
    v=m.cashflow_schedule(ints([0,1,2,7]),a(amounts))
    check('6.8 nominal cumulative '+str(amounts),lambda:compare(v['cumulative'],[sum(map(f,amounts[:i])) for i in range(1,5)]))
    check('6.8 net '+str(amounts),lambda:compare(v['nominal_net'],sum(map(f,amounts))))
check('6.8 reject duplicate periods',lambda:reject(lambda:m.cashflow_schedule(ints([1,1]),a([10,20]))))

m=load(9,'return_vectors')
p=[100,110,99,108.9,101.]; t=[0,1,3,4,10]
v=m.return_path(ints(t),a(p))
for k,e in [('start_periods',t[:-1]),('end_periods',t[1:]),('gross',[f(y)/f(x) for x,y in zip(p,p[1:])]),('simple',[relative(x,y) for x,y in zip(p,p[1:])]),('growth',[f(x)/f(p[0]) for x in p[1:]])]:
    check('6.9 '+k,lambda:compare(v[k],e))
for start,end in near_pairs:
    check(f'6.9 near balance {start!r} {end!r}',lambda:compare(m.return_path(ints([0,1]),a([start,end]))['simple'],[relative(start,end)],atol=0,rtol=2e-15))
check('6.9 positive small gross retained',lambda:compare(m.return_path(ints([0,1]),a([1,1e-30]))['gross'],[1e-30],atol=0))
check('6.9 zero price rejects',lambda:reject(lambda:m.return_path(ints([0,1]),a([1,0]))))

m=load(10,'weight_vectors')
ids=('A','B','C'); vals=[600,300,100]; ret=[.1,-.05,0]
w=m.weights_from_values(a(vals),ids)
expected=[F(x,sum(vals)) for x in vals]
check('6.10 weights',lambda:compare(w,expected))
v=m.contributions(w,ids,a(ret),ids)
parts=[x*f(y) for x,y in zip(expected,ret)]
check('6.10 contributions',lambda:compare(v['contributions'],parts))
check('6.10 return',lambda:compare(v['portfolio_return'],sum(parts)))
check('6.10 wrong ids',lambda:reject(lambda:m.contributions(w,ids,a(ret),ids[::-1])))

m=load(11,'matrix_models')
returns=[[.1,-.05,0],[-.2,.1,0],[0,0,.002]]
weights=[[.6,.3,.1],[.2,.3,.5]]
v=m.allocation_scenarios(a(returns),ids,('UP','DOWN','YIELD'),a(weights),ids,('P1','P2'))
check('6.11 non-square scenario allocation',lambda:compare(v['returns'],[[sum(f(x)*f(y) for x,y in zip(row,w)) for w in weights] for row in returns]))
check('6.11 bad cell budget',lambda:reject(lambda:m.allocation_scenarios(a(returns),ids,('UP','DOWN','YIELD'),a(weights),ids,('P1','P2'),max_cells=8)))

m=load(12,'linear_algebra_lab')
for mat,b in [([[2,1],[1,3]],[5,5]),([[4,2],[3,5]],[3,1]),([[3,0],[0,.5]],[6,-5])]:
    (aa,bb),(cc,dd)=mat; e,g=b; det=f(aa)*f(dd)-f(bb)*f(cc)
    x=[(f(e)*f(dd)-f(bb)*f(g))/det,(f(aa)*f(g)-f(e)*f(cc))/det]
    v=m.solve_payoffs(a(mat),a(b))
    check('6.12 Cramer '+str(mat),lambda:compare(v['units'],x))
    check('6.12 exact row residual '+str(mat),lambda:compare(v['residual'],[sum(f(k)*f(z) for k,z in zip(row,v['units']))-f(target) for row,target in zip(mat,b)]))
check('6.12 diagonal condition',lambda:compare(m.solve_payoffs(a([[3,0],[0,.5]]),a([6,-5]))['condition_2'],6))
check('6.12 singular',lambda:reject(lambda:m.solve_payoffs(a([[1,2],[2,4]]),a([3,6]))))
check('6.12 ill-conditioned',lambda:reject(lambda:m.solve_payoffs(a([[1,0],[0,1e-10]]),a([1,1]))))

m=load(13,'random_lab')
from copy import deepcopy
rng=m.make_rng(42); initial=deepcopy(rng.bit_generator.state)
check('6.13 rejected shape',lambda:reject(lambda:m.innovations(rng,0,2)))
check('6.13 rejection preserves state',lambda:equal(rng.bit_generator.state,initial))
x=m.innovations(rng,2,3); after=deepcopy(rng.bit_generator.state)
check('6.13 shape dtype',lambda:equal((x.shape,x.dtype),((2,3),np.dtype('float64'))))
check('6.13 state advance',lambda:equal(initial!=after,True))
check('6.13 fresh explicit replay',lambda:compare(x,m.innovations(m.make_rng(42),2,3),atol=0,rtol=0))

m=load(14,'precision_lab')
for rs in ([1e-17]*3,[.1,-.1,.125],[-.5,.5]*5,[1e-10]*100):
    expected=math.prod(1+f(x) for x in rs)-1
    check('6.14 Fraction linked '+str(rs[:3]),lambda:compare(m.linked_return(a(rs)),expected,atol=0,rtol=3e-14))
for x,y,rtol,atol in [(1,2,.5,0.),(2,1,.5,0.),(1e-9,0,0.,1e-12),(1e-9,0,0.,1e-8)]:
    expected=abs(f(x)-f(y))<=f(atol)+f(rtol)*abs(f(y))
    check(f'6.14 reference tolerance {x} {y} {rtol} {atol}',lambda:equal(m.agrees(a([x]),a([y]),rtol=rtol,atol=atol),expected))
# exact float tolerance contract; use actual float values above
check('6.14 shape reject',lambda:reject(lambda:m.agrees(a([1]),a([1,1]),rtol=0.,atol=0.)))

m=load(15,'performance_lab')
q0,start,end=[10.,-5.,0.],[100.,80.,50.],[105.,76.,52.]
expected=[f(x)*(f(z)-f(y)) for x,y,z in zip(q0,start,end)]
for name,fn,args in [('python',m.python_lists,(q0,start,end)),('numpy lists',m.numpy_lists,(q0,start,end)),('resident',m.numpy_resident,(a(q0),a(start),a(end)))]:
    check('6.15 '+name,lambda:compare(fn(*args),expected))
arrays,lists=m.prepare(19)
check('6.15 deterministic payload',lambda:equal(sum(x.nbytes for x in arrays),19*8*3))

m=load(16,'portfolio')
args=dict(assets=ids,quantities=[6,3,1],opening_prices=[100,100,100],scenario_assets=ids,scenarios=('up','down','flat'),closing_prices=[[110,95,100],[80,105,100],[100,100,100]])
def project(**changes): return m.calculate(**(args|changes))
for q,p0,p1 in [([6,3,1],[100,100,100],args['closing_prices']),([2,0,.125],[4.,10.,16.],[[5,1,12],[0,0,0],[4,10,16]])]:
    v=project(quantities=q,opening_prices=p0,closing_prices=p1)
    marks=[f(x)*f(y) for x,y in zip(q,p0)]; opening=sum(marks); w=[x/opening for x in marks]
    ar=[[relative(x,y) for x,y in zip(p0,row)] for row in p1]
    contrib=[[x*y for x,y in zip(w,row)] for row in ar]
    ends=[sum(f(x)*f(y) for x,y in zip(q,row)) for row in p1]
    for key,expected in [('opening_value',opening),('weights',w),('asset_returns',ar),('contributions',contrib),('portfolio_returns',[(x-opening)/opening for x in ends]),('ending_values',ends),('pnl',[x-opening for x in ends])]:
        check('6.16 '+key+' '+str(q),lambda:compare(getattr(v,key),expected))
for start,end in near_pairs:
    check(f'6.16 near balance {start!r} {end!r}',lambda:compare(m.calculate(('A',),[1],[start],('A',),('s',),[[end]]).asset_returns,[[relative(start,end)]],atol=0,rtol=2e-15))
# Masked numeric data and Boolean values in mixed sequences are not observations.
for name,ch in [
 ('masked quantities',dict(quantities=np.ma.array([6,3,1],mask=[True,False,False]))),
 ('masked opening',dict(opening_prices=np.ma.array([100,100,100],mask=[False,True,False]))),
 ('masked closing',dict(closing_prices=np.ma.array(args['closing_prices'],mask=[[True,False,False],[False]*3,[False]*3]))),
 ('masked nested row',dict(closing_prices=[np.ma.array([110,95,100],mask=[True,False,False]),[80,105,100],[100,100,100]])),
 ('mixed Boolean quantity',dict(quantities=[True,3,1])),
 ('mixed NumPy Boolean opening',dict(opening_prices=[100,np.bool_(True),100])),
 ('mixed Boolean closing',dict(closing_prices=[[110,True,100],[80,105,100],[100,100,100]])),
 ]:
    check('6.16 reject '+name,lambda:reject(lambda:project(**ch)))
for name,ch in [
 ('list tuple numeric',dict(quantities=(6,np.int64(3),np.float64(1)))),
 ('exact ndarray',dict(quantities=a([6,3,1]))),
 ('exact ndarray rows',dict(closing_prices=[a(row) for row in args['closing_prices']])),
 ]:
    check('6.16 compatible '+name,lambda:compare(project(**ch).pnl,[45,-105,0]))

print('TOTAL',counts[0],'PASS',counts[1],'FAIL')
sys.exit(bool(counts[1]))
