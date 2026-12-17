from pathlib import Path
from math import nextafter
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# 3*(2-2^-52) exceeds 6-2^-50, but rounds down to that tolerance.
x=nextafter(2.,1); t=nextafter(6.,0)
for tol,expected in [(t,False),(6.,True)]:
    r=f((x,-1),0,(3,0,0),1,tol)
    assert r['complementarity'][0]==-t
    print(tol.hex(),r['passes'],'expected',expected)
    assert r['passes']==expected
