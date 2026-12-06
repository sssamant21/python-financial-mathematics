import sys, math
from decimal import Decimal as D, localcontext
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
from section_15_01 import account_value,present_value
bad=[]
with localcontext() as ctx:
    ctx.prec=80
    for fn,sign in [(account_value,1),(present_value,-1)]:
        for x,z in [(1e-300,800),(1e300,-800),(0.,800),(1.,800),(1e300,-730)]:
            if sign<0: x=-x
            expected=float(D(x)*D(z).exp())
            try: got=fn(x,sign*z,1)
            except ValueError: got=None
            if math.isfinite(expected):
                if got is None or not math.isclose(got,expected,rel_tol=1e-14):
                    bad.append((fn.__name__,x,z,got,expected))
            elif got is not None: bad.append(('overflow',got))
print('10 cases; failures:',bad)
assert not bad
