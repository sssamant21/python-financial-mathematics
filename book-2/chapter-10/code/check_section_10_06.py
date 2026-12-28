"""Independent mathematical reference checks for Section 10.6."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_10_06 import (
    finite,finite_horizon_pv,perpetuity_pv,tail_value,
    horizon_for_tail_fraction,p_integral_from_one,assessment)

def close(a: float,b: float,rel_tol: float=1e-10,abs_tol: float=1e-9) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[...,object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(perpetuity_pv(1200,0,0.06),20000)
    close(perpetuity_pv(1000,0.02,0.05),1000/0.03)
    close(perpetuity_pv(0,0.05,0.05),0)
    for growth in (0,0.02,0.04,0.049):
        for T in (0,1,10,100):
            finite_value=finite_horizon_pv(1000,growth,0.05,T)
            remainder=tail_value(1000,growth,0.05,T)
            close(finite_value+remainder,perpetuity_pv(1000,growth,0.05))
            assert remainder>=0
    close(finite_horizon_pv(1000,0.05,0.05,10),10000)
    close(finite_horizon_pv(0,0.1,0.01,10),0)
    close(horizon_for_tail_fraction(0.02,0.05,0.01),math.log(100)/0.03)
    close(p_integral_from_one(2),1)
    close(p_integral_from_one(3),0.5)
    rejects(ValueError,perpetuity_pv,1000,0.05,0.05)
    rejects(ValueError,perpetuity_pv,1000,0.06,0.05)
    rejects(ValueError,tail_value,1000,0.06,0.05,10)
    rejects(ValueError,horizon_for_tail_fraction,0.02,0.05,1)
    rejects(ValueError,p_integral_from_one,1)
    rejects(ValueError,finite_horizon_pv,1000,0,0.05,-1)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    assert perpetuity_pv(0,1e308,-1e308)==0
    assert perpetuity_pv(0,-1e308,1e308)==0
    assert perpetuity_pv(1,-1e308,1e308)==5e-309
    assert perpetuity_pv(1e308,-1e308,1e308)==0.5
    assert perpetuity_pv(-1e308,-1e308,1e308)==-0.5
    assert perpetuity_pv(1,-1e-16,1)==0.9999999999999999
    assert perpetuity_pv(1e308,-1e-16,1)==9.999999999999998e307
    assert finite_horizon_pv(0,1e308,-1e308,1)==0
    assert finite_horizon_pv(1,1e308,-1e308,0)==0
    close(finite_horizon_pv(1e-300,1,0,1000),1.970071114017047e134,rel_tol=1e-14,abs_tol=0)
    assert finite_horizon_pv(math.ulp(0.),1,0,745)>0
    assert finite_horizon_pv(1e308,-1e308,1e308,1)==0.5
    assert finite_horizon_pv(1e308,0,1e308,1e308)==1
    assert finite_horizon_pv(1,0,1e-300,1e-300)==1e-300
    rejects(ValueError,finite_horizon_pv,1,1,0,1000)
    assert tail_value(0,1e308,-1e308,1)==0
    assert tail_value(0,-1e308,1e308,1)==0
    assert tail_value(1e308,-1e308,1e308,0)==0.5
    assert tail_value(1e308,-1e308,1e308,1)==0
    close(tail_value(1e308,0,.5,2),7.357588823428846e+307,rel_tol=1e-14,abs_tol=0)
    close(tail_value(-1e308,0,.5,2),-7.357588823428846e+307,rel_tol=1e-14,abs_tol=0)
    close(tail_value(1e308,0,1,1000),5.075958897549457e-127,rel_tol=1e-14,abs_tol=0)
    close(tail_value(1,-1e-16,1,700),9.85967654375908e-305,rel_tol=1e-14,abs_tol=0)
    assert horizon_for_tail_fraction(.02,.05,.01)==153.50567286626972
    assert horizon_for_tail_fraction(0,.05,.05)==59.91464547107982
    assert horizon_for_tail_fraction(0,1,math.nextafter(1,0))==1.1102230246251568e-16
    assert horizon_for_tail_fraction(0,1,math.ulp(0.))==744.4400719213813
    assert horizon_for_tail_fraction(0,1e308,.01)==4.605170185988092e-308
    assert horizon_for_tail_fraction(-1e308,1e308,.01)==2.302585092994046e-308
    assert horizon_for_tail_fraction(-1e308,1e308,math.nextafter(1,0))==math.ulp(0.)
    assert p_integral_from_one(2**54+4)==5.551115123125782e-17
    report=assessment()
    assert len(report["scenarios"])==5
    assert not report["scenarios"][-1]["converges"]
    assert report["runtime_certified"] is False
    assert report["independent_review_completed"] is False
    assert [row["growth"] for row in report["scenarios"]] == [0,.02,.04,.049,.05]
    with localcontext() as ctx:
        ctx.prec = 110
        for g in (0.,.02,.04,.049,.05,.06):
            decay = Decimal(.05)-Decimal(g)
            for amount in (-1000,1000):
                for years in (0,10,30,100):
                    factor = (-decay*years).exp()
                    expected = amount*(1-factor)/decay if decay else Decimal(amount*years)
                    assert finite_horizon_pv(amount,g,.05,years) == float(expected)
                    if decay > 0:
                        assert tail_value(amount,g,.05,years) == float(amount*factor/decay)
                    else:
                        rejects(ValueError,tail_value,amount,g,.05,years)
                if decay > 0:
                    assert perpetuity_pv(amount,g,.05) == float(Decimal(amount)/decay)
                else:
                    rejects(ValueError,perpetuity_pv,amount,g,.05)
            if decay > 0:
                for fraction in (.01,.05,.5):
                    duration = horizon_for_tail_fraction(g,.05,fraction)
                    previous = math.nextafter(duration,0.)
                    assert (-decay*Decimal(duration)).exp() <= Decimal(fraction)
                    assert (-decay*Decimal(previous)).exp() > Decimal(fraction)
        for spread,limit,low,high in (("0.03","0.01","153.5","153.51"),("0.05","0.05","59.91","59.92")):
            assert (-Decimal(spread)*Decimal(low)).exp() > Decimal(limit)
            assert (-Decimal(spread)*Decimal(high)).exp() <= Decimal(limit)
    print("PASS: Section 10.6 independent reference checks")

if __name__=="__main__":
    run()
