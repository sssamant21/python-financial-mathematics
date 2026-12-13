"""At x=1 a unit gradient divided by 2^54 is half a predecessor spacing."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_06 import newton_solve
for power,status,count in [(54,'stagnation',0),(53,'gradient_tolerance',1)]:
    h=2**power
    # Exact derivative of (x-1)+h*(x-1)^2/2.
    calls=[]
    def grad(x):
        calls.append(x)
        return 1+h*(x-1)
    r=newton_solve(1,grad,lambda x:h,tolerance=0,max_iterations=1)
    expected=[1.] if power==54 else [1.,math.nextafter(1.,0.)]
    assert (r['status'],r['iterations'])==(status,count),r
    assert calls==expected and [row['x'] for row in r['history']]==expected
assert newton_solve(1,lambda x:1,lambda x:0,tolerance=1)['status']=='gradient_tolerance'
print('Half/full-spacing Newton steps, gradient call trace and tolerance precedence passed')
