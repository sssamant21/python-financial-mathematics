"""Exact dyadic directional derivatives of q(x,y)=2x²-6xy-y²."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_03 import quadratic_form
A=((2,-3),(-3,-1))
for x,y in [(2,-1),(-.5,1.5)]:
    r=quadratic_form(A,(x,y))
    for u,v in [(1,-2),(-.5,1),(1,0),(0,1)]:
        # Expand the scalar polynomial at (x+t*u,y+t*v).
        first=4*x*u-6*(x*v+y*u)-2*y*v
        second=4*u*u-12*u*v-2*v*v
        g,h=r["gradient"],r["hessian"]
        assert g[0]*u+g[1]*v==first
        assert u*(h[0][0]*u+h[0][1]*v)+v*(h[1][0]*u+h[1][1]*v)==second
        t=.25
        plus=quadratic_form(A,(x+t*u,y+t*v))["quadratic_value"]
        minus=quadratic_form(A,(x-t*u,y-t*v))["quadratic_value"]
        assert (plus-minus)/(2*t)==first
        assert (plus+minus-2*r["quadratic_value"])/(t*t)==second
print("Eight dyadic point/direction pairs matched polynomial coefficients and centered differences")
