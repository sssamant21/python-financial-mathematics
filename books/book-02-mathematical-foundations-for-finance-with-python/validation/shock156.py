import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import second_order_change
# At (r,t)=(3,2), (3s,-2s) changes the exponent by -6s² exactly.
for s in (5/32,-5/32,2.**-40,-2.**-40,2.**-100,-2.**-100):
    got=second_order_change(100,3,2,3*s,-2*s)
    want=-600*math.exp(6)*s*s
    assert got['linear']==0 and all(math.isclose(got[k],want,rel_tol=2e-15) for k in ('quadratic','second_order')),got
print('six opposing shocks passed')
for dr in (math.nextafter(-2.,0),-2.,math.nextafter(-2.,-3)):
    got=second_order_change(100,1,1,dr,0)
    want=100*math.e*dr*((2+dr)/2)
    assert math.isclose(got['second_order'],want,rel_tol=2e-15),(got,want)
print('three cancellation boundaries passed')
