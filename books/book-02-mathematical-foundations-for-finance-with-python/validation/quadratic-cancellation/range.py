"""Exact binary64 subnormal and overflow boundaries for Section 14.3."""
import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_03 import quadratic_form
tiny = math.ulp(0.)
for sign in (-1,1):
    for x, expected in [(1.,sign*tiny),(.5,math.copysign(0.,sign))]:
        r = quadratic_form(((sign*tiny,0),(0,0)),(x,0))
        for name in ("quadratic_value","polynomial_value"):
            assert r[name].hex() == expected.hex()
# q=0 for the zero vector, but the Hessian's diagonal is 2*maxfloat.
try: quadratic_form(((sys.float_info.max,0),(0,0)),(0,0))
except ValueError: pass
else: raise AssertionError("overflowing Hessian accepted")
print("Subnormals preserved; quarter-subnormal values rounded to signed zero; Hessian overflow rejected")
