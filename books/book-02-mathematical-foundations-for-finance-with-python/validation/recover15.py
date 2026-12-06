import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
with localcontext() as ctx:
    ctx.prec=90
    for s,fn in [(1,lab.future_partials),(-1,lab.present_partials)]:
        for r,t in [(-800.,1.),(-800*2.**-900,2.**900),(-2.**900,800*2.**-900)]:
            val=D(r*t).exp()
            assert float(val)==0
            p=fn(1,s*r,t)
            for k,m in [('rate',s*t),('time',r)]:
                expected=float(D(m)*val)
                assert math.isclose(p[k],expected,rel_tol=1e-14),(k,p[k],expected)
print('12 partial comparisons passed')
