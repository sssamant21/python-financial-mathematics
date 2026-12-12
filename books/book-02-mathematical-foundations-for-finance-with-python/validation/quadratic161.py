"""Independent power-of-two scale identities for the translated quadratic."""
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_01 import two_variable_objective as q
u=2.**-538
# At displacement (u,u), 5*u² = 1.25 times the minimum subnormal.
for sign in (-1,1):
    assert q(sign*u,sign*u,0,0)==math.ulp(0.)
    assert q(sign*2**500,0,0,0)==2.**1001
assert q(2.**900,-2.**900,2.**900,-2.**900)==0
for args,exc in [((2.**600,0,0,0),ValueError),((True,0,0,0),TypeError),((0,0,math.nan,0),ValueError)]:
    try: q(*args)
    except exc: pass
    else: raise AssertionError(args)
print('Five numerical cases and three range/domain rejections passed')
