import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_05 import financial_jacobian
from section_15_06 import rate_time_hessian
# At rt=0, exponential series truncation through degree two is exact for derivatives.
for r,t in [(0,0),(0,3),(.25,0),(-.5,0)]:
    assert financial_jacobian(r,t)==((1000*t,1000*r),)*2
    for p in (0,8,1000):
        assert rate_time_hessian(p,r,t)==((p*t*t,p),(p,p*r*r))
print('four Jacobians and twelve Hessians passed')
