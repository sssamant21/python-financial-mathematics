from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.10-multi-asset-portfolios.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class MultiAssetTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'multi_asset_portfolios.py';f.write_text(lab)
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
# Nonuniform scenario weights, including cash-like third asset.
p=[F(1,4),F(1,2),F(1,4)]
rows=[[F(-1,10),F(2,10),F(1,100)],[F(1,10),F(-1,10),F(1,100)],[F(3,10),F(0),F(1,100)]]
mu=[sum(p[k]*row[i] for k,row in enumerate(rows)) for i in range(3)]
cov=[[sum(p[k]*(r[i]-mu[i])*(r[j]-mu[j]) for k,r in enumerate(rows)) for j in range(3)] for i in range(3)]
for w in [[F(1,2),F(3,10),F(1,5)],[F(6,5),F(-2,5),F(1,5)]]:
 r=[sum(x*y for x,y in zip(w,row)) for row in rows];mean=sum(x*y for x,y in zip(p,r));q=sum(x*(y-mean)**2 for x,y in zip(p,r))
 for order in permutations(range(3)):
  ww=[float(w[i]) for i in order];rr=[[float(row[i]) for i in order] for row in rows]
  s=ns['scenario_statistics'](ww,list(map(float,p)),rr,True)
  z=ns['portfolio_statistics'](ww,[float(mu[i]) for i in order],[[float(cov[i][j]) for j in order] for i in order],True)
  near(s['expected_return'],mean);near(s['variance'],q);near(s['volatility'],math.sqrt(q))
  near(z['expected_return'],mean);near(z['variance'],q);near(z['volatility'],math.sqrt(q))
  for j,i in enumerate(order):near(z['variance_contributions'][j],w[i]*sum(p[k]*(row[i]-mu[i])*(r[k]-mean) for k,row in enumerate(rows)))
# Multi-period buy-and-hold versus resetting weights. Independent share/NAV ledger.
w=[F(1,2),F(3,10),F(1,5)];r1=[F(1,2),F(-1,5),F(0)];r2=[F(-1,5),F(1,2),F(0)]
end=[a*(1+b) for a,b in zip(w,r1)];nav=sum(end);drift=ns['drifted_weights'](list(map(float,w)),list(map(float,r1)))
for a,b in zip(drift,end):near(a,b/nav)
hold=sum(a*(1+b) for a,b in zip(end,r2));rebalanced=nav*sum(a*(1+b) for a,b in zip(w,r2))
near(nav*sum(a*(1+float(b)) for a,b in zip(drift,r2)),hold)
assert hold!=rebalanced;count+=1
reject(lambda:ns['drifted_weights']([.5,.5],[-1,-1]))
print(count,'supplemental predicates passed')
