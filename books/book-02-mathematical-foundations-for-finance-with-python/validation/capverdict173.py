import math,runpy
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# At w1=1, exact cap excess exceeds 1-2^-53 iff cap < 2^-53.
t=math.nextafter(1.,0);cut=2**-53
for u in (cut,math.nextafter(cut,1),math.nextafter(cut,0)):
    r=f((1,0),0,(0,0,0),u,t)
    assert r['inequality_residuals'][2]==t
    print(u.hex(),r['passes'],'expected',u>=cut)
    assert r['passes']==(u>=cut)
