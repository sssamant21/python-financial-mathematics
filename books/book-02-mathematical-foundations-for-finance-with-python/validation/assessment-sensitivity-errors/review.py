"""Independent Decimal revaluation, with signed error defined as approximation minus exact."""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_04 import derivatives,approximations,pv,central_difference
with localcontext() as ctx:
    ctx.prec=60
    exact=D(100)*D("-.02").exp()
    for sign in (1,-1):
        slope,curvature=derivatives(sign*100,0,2)
        assert (slope,curvature)==(-200*sign,400*sign)
        assert F(slope)/10000==-sign*F(1,50)
        linear,quadratic=approximations(sign*100,0,2,.01)
        assert (linear,quadratic)==(98*sign,98.02*sign)
        assert math.isclose(pv(sign*100,.01,2),float(sign*exact),rel_tol=0,abs_tol=2e-14)
        errors=[D.from_float(x)-sign*exact for x in (linear,quadratic)]
        assert sign*errors[0]<0<sign*errors[1] and abs(errors[1])<abs(errors[0])
        print(sign,"approximation minus exact:",*(f"{x:.8f}" for x in errors))
    coarse,fine=(abs(central_difference(100,0,2,h)+200) for h in (.01,.005))
    assert 3.99<coarse/fine<4.01
    try: central_difference(100,1.,2,2**-60)
    except ValueError as exc: assert "distinct" in str(exc)
    else: raise AssertionError("indistinguishable perturbations accepted")
    print("halving the coarse step reduces error about fourfold; collapsed stencil rejected")
