"""Exact finite differences on the printed quadratic; compare emitted assessment."""
import json,subprocess,sys
from fractions import Fraction as F
from pathlib import Path
code=Path(__file__).resolve().parents[1]/'chapter-15/code'
r=json.loads(subprocess.check_output([sys.executable,'-B','section_15_10.py'],cwd=code))
def f(x,y): return (x+y)*(x+2*y)
def v(i,j): return f(1+i,2+j)
base=v(0,0)
gx,gy=F(v(1,0)-v(-1,0),2),F(v(0,1)-v(0,-1),2)
xx,yy=v(1,0)+v(-1,0)-2*base,v(0,1)+v(0,-1)-2*base
xy=v(1,1)-v(1,0)-v(0,1)+base
assert base==r['polynomial_base']==15 and [gx,gy]==r['polynomial_gradient']==[8,11]
assert [[xx,xy],[xy,yy]]==r['polynomial_hessian']==[[2,3],[3,4]]
assert xx*yy-xy**2==-1
dx,dy=F(1,10),F(-1,5)
linear=gx*dx+gy*dy
delta=v(dx,dy)-base
assert linear==F(-7,5) and delta-linear==F(3,100)
assert delta==F(-137,100)==F(str(r['polynomial_exact_change']))
print('Base, differential, Hessian, determinant, correction and exact change agree')
