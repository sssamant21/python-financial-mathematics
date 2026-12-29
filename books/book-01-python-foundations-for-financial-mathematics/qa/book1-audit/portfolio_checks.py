"""Run from Book 1 root after portfolio_review.py. Execute only trusted manuscript code."""
import csv
import math
import sys
import types
from collections import Counter
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from pathlib import Path

import audit as a

tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('16.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'portfolio{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[0], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'16.{i}', label, actual, expected, 'exact' if exact else 'close'))


def series(i, name, values, expected):
    check(i,name+' length',len(values),len(expected),True)
    for k,(u,v) in enumerate(zip(values,expected)):
        check(i,f'{name} {k}',u,v)

w=[.5,.3,.2]
mu=[.08,.05,.02]
cov=[[.04,.006,0],[.006,.09,0],[0,0,.0004]]
data=[[.1,-.02,.01],[-.03,.04,.02],[.01,.07,-.03],[.05,-.01,.01]]
pr=[.1,.2,.3,.4]
W,U,C,X,P=map(np.array,(w,mu,cov,data,pr))
q=W@C@W
sigma=np.sqrt(q)
vc=W*(C@W)
r=X@W
drift=W*(1+X[0])/(1+r[0])
check(1,'return',m[1].portfolio_return(w,data[0]),r[0])
check(1,'value',m[1].portfolio_value([3,2],[20,25]),110)
series(1,'drift',m[1].post_return_weights(w,data[0]),drift)
series(2,'normalized',m[2].weights_from_values([50,30,20]),W)
check(2,'gross',m[2].exposures([1.2,-.2])['gross'],1.4)
check(2,'HHI',m[2].concentration_hhi(w),W@W)
series(2,'trade',m[2].target_trades([45,45,10],w),[5,-15,10])
check(3,'buy and hold',m[3].buy_and_hold(w,data)['cumulative_return'],W@np.prod(1+X,axis=0)-1)
check(3,'constant mix',m[3].constant_mix(w,data)['cumulative_return'],np.prod(1+r)-1)
series(3,'contributions',m[3].contribution(w,data[0]),W*X[0])
for i,model in [(4,m[4].scenario_portfolio_distribution(w,pr,data)),(10,m[10].scenario_statistics(w,pr,data))]:
    series(i,'scenarios',model['scenario_returns'],r)
    check(i,'mean',model['mean' if i==4 else 'expected_return'],P@r)
    check(i,'variance',model['variance'],P@r**2-(P@r)**2)
series(4,'expectation',m[4].scenario_expected_returns(pr,data),P@X)
fixture={}
exec(a.blocks(next(Path('chapter-16').glob('16.05*')).read_text())[1],fixture)
for j,observations in enumerate([fixture['rows'],data]):
    for d in [0,1]:
        actual=m[5].covariance_matrix(observations,d)
        series(5,f'fixture {j} ddof {d}',np.ravel(actual),np.cov(observations,rowvar=False,ddof=d).ravel())
series(5,'corr',np.ravel(m[5].correlation_matrix(m[5].covariance_matrix(data))),np.corrcoef(X.T).ravel())
for i in [5,6,7,8]:
    check(i,'variance',m[i].portfolio_variance(w,cov),q)
    check(i,'hedge',m[i].portfolio_variance([.5,.5],[[1,-1],[-1,1]]),0,True)
    for c in [-1.0000000000005,-2]:
        try:
            m[i].portfolio_variance([.5,.5],[[1,c],[c,1]])
        except ValueError:
            check(i,f'reject covariance {c}',True,True,True)
        else:
            raise AssertionError((i,c))
series(6,'gradient',m[6].marginal_variance(w,cov),2*C@W)
series(6,'components',m[6].asset_variance_contributions(w,cov),vc)
decomp=m[6].variance_decomposition(w,cov)
check(6,'diagonal',decomp['diagonal'],W**2@C.diagonal())
check(6,'cross',decomp['cross'],2*W@np.triu(C,1)@W)
risk=m[7].component_volatility(w,cov)
for key,val in dict(component=vc/sigma,marginal=C@W/sigma,percent=vc/q).items():
    series(7,key,risk[key],val)
check(7,'sample',m[7].realized_sample_volatility(r.tolist()),np.std(r,ddof=1))
stand=W@np.sqrt(C.diagonal())
check(8,'benefit',m[8].diversification_benefit(w,cov),stand-sigma)
check(8,'ratio',m[8].diversification_ratio(w,cov),stand/sigma)
check(8,'effective N',m[8].effective_number(w),1/(W@W))
for rho in [-1,-.5,0,.1,.9,1]:
    matrix=np.array([[.04,.06*rho],[.06*rho,.09]])
    def objective(t):
        weights=np.array([t,1-t])
        return weights@matrix@weights
    ref=minimize_scalar(objective,bounds=(0,1),method='bounded',options={'xatol':1e-14})
    best=m[9].minimum_variance_weight(.2,.3,rho)['w1']
    check(9,f'minimum variance rho {rho}',objective(best),min(ref.fun,objective(0),objective(1)))
    for t in [0,.3,.6,1]:
        check(9,f'rho {rho} weight {t}',m[9].portfolio(t,.08,.04,.2,.3,rho)['variance'],objective(t))
for i,report in [(10,m[10].portfolio_statistics(w,mu,cov)),(15,m[15].report(w,mu,cov)),(16,m[16].portfolio_stats(w,mu,cov))]:
    check(i,'mean',report['mean' if i==16 else 'expected_return'],W@U)
    check(i,'variance',report['variance'],q)
    check(i,'volatility',report['volatility'],sigma)
    series(i,'variance components',report['variance_contributions'],vc)
    if i!=10:
        series(i,'vol components',report['volatility_contributions'],vc/sigma)
        series(i,'drift',m[i].drift(w,data[0])['weights' if i==16 else 'ending_weights'],drift)
        series(i,'rebalance',m[i].rebalance([.4,.4,.2],w,100)['trades'],[10,-10,0])
series(11,'corr',np.ravel(m[11].correlation_matrix(X.T.tolist())),np.corrcoef(X.T).ravel())
check(11,'vol',m[11].portfolio_volatility(w,cov),sigma)
grid=m[12].candidates([.08,.04],[[.04,0],[0,.09]],52)
check(12,'grid count',len(grid),53,True)
check(12,'GMV',m[12].min_variance_portfolio(grid)['weights'][0],9/13)
check(12,'target',m[12].min_variance_for_target(grid,.07)['weights'][0],.75)
check(12,'efficient count',len(m[12].efficient_subset(grid)),17,True)
check(12,'Sharpe',m[12].sharpe_ratio(.08,.2,.02),.3)
for cap in [.45,.5,.6]:
    res=m[13].check_constraints(w,[0]*3,[cap,1,1],{'risk':[0,1]},{'risk':[0,.8]},[.4,.4,.2],.1)
    check(13,f'cap {cap}',res['feasible'],cap>=.5,True)
    check(13,f'turnover {cap}',res['one_way_turnover'],.1)
    check(13,f'group {cap}',res['group_exposures']['risk'],.8)
for rate in [0,.001,.05,.2]:
    start=[.1,.8,.1]
    out=m[14].net_after_proportional_cost(start,w,100,rate)
    post=brentq(lambda nav:nav+rate*np.abs(nav*W-100*np.array(start)).sum()-100,0,100)
    check(14,f'post {rate}',out['post_cost_nav'],post)
    check(14,f'cost {rate}',out['cost'],100-post)
    series(14,f'trades {rate}',out['trade_dollars'],post*W-100*np.array(start))
series(15,'sample cov',np.ravel(m[15].sample_covariance(X.T.tolist())),np.cov(X.T).ravel())
check(15,'stress',m[15].stress(w,mu,cov,2)['variance'],4*q)
check(15,'equity cap',m[15].within_caps(w,[.45,1,1]),False,True)
check(16,'case A variance',q,.019916)
series(16,'case A percentage points',np.round(vc/sigma*100,4),[7.7237,6.3774,.0113])
check(16,'case B variance',m[9].portfolio(9/13,.08,.04,.2,.3,0)['variance'],.0036/.13)
series(16,'case C trades',m[16].rebalance([55/105,50/105],[.5,.5],105)['trades'],[-2.5,2.5])
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected portfolio checks only',
                   sources='retrieved, see portfolio_sources.tsv')
with (a.q/'portfolio_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
