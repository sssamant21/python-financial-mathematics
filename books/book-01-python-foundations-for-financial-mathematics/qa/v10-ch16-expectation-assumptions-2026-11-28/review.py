from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib, math, re, subprocess, sys, tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.04-expected-portfolio-return.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class ExpectedPortfolioReturnTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'expected_portfolio_return.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
def q(x):return F(str(x))
# Same marginal means but different joint risk; signed exposures explicitly allowed.
for rows in [[[-.1,-.1],[.1,.1]],[[-.1,.1],[.1,-.1]],list(product([-.1,.1],repeat=2))]:
 n=len(rows);probs=[1/n]*n
 for ws in [[.5,.5],[1.2,-.2],[1,0]]:
  out=ns['scenario_portfolio_distribution'](ws,probs,rows,allow_short=True)
  returns=[sum(q(w)*q(r) for w,r in zip(ws,row)) for row in rows]
  mean=sum(returns)/n
  variance=sum((r-s)**2 for r in returns for s in returns)/(2*n*n)
  for a,b in zip(out['scenario_returns'],returns):near(a,b)
  near(out['mean'],mean);near(out['variance'],variance);near(out['sd'],math.sqrt(variance))
  asset_means=ns['scenario_expected_returns'](probs,rows)
  near(ns['expected_portfolio_return'](ws,asset_means,allow_short=True),mean)
# Two periods with identical marginals; product expectation depends on dependence.
for paths,expected in [(list(product([F(-1,10),F(1,10)],repeat=2)),0),([(F(-1,10),F(-1,10)),(F(1,10),F(1,10))],F(1,100)),([(F(-1,10),F(1,10)),(F(1,10),F(-1,10))],F(-1,100))]:
 near(sum((1+x)*(1+y)-1 for x,y in paths)/len(paths),expected)
 for i in range(2):near(ns['historical_mean_returns']([[float(path[i])] for path in paths])[0],0)
 # Sampling mean variance under the three joint laws, finite enumeration not inference.
 means=[(x+y)/2 for x,y in paths]
 expected_var={4:F(1,200),2:F(1,100) if expected>0 else 0}[len(paths)]
 near(sum(x*x for x in means)/len(means),expected_var)
near(ns['forecast_error']([.05],[.02])[0],-.03)
print(count,'supplemental predicates passed')
