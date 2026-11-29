from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-17/17.06-constrained-optimization.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(x for x in blocks if 'class ConstrainedTests' in x)
scipy_code=next(x for x in blocks if 'from scipy.optimize import minimize' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'constrained_optimization.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
sn={};exec(scipy_code,sn)
print('SciPy source result',sn['result'].x,sn['result'].fun)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-12),(a,b);count+=1
def check(p):
 global count
 assert p;count+=1
near(sn['result'].x[0],.4);near(sn['result'].x[1],.6);near(sn['result'].fun,.0388)
# KKT directional stationarity: interior, active upper/lower, singleton, flat.
for aa,bb,cc,ca,cb,ma,mb in [(.04,.09,0,1,1,0,0),(.04,.09,0,.4,1,0,0),(.04,.09,0,1,1,.8,0),(.04,.09,0,.5,.5,0,0),(.04,.04,.04,.8,.8,0,0)]:
 a,b,c,ca,cb,ma,mb=map(lambda x:F(str(x)),(aa,bb,cc,ca,cb,ma,mb))
 lo=max(ma,1-cb);hi=min(ca,1-mb)
 result=ns['constrained_two_asset_gmv'](aa,bb,cc,float(ca),float(cb),float(ma),float(mb))
 w=F(str(result['weight_a']));near(result['weight_b'],1-w)
 near(result['feasible_interval'][0],lo);near(result['feasible_interval'][1],hi)
 q=lambda x:a*x*x+b*(1-x)**2+2*c*x*(1-x)
 near(result['variance'],q(w))
 # exact derivative sign on feasible one-sided directions
 derivative=2*((a+b-2*c)*w+c-b)
 if lo<hi:
  if w==lo:check(derivative>=0)
  elif w==hi:check(derivative<=0)
  else:near(derivative,0)
 check(result['nonunique']==(a+b-2*c==0 and lo<hi))
 for i in range(21):check(result['variance']<=float(q(lo+(hi-lo)*F(i,20)))+1e-14)
 # finite penalty is not hard feasibility: source grid samples penalized objective.
 if hi==F(2,5):
  penalized=lambda x:float(q(F(str(x)))+F(1,100)*max(F(0),F(str(x))-hi)**2)
  r=ns['grid_solve'](penalized,0,1,100)
  check(r['x']>.4)
print(count,'supplemental predicates passed')
