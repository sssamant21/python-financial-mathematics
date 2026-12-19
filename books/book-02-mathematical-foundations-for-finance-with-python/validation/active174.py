"""The cap is within tolerance iff the represented gap is at most t."""
import math,runpy
from pathlib import Path
s=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_04.py'))
t=math.nextafter(1.,0); cut=2**-53
for u in (math.nextafter(cut,0),cut,math.nextafter(cut,1)):
    sol=dict(s['optimal_portfolio'](u),weights=(1.,0.),multipliers=(0.,0.,0.),**{'lambda':0.})
    r=s['kkt_report'](sol,t)
    assert r['inequalities'][2]==t
    print(u.hex(),r['active'],r['passes'],'expected cap within tolerance:',u>=cut)
    assert (2 in r['active'])==(u>=cut) and r['passes']==(u>=cut)
