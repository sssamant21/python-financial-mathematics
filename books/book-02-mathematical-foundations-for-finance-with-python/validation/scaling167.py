"""Isolate the second axis: both coordinate systems must give v²/2."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_07 import raw_quadratic,scaled_quadratic,to_scaled,to_raw
for y in (3.,4.,-1.,2.**512,-2.**512):
    v=F(y)-3
    u,z=to_scaled(.02,y)
    assert (u,z)==(0.,float(v))
    assert raw_quadratic(.02,y)==float(v*v/2)
    assert scaled_quadratic(u,z)==float(F(z)**2/2)
    assert to_raw(u,z)==(.02,y)
for fn,args in [(raw_quadratic,(.02,1e308)),(scaled_quadratic,(0,1e308))]:
    try: fn(*args)
    except ValueError: pass
    else: raise AssertionError('unrepresentable loss accepted')
print('Five axis scaling and round-trip cases, two final overflow rejections passed')
