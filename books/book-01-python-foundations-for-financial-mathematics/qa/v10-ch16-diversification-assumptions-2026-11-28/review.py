from pathlib import Path
from fractions import Fraction as F
from itertools import product
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.08-diversification.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class DiversificationTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'diversification.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
# Shared factor and independent residual signs, finite equiprobable state enumeration.
for n in (2,3,5):
 for factor_scale in (F(0),F(1,10),F(1,5)):
  paths=list(product([-1,1],repeat=n+1))
  rows=[[factor_scale*s[0]+F(1,10)*s[i+1] for i in range(n)] for s in paths]
  cov=[[sum(r[i]*r[j] for r in rows)/len(rows) for j in range(n)] for i in range(n)]
  weights=[F(1,n)]*n
  returns=[sum(w*x for w,x in zip(weights,row)) for row in rows]
  q=sum(r*r for r in returns)/len(returns)
  c=[[float(x) for x in row] for row in cov];w=list(map(float,weights))
  near(ns['portfolio_variance'](w,c),q)
  near(ns['portfolio_volatility'](w,c),math.sqrt(q))
  near(ns['effective_number'](w),n)
  standalone=math.sqrt(cov[0][0]);near(ns['diversification_ratio'](w,c),standalone/math.sqrt(q))
  near(ns['diversification_benefit'](w,c),standalone-math.sqrt(q))
# Holdings drift when one doubles; equal target vs current weighting.
for w in [[.5,.5],[2/3,1/3]]:
 q=list(map(lambda x:F(str(x)),w));q=[x/sum(q) for x in q]
 near(ns['effective_number'](w),1/sum(x*x for x in q))
 near(ns['portfolio_variance'](w,[[.04,0],[0,.04]]),F(4,100)*sum(x*x for x in q))
# Base currency conversion is a separate caller law, FX offsets or amplifies local returns.
for local,fx,expected in [(F(1,10),F(-1,11),0),(F(1,10),F(1,10),F(21,100))]:
 near((1+local)*(1+fx)-1,expected)
print(count,'supplemental predicates passed')
