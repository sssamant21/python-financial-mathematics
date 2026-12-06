import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_01 import account_value,present_value
tiny=math.ulp(0.)
large=sys.float_info.max
with localcontext() as ctx:
    ctx.prec=90
    for fn,s in [(account_value,1),(present_value,-1)]:
        for z in (1450.,math.nextafter(1500.,0.),1500.,math.nextafter(1500.,math.inf)):
            for x,e in [(tiny,z),(large,-z)]:
                want=float(D(x)*D(e).exp())
                try: got=fn(s*x,s*e,1)
                except ValueError:
                    assert math.isinf(want)
                else:
                    assert math.isfinite(want) and math.isclose(got,s*want,rel_tol=1e-14)
        # Finite operands whose product overflows: even the smallest positive
        # amount grows beyond range; even the largest decays below half an ulp.
        assert fn(0,s*large,2)==0
        assert fn(s*large,-s*large,2)==0
        assert fn(s*large,s*large,0)==s*large
        try: fn(s*tiny,s*large,2)
        except ValueError: pass
        else: raise AssertionError('unrepresentable growth')
print('16 Decimal comparisons and 8 product controls passed')
