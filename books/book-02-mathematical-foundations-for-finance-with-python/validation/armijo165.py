"""At x=0 the gradient is one and a unit step gives exactly 1/2 decrease."""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_05 import armijo_step
for offset in (0.,2.**52):
    def f(x): return offset+(x+x*x/2)
    for c in (.5,math.nextafter(.5,0.),math.nextafter(.5,1.)):
        r=armijo_step(0,f,lambda x:1+x,c=c,max_backtracks=0)
        expected='accepted' if c<=.5 else 'line_search_failed'
        assert r['status']==expected,(offset,c,r,expected)
print('Six Armijo boundary decisions passed, with and without objective offset')
