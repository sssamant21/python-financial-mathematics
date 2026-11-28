from pathlib import Path
from fractions import Fraction as F
from itertools import product
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.11-correlation-and-diversification.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class CorrelationTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'correlation.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b)
 count+=1
def cov(x,y):
 n=len(x);return sum((a-b)*(c-d) for (a,c),(b,d) in product(zip(x,y),repeat=2))/(2*n*(n-1))
# Two constant-marginal regimes, pooled sample can hide opposing correlations.
x=[-1,1,-1,1,-1,1,-1,1];y=[-1,1,-1,1,1,-1,1,-1]
for a,b,rho in [(x[:4],y[:4],1),(x[4:],y[4:],-1),(x,y,0)]:
 f,g=list(map(F,a)),list(map(F,b))
 near(ns['sample_covariance'](a,b),cov(f,g));near(ns['sample_correlation'](a,b),rho)
 matrix=ns['correlation_matrix']([a,b])
 for i,j in product(range(2),repeat=2):near(matrix[i][j],1 if i==j else rho)
 s=[math.sqrt(cov(f,f)),math.sqrt(cov(g,g))]
 c=ns['covariance_from_volatility'](s,matrix)
 actual=[F(a+b,2) for a,b in zip(a,b)]
 near(ns['portfolio_volatility']([.5,.5],c),math.sqrt(cov(actual,actual)))
# Nonlinear dependence: y=x^2, zero covariance on symmetric fixture but correlated tails.
x=[-2,-1,0,1,2];y=[4,1,0,1,4]
near(ns['sample_correlation'](x,y),0)
assert sum(a*a==b for a,b in zip(x,y))==len(x);count+=1
# One paired outlier alters correlation; independently compute pairwise centered moments.
for a,b in [([1,2,3,4],[1,2,3,4]),([1,2,3,4,100],[1,2,3,4,-100])]:
 f,g=list(map(F,a)),list(map(F,b))
 near(ns['sample_covariance'](a,b),cov(f,g))
 near(ns['sample_correlation'](a,b),float(cov(f,g))/math.sqrt(cov(f,f)*cov(g,g)))
print(count,'supplemental predicates passed')
