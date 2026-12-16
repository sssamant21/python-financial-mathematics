"""Exactly dyadic controlling violations; other residuals strictly smaller."""
import runpy,math
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
for label,w,lam,m,u,key,i,threshold in [
 ('equality',(0,0),0,(0,0,0),1,'equality_residual',None,1.),
 ('cap',(.5,.5),-.1,(0,0,.05),.25,'inequality_residuals',2,.25),
 ('dual',(.5,.5),-.1,(-.25,0,-.2),.5,'dual_multipliers',0,.25),
 ('complementarity',(.5,.5),-.1,(.125,0,.175),.5,'complementarity',0,.0625),
 ('stationarity',(.5,.5),-.1,(0,0,.55),.5,'stationarity',0,.5)]:
    for tol,expected in [(math.nextafter(threshold,0),False),(threshold,True),(math.nextafter(threshold,math.inf),True)]:
        r=f(w,lam,m,u,tol); val=r[key] if i is None else r[key][i]
        assert abs(val)==threshold and r['passes']==expected,(label,tol,r)
    print(label,threshold,'rejected below; accepted at and above')
