from pathlib import Path
from fractions import Fraction as F
from itertools import product
import math,hashlib,re,subprocess,sys,tempfile
p=Path(__file__).resolve().parents[2]/'chapter-21/21.18-further-study-and-transition-to-book-2.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class TransitionChecks' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'book1_transition_checks.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
count=0
def check(p):
 global count
 assert p;count+=1
# Same cross-sectional asset observations, different longitudinal portfolio laws.
a,b=F(1,10),F(-1,20);w=F(3,5)
cross=(a+b)/2;samplevar=(a-cross)**2+(b-cross)**2
check(cross==F(1,40));check(samplevar==F(9,800));check(w*a+(1-w)*b==F(1,25))
# Two hypothetical time-series with same first observed portfolio return.
for paths,expected in [([F(1,25)]*2,0),([F(1,25),F(-1,25)],F(2,625))]:
 m=sum(paths)/2;check(sum((x-m)**2 for x in paths)==expected)
# Model expectation100 not a finite sample acceptance criterion.
for n in [1,2,4,8]:
 means=[sum(row)/n for row in product([F(90),F(110)],repeat=n)]
 check(sum(means)/len(means)==100)
 check(sum((x-100)**2 for x in means)/len(means)==F(100,n))
 check(any(x!=100 for x in means))
 check(sum(x==100 for x in means)==(math.comb(n,n//2) if n%2==0 else 0))
# Independent versus identical shared draws: same marginal mean and variance, different mean-SE.
for n in [2,4,8]:
 means=[sum([x]*n)/n for x in [F(90),F(110)]]
 check(sum(means)/2==100);check(sum((x-100)**2 for x in means)/2==100)
# PV derivatives only under fixed amount and admissible rate; changing cash flow can invert effect.
for r in [F(0),F(1,10),F(1,2)]:
 c=F(110);h=F(1,100)
 exact=c/(1+r);higher=c/(1+r+h)
 check(higher<exact)
 check((higher-exact)/h==-c/((1+r+h)*(1+r)))
check(F(165)/F(3,2)>F(110)/F(11,10))
# Prior linked risk gates remain independent of this standalone demonstration.
book=p.parents[1];repo=book.parents[1]
for rel in [Path('README.md'),Path('MASTER-TOC.md')]:
 check((book.parent/'book-02-mathematical-foundations-for-finance-with-python'/rel).is_file())
print(count,'supplemental predicates passed')
