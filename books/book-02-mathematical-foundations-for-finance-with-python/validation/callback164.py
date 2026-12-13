"""Exercise all three callback sites, including numerically inactive endpoints."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import convexity_gap as gap
for point in (0.,2.,1.):
    for invalid,error in [(True,TypeError),('1',TypeError),(float('inf'),ValueError),(float('nan'),ValueError),(10**500,ValueError)]:
        try: gap(lambda z:invalid if z==point else z,0,2,.5)
        except error: pass
        else: raise AssertionError((point,invalid))
assert gap(lambda z:3*z-2,0,2,.5)==0
assert gap(lambda z:-z*z,0,2,.5)==-1
try: gap(lambda z:False if z==2 else 0,0,2,1)
except TypeError: pass
else: raise AssertionError('invalid endpoint accepted')
print('16 invalid callback cases rejected; affine and concave controls passed')
