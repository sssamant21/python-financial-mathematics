"""Reduced objective derivative (22x-16)/100; feasibility x<=cap."""
import runpy,math
from fractions import Fraction as Q
from pathlib import Path
s=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))
for cap in (Q(3,5),Q(8,11),Q(4,5)):
    x=min(cap,Q(8,11)); y=1-x
    mu=(16-22*x)/100
    sol=s['portfolio'](float(cap))
    r=s['kkt_report'](sol['weights'],sol['lambda'],sol['multipliers'],float(cap))
    for got,want in zip((*r['inequality_residuals'],*r['dual_multipliers'],*r['stationarity'],*r['complementarity'],r['equality_residual']),(-x,-y,x-cap,0,0,mu,0,0,0,0,0,0),strict=True):
        assert abs(got-float(want))<1e-15
    assert r['passes']
    print('Exact cap',cap,'signed cap residual',x-cap,'multiplier',mu,'represented-input report passed')
