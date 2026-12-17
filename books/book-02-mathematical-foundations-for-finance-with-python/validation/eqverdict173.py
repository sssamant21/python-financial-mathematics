from pathlib import Path
from math import nextafter,inf
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# Residual magnitude is 1+2^-54, rounded to 1 for display in both cases.
for w in ((2,2**-54),(0,-2**-54)):
    for tol in (1.,nextafter(1.,inf)):
        r=f(w,0,(0,0,0),1,tol)
        print(w,tol,r['equality_residual'],r['passes'])
        assert abs(r['equality_residual'])==1 and r['passes']==(tol>1)
