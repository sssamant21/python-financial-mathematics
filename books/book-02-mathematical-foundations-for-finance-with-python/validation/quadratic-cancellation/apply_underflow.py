"""A rounded product may be zero even when the reported scalar is nonzero."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import apply
u=math.ulp(0.)
for sign in (-1,1):
    # Ax=(sign*u/2,0); x^T Ax=sign*u exactly. The half-unit ties to signed zero.
    r=apply(((0,sign*u),(0,0)),(2,.5))
    assert r["product"][0].hex()==math.copysign(0.,sign).hex()
    assert r["product"][1]==0 and r["quadratic_form"]==sign*u
    # Conversely Ax=(sign*u,0), x^T Ax=sign*u/2, which ties to zero.
    r=apply(((0,sign*u),(0,0)),(.5,1))
    assert r["product"]==(sign*u,0)
    assert r["quadratic_form"].hex()==math.copysign(0.,sign).hex()
print("Both underflow directions passed for both signs, including signed-zero ties")
