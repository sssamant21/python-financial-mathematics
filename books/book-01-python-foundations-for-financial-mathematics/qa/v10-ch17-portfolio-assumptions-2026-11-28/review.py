from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-17/17.07-portfolio-optimization.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(x for x in blocks if 'class PortfolioTests' in x);snippet=next(x for x in blocks if 'from scipy.optimize import minimize' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'portfolio_optimization.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns);sn={};exec(snippet,sn)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-12),(a,b);count+=1
def check(p):
 global count
 assert p;count+=1
near(sn['result'].x[0],.4);near(sn['result'].x[1],.6);near(sn['result'].fun,.0388)
# Rational signed-score ranking: negative Sharpe reverses squared-magnitude ordering.
for mu,c,rf in [([F(8,100),F(4,100)],[F(4,100),F(9,100),F(0)],F(2,100)),([F(8,100),F(4,100)],[F(4,100),F(9,100),F(0)],F(1,10)),([F(4,100),F(8,100)],[F(4,100),F(4,100),F(-4,100)],F(6,100))]:
 a,b,k=c;cov=[[float(a),float(k)],[float(k),float(b)]]
 for steps in [8,16,32]:
  candidates=[];skipped=0
  for i in range(steps+1):
   w=F(i,steps);m=w*mu[0]+(1-w)*mu[1];q=a*w*w+b*(1-w)**2+2*k*w*(1-w)
   if not q:skipped+=1;continue
   excess=m-rf;key=(1 if excess>0 else -1 if excess<0 else 0,(excess*excess/q)*(1 if excess>=0 else -1))
   candidates.append((key,w,m,q))
  _,w,m,q=max(candidates,key=lambda x:x[0])
  r=ns['grid_max_sharpe'](list(map(float,mu)),cov,float(rf),steps)
  near(r['weights'][0],w);near(r['expected_return'],m);near(r['variance'],q);near(r['sharpe'],float(m-rf)/math.sqrt(q))
  check(r['zero_volatility_skipped']==skipped);check(r['evaluations']==steps+1)
# Return slope changes active lower/upper target boundary.
for means,target,w in [([.08,.04],.07,F(3,4)),([.04,.08],.07,F(1,4))]:
 r=ns['efficient_target'](means,[[.04,0],[0,.09]],target)
 near(r['weights'][0],w);near(r['expected_return'],target)
 near(r['variance'],F(4,100)*w*w+F(9,100)*(1-w)**2)
print(count,'supplemental predicates passed')
