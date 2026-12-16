from pathlib import Path
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# Integer weights chosen so each targeted gradient is an integer: 0 or +/-1.
for k in (5,-5):
    for w,i,lam in [((-9*k,k),1,0),((50-9*k,k),1,-1),((k,50-4*k),0,-1)]:
        got=f(w,lam,(0,0,0),1,0)['stationarity'][i]
        print(w,i,got,'expected 0')
        assert got==0
