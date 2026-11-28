from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,math,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.05-covariance-matrices.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(x for x in blocks if 'class CovarianceTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'covariance_matrices.py';f.write_text(lab)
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
# Two complete observations, three assets: rank-one covariance outer product.
rows=[[1,2,4],[3,6,8]]
for ddof in [0,1]:
 cov=ns['covariance_matrix'](rows,ddof)
 delta=[F(b-a) for a,b in zip(*rows)]
 for i,j in product(range(3),repeat=2):near(cov[i][j],delta[i]*delta[j]/(2*(2-ddof)))
 for w in [[1,-1,1],[2,-1,0],[0,1,-1],[1,1,1]]:
  near(ns['portfolio_variance'](w,cov),sum(x*y for x,y in zip(w,delta))**2/(2*(2-ddof)))
# Incomplete pair samples: A/B opposite, B/C opposite, A/C opposite.
# Population variances all 1, every pair covariance -1; inconsistent common matrix.
pairs=[[(1,-1),(-1,1)]]*3
for pair in pairs:
 c=ns['covariance_matrix'](pair,0)
 near(c[0][0],1);near(c[1][1],1);near(c[0][1],-1)
assembled=[[1,-1,-1],[-1,1,-1],[-1,-1,1]]
near(sum(sum(row) for row in assembled),-3)
reject(lambda:ns['portfolio_variance']([1,1,1],assembled))
reject(lambda:ns['correlation_matrix'](assembled))
reject(lambda:ns['covariance_matrix']([[1,2,None],[2,3,4]]))
# Identical marginals but calendar shuffle changes covariance.
near(ns['covariance_matrix']([[1,1],[-1,-1]],0)[0][1],1)
near(ns['covariance_matrix']([[1,-1],[-1,1]],0)[0][1],-1)
# Common complete rows produce PSD sample; removing rows changes estimate.
for data in [[[1,2],[3,0],[5,4]],[[1,2],[5,4]]]:
 n=len(data);c=ns['covariance_matrix'](data)
 for i,j in product(range(2),repeat=2):
  near(c[i][j],sum(F(x[i]-y[i])*F(x[j]-y[j]) for x in data for y in data)/(2*n*(n-1)))
print(count,'supplemental predicates passed')
