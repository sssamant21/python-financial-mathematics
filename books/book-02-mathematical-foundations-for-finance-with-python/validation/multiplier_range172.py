"""Exact section equations on equal weights: g1=a/10, g2=a/5."""
import runpy,sys,math
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/"chapter-17/code/section_17_02.py"))["residuals"]
for sign in (-1,1):
    for exponent in (-1000,0,1018):
        u=sign*2.0**exponent
        for i,lam in enumerate((-u,-2*u)):
            for l in (lam,math.nextafter(lam,0)):
                got=f(10*u,10*u,l,20*u)["stationarity"][i]
                assert got==l-lam
    M=sign*sys.float_info.max
    # Feasibility cancels; first gradient is .06M, same sign as multiplier.
    try: f(M,-M,M,0)
    except ValueError as exc: assert "stationarity1" in str(exc)
    else: raise AssertionError("overflow accepted")
print("24 exact/adjacent multiplier cases and both signed stationarity overflows passed.")
