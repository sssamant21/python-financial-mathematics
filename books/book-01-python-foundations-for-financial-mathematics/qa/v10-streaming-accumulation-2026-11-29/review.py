from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
from collections import Counter
import hashlib,math,random,re,sys
base=Path(__file__).resolve().parents[2]/"chapter-18"
def source(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes()
    print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e);return e
s=source("18.13-*");p=source("18.14-*")
def expected(values):
    n=len(values);counts=Counter(values);m=sum(F(v)*k for v,k in counts.items())/n
    q=sum((F(v)-m)**2*k for v,k in counts.items())/(n-1)
    return m,q
def root(q):
    with localcontext() as c:
        c.prec=100
        return float((Decimal(q.numerator)/Decimal(q.denominator)).sqrt())
def ck(actual,want):
    assert math.isclose(actual,float(want),rel_tol=5e-13,abs_tol=1e-12),(actual,want)
nchecks=0
for n in (2,3,101,10000,100000):
    for seed in (0,42,2026):
        rng=random.Random(seed);values=[80. if (u:=rng.random())<.25 else 100. if u<.75 else 120. for _ in range(n)]
        m,q=expected(values);a=s["streaming_run"](n,seed);b=s["run_batches"](n,137,seed)
        assert a==b and a.count==n
        assert list(p["sample_values"](n,seed))==values
        r=p["report"](values,100.,.95)
        ck(a.mean,m);ck(a.sample_variance(),q);ck(a.standard_error(),root(q/n))
        assert r["count"]==n
        assert r["mean_terminal"]==float(m) and r["sample_sd"]==root(q) and r["standard_error_mean"]==root(q/n)
        print("model",n,seed,"mean error",float(F(a.mean)-m),"variance error",float(F(a.sample_variance())-q),"report keys",sorted(r))
        nchecks+=1
for values in ([1e16,1.,-1e16],[-1e16,1e16,1.],[1e16,1e16+2,1e16+4],[0.,1e-200]):
    a=s["RunningStats"]()
    for v in values:a.update(v)
    m,q=expected(values)
    print("precision exposure",values,"mean",a.mean,"exact",float(m),"m2",a.m2,"exact variance",str(q),"exact SE",root(q/len(values)))
print("MODEL FIXTURES",nchecks)
