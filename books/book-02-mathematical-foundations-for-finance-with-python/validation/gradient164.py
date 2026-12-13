"""Recover derivatives via exact unit-step differences of the printed variance."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_04 import portfolio_gradient,portfolio_hessian
def v(x,y): return (4*x*x+2*x*y+9*y*y)/100
def grad(x,y):
    return ((v(x+1,y)-v(x-1,y))/2,(v(x,y+1)-v(x,y-1))/2)
for a,b in [(0.6,0.4),(1,-4),(-9,1),(2.**-1070,-2.**-1069),(1e308,-1e308)]:
    expected=tuple(map(float,grad(F(a),F(b))))
    assert portfolio_gradient(a,b)==expected,(a,b,portfolio_gradient(a,b),expected)
origin=grad(F(0),F(0))
for j,location in enumerate(((1,0),(0,1))):
    column=grad(*map(F,location))
    assert tuple(row[j] for row in portfolio_hessian())==tuple(float(a-b) for a,b in zip(column,origin))
print('Five exact gradient vectors and both Hessian columns passed')
