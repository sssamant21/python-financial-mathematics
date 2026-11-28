from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,math,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.07-portfolio-volatility.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class PortfolioVolatilityTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'portfolio_volatility.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
def reject(fn):
 global count
 try:fn()
 except ValueError:count+=1;return
 raise AssertionError('expected rejection')
# Exact finite law: linear signed hedge has negative component risk; scaling covariance
# changes volatility and absolute component units, not percentage risk budget.
for rho in [F(-1,2),F(0),F(1,2),F(1)]:
 for scale in [F(1),F(4),F(1,100)]:
  cov=[[F(4,100)*scale,F(2,100)*rho*scale],[F(2,100)*rho*scale,F(1,100)*scale]]
  w=[F(6,5),F(-1,5)]
  c=[[float(x) for x in row] for row in cov];ws=list(map(float,w))
  m=[sum(cov[i][j]*w[j] for j in range(2)) for i in range(2)]
  q=sum(x*y for x,y in zip(w,m));sd=math.sqrt(q)
  r=ns['component_volatility'](ws,c,True)
  near(ns['portfolio_volatility'](ws,c,True),sd);near(r['total'],sd)
  for i in range(2):
   near(r['marginal'][i],float(m[i])/sd);near(r['component'][i],float(w[i]*m[i])/sd);near(r['percent'][i],w[i]*m[i]/q)
  near(sum(r['component']),sd);near(sum(r['percent']),1)
# Covariance-only linear zero exposure cannot reproduce nonlinear payoff R^2.
for rs in [[-0.2,0.2],[-0.2,0,0.2]]:
 q=list(map(lambda x:F(str(x)),rs));n=len(q)
 payoff=[x*x for x in q];v=sum((x-y)**2 for x in payoff for y in payoff)/(2*n*(n-1))
 near(ns['realized_sample_volatility']([float(x) for x in payoff]),math.sqrt(v))
 near(ns['portfolio_volatility']([1],[[0]]),0)
near(ns['scale_volatility'](.02,12,True),.02*math.sqrt(12))
reject(lambda:ns['scale_volatility'](.02,12,False))
reject(lambda:ns['component_volatility']([.5,.5],[[1,-1],[-1,1]]))
print(count,'supplemental predicates passed')
