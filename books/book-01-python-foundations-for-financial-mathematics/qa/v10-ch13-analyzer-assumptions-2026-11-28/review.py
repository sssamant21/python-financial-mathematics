from pathlib import Path
from fractions import Fraction as F
import hashlib, math, re, subprocess, sys, tempfile
p=Path(__file__).resolve().parents[2]/'chapter-13/13.14-chapter-project-investment-performance-analyzer.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=next(b for b in blocks if 'class AnalyzerTests' in b)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
    f=Path(t)/'investment_performance_analyzer.py'; f.write_text(lab)
    subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
    subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'}; exec(lab,ns)
count=0
def near(a,b):
    global count
    assert math.isclose(a,float(b),rel_tol=1e-10,abs_tol=1e-12),(a,b)
    count+=1
def reject(fn):
    global count
    try: fn()
    except ValueError: count+=1; return
    raise AssertionError('expected rejection')
rs=[.03,-.02,.04,-.01,.02,.01]
q=[F(str(x)) for x in rs]; n=len(q); a=sum(q)/n; g=math.prod(1+x for x in q)
v=sum((x-y)**2 for x in q for y in q)/(2*n*(n-1))
r=ns['report'](rs,.002)
for k,x in [('arithmetic',a),('cumulative',g-1),('sample_volatility',math.sqrt(v)),('annualized_volatility',math.sqrt(12*v)),('annualized_sharpe',float(a-F(2,1000))*math.sqrt(12/v))]: near(r[k],x)
near((1+r['geometric'])**n,g)
near(eval(blocks[0],{'math':math,'returns':rs}),r['geometric'])
# Fund returns unchanged under variable contribution sizes, investor IRR changes.
for c in [0,50,200,-50]:
    end=F(9,10)*(110+c)
    near(ns['twr'](100,[(110,c),(float(end),0)]),F(-1,100))
    # solve 100*z^2+c*z-end=0, z=1+r
    z=(-c+math.sqrt(c*c+400*float(end)))/200
    rate=ns['irr']([-100,-c,float(end)])
    near(rate,z-1)
    residual=ns['npv'](rate,[-100,-c,float(end)])
    assert abs(residual)<=1e-9, residual; count+=1
# Two positive discount-factor roots: brackets choose separate IRRs.
for lo,hi,expected in [(0,.15,.1),(.15,.3,.2)]:
    near(ns['irr']([-100,230,-132],lo,hi),expected)
reject(lambda:ns['irr']([-100,230,-132],0,.3))
# Full-loss path remains zero; reporting zero variance returns undefined Sharpe.
near(ns['link']([.1,-1,.5]),-1)
near(ns['geometric']([.1,-1,.5]),-1)
near(ns['drawdowns']([.1,-1,.5])[-1],-1)
assert ns['report']([.02,.02])['annualized_sharpe'] is None; count+=1
reject(lambda:ns['twr'](100,[(110,0),(144,1)]))
reject(lambda:ns['twr'](100,[(110,-110),(144,0)]))
print(count,'supplemental predicates passed')
