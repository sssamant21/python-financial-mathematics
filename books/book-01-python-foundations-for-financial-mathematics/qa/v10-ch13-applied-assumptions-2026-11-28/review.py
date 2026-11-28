from pathlib import Path
from fractions import Fraction as F
import hashlib, math, re, subprocess, sys, tempfile
p=Path(__file__).resolve().parents[2]/'chapter-13/13.15-exercises-and-applied-problems.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class Chapter13AcceptanceTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'chapter13_exercises.py'; f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-11),(a,b)
 count+=1
def q(xs):return [F(str(x)) for x in xs]
def var(xs):return sum((x-y)**2 for x in xs for y in xs)/(2*len(xs)*(len(xs)-1))
# Hold distribution as cash or buy fractional shares at ex-dividend price.
cash=F(101)+2; reinvest=F(101)*(1+F(2,104))
near(ns['cumulative']([.06,float(F(-3,106))]),cash/100-1)
near(ns['cumulative']([.06,float(F(-3,104))]),reinvest/100-1)
assert cash!=reinvest;count+=1
for rs in [[.03,-.02,.04,-.01,.02,.01],[.02,-.01,.03,-.02,.01,.02]]:
 x=q(rs);n=len(x); mu=sum(x)/n;factor=math.prod(1+r for r in x);variance=var(x)
 near(ns['arithmetic'](rs),mu);near(ns['cumulative'](rs),factor-1)
 near((1+ns['geometric'](rs))**n,factor)
 near(ns['sample_volatility'](rs),math.sqrt(variance))
 near(ns['sharpe'](rs,.002,12),float(mu-F(2,1000))*math.sqrt(12/variance))
 wealth=[F(1)]
 for r in x:wealth.append(wealth[-1]*(1+r))
 for i,z in enumerate(ns['drawdowns'](rs)):near(z,wealth[i]/max(wealth[:i+1])-1)
 # Independent supplemental aligned benchmark metrics; permuted benchmark changes IR.
 b=q([.02,-.01,.02,-.01,.01,.01]); active=[r-s for r,s in zip(x,b)]
 ir=float(sum(active)/n)*math.sqrt(12/var(active))
 shifted=[r-s for r,s in zip(x,b[1:]+b[:1])]
 assert not math.isclose(ir,float(sum(shifted)/n)*math.sqrt(12/var(shifted)));count+=1
for scale in [1,1000,0.001]:
 flows=[-100*scale,-50*scale,144*scale]
 rate=ns['irr'](flows)
 near(rate,(-50+math.sqrt(2500+57600))/200-1)
 assert abs(ns['npv'](rate,flows))<=1e-9*scale;count+=1
 near(ns['twr'](100*scale,[(110*scale,50*scale),(144*scale,0)]),-.01)
print(count,'supplemental predicates passed')
