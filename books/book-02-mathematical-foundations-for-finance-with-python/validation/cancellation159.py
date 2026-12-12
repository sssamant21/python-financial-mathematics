"""Reproduce a zero secant from distinct inputs with identically rounded outputs."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_09 import centered_jacobian_column
# At r=t=1/16 the two analytical columns are identical by symmetry.
x=1/16
want=(x*math.exp(x*x),-x*math.exp(-x*x)/2)
for i in (1,2):
    tiny=math.ulp(x)
    assert x-tiny<x<x+tiny
    assert centered_jacobian_column((1,x,x),i,tiny)==(0.,0.)
    recovered=centered_jacobian_column((1,x,x),i,1e-4)
    assert all(math.isclose(a,b,rel_tol=1e-9) for a,b in zip(recovered,want))
print('Rate and time: one-ulp step loses both slopes; wider step recovers both')
