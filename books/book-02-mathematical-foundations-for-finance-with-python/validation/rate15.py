"""Power-of-two ratios need not fit a float for their logarithms to fit."""
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_01 import rate_for_target
failed=[]
for a,b in [(-1000,1000),(1000,-1000),(0,-1074),(0,0)]:
    try:
        actual=rate_for_target(2.**a,2.**b,2)
        assert math.isclose(actual,(b-a)*math.log(2)/2,rel_tol=1e-14)
    except ValueError as e: failed.append((a,b,str(e)))
for args in [(0,1,1),(1,0,1),(1,1,0)]:
    try: rate_for_target(*args)
    except ValueError: continue
    raise AssertionError(args)
assert not failed,failed
print('4 ratios and 3 domain exclusions passed')
