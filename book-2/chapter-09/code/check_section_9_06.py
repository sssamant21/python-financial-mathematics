"""Independent reference checks for Section 9.6."""
import math
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from section_9_05 import portfolio_report

if not __debug__:
    raise RuntimeError("Run checks without optimization")

from section_9_06 import (
    finite, validate_flows, portfolio_sensitivity, parallel_shock,
    spot_curve_sensitivity, spot_shock)

def close(a: float, b: float, rel_tol: float = 1e-8, abs_tol: float = 1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    for rate in (-0.02,0,0.04,0.1):
        model=portfolio_sensitivity([(10000,5)],rate)
        v=10000*math.exp(-5*rate)
        close(model["value"],v)
        close(model["first"],-5*v)
        close(model["second"],25*v)
        close(model["duration"],5)
        close(model["convexity"],25)
        close(model["cash_flow_derivatives"][0],math.exp(-5*rate))
        for h in (-0.01,-0.001,0.001,0.01):
            report=parallel_shock([(10000,5)],rate,h)
            close(report["exact_change"],v*math.expm1(-5*h))
            assert abs(report["quadratic_error"])<abs(report["linear_error"])
    flows=[(100,1),(1100,2)]
    m=portfolio_sensitivity(flows,0.04)
    v1,v2=100*math.exp(-0.04),1100*math.exp(-0.08)
    close(m["value"],v1+v2)
    close(m["duration"],(v1+2*v2)/(v1+v2))
    close(m["convexity"],(v1+4*v2)/(v1+v2))
    assert m["convexity"]>=m["duration"]**2
    close(sum(m["value_weights"]),1)
    spot=spot_curve_sensitivity(flows,[0.035,0.04])
    close(spot["value"],100*math.exp(-0.035)+1100*math.exp(-0.08))
    close(spot["spot_derivatives"][0],-100*math.exp(-0.035))
    close(spot["spot_derivatives"][1],-2200*math.exp(-0.08))
    bumps=[0.001,-0.002]
    change=spot_shock(flows,[0.035,0.04],bumps)
    exact=(100*math.exp(-0.035)*math.expm1(-0.001)
           +1100*math.exp(-0.08)*math.expm1(0.004))
    close(change["exact_change"],exact)
    close(change["linear_change"],sum(d*h for d,h in zip(spot["spot_derivatives"],bumps)))
    rejects(ValueError,validate_flows,[])
    rejects(ValueError,portfolio_sensitivity,[(0,5)],0.04)
    rejects(ValueError,portfolio_sensitivity,[(100,-1)],0.04)
    rejects(ValueError,spot_curve_sensitivity,flows,[0.04])
    rejects(ValueError,spot_shock,flows,[0.04,0.04],[0.001])
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    # Exercise 7 uses decimal annual rates.
    basis_points = 25/10000
    assert basis_points == .0025
    assert parallel_shock([(8000,4)], 0, basis_points)["linear_change"] == -80
    immediate = portfolio_sensitivity([(100,0),(200,0)], .04)
    assert immediate["first"] == immediate["second"] == 0
    assert immediate["duration"] == immediate["convexity"] == 0
    # Independently differentiate the two-payment model by centered sampling.
    def value(r: float) -> float:
        return 100/math.exp(r) + 1100/math.exp(2*r)
    for step in (.001, .0005, .00025):
        plus, minus = value(.04+step), value(.04-step)
        close((plus-minus)/(2*step), m["first"], 1e-6, 0)
        close((plus-2*value(.04)+minus)/step**2, m["second"], 1e-6, 0)
        for i in range(2):
            rates = [.035,.04]
            rates[i] += step
            above = 100/math.exp(rates[0])+1100/math.exp(2*rates[1])
            rates[i] -= 2*step
            below = 100/math.exp(rates[0])+1100/math.exp(2*rates[1])
            close((above-below)/(2*step), spot["spot_derivatives"][i], 1e-6, 0)
    with localcontext(Context(prec=110)):
        for r in (-.02, 0., .04):
            for h in (-.005, .005):
                old = portfolio_report(flows, r, h)
                flat = parallel_shock(flows, r, h)
                uniform = spot_shock(flows, [r,r], [h,h])
                assert flat["exact_change"] == old["exact_change"] == uniform["exact_change"]
                assert flat["linear_change"] == old["linear_change"] == uniform["linear_change"]
                assert flat["quadratic_change"] == old["quadratic_change"]
            for z in (-.01, .035, .06):
                curve = spot_curve_sensitivity(flows, [z,r])
                a = 100/Decimal(z).exp()
                b = 1100/(2*Decimal(r)).exp()
                for actual, target in zip([curve["value"], *curve["spot_derivatives"], curve["parallel_first"]],
                                          [a+b, -a, -2*b, -a-2*b], strict=True):
                    close(actual, float(target), 2e-15, 0)
                for u,w in ((.001,-.002),(-.002,.001),(.0001,0.),(0.,-.0001)):
                    scenario = spot_shock(flows, [z,r], [u,w])
                    end = 100/(Decimal(z)+Decimal(u)).exp()+1100/(2*(Decimal(r)+Decimal(w))).exp()
                    delta = end-(a+b)
                    linear = -a*Decimal(u)-2*b*Decimal(w)
                    close(scenario["exact_change"], float(delta), 2e-15, 0)
                    close(scenario["linear_change"], float(linear), 2e-15, 0)
                    close(scenario["linear_error"], float(delta-linear), 2e-15, 0)
    # A common node moves both payments at the same maturity.
    split = spot_curve_sensitivity([(40,1),(60,1),(1100,2)], [.035,.035,.04])
    close(sum(split["spot_derivatives"][:2]), spot["spot_derivatives"][0])
    print("PASS: Section 9.6 reference checks")

if __name__=="__main__":
    run()
