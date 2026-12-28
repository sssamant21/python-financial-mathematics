"""Independent reference checks for Section 9.8."""
import math
from decimal import Decimal, localcontext
from typing import Callable
from section_9_06 import parallel_shock, spot_shock

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_9_08 import (
    finite,bp_to_decimal,parallel_report,spot_scenario,validate_flows)

def close(a: float, b: float, rel_tol: float=1e-9, abs_tol: float=1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    close(bp_to_decimal(25),0.0025)
    close(bp_to_decimal(-50),-0.005)
    flows=[(100,1),(1100,2)]
    report=parallel_report(flows,0.04,[-100,-50,0,50,100],0.25)
    v1,v2=100*math.exp(-0.04),1100*math.exp(-0.08)
    value=v1+v2
    close(report["baseline_value"],value)
    close(report["first_derivative"],-v1-2*v2)
    close(report["second_derivative"],v1+4*v2)
    assert len(report["scenarios"])==5
    for row in report["scenarios"]:
        h=row["shock_decimal"]
        exact=v1*math.expm1(-h)+v2*math.expm1(-2*h)
        linear=(-v1-2*v2)*h
        quadratic=linear+0.5*(v1+4*v2)*h*h
        close(row["exact_change"],exact)
        close(row["linear_change"],linear)
        close(row["quadratic_change"],quadratic)
        close(row["exact_value"],value+exact)
        assert abs(row["quadratic_error"])<=abs(row["linear_error"])+1e-10
        assert row["quadratic_within_tolerance"]==(abs(row["quadratic_error"])<=0.25)
        if h>0:
            assert exact<0
        if h<0:
            assert exact>0
        if h==0:
            close(exact,0)
            close(row["linear_change"],0)
            close(row["quadratic_change"],0)
    spot=spot_scenario(flows,[0.035,0.04],[10,-20])
    expected=100*math.exp(-0.035)*math.expm1(-0.001)+1100*math.exp(-0.08)*math.expm1(0.004)
    close(spot["exact_change"],expected)
    rejects(ValueError,validate_flows,[])
    rejects(ValueError,parallel_report,flows,0.04,[0],-0.1)
    rejects(ValueError,spot_scenario,flows,[0.04],[10,20])
    rejects(ValueError,spot_scenario,flows,[0.04,0.04],[10])
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("inf"),"value")
    # Reprice each payment independently, using 110-digit decimal arithmetic.
    with localcontext() as ctx:
        ctx.prec = 110
        for rate in (-.02, 0., .04):
            grid = [-100, -50, -1, 0, 1, 50, 100]
            rows = parallel_report(iter(flows),rate,iter(grid),.01)["scenarios"]
            assert [item["shock_bp"] for item in rows] == grid
            for item in rows:
                bp = item["shock_bp"]
                bump = bp/10000
                old = parallel_shock(flows,rate,bump)
                assert old["exact_change"] == item["exact_change"]
                assert old["linear_change"] == item["linear_change"]
                assert old["quadratic_change"] == item["quadratic_change"]
                for rates, shocks in (([rate,rate],[bp,bp]), ([rate,.035],[bp,-bp/2])):
                    rep = spot_scenario(iter(flows),iter(rates),iter(shocks))
                    ref = spot_shock(flows,rates,[b/10000 for b in shocks])
                    assert rep["exact_change"] == ref["exact_change"]
                    assert rep["linear_change"] == ref["linear_change"]
                    base = end = first = correction = Decimal(0)
                    for (c,t),z,b in zip(flows,rates,shocks):
                        v = c*(-Decimal(z)*t).exp()
                        x = -Decimal(b/10000)*t
                        base += v
                        end += v*x.exp()
                        first += v*x
                        correction += v*x*x/2
                    exact_d = end-base
                    second = first+correction
                    assert rep["baseline_value"] == float(base)
                    assert rep["exact_change"] == float(exact_d)
                    assert rep["linear_change"] == float(first)
                    assert rep["quadratic_change"] == float(second)
                    assert rep["linear_error"] == float(exact_d-first)
                    assert rep["quadratic_error"] == float(exact_d-second)
                    assert rep["absolute_linear_error"] == float(abs(exact_d-first))
                    assert rep["absolute_quadratic_error"] == float(abs(exact_d-second))
                    if shocks == [bp,bp] and rates == [rate,rate]:
                        assert item["exact_value"] == float(end)
                        assert item["linear_value"] == float(base+first)
                        assert item["quadratic_value"] == float(base+second)
                        assert item["linear_within_tolerance"] == (abs(float(exact_d-first)) <= .01)
                        assert item["quadratic_within_tolerance"] == (abs(float(exact_d-second)) <= .01)
    sample = parallel_report(flows,.04,[50])["scenarios"][0]
    assert "linear_within_tolerance" not in sample and "quadratic_within_tolerance" not in sample
    limit = sample["absolute_linear_error"]
    for threshold, passed in ((limit,True),(math.nextafter(limit,0.),False)):
        test = parallel_report(flows,.04,[50],threshold)["scenarios"][0]
        assert test["linear_within_tolerance"] is passed
    assert parallel_report([(100,0)],.04,[100],0)["scenarios"][0]["exact_change"] == 0
    print("PASS: Section 9.8 reference checks")

if __name__=="__main__":
    run()
