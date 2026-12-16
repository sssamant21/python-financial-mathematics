"""Use an exact endpoint witness and a local objective comparison."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math,runpy
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_01.py'))
caps=(0,math.ulp(0.),.1,.25,math.nextafter(.5,0),.5,math.nextafter(.5,1),.75,math.nextafter(1,0),1)
step=F(1,2**53)
counts=[0,0]
for u,v in product(map(F,caps),repeat=2):
    if u+v<1:
        try: m['minimum_variance_full_investment'](float(u),float(v))
        except ValueError as exc: assert str(exc)=='infeasible full-investment caps'
        else: raise AssertionError((u,v))
        counts[0]+=1
        continue
    witness=u if u>=v else 1-v
    assert witness<=u and 1-witness<=v and (witness/step).denominator==1
    r=m['minimum_variance_full_investment'](float(u),float(v))
    a,b=map(F,(r['w1'],r['w2']))
    assert a+b==1 and 0<=a<=u and 0<=b<=v
    for x in (a-step,a+step):
        if 0<=x<=u and 0<=1-x<=v: assert abs(a-F(8,11))<=abs(x-F(8,11))
    counts[1]+=1
print('Rejected, exactly funded:',*counts)
