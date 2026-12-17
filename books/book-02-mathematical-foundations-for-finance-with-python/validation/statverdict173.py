from math import nextafter,inf
from fractions import Fraction as Q
from pathlib import Path
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# At equal weights gradient component one is 1/20. Decimal-looking
# multipliers are represented binary64 inputs, not exact tenths.
q=Q(1,20)+Q(-.1)+Q(.55)
assert Q(.5)<q<Q(nextafter(.5,inf))
for t in (.5,nextafter(.5,inf)):
    r=f((.5,.5),-.1,(0,0,.55),.5,t)
    print('display',r['stationarity'][0],'exact',q,'tolerance',t,'pass',r['passes'])
    assert r['stationarity'][0]==.5 and r['passes']==(q<=t)
