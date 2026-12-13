"""At 1 the predecessor is 2^-53 away; half that displacement rounds to even."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_05 import gradient_descent
def run(step,tol,budget):
    return gradient_descent(1.,lambda x:x,lambda x:1.,step,tol,budget)
for step in (2.**-55,2.**-54):
    r=run(step,0,4)
    assert (r['status'],r['iterations'],r['x'])==('stagnation',0,1.),r
    assert len(r['history'])==1 and r['gradient']==1
r=run(2.**-53,0,1)
assert (r['status'],r['iterations'],r['x'])==('max_iterations',1,math.nextafter(1.,0.))
assert run(2.**-55,1,4)['status']=='gradient_tolerance'
print('Sub-half and half-spacing stagnation, representable progress and tolerance precedence passed')
