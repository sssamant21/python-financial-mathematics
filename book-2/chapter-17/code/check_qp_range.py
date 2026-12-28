"""Independent rational oracle for Section 17.6 variance/gradient reports."""
from fractions import Fraction
import math
from section_17_06 import variance,gradient

def run():
    outcomes=[]
    def probe(label,fn):
        try:fn()
        except Exception as exc:
            outcomes.append(False);print('FAIL',label,type(exc).__name__,str(exc))
        else:
            outcomes.append(True);print('PASS',label)
    def value(kind,w,expected):
        out=kind(*w)
        assert out==expected,(out,expected)
    def reject(kind,w,field):
        try:kind(*w)
        except ValueError as exc:
            assert field in str(exc),str(exc)
        else:raise AssertionError('nonzero unreportable value accepted')
    def oracle(w):
        a,b=map(Fraction,w)
        # Independent exact decimal variance polynomial and its partials.
        return ((4*a*a+2*a*b+9*b*b)/100,
                ((8*a+2*b)/100,(2*a+18*b)/100))
    tiny=math.ulp(0.)
    y=4.5e154
    for pair in ((0.,0.),(.6,.4),(.5,.5),(-y/4,y),(2.0**510,-2.0**510),
                 (1e308,-4e307),(-1e308,4e307)):
        v,g=oracle(pair)
        try:vf=float(v)
        except OverflowError:
            probe('variance overflow '+repr(pair),lambda w=pair:reject(variance,w,'variance'))
        else:
            probe('variance value '+repr(pair),lambda w=pair,e=vf:value(variance,w,e))
        probe('gradient value '+repr(pair),lambda w=pair,e=tuple(map(float,g)):value(gradient,w,e))
    assert oracle((tiny,0.))[0]>0 and oracle((tiny,0.))[1][0]>0
    probe('tiny positive variance',lambda:reject(variance,(tiny,0.),'variance'))
    probe('tiny nonzero gradient',lambda:reject(gradient,(tiny,0.),'gradient'))
    # Exact cancellation of first component: (8*1+2*(-4))/100=0.
    probe('exact cancellation',lambda:value(gradient,(1.,-4.),(0.,float(Fraction(-70,100)))))
    print(sum(outcomes),'passed',len(outcomes)-sum(outcomes),'failed')
    if not all(outcomes):raise SystemExit(1)

if __name__=='__main__':run()
