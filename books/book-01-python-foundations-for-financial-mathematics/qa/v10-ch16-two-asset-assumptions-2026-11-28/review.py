from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.09-two-asset-portfolios.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class TwoAssetTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'two_asset_portfolios.py';f.write_text(lab)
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
# Independent two-state factor construction: B = rho*s2*z + sqrt(1-rho^2)*s2*e
# rational Pythagorean rho and independent signs produce exact finite states.
for rho,other in [(F(0),F(1)),(F(3,5),F(4,5)),(F(-3,5),F(4,5)),(F(1),F(0))]:
 s1,s2=F(1,5),F(3,10);rows=[(s1*z,s2*(rho*z+other*e)) for z in [-1,1] for e in [-1,1]]
 def risk(w):return sum((w*a+(1-w)*b)**2 for a,b in rows)/4
 opt=ns['minimum_variance_weight'](float(s1),float(s2),float(rho))['w1'];qopt=ns['portfolio'](opt,.09,.05,float(s1),float(s2),float(rho))['variance']
 # Direct enumeration of feasible grid, with actual optimum compared against every grid value.
 for i,row in enumerate(ns['frontier'](.09,.05,float(s1),float(s2),float(rho),20)):
  w=F(i,20);near(row['variance'],risk(w));near(row['expected_return'],F(5,100)+w*F(4,100));check(qopt<=float(risk(w))+1e-14)
 # Efficiency direction depends on expected-return ordering, not just covariance.
 for m1,m2 in [(.09,.05),(.05,.09)]:
  v=ns['portfolio'](opt,m1,m2,.2,.3,float(rho))
  for w in [0,1]:
   r=ns['portfolio'](w,m1,m2,.2,.3,float(rho))
   if (w<opt and m1>m2) or (w>opt and m1<m2):
    check(v['expected_return']>=r['expected_return'] and v['variance']<=r['variance']+1e-14)
for t in [.05,.06,.07,.09]:
 w=ns['target_return_weight'](t,.09,.05)['w1'];near(ns['portfolio'](w,.09,.05,.2,.3,0)['expected_return'],t)
print(count,'supplemental predicates passed')
