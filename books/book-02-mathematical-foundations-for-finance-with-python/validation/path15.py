from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=60
    h=D('1e-15')
    for sign in (1,-1):
        def path(s):
            return (1000+100*s)*(sign*(D('.1')+D('.045')*s+D('.005')*s*s)).exp()
        slope=(path(h)-path(-h))/(2*h)
        change=path(1)-path(0)
        args=(1000,sign*.05,2,100,sign*.01,.5)
        assert math.isclose(lab.total_differential(*args),float(slope),rel_tol=1e-12)
        assert math.isclose(lab.scenario_change(*args),float(change),rel_tol=1e-12)
        if sign==1: assert math.isclose(lab.assessment()['path_derivative_at_zero'],float(slope),rel_tol=1e-12)
        print(sign,float(slope),float(change))
