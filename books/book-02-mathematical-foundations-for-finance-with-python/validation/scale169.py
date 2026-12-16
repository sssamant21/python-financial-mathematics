import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
import section_16_09 as m
rows=[(2,875)]
# At rate zero the raw error is 125, the normalized error is 1/8.
assert m.price_metrics(0,rows)['rmse']==125
assert (m.objective(0,rows),m.gradient(0,rows),m.curvature(rows))==(1/128,1/4,4)
for sign in (-1,1):
    r=sign*2**-55
    assert m.objective(r,[(1,1000)])==m.gradient(r,[(1,1000)])==0
    assert r*r/2>0
assert 'rounded' in m.assessment()['objective_units']
print('Raw RMSE 125; normalized loss 1/128, gradient 1/4, curvature 4; signed par cases rounded to zero.')
