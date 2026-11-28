from pathlib import Path
from fractions import Fraction as F
from itertools import product
import math, hashlib, re, subprocess, sys, tempfile
p=Path(__file__).resolve().parents[2]/'chapter-13/13.11-volatility.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
assert len(blocks)==2
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
    f=Path(t)/'volatility.py'; f.write_text(blocks[1])
    subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
    subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'}; exec(blocks[0],ns); exec(blocks[1],ns)
count=0
def near(actual,expected):
    global count
    assert math.isclose(actual,float(expected),rel_tol=1e-12,abs_tol=1e-15),(actual,expected)
    count+=1
def var(xs):
    xs=list(map(lambda x:F(str(x)),xs))
    return sum((x-y)**2 for x in xs for y in xs)/(2*len(xs)**2)
def pop(xs): return math.sqrt(var(xs))
# Four equally probable paths: independent, perfectly positive, perfectly negative.
for paths,expected in [(list(product([-.1,.1],repeat=2)),F(2,100)),([(-.1,-.1),(.1,.1)],F(4,100)),([(-.1,.1),(.1,-.1)],0)]:
    near(var([x for x,y in paths]),F(1,100))
    near(var([y for x,y in paths]),F(1,100))
    near(var([float(F(str(x))+F(str(y))) for x,y in paths]),expected)
    near(ns['annualize_volatility'](.1,2),math.sqrt(.02))
# Compounding simple returns differs from a sum even under independent draws.
paths=list(product([F(-1,10),F(1,10)],repeat=2))
comp=[(1+x)*(1+y)-1 for x,y in paths]
near(var(comp),F(201,10000))
near(ns['population_volatility']([float(x) for x in comp]),math.sqrt(.0201))
# Same gross factors under simple and log measures, different dispersion.
rs=[-.5,1.]
near(ns['population_volatility'](rs),.75)
near(ns['population_volatility']([math.log1p(x) for x in rs]),math.log(2))
# Upside stress changes symmetric volatility, but not downside numerator.
rs=[.01,-.005,.015,-.01,.007,-.008,.022,-.017,.004,-.003]
for data in [rs,rs+[.15],rs+[-.15]]:
    near(ns['population_volatility'](data),pop(data))
    near(ns['sample_volatility'](data),math.sqrt(var(data)*len(data)/(len(data)-1)))
    q=list(map(lambda x:F(str(x)),data))
    near(ns['downside_deviation'](data),math.sqrt(sum(min(0,x)**2 for x in q)/len(q)))
    roll=ns['rolling_sample_volatility'](data,3)
    assert len(roll)==len(data)-2; count+=1
    for i,z in enumerate(roll): near(z,math.sqrt(var(data[i:i+3])*F(3,2)))
near(ns['population_volatility'](ns['returns']),math.sqrt(F(344,1000000)))
# Signed exposures: covariance sign depends on exposure signs.
for rho in [-1,0,1]:
    near(ns['portfolio_volatility'](.5,.2,-.5,.2,rho),math.sqrt(F(2,100)*(1-rho)))
# No claim weights sum to one: helper models supplied exposures.
near(ns['portfolio_volatility'](2,.2,0,.2,0),.4)
print(count,'supplemental predicates passed')
