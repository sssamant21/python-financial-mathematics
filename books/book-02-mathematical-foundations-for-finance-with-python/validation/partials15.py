import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_02 as lab
with localcontext() as ctx:
    ctx.prec=80
    for s,value,partials in [(1,lab.future_value,lab.future_partials),(-1,lab.present_value,lab.present_partials)]:
        for a,z in [(1e300,-800),(1e-300,800),(0.,800)]:
            want=D(a)*D(z).exp()
            assert math.isclose(value(a,s*z,1),float(want),rel_tol=1e-14)
            if z>0:
                try: partials(a,s*z,1)
                except ValueError: continue
                raise AssertionError('unrepresentable amount derivative')
            p=partials(a,s*z,1)
            assert math.isclose(p['rate'],float(s*want),rel_tol=1e-14)
            assert math.isclose(p['time'],float(z*want),rel_tol=1e-14)
print('scaled values, derivatives and range exclusions passed')
