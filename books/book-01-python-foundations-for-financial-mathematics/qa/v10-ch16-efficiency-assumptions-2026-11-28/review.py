from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.12-efficient-portfolio-concepts.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class EfficientTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'efficient_portfolio.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
def check(p):
 global count
 assert p;count+=1
# Finite grid, compare exact independent Pareto scan, target and min risk under stress.
means=[F(4,100),F(8,100),F(6,100)]
for diag in [[F(1,100),F(4,100),F(9,100)],[F(9,100),F(4,100),F(1,100)]]:
 for steps in [4,8]:
  cov=[[float(diag[i]) if i==j else 0 for j in range(3)] for i in range(3)]
  cs=ns['candidates'](list(map(float,means)),cov,steps)
  ref={}
  for i in range(steps+1):
   for j in range(steps-i+1):
    w=(F(i,steps),F(j,steps),F(steps-i-j,steps));ref[tuple(map(float,w))]=(sum(x*y for x,y in zip(w,means)),sum(x*x*y for x,y in zip(w,diag)))
  check(len(cs)==len(ref))
  for r in cs:
   m,v=ref[r['weights']];near(r['expected_return'],m);near(r['variance'],v)
  efficient={w for w,(m,v) in ref.items() if not any(a>=m and b<=v and (a>m or b<v) for a,b in ref.values())}
  check({r['weights'] for r in ns['efficient_subset'](cs)}==efficient)
  best=min(ref.values(),key=lambda x:(x[1],-x[0]))
  r=ns['min_variance_portfolio'](cs);near(r['variance'],best[1]);near(r['expected_return'],best[0])
  for target in [F(5,100),F(7,100)]:
   best=min((x for x in ref.values() if x[0]>=target),key=lambda x:(x[1],-x[0]))
   r=ns['min_variance_for_target'](cs,float(target));near(r['variance'],best[1]);near(r['expected_return'],best[0])
# Nested dyadic grid converges toward analytic continuous optimum but is not it.
old=math.inf
for steps in [4,8,16,32]:
 cs=ns['candidates']([.04,.08],[[.01,0],[0,.04]],steps)
 q=ns['min_variance_portfolio'](cs)['variance']
 check(q<=old);check(q>=.008-1e-14);old=q
check(old>.008)
print(count,'supplemental predicates passed')
