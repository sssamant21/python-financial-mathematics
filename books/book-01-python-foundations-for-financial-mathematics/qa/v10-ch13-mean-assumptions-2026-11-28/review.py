import hashlib, math, re, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parents[2]/'chapter-13/13.08-arithmetic-vs-geometric-mean-return.md'
blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
assert len(blocks)==2
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
with tempfile.TemporaryDirectory() as t:
    f=Path(t)/'arithmetic_geometric_means.py'; f.write_text(blocks[1])
    subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
    subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'}; exec(blocks[1],ns)
count=0
def near(actual,expected):
    global count
    assert math.isclose(actual,float(expected),rel_tol=1e-12,abs_tol=1e-14),(actual,expected)
    count+=1
for rs in [[.5,-.5],[.1,.1,.1],[.2,-.1],[.25,-.2],[.1,-.1],[.08,-.06,.05,-.04,.07,-.03],[.1,-1,.2]]:
    q=list(map(lambda x:F(str(x)),rs)); n=len(q); factor=math.prod(1+x for x in q); avg=sum(q)/n; var=sum((x-avg)**2 for x in q)/n
    g=ns['geometric_mean'](rs)
    near(ns['arithmetic_mean'](rs),avg)
    near(ns['cumulative_return'](rs),factor-1)
    near(ns['terminal_wealth'](20000,rs),20000*factor)
    near((1+g)**n,factor)
    near(ns['population_variance'](rs),var)
    near(ns['approximate_geometric_mean'](rs),avg-var/2)
    near(ns['geometric_mean'](list(reversed(rs))),g)
    assert g<=float(avg)+1e-14; count+=1
    if factor:
        near(eval(blocks[0],{'math':math,'returns':rs}),g)
# Two equal-length scenarios: 100% and -50%, equally likely, versus serially linked.
near((F(1)+F(-1,2))/2,F(1,4))
near(ns['geometric_mean']([1,-.5]),0)
# Same marginal asset geometric means; portfolio rebalanced each period.
near(ns['geometric_mean']([1,-.5]),ns['geometric_mean']([-.5,1]))
near(ns['geometric_mean']([.25,.25]),F(1,4))
print(count,'supplemental predicates passed')
