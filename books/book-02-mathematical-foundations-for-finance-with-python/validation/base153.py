from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=90
    for p in (1.,2.):
        for r,t,dr,dt in [(-800.,1.,2.**900,0.),(-800.,1.,0.,2.**900),(-800.,1.,800.,1.)]:
            base=D(p)*D(-800).exp()
            assert float(base)==0
            expected=float(base*(D(dr)-800*D(dt)))
            got=lab.total_differential(p,r,t,0,dr,dt)
            assert math.isclose(got,expected,rel_tol=1e-14),(got,expected)
print('six recovered or cancelling differentials passed')
