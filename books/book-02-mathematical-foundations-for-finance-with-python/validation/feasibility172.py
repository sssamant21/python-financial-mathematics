"""Powers-of-two cancellation and range oracles for the source residual."""
import math, runpy, sys
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/"chapter-17/code/section_17_02.py"))["residuals"]
M=sys.float_info.max
bad=[]
for s in (-1,1):
    for a,c,b,want in [(2,math.nextafter(-1,0),1,2**-53),(M,M,M,M),(1,-1,0,0)]:
        try: got=f(s*a,s*c,0,s*b)["feasibility"]
        except ValueError as exc: got=str(exc)
        print((s*a,s*c,s*b),got,"expected",s*want)
        if got!=s*want: bad.append(got)
    try: f(s*M,s*M,0,0)
    except ValueError as exc: assert "feasibility" in str(exc)
    else: bad.append("unrepresentable sum accepted")
assert not bad,bad
