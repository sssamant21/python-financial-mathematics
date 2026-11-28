from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.15-chapter-project-portfolio-risk-and-return-engine.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class Tests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'portfolio_engine.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-12),(a,b)
 count+=1
def check(p):
 global count
 assert p;count+=1
# Two successive periods with three positions. Exact dollar ledger and rebalance.
target=[F(1,2),F(3,10),F(1,5)]; values=[100*x for x in target]
for ret in [[F(1,2),F(-1,5),F(0)],[F(-1,5),F(1,2),F(1,10)]]:
 nav=sum(values);w=[x/nav for x in values]
 z=ns['drift'](list(map(float,w)),list(map(float,ret)))
 end=[a*(1+b) for a,b in zip(values,ret)];endnav=sum(end)
 near(z['portfolio_return'],endnav/nav-1)
 for a,b in zip(z['ending_weights'],end):near(a,b/endnav)
 trade=ns['rebalance'](z['ending_weights'],list(map(float,target)),float(endnav))
 expected=[x*endnav-y for x,y in zip(target,end)]
 for a,b in zip(trade['trades'],expected):near(a,b)
 near(sum(trade['trades']),0);near(trade['gross_traded'],sum(map(abs,expected)))
 near(trade['one_way_turnover'],sum(map(abs,expected))/(2*endnav))
 # Hypothetical cost is separate ledger, not included in source frictionless trades.
 cost=sum(map(abs,expected))*F(1,1000);check(endnav-cost<endnav)
 check(ns['within_caps'](z['ending_weights'],[.6,.6,.6])==all(x/endnav<=F(3,5) for x in end))
 values=[x*endnav for x in target]
# Model covariance from asset-major histories, permutation-aligned inputs and stress.
rows=[[F(1,100),F(-1,100),F(2,100),F(0)],[F(2,100),F(0),F(3,100),F(-1,100)],[F(1,1000)]*4]
mu=[sum(row)/4 for row in rows]
pr=[sum(target[i]*rows[i][j] for i in range(3)) for j in range(4)];m=sum(pr)/4
q=sum((x-m)**2 for x in pr)/3
for order in permutations(range(3)):
 rr=[[float(x) for x in rows[i]] for i in order];c=ns['sample_covariance'](rr)
 w=[float(target[i]) for i in order];mm=[float(mu[i]) for i in order]
 for scale in [0,1,2]:
  r=ns['stress'](w,mm,c,scale)
  near(r['expected_return'],m);near(r['variance'],q*scale**2);near(r['volatility'],math.sqrt(q)*scale)
  near(sum(r['variance_contributions']),q*scale**2)
  if scale:near(sum(r['volatility_contributions']),math.sqrt(q)*scale)
  else:check(r['volatility_contributions'] is None)
print(count,'supplemental predicates passed')
