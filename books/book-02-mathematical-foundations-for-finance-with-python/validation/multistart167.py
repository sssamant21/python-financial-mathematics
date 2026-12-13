"""Independently bracket both minima using bisection on 20x³-20x+1."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_07 import multistart
def root(a,b):
    a,b=F(a),F(b)
    for _ in range(60):
        m=(a+b)/2
        if 20*m**3-20*m+1>0:b=m
        else:a=m
    return float((a+b)/2)
roots={-1.5:root(-2,-1),1.5:root(F(3,4),1)}
for starts in permutations((10.,-1.5,1.5)):
    result=multistart(starts)
    assert [r['start'] for r in result['runs']]==list(starts)
    for r in result['runs']:
        if r['start']==10:
            assert (r['status'],r['iterations'],r['x'])==('no_descent',0,10)
        else:
            x=roots[r['start']]
            assert r['status']=='gradient_tolerance' and abs(r['x']-x)<2e-10
            assert abs(r['objective']-((x*x-1)**2+x/5))<1e-14
    assert result['best_observed']['start']==-1.5 and not result['global_optimality_certified']
assert multistart([10.])['best_observed'] is None
print('Six start orders matched two bracketed minima; nonconverged-only run had no best')
