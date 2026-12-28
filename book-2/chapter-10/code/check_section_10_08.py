"""Independent reference checks for Section 10.8."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from section_10_08 import (
    finite,continuous_pv,schedule_pv,equal_payment_pv,timing_ratio,comparison,applied_assessment)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, rel_tol: float = 1e-10, abs_tol: float = 1e-9) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_continuous_complete_scale() -> None:
    import section_10_08 as lab
    from unittest.mock import patch
    with localcontext() as ctx:
        ctx.prec=1800
        expected=float(Decimal.from_float(1e308)*(1-(-Decimal(2)).exp()))
        growth=float(Decimal.from_float(1e-308)*((Decimal(710)).exp()-1))
    assert continuous_pv(1e308,1.,2.)==expected
    assert continuous_pv(-1e308,1.,2.)==-expected
    assert continuous_pv(1e308,1e308,1e308)==1.
    assert continuous_pv(1e-308,-1.,710.)==growth
    assert continuous_pv(0.,-1e308,1e308)==0.
    assert continuous_pv(1e-308,1e308,1.)==0.  # Declared final-underflow policy.
    from section_10_05 import constant_pv
    with patch.object(lab,"constant_pv",wraps=constant_pv) as shared:
        continuous_pv(1200.,.06,2.)
        shared.assert_called_once_with(1200.,.06,2.)


def check_equal_payment_complete_scale() -> None:
    import section_10_08 as lab
    with localcontext() as ctx:
        ctx.prec=1800
        c=Decimal.from_float(1e308)
        expected=float(c*((-Decimal(1)).exp()+(-Decimal(2)).exp()))
    assert equal_payment_pv(1e308,1.,2.,2,"end")==expected
    assert equal_payment_pv(1.,1e308,1e308,2,"begin")==5e307
    assert equal_payment_pv(1.,1e308,1e308,2,"end")==0.
    with localcontext() as ctx:
        ctx.prec=1800
        immediate=float(Decimal.from_float(1e-308)*Decimal.from_float(1e308))
    assert equal_payment_pv(1e-308,-1e308,1e308,1,"begin")==immediate
    for timing in ("begin","mid","end"):
        rejects(ValueError,equal_payment_pv,1e308,0.,2.,2,timing)
        close(equal_payment_pv(1200.,.06,2.,10**400,timing),continuous_pv(1200.,.06,2.))
        rejects(ValueError,equal_payment_pv,1.,.1,1.,1<<4096,timing)


def check_schedule_complete_scale() -> None:
    import itertools
    assert schedule_pv([(0.,1e308),(1.,1e308),(2.,-1e308),(3.,-1e308),(4.,3.)],0.)==3.
    assert schedule_pv([(10001.,1e308),(10001.,-1e308),(0.,3.)],-1.)==3.
    with localcontext() as ctx:
        ctx.prec=2200
        expected=float(Decimal.from_float(1e-308)*Decimal(710).exp())
    assert schedule_pv([(710.,1e-308)],-1.)==expected
    assert schedule_pv([(1e308,0.)],-1e308)==0.
    assert schedule_pv([(0.,1e308),(math.ulp(0.),-1e308)],1e-308)==math.ulp(0.)
    assert schedule_pv([(1.,math.ulp(0.))],1.)==0.
    rejects(ValueError,schedule_pv,[(0.,1e308),(0.,1e308)],0.)
    rejects(ValueError,schedule_pv,[(10001.,1.),(-1.,1.)],-1.)
    rejects(ValueError,schedule_pv,itertools.repeat((0.,1.)),0.)


def check_ratio_complete_range_and_report() -> None:
    for rate in (710.,1500.):
        with localcontext() as ctx:
            ctx.prec=2200
            expected=float(Decimal.from_float(rate)/(Decimal.from_float(rate).exp()-1)*((Decimal.from_float(rate)/2).exp()))
        assert timing_ratio(rate,1.,1,"mid")==expected
    assert timing_ratio(1e308,1.,1,"begin")==1e308
    assert timing_ratio(-1e308,1.,1,"end")==1e308
    assert timing_ratio(1e308,1e308,1,"end")==0.
    rejects(ValueError,timing_ratio,1e308,1e308,1,"begin")
    for timing in ("begin","mid","end"):
        assert timing_ratio(.06,2.,10**400,timing)==1.
        rejects(ValueError,timing_ratio,.1,1.,1<<4096,timing)
    rejects(ValueError,comparison,1e308,1.,2.)


def check_assessment() -> None:
    cases = applied_assessment()
    assert [case["rate"] for case in cases] == [0.06, 0.0, -0.02]
    with localcontext() as ctx:
        ctx.prec = 90
        for case in cases:
            assert case["status"] == "Draft"
            assert case["payment_rate"] == 1200 and case["horizon"] == 2
            r = Decimal.from_float(case["rate"])
            reference = 1200*(1-(-2*r).exp())/r if r else Decimal(2400)
            report = case["report"]
            assert report["continuous_pv"] == float(reference)
            assert [row["n"] for row in report["scenarios"]] == [2, 8, 24, 730]
            for row in report["scenarios"]:
                n = int(row["n"])
                assert row["payment_amount"] == 2400/n and row["nominal_total"] == 2400
                for j, timing in enumerate(("begin", "mid", "end")):
                    # Actual dates in years are (2i+j)/n over this two-year horizon.
                    pv = sum(((-r*(2*i+j)/n).exp() for i in range(n)), Decimal(0))*2400/n
                    assert row[timing+"_pv"] == float(pv)
                    delta = pv-reference
                    close(row[timing+"_difference"], float(delta), 0, 1e-12)
                    close(row[timing+"_absolute_difference"], float(abs(delta)), 0, 1e-12)
                    close(row[timing+"_relative_difference"], float(delta/reference), 0, 5e-16)
                    assert timing_ratio(float(r), 2, n, timing) == float(pv/reference)
                if r:
                    assert row["mid_pv"] < float(reference) < max(row["begin_pv"], row["end_pv"])
    for timing in ("begin", "mid", "end"):
        assert equal_payment_pv(10, 0.1, 0, 4, timing) == 0
        assert timing_ratio(0.1, 0, 4, timing) == 1
        for rate in (-0.06, 0.06):
            assert equal_payment_pv(-10, rate, 2, 4, timing) == -equal_payment_pv(10, rate, 2, 4, timing)
            errors = [abs(timing_ratio(rate, 2, n, timing)-1) for n in (64, 128)]
            close(errors[0]/errors[1], 4 if timing == "mid" else 2, 0.001)
    dates = [(i/2, 500.0) for i in range(1, 5)]
    assert schedule_pv(dates, 0.06) == equal_payment_pv(1000, 0.06, 2, 4)


def run() -> None:
    check_assessment()
    check_ratio_complete_range_and_report()
    check_schedule_complete_scale()
    check_equal_payment_complete_scale()
    check_continuous_complete_scale()
    c,T=1200,2
    close(continuous_pv(c,0,T),2400)
    close(schedule_pv([(0,100),(1,100)],0),200)
    close(schedule_pv([(0,100),(1,100)],math.log(2)),150)
    for rate in (-0.02,0,0.06):
        continuous=continuous_pv(c,rate,T)
        for n in (2,8,24,730):
            for timing in ("begin","mid","end"):
                exact=equal_payment_pv(c,rate,T,n,timing)
                offset={"begin":0,"mid":0.5,"end":1}[timing]
                explicit=math.fsum((c*T/n)*math.exp(-rate*(i+offset)*T/n)
                                   for i in range(n))
                close(exact,explicit)
                close(exact,continuous*timing_ratio(rate,T,n,timing))
            start=equal_payment_pv(c,rate,T,n,"begin")
            middle=equal_payment_pv(c,rate,T,n,"mid")
            end=equal_payment_pv(c,rate,T,n,"end")
            if rate>0:
                assert start>middle>end
            elif rate<0:
                assert start<middle<end
            else:
                close(start,middle)
                close(middle,end)
        for timing in ("begin","mid","end"):
            assert abs(equal_payment_pv(c,rate,T,730,timing)-continuous)<abs(
                equal_payment_pv(c,rate,T,2,timing)-continuous)+1e-9
    close(equal_payment_pv(1000,0,2,4),2000)
    close(equal_payment_pv(0,0.06,2,4),0)
    rejects(ValueError,equal_payment_pv,1000,0.06,2,0)
    rejects(ValueError,equal_payment_pv,1000,0.06,2,2,"other")
    rejects(ValueError,continuous_pv,1000,0.06,-1)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    report=comparison()
    assert len(report["scenarios"])==4 and report["runtime_certified"] is False
    print("PASS: Section 10.8 independent reference checks")

if __name__=="__main__":
    run()
