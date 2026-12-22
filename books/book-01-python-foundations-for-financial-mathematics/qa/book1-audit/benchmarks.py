"""Independent cash-flow, moment and portfolio identities. Run from the Book 1 root."""
from decimal import Decimal
from fractions import Fraction as F
from math import isclose, prod
import sys, types, csv
import audit as a

def module(s):
    c,n=map(int,s.split('.'))
    blocks=a.code(c,n)
    src=blocks[0] if c==21 else max(blocks,key=len)
    m=types.ModuleType('bench_'+s.replace('.','_'))
    sys.modules[m.__name__]=m
    exec(compile(src,s,'exec'),m.__dict__)
    return m

keys='9.1 10.12 11.7 12.6 13.3 14.1 14.10 15.1 16.1 17.2 18.1 19.1 20.14 21.5 21.6 21.7 21.8 21.9 21.10 21.11'.split()
M={s:module(s) for s in keys}
results=[]
def check(s,case,actual,expected):
    ref=float(expected)
    if not isclose(float(actual),ref,rel_tol=2e-12,abs_tol=1e-13):
        raise ArithmeticError((s,case,actual,expected))
    results.append((s,case,actual,ref,abs(float(actual)-ref)))

for r in (-.125,0.,.03125,.125):
    d=1/(1+F(r))
    check('20.14',f'pv {r}',M['20.14'].present_value(100.,r),100*d)
    check('18.1',f'pv {r}',M['18.1'].discounted(100.,r),100*d)
    for n in (1,2,12,48):
        case=f'r={r} n={n}'
        factors=[F(1)]
        for _ in range(n):
            factors.append(factors[-1]*d)
        for future in (True,False):
            value=100/factors[-1] if future else 100*factors[-1]
            tag=('fv ' if future else 'pv ')+case
            check('9.1',tag,M['9.1'].equivalent(100.,r,n,to_future=future),value)
            fun=M['21.5'].future_value if future else M['21.5'].present_value
            check('21.5',tag,fun(100.,r,n),value)
        flows=[-1000.]+[62.5]*n
        flows[-1]+=1000.
        pv=sum(F(x)*f for x,f in zip(flows[1:],factors[1:],strict=True))
        for s in ('10.12','17.2'):
            check(s,case,M[s].npv(r,flows),pv-1000)
        check('21.6',case,M['21.6'].net_present_value(flows,r),pv-1000)
        check('12.6',case,M['12.6'].price(1000.,.0625,n,r,frequency=1),pv)
        check('21.8',case,M['21.8'].fixed_coupon_bond_price(1000.,.0625,r,n),pv)
        if r>=0:
            for s in ('11.7','21.7'):
                check(s,case,M[s].level_payment(1000.,r,n),1000/sum(factors[1:]))
for x in ([.25,-.125,.5,0.],[0.,0.],[-.5,.5],[.125]*6):
    xs=list(map(F,x))
    n=len(xs)
    mu=sum(xs)/n
    ss=sum(t*t for t in xs)-n*mu*mu
    linked=prod(1+t for t in xs)-1
    for s in ('13.3','21.9'):
        check(s,str(x),M[s].linked_return(x),linked)
    check('15.1',str(x),M['15.1'].compounded_return(x),linked)
    for k,y in [('mean',mu),('population_variance',ss/n),('sample_variance',ss/(n-1))]:
        check('15.1',k+str(x),M['15.1'].describe(x)[k],y)
        if k!='mean':
            check('14.10',k+str(x),getattr(M['14.10'],k)(x),y)
        if k!='population_variance':
            check('21.11',k+str(x),getattr(M['21.11'].summarize_sample(x),k),y)
for p in (0.,.25,.5,1.):
    scenarios=[(p,12.),(1-p,-4.)]
    check('14.1',f'mean {p}',M['14.1'].expected_payoff(scenarios),16*F(p)-4)
    check('14.1',f'variance {p}',M['14.1'].outcome_variance(scenarios),256*F(p)*(1-F(p)))
    for s in ('16.1','21.10'):
        check(s,str(p),M[s].portfolio_return([p,1-p],[.25,-.125]),(125*F(p)+F(175,2)*(1-F(p)))/100-1)
    if p in (0.,1.):
        for i,v in enumerate(M['18.1'].simulate_values(100.,.25,-.125,p,8,42)):
            check('18.1',f'p={p} draw={i}',v,125 if p else 87.5)
for end in (25,100,125):
    check('19.1',str(end),M['19.1'].simple_return(Decimal(100),Decimal(end)),F(end-100,100))
    check('21.9',str(end),M['21.9'].simple_price_return(100.,float(end)),F(end-100,100))
with (a.q/'benchmarks.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(('section','case','actual','reference','absolute_error'))
    w.writerows(results)
print(len(results),len(set(r[0] for r in results)),max(r[-1] for r in results))

