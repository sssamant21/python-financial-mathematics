"""Cross-check scaled exponentials via two half-exponent factors."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_08 import future_value
for p,r in ((1e-300,720.),(1e300,-750.),(1e300,-740.)):
    half=math.exp(r/2)
    want=(p*half)*half
    assert math.isclose(future_value(p,r,1),want,rel_tol=4e-15)
for r in (-2000.,2000.):
    try: future_value(1,r,1)
    except ValueError: pass
    else: raise AssertionError(r)
print('three representable products and two range rejections passed')
