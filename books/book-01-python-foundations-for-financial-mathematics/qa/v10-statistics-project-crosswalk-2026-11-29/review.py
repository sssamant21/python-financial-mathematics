from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
import hashlib,math,re,itertools
base=Path(__file__).resolve().parents[2]
def load(chapter,pattern,fence):
    p=next((base/chapter).glob(pattern));raw=p.read_bytes()
    print(p.name,hashlib.sha256(raw).hexdigest())
    blocks=re.findall(fence+r"python\n(.*?)\n"+fence,raw.decode(),re.S)
    code=next(b for b in blocks if "def summarize_sample(" in b or "def report(values," in b)
    e={"__name__":"review"};exec(compile(code,str(p),"exec"),e);return e
s=load("chapter-21","21.11-*","```");p=load("chapter-18","18.14-*","~~~")
def root(q):
    with localcontext() as c:
        c.prec=100
        return float((Decimal(q.numerator)/Decimal(q.denominator)).sqrt())
def moments(vals):
    x=list(map(F,vals));m=sum(x)/len(x);q=sum((v-m)**2 for v in x)/(len(x)-1);return m,q
count=0;different=0
for n in range(2,6):
    for vals in itertools.product((80.,100.,120.),repeat=n):
        m,q=moments(vals);a=s["summarize_sample"](vals);r=p["report"](vals,100.,.95)
        assert a.count==r["count"]==n and a.mean==r["mean_terminal"]==float(m)
        assert a.sample_variance==float(q) and a.sample_stddev==math.sqrt(float(q))
        assert r["sample_sd"]==root(q) and r["standard_error_mean"]==root(q/n)
        different+=a.sample_stddev!=r["sample_sd"];count+=1
print("shared fixtures",count,"SD rounding differences",different)
# Project can report SD even when variance isn't reportable; toolkit requires variance.
vals=(100.,100.)
for vals in ((0.,1e-200),(0.,1e155)):
    m,q=moments(vals)
    try:s["summarize_sample"](vals)
    except ValueError:pass
    else:raise AssertionError("unreportable required variance accepted")
    r=p["report"](vals,100.,.95)
    assert r["sample_sd"]==root(q) and r["standard_error_mean"]==root(q/2)
    print("different report contract",vals,r["sample_sd"],r["standard_error_mean"])
# Collection limits deliberately differ; avoid oversized processing by testing toolkit only.
try:s["summarize_sample"]([100.]*10001)
except ValueError:pass
else:raise AssertionError("toolkit limit accepted")
assert p["report"]([100.]*10001,100.,.95)["count"]==10001
print("PASS shared fixture crosswalk and 3 contract distinctions")
