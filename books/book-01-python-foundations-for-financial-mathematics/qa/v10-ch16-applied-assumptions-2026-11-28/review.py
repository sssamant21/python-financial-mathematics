from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-16/16.16-exercises-and-applied-problems.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class Chapter16Tests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'chapter16_exercises.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def near(a,b):
 global count
 assert math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-14),(a,b);count+=1
def check(p):
 global count
 assert p;count+=1
# Case B: finite feasible samples above the target threshold; analytic derivative positive there.
for i in range(15,21):
 w=F(i,20);r=ns['portfolio_stats']([float(w),float(1-w)],[.08,.04],[[.04,0],[0,.09]])
 q=F(4,100)*w*w+F(9,100)*(1-w)**2
 near(r['variance'],q);near(r['mean'],F(4,100)+F(4,100)*w)
 check(q>=F(4,100)*F(3,4)**2+F(9,100)*F(1,4)**2)
# Case E: sector cap A+B<=.7 and cash cap .3 force C=.3 exactly.
# A<=.6, B=.7-A and means .08,.05,.02 give maximum .059.
for i in range(3,7):
 w=[F(i,10),F(7-i,10),F(3,10)]
 r=ns['portfolio_stats'](list(map(float,w)),[.08,.05,.02],[[.04,0,0],[0,.09,0],[0,0,.0004]])
 m=sum(a*b for a,b in zip(w,[F(8,100),F(5,100),F(2,100)]))
 near(r['mean'],m);check(m<=F(59,1000));check(m<F(6,100))
# Case C: varying signed market movements and supplemental threshold/cost ledger.
for a,b in [(F(1,10),0),(F(1,2),0),(F(-1,5),F(1,10))]:
 end=[50*(1+a),50*(1+b)];nav=sum(end)
 r=ns['drift']([.5,.5],[float(a),float(b)])
 near(r['return'],nav/100-1)
 for x,y in zip(r['weights'],end):near(x,y/nav)
 tr=ns['rebalance'](r['weights'],[.5,.5],float(nav))
 expected=[nav/2-x for x in end]
 for x,y in zip(tr['trades'],expected):near(x,y)
 near(sum(map(abs,tr['trades'])),sum(map(abs,expected)));near(tr['one_way_turnover'],abs(expected[0])/nav)
 check((abs(expected[0])/nav>F(5,100))==(max(abs(x/nav-F(1,2)) for x in end)>F(5,100)))
print(count,'supplemental predicates passed')
