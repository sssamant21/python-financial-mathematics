"""Display-decimal order-statistic oracle against the exact 18.12 source."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import permutations
import hashlib, re, sys
book=Path(__file__).resolve().parents[2]
p=book/'chapter-18/18.12-risk-simulation.md'
raw=p.read_bytes()
blocks=re.findall(r'~~~python\n(.*?)\n~~~',raw.decode(),re.S)
assert len(blocks)==1
print('manuscript',hashlib.sha256(raw).hexdigest(),'listing',hashlib.sha256(blocks[0].encode()).hexdigest())
ns={'__name__':'risk_source'};exec(compile(blocks[0],str(p),'exec'),ns)
def represented(x):return F(x) if type(x) is int else F(str(x))
def atom_oracle(values, alpha):
    counts=Counter(map(represented,values)); n=len(values); a=F(str(alpha))
    # Independent CDF and remaining probability mass at each atom.
    accumulated=F(0);tail=F(0);quantile=None
    for v,count in sorted(counts.items()):
        upper=accumulated+F(count,n)
        if quantile is None and upper>=a:quantile=v
        tail+=v*max(F(0),upper-max(a,accumulated))
        accumulated=upper
    return quantile,tail/(1-a)
def reported_expected(x):
    if x.denominator==1:return x
    return represented(float(x))
cases=[]
def check(name, actual, expected):
    ok=actual==expected;cases.append(ok)
    print('PASS' if ok else 'FAIL',name,'actual',actual,'expected',expected)
# Float 1e23's represented binary value is below 1e23, while its documented
# decimal interpretation equals 1e23. The exact integer lies strictly between.
middle=99_999_999_999_999_995_000_000
assert F(1e23)<F(middle)<F(str(1e23))
print('binary float',F(1e23),'integer',middle,'displayed float',F(str(1e23)))
fixtures={
    'positive mixed':[1e23,middle],
    'negative mixed':[-1e23,-middle],
    'three distinct plus tie':[1e23,middle,10**23,0],
    'negative gains plus tie':[-1e23,-middle,-10**23,0],
    'ordinary unequal':[-10,0.1,20,40.5],
    'constant':[10,10.0,10],
    'single':[0.5],
}
for name,values in fixtures.items():
    for order in (values,list(reversed(values))):
        for alpha in (.25,.5,.75,.9):
            var,es=atom_oracle(order,alpha)
            actual_var=represented(ns['nearest_rank_var'](iter(order),alpha))
            actual_es=represented(ns['empirical_es'](iter(order),alpha))
            check(f'{name} {tuple(order)} alpha={alpha} VaR',actual_var,var)
            check(f'{name} {tuple(order)} alpha={alpha} ES',actual_es,reported_expected(es))
        expected=F(sum(represented(x)>0 for x in order),len(order))
        actual=represented(ns['loss_frequency'](iter(order)))
        check(f'{name} frequency',actual,represented(float(expected)))
print('SUMMARY',sum(cases),'/',len(cases),'passed')
sys.exit(not all(cases))
