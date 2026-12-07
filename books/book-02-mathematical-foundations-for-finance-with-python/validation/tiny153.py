from decimal import Decimal as D, localcontext
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_03 as lab
with localcontext() as ctx:
    ctx.prec=100
    for h in (1e-20,-1e-20,1e-10,-1e-10):
        for dp,dr,dt in [(h,0,0),(0,h,0),(0,0,h),(h,h,h)]:
            p,r,t=D(1000),D(.05),D(2)
            want=float((p+D(dp))*((r+D(dr))*(t+D(dt))).exp()-p*(r*t).exp())
            got=lab.scenario_change(1000,.05,2,dp,dr,dt)
            assert math.isclose(got,want,rel_tol=1e-13),(got,want)
print('16 signed tiny shocks passed')
