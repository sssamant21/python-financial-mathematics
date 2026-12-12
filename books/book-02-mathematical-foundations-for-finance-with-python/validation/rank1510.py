"""Exercises 32–40: exact quadratic differences and an outer-product Jacobian."""
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-15/code'))
import section_15_08 as iso
from section_15_05 import financial_jacobian,financial_outputs
def q(x,y): return (4*x*x+2*x*y+9*y*y)/100
x,y=F(3,5),F(2,5)
dx=(q(x+1,y)-q(x-1,y))/2
dy=(q(x,y+1)-q(x,y-1))/2
def close(a,b): assert math.isclose(a,float(b),rel_tol=3e-15),(a,b)
for a,b in zip(iso.portfolio_gradient(.6,.4),(dx,dy)): close(a,b)
close(iso.portfolio_variance(.6,.4),q(x,y))
close(iso.iso_variance_slope(.6,.4),-dx/dy)
close(iso.fully_invested_derivative(.6,.4),dx-dy)
assert [q(x+1,y)+q(x-1,y)-2*q(x,y),q(x+1,y+1)-q(x+1,y)-q(x,y+1)+q(x,y),q(x,y+1)+q(x,y-1)-2*q(x,y)]==[F(8,100),F(2,100),F(18,100)]
with localcontext() as c:
    c.prec=60
    # G depends only on u=rt; J = column dG/du times row (t,r).
    for row,k in zip(financial_jacobian(.05,2),(1,2)):
        scale=1000*(D('.1')*k).exp()
        for got,v in zip(row,(2,D('.05'))): close(got,scale*v)
assert financial_outputs(.05,2)==financial_outputs(.1,1)
print('Portfolio derivatives and rank-one factorization verified at reference inputs')
