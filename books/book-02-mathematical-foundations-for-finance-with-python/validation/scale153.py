from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=90
    for p,r in [(1e-300,800),(1e300,-800),(0.,800)]:
        want=float(D(p)*D(r).exp())
        for fn,args in [(lab.future_value,()),(lab.total_differential,(p,0,0)),(lab.scenario_change,(p,0,0))]:
            assert math.isclose(fn(p,r,1,*args),want,rel_tol=1e-14)
print('nine scaled comparisons passed')
