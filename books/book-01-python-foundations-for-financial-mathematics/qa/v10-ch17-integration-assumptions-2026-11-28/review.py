from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-17/17.08-numerical-integration.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(x for x in blocks if 'class IntegrationTests' in x);snippet=next(x for x in blocks if 'from scipy.integrate import quad' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'numerical_integration.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns);sn={};exec(snippet,sn)
count=0
def near(a,b,atol=1e-12,rtol=1e-12):
 global count
 assert math.isclose(a,float(b),rel_tol=rtol,abs_tol=atol),(a,b);count+=1
def check(p):
 global count
 assert p;count+=1
near(sn['value'],1/3);near(sn['pv'],100*(-math.expm1(-.1))/.05)
# Uniform density on [0,2]; finite truncation and conditional density differ.
for rate in [0,.05,-.05]:
 d=math.exp(-rate*2)
 near(ns['discounted_payoff_expectation'](lambda x:x,lambda x:.5,0,2,n=16,rate=rate,horizon=2),d)
 near(ns['discounted_payoff_expectation'](lambda x:x,lambda x:.5,0,1,n=16,rate=rate,horizon=2),.25*d)
 near(ns['discounted_payoff_expectation'](lambda x:x,lambda x:1,0,1,n=16,rate=rate,horizon=2),.5*d)
# Narrow positive step misses all nodes on a coarse grid: quadrature agreement not accuracy.
payoff=lambda x:1 if .201 < x < .209 else 0
for method in ['midpoint','trapezoid','simpson']:near(ns[method](payoff,0,1,10),0)
check(F(8,1000)>0)
# Absolute error near tails is not relative accuracy. Record selected grid observations.
for z in [-6,-5,-3,0,3,5,6]:
 ref=.5*math.erfc(-z/math.sqrt(2))
 for n in [200,2000]:
  try:actual=ns['normal_cdf_integrated'](z,n)
  except ValueError:
   print('rejected grid',z,n);check(n==200 and abs(z)>=5);continue
  err=abs(actual-ref)
  print('cdf',z,n,actual,ref,'abs error',err,'relative error',err/ref)
  near(actual,ref,atol=1e-8 if n==200 else 1e-11,rtol=0)
# Range restrictions are explicit, not tail support.
for z in [-6.1,6.1]:
 try:ns['normal_cdf_integrated'](z)
 except ValueError:check(True)
 else:raise AssertionError('outside domain')
print(count,'supplemental predicates passed')
