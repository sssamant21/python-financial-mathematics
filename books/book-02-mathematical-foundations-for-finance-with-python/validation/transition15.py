import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
with localcontext() as ctx:
    ctx.prec=90
    for s,fn in [(1,lab.future_partials),(-1,lab.present_partials)]:
        for scale in (2.**-900,2.**900):
            for a in (0.25,0.5,2.,4.):
                rate=-708*s/scale
                p=fn(a,rate,scale)
                value=D(a)*D(-708).exp()
                for key,m in [('rate',s*scale),('time',s*rate)]:
                    want=float(value*D(m))
                    assert math.isclose(p[key],want,rel_tol=2e-15,abs_tol=math.ulp(0.)),(key,want,p[key])
print('32 nonunit derivative comparisons passed')
