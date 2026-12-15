"""Probe either side of the central maximum, inside and outside gradient tolerance."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_07 import local_descent
lo,hi=F(0),F(1,10)
for _ in range(80):
    m=(lo+hi)/2
    if 20*m**3-20*m+1>0:lo=m
    else:hi=m
for sign in (-1,1):
    for distance,stop in [(F(1,10**10),True),(F(1,10**8),False)]:
        x=float(m+sign*distance)
        g=4*F(x)**3-4*F(x)+F(.2)
        assert (abs(g)<=F(1e-9))==stop and 12*x*x-4<0
        r=local_descent(x)
        assert r['status']=='gradient_tolerance'
        if stop: assert r['iterations']==0 and r['x']==x
        else: assert r['iterations']>0 and sign*r['x']>.9 and r['objective']<.3
print('Both sides: inner starts stopped in negative curvature; outer starts reached opposite wells')
