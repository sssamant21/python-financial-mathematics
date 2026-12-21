"""Exact-source siblings of the displayed-decimal order/tie/threshold defect."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, math, re, sys
book=Path(__file__).resolve().parents[2]
def load(pattern,fn):
    p=next(book.glob(pattern));raw=p.read_bytes()
    code=next(c for c in re.findall(r'(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$',raw.decode()) if 'def '+fn+'(' in c[1])[1]
    print(p.relative_to(book),hashlib.sha256(raw).hexdigest(),hashlib.sha256(code.encode()).hexdigest())
    e={'__name__':'source'};exec(compile(code,str(p),'exec'),e);return e
def exact(x):return F(x) if type(x) is int else F(str(x))
def ordered(x):return sorted(map(exact,x))
def q7(x,p):
    a=ordered(x); h=(len(a)-1)*F(str(p)); k=math.floor(h)
    if h==k:return a[k]
    return (1-(h-k))*a[k]+(h-k)*a[k+1]
m=99_999_999_999_999_995_000_000
fixtures=[[1e23,m,-1e23],[-1e23,-m,1e23],[1e23,m,10**23,0],[-1e23,-m,-10**23,0],[1,2,3,4],[-10.,0,20.5,40]]
cases=[]
def check(name,a,b):
    ok=a==b;cases.append(ok);print('PASS' if ok else 'FAIL',name,'actual',a,'expected',b)
p14=load('chapter-14/14.17-*.md','empirical_quantile')
p15=load('chapter-15/15.02-*.md','quantile_type7')
corr=load('chapter-15/15.06-*.md','average_tie_ranks')
r11=load('chapter-15/15.11-*.md','tail_sample')
r14=load('chapter-15/15.14-*.md','historical_tail')
p18=load('chapter-18/18.14-*.md','empirical_risk')
for inputs in fixtures:
    for x in (inputs,list(reversed(inputs))):
        ranks=[1+sum(v<a for v in map(exact,x))+F(sum(v==a for v in map(exact,x))-1,2) for a in map(exact,x)]
        check('15.6 rank/tie '+str(x),corr['average_tie_ranks'](x),list(map(float,ranks)))
        for p in (.25,.5,.75):
            want=q7(x,p)
            check('14.17 Type7 '+str((x,p)),p14['empirical_quantile'](x,p),float(want))
            actual=p15['quantile_type7'](x,p)
            h=(len(x)-1)*F(str(p))
            check('15.2 Type7 '+str((x,p)),exact(actual),want if h.denominator==1 else exact(float(want)))
            a=ordered(x);k=math.ceil(F(str(p))*len(x))
            check('15.2 nearest '+str((x,p)),exact(p15['nearest_rank_quantile'](x,p)),a[k-1])
            # Project and lesson use ceil-count lower tail (not 18.12's fractional upper tail).
            check('15.11 selected order '+str((x,p)),list(map(exact,r11['tail_sample'](x,p)[0])),a)
            es=-sum(a[:k])/k
            check('15.11 ES '+str((x,p)),r11['historical_expected_shortfall'](x,p),float(es))
            check('15.14 ES '+str((x,p)),r14['historical_tail'](x,p)['es'],float(es))
            # Upper-tail project uses interval occupancy from the CDF.
            alpha=F(str(p));n=len(a);mass=F(0)
            for i,v in enumerate(a):mass+=v*max(F(0),F(i+1,n)-max(alpha,F(i,n)))
            upper_es=mass/(1-alpha);var=a[k-1]
            actual=p18['empirical_risk'](iter(x),p)
            check('18.14 VaR '+str((x,p)),exact(actual[0]),var)
            check('18.14 ES '+str((x,p)),exact(actual[1]),upper_es if upper_es.denominator==1 else exact(float(upper_es)))
        check('15.2 median '+str(x),exact(p15['median'](x)),q7(x,.5) if len(x)%2 else exact(float(q7(x,.5))))
for x,cut in [([1e23,m],m),([1e23,m],10**23),([-1e23,-m],-m),([1,2,3],2)]:
    check('15.2 downside '+str(x),p15['downside_fraction'](x,cut),sum(exact(v)<exact(cut) for v in x)/len(x))
print('SUMMARY',sum(cases),'/',len(cases),'passed')
sys.exit(not all(cases))
