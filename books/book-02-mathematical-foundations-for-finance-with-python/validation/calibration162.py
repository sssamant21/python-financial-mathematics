"""Compare both sections with the exact affine residual at represented rates."""
import math,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
import section_16_01 as a, section_16_02 as b
for target in (999.,1000.,1100.,math.nextafter(1000.,math.inf)):
    optimum=float((F(target)-1000)/2000)
    assert a.analytic_minimizer(target)==b.financial_optimum(target)==optimum
    for r in (math.nextafter(optimum,-math.inf),optimum,math.nextafter(optimum,math.inf)):
        e=F(1000)+2000*F(r)-F(target)
        for f,g,expected in ((a.loss,b.financial_loss,e**2),(a.gradient,b.financial_gradient,4000*e)):
            assert f(r,target)==g(r,target)==float(expected),(r,target,g(r,target),float(expected))
print('Four optima and 12 rate/target loss-gradient pairs reconciled')
