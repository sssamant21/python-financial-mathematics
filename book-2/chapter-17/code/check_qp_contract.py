"""Scoped QP diagnostic contract and cap-boundary checks."""
from copy import deepcopy
from fractions import Fraction
import math
from section_17_06 import solve,kkt_report

def run():
    bad=[]
    base=solve(.6)
    def probe(label, fn):
        try:
            fn()
            print('PASS',label)
        except Exception as exc:
            bad.append(label)
            print('FAIL',label,type(exc).__name__,str(exc))
    def rejects(field,value,kind):
        s=deepcopy(base);s[field]=value
        try:kkt_report(s)
        except kind:return
        raise AssertionError('expected '+kind.__name__)
    for field,value,kind in (
        ('weights',[.6],ValueError),('weights',{'x':.6,'y':.4},ValueError),
        ('weights',[True,0],TypeError),('weights',[.6,math.inf],ValueError),
        ('multipliers',[0.,0.,.028,4.],ValueError),
        ('multipliers',[0.,0.],ValueError),
        ('multipliers',[False,0.,.028],TypeError),
        ('multipliers',[0.,0.,math.nan],ValueError),
        ('lambda',True,TypeError),('lambda',math.inf,ValueError),
        ('cap',True,TypeError),('cap',1.1,ValueError),('cap',math.inf,ValueError),
    ):
        probe(str((field,value)),lambda f=field,v=value,k=kind:rejects(f,v,k))
    def equality():
        s=dict(base,weights=(.5,math.nextafter(.5,1.)))
        expected=Fraction(s['weights'][0])+Fraction(s['weights'][1])-1
        assert expected==Fraction(1,2**53)
        report=kkt_report(s,0)
        assert report['equality_residual']==float(expected), report
        assert not report['passes']
    probe('represented equality residual',equality)
    def product_underflow():
        s=dict(solve(.5),multipliers=(math.ulp(0.),0.,0.))
        try:kkt_report(s)
        except ValueError as exc:
            assert 'complementarity' in str(exc);return
        raise AssertionError('nonzero product disappeared')
    probe('nonzero complementarity underflow',product_underflow)
    def stationarity_underflow():
        s=dict(base,weights=(math.ulp(0.),0.),multipliers=(0.,0.,0.),**{'lambda':0.})
        try:kkt_report(s)
        except ValueError as exc:
            assert 'stationarity' in str(exc);return
        raise AssertionError('nonzero stationarity disappeared')
    probe('nonzero stationarity underflow',stationarity_underflow)
    for cap in (0.,.5,.6,math.nextafter(8/11,0.),8/11,math.nextafter(8/11,1.),1.):
        def cap_boundary(cap=cap):
            x=min(Fraction(cap),Fraction(8,11))
            s=solve(cap)
            assert s['weights']==(float(x),float(1-x)),s
            assert s['lambda']==float((8*x-9)/50),s
            assert s['multipliers']==(0.,0.,float(max(Fraction(0),(8-11*x)/50))),s
            expected=(11*x*x-16*x+9)/100
            assert math.isclose(s['variance'],float(expected),rel_tol=1e-14)
            assert kkt_report(s)['passes'],s
        probe('cap '+repr(cap),cap_boundary)
    # Valid but nonstationary candidate, with exact positive variance improvement.
    s=dict(solve(.6),weights=(.5,.5))
    probe('valid suboptimal candidate rejected',lambda: assert_not_pass(s))
    print(len(bad),'failed')
    if bad: raise SystemExit(1)

def assert_not_pass(s):
    assert not kkt_report(s)['passes']

if __name__=='__main__':run()
