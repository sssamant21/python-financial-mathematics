from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import math,re,sys
chapter=Path(__file__).resolve().parents[2]/"chapter-21"
sys.path.insert(0,str(chapter/"code"))
from section_21_06 import diagnostics
from section_21_03 import present_value
p=next(chapter.glob("21.10-*.md")).read_text()
s=next((chapter/"solutions").glob("21.10-*.md")).read_text()
def ids(text): return [int(n) for n in re.findall(r"^(\d+)\. ",text,re.M)]
assert ids(p.split("## Twelve-step")[0])==ids(s)==list(range(1,59))
assert ids(p.split("## Twelve-step")[1])==list(range(1,13))
# Independent binary64 ratios: 1.2 is below 6/5, -0.2 below -1/5.
res=F(*float(1.2).as_integer_ratio())+F(*float(-.2).as_integer_ratio())-1
assert res==-F(1,2**54) and diagnostics(1.2,-.2)["equality_residual"]==res
assert diagnostics(1.2,-.2)["long_only_violation"]==.2
with localcontext() as ctx:
    ctx.prec=60
    wrong=float(D(125)*D("-.25").exp())
assert present_value([(125,1)],.25,"effective_annual")==100
assert math.isclose(present_value([(125,1)],.25,"continuous"),wrong,abs_tol=1e-13,rel_tol=0)
assert "2^{-54}" in s.split("36. ")[1].split("\n")[0], "answer 36 omits the code's represented residual"
print("58 paired numbers; 12 lab steps; Q36 exact-decimal zero vs binary64 -2^-54; Q56 effective 100 vs continuous",wrong)
