from fractions import Fraction as F
from pathlib import Path
import runpy
m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_01.py'))
N=2**53
for u,v in [(1,.15),(.1,1),(.6,1),(1,1)]:
    r=m['minimum_variance_full_investment'](u,v)
    a,b=map(F,(r['w1'],r['w2']))
    assert a+b==1 and a<=F(u) and b<=F(v),(a,b,u,v)
    # On the budget line variance is (11a^2-16a+9)/100.
    for neighbor in (a-F(1,N),a+F(1,N)):
        if 0<=neighbor<=F(u) and 0<=1-neighbor<=F(v):
            assert abs(a-F(8,11))<=abs(neighbor-F(8,11))
    print(u,v,a,b)
