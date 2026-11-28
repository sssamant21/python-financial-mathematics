from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,math,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.06-portfolio-variance.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class PortfolioVarianceTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'portfolio_variance.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
# Equally weighted factor states, three dependence regimes; same marginal variance.
for states in [list(product([F(-1,10),F(1,10)],repeat=2)),[(F(-1,10),F(-1,10)),(F(1,10),F(1,10))],[(F(-1,10),F(1,10)),(F(1,10),F(-1,10))]]:
 n=len(states);cov=[[sum(s[i]*s[j] for s in states)/n for j in range(2)] for i in range(2)]
 c=[[float(x) for x in row] for row in cov]
 for w in [[F(1,2),F(1,2)],[F(6,5),F(-1,5)],[F(1),F(0)]]:
  ws=list(map(float,w));r=[sum(x*y for x,y in zip(w,s)) for s in states]
  q=sum(x*x for x in r)/n
  near(ns['portfolio_variance'](ws,c,True),q)
  near(ns['volatility'](ws,c,True),math.sqrt(q))
  vc=ns['asset_variance_contributions'](ws,c,True)
  for i in range(2):near(vc[i],sum(w[i]*s[i]*z for s,z in zip(states,r))/n)
  near(sum(vc),q)
  # Same one-period distribution with independent/shared/opposed time coupling.
  for paths,scale in [(list(product(r,repeat=2)),2),(list(zip(r,r)),4),(list(zip(r,[-x for x in r])),0)]:
   near(sum((x+y)**2 for x,y in paths)/len(paths),scale*q)
print(count,'supplemental predicates passed')
