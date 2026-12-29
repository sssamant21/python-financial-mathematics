"""Run from Book 1 root after probability_review.py. Execute only trusted manuscript code."""
import csv
import math
import sys
import types
from collections import Counter
from decimal import Decimal as D, getcontext
from random import Random
from fractions import Fraction
from itertools import product
import mpmath as mp
from pathlib import Path

import audit as a

getcontext().prec = 80
tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('14.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'probability{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(max(a.blocks(p.read_text()),key=len), str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'14.{i}', label, actual, expected, 'exact' if exact else 'close'))


mp.mp.dps = 80


def relative(i, label, actual, ref):
    if abs(mp.mpf(actual)/ref-1) > mp.mpf('2e-12'):
        raise ValueError(i,label,actual,ref)
    results.append((f'14.{i}',label,actual,mp.nstr(ref,40),'relative 2e-12'))


# Enumerate a finite sample space and compare with direct probability masses.
states = [(0,0),(0,1),(1,0),(1,1)]
counts = [72,8,15,5]
w = dict(zip(states,[c/100 for c in counts]))
events = [{x for j,x in enumerate(states) if mask & (1<<j)} for mask in range(16)]
def mass(event):
    return D(sum(c for s,c in zip(states,counts) if s in event))/100


check(2,'product',m[2].sample_space([0,1],[0,1]),tuple(states),True)
for j,event in enumerate(events):
    other = {(1,0),(1,1)}
    for i,fn in [(2,m[2].probability),(3,m[3].probability),(4,m[4].prob),(5,m[5].p)]:
        check(i,f'mask {j}',fn(w,event),mass(event))
    check(3,f'union {j}',m[3].union_probability(w,event,other),mass(event|other))
    check(3,f'intersection {j}',m[3].intersection_probability(w,event,other),mass(event&other))
    for i,fn in [(3,m[3].conditional_probability),(4,m[4].conditional),(5,m[5].conditional)]:
        check(i,f'given stress {j}',fn(w,event,other),mass(event&other)/mass(other))
    for i in (3,5):
        check(i,f'independence {j}',m[i].independent(w,event,other),
              mass(event&other)==mass(event)*mass(other),True)
check(4,'posterior stress given default',m[4].bayes(.2,.25,.1),D(5)/13)
check(4,'total default',m[4].total_probability([(.2,.25),(.8,.1)]),.13)
check(5,'independent default',m[5].at_least_one_independent([.1]*10),1-D('.9')**10)

for values,ps in [([-20,5,30],[.25,.5,.25]),([-100,0,200],[.1,.7,.2]),([1,2,3],[0,.5,.5])]:
    tag=str(values)
    pmf=dict(zip(values,ps))
    scenarios=list(zip(ps,values))
    probs=list(map(lambda x:D(str(x)),ps))
    mu=sum(x*p for x,p in zip(values,probs))
    var=sum(x*x*p for x,p in zip(values,probs))-mu**2
    mapping=dict(enumerate(values))
    weights=dict(enumerate(ps))
    for i,x,y in [(1,m[1].expected_payoff(scenarios),m[1].outcome_variance(scenarios)),
                  (6,m[6].expected(weights,mapping),m[6].variance(weights,mapping)),
                  (7,m[7].expectation(pmf),m[7].variance(pmf)),
                  (10,m[10].mean(pmf),m[10].variance(pmf)),
                  (16,*m[16].exact_moments(values,ps)[:2]),(17,*m[17].exact_moments(values,ps))]:
        check(i,tag+' expectation',x,mu)
        check(i,tag+' variance',y,var)
    check(9,tag+' expected',m[9].expected(pmf),mu)
    check(9,tag+' second moment',m[9].transformed_expected(pmf,lambda x:x*x),var+mu**2)
    check(10,tag+' SD',m[10].standard_deviation(pmf),var.sqrt())
    check(1,tag+' loss',m[1].probability_of_loss(scenarios),sum(p for p,x in zip(probs,values) if x<0))
    check(1,tag+' downside',m[1].expected_shortfall_below_zero(scenarios),sum(-x*p for p,x in zip(probs,values) if x<0))
check(9,'credit loss',m[9].expected_loss(100000,.6,.02),1200)
for n,p in [(1,.3),(5,.25),(10,.1)]:
    freq=[D(0)]*(n+1)
    q=D(str(p))
    for path in product([0,1],repeat=n):
        freq[sum(path)] += math.prod(q if v else 1-q for v in path)
    for j,v in enumerate(freq):
        tag=f'binomial {n} {p} {j}'
        check(7,tag,float(m[7].binomial_pmf(n,p)[j]),v)
        for i in [12,17]:
            relative(i,tag,m[i].binomial_pmf(j,n,p),mp.mpf(str(v)))
for rate in [.1,2,15]:
    for k in [0,1,5,12]:
        ref=mp.exp(-mp.mpf(str(rate)))*mp.mpf(str(rate))**k/mp.factorial(k)
        for i in [12,17]:
            relative(i,f'Poisson {rate} {k}',m[i].poisson_pmf(k,rate),ref)
    for t in [.001,1,10]:
        ref=-(D(str(rate))*D(str(t)))
        for i in (8,12):
            check(i,f'exponential {rate} {t}',m[i].exponential_cdf(t,rate),1-ref.exp())
        check(8,f'survival {rate} {t}',m[8].exponential_survival(t,rate),ref.exp())
for z in [-10,-3,-.5,0,1,4,8]:
    cdf=mp.erfc(-z/mp.sqrt(2))/2
    for i,fn in [(12,m[12].normal_cdf),(13,m[13].cdf),(17,m[17].normal_cdf)]:
        relative(i,f'normal {z}',fn(z),cdf)
    relative(13,f'tail {z}',m[13].survival(z),1-cdf)
for a0,b0 in [(0,1e-18),(1,1.000000000000001),(-2.0000001,-2),(8,8.00001),(-1,1),(8,9)]:
    lo,hi=mp.mpf(str(a0)),mp.mpf(str(b0))
    ref=(mp.erf(hi/mp.sqrt(2))-mp.erf(lo/mp.sqrt(2)))/2
    relative(13,f'interval {a0} {b0}',m[13].interval(a0,b0),ref)
for p in [.001,.05,.95,.999]:
    z=mp.sqrt(2)*mp.erfinv(2*mp.mpf(str(p))-1)
    check(13,f'quantile {p}',m[13].quantile(p),z)
    check(13,f'VaR {p}',m[13].loss_var(.01,.02,p,100000),2000*z-1000)

def cov(x,y):
    n=len(x)
    return D(sum(u*v for u,v in zip(x,y)))/n-D(sum(x))*sum(y)/(n*n)


for x,y in [([1,2,4],[4,1,3]),([1,2,3],[9,6,3]),([-1,0,1],[1,0,1])]:
    c=cov(x,y)
    tag=str(y)
    check(11,tag+' population',m[11].population_covariance(x,y),c)
    check(11,tag+' sample',m[11].sample_covariance(x,y),c*len(x)/(len(x)-1))
    check(11,tag+' correlation',m[11].correlation(x,y),c/(cov(x,x)*cov(y,y)).sqrt())
    z=[u+v for u,v in zip(x,y)]
    def exact_cov(a,b):
        return Fraction(sum(u*v for u,v in zip(a,b)),len(a))-Fraction(sum(a)*sum(b),len(a)**2)
    check(11,tag+' portfolio',m[11].portfolio_variance([.5,.5],[exact_cov(x,x),exact_cov(y,y)],exact_cov(x,y)),cov(z,z)/4)

values=[-20,5,30]
ps=[.25,.5,.25]
for n,mu,se in [(1000,5.475,.55629),(20000,5.07625,.12522)]:
    rng=Random(42)
    reference=[-20 if u<.25 else 5 if u<.75 else 30 for u in (rng.random() for _ in range(n))]
    for i,fn in [(14,m[14].draw),(15,m[15].scenario_draws),(16,m[16].simulate),(17,m[17].sample_scenarios)]:
        draws=fn(values,ps,n,42)
        check(i,f'seed 42 path {n}',draws==reference,True,True)
    check(16,f'stress {n}',m[16].paired_stress(draws,2)==[x+2 for x in reference],True,True)
    check(17,f'mean {n}',m[17].summarize(draws)[0],mu)
    check(17,f'printed SE {n}',round(m[17].summarize(draws)[2],5),se,True)
    sd=(cov(reference,reference)*n/(n-1)).sqrt()
    check(14,f'SE {n}',m[14].se(draws),sd/D(n).sqrt())
    check(16,f'SD {n}',m[16].summarize(draws)['sample_sd'],sd)
    for q,v in [(.05,-20),(.95,30)]:
        for i,fn in [(14,m[14].quantile),(16,m[16].empirical_quantile),(17,m[17].empirical_quantile)]:
            check(i,f'quantile {q} {n}',fn(draws,q),v,True)
    if n==1000:
        rng=Random(43)
        sums=[sum(reference[int(rng.random()*n)] for _ in range(n)) for _ in range(500)]
        means=[v/n for v in sums]
        check(17,'500 bootstrap means',m[17].bootstrap_means(draws,500,43)==means,True,True)
        check(16,'bootstrap SE',m[16].bootstrap_mean_se(draws,500,43),(cov(sums,sums)*500/499).sqrt()/n)
check(15,'paired shock',m[15].paired_mean_difference(1000,42),.02)
for i,fn in [(12,m[12].simulate_defaults),(16,m[16].default_count_simulation)]:
    counts=fn(10,.1,20000,42)
    for k,target in [(0,6960),(1,7766)]:
        check(i,f'count of {k} defaults',counts.count(k),target,True)
    check(i,'average defaults',sum(counts)/20000,1.0017)
# Reconstruct each printed bootstrap from independent integer index draws.
for i,n,reps,seed,expected in [(14,1000,2000,42,.55370),(16,20000,500,43,.12228)]:
    rng=Random(seed)
    sums=[sum(reference[int(rng.random()*n)] for _ in range(n)) for _ in range(reps)]
    dispersion=(cov(sums,sums)*reps/(reps-1)).sqrt()/n
    check(i,f'printed bootstrap {reps} x {n}',round(float(dispersion),5),expected,True)
    if i==14:
        check(i,'2000 resample means',m[i].bootstrap(reference[:n],reps,seed)==[v/n for v in sums],True,True)
    else:
        log=(a.q/'probability.log').read_text()
        observed=float(log.split('Bootstrap SE: ')[1].splitlines()[0])
        check(i,'driver bootstrap SE',observed,dispersion)
        check(i,'driver seed 44 defaults',sum(m[i].default_count_simulation(10,.1,n,44))/n,.9896)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected probability checks only',
                   sources='retrieved, see probability_sources.tsv')
with (a.q/'probability_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
