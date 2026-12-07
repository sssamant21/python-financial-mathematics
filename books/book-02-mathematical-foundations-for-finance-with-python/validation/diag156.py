import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_06 import rate_time_hessian
from decimal import Decimal as D, localcontext
# At zero exponent the nonzero diagonal is p*x², exactly a power of two.
for k in (600,-600,700,-700):
    x=2.**k
    p=2.**(-k)
    for r,t,want in [(0,x,((x,p),(p,0))),(-x,0,((0,p),(p,x)))]:
        assert rate_time_hessian(p,r,t)==want
print('eight scaled Hessians passed')
