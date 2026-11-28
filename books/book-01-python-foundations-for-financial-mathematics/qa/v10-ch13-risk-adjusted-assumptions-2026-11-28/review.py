from pathlib import Path
from fractions import Fraction as F
import hashlib, math, re, subprocess, sys, tempfile
p=Path(__file__).resolve().parents[2]/'chapter-13/13.13-risk-adjusted-performance-concepts.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(b for b in blocks if 'class RiskAdjustedTests' in b)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
    f=Path(t)/'risk_adjusted_performance.py'; f.write_text(lab)
    subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
    subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'}; exec(lab,ns)
count=0
def near(a,b):
    global count
    assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-15),(a,b)
    count+=1
def reject(fn):
    global count
    try: fn()
    except ValueError: count+=1; return
    raise AssertionError('expected rejection')
def q(xs): return [F(str(x)) for x in xs]
def mean(xs): return sum(xs)/len(xs)
def sv(xs): return sum((x-y)**2 for x in xs for y in xs)/(2*len(xs)*(len(xs)-1))
for rs in [[.1,-.1],[.02,-.01,.04],[-.02,-.01,-.04],[.01,.02,-.04,.03]]:
    vals=q(rs)
    for rf in [0,.01,-.01]:
        excess=[x-F(str(rf)) for x in vals]
        near(ns['sharpe_ratio'](rs,rf,12),float(mean(excess))*math.sqrt(12/sv(excess)))
        den=sum(min(0,x)**2 for x in excess)/len(excess)
        if den: near(ns['sortino_ratio'](rs,rf,12),float(mean(excess))*math.sqrt(12/den))
        else: reject(lambda:ns['sortino_ratio'](rs,rf,12))
        near(ns['downside_deviation'](rs,rf),math.sqrt(den))
    near(ns['information_ratio'](rs,12),float(mean(vals))*math.sqrt(12/sv(vals)))
# Variable matched risk-free rates are not a constant shift.
asset=q([.02,.04,.01]); rf=q([.01,.03,0]); excess=[a-b for a,b in zip(asset,rf)]
near(sv(excess),0)
reject(lambda:ns['sharpe_ratio']([float(x) for x in excess]))
# Same asset observations, different date association: opposite beta.
near(ns['beta']([.2,-.2],[.1,-.1]),2)
near(ns['beta']([.2,-.2],[-.1,.1]),-2)
# Same marginal returns, different wealth path and maximum drawdown.
for rs in [[.5,-.2,-.2,.5],[-.2,.5,-.2,.5]]:
    balance=peak=F(1); dd=F(0)
    for x in q(rs):
        balance*=1+x; peak=max(peak,balance); dd=min(dd,balance/peak-1)
    near(ns['max_drawdown'](rs),dd)
    near(ns['calmar_ratio'](.12,float(dd)),F(12,100)/abs(dd))
reject(lambda:ns['calmar_ratio'](.12,0))
reject(lambda:ns['beta']([.1,.2],[.01,.01]))
reject(lambda:ns['information_ratio']([.01,.01]))
print(count,'supplemental predicates passed')
