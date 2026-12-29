"""Independent analytic reference checks for Book 02 Section 17.9."""
import math
from typing import Any, Callable
from collections.abc import Sequence
from section_17_09 import Pair, Certificate
from section_17_08 import verify
from section_17_07 import allocation, trade_report

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from fractions import Fraction
from section_17_09 import (assessment,finite,validate_caps,objective,
                           gradient,verify_candidate,optimize,financial_report)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: Any) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_certificate_fields(weights: Pair, lam: float, multipliers: Sequence[float],
                             caps: Pair = (0.6,1), expected_pass: bool | None = None) -> Certificate:
    report=verify_candidate(weights,lam,multipliers,caps)
    x,y=(Fraction(v) for v in weights)
    u,v=(Fraction(z) for z in caps)
    multiplier=tuple(Fraction(z) for z in multipliers)
    lagrange=Fraction(lam)
    # Differentiate the explicit variance polynomial using rational constants.
    stationarity=(2*x/25+y/50+lagrange-multiplier[0]+multiplier[2],
                  x/50+9*y/50+lagrange-multiplier[1]+multiplier[3])
    inequalities=(-x,-y,x-u,y-v)
    products=tuple(a*b for a,b in zip(multiplier,inequalities))
    equality=x+y-1
    expected: dict[str, Fraction | int]={
        "equality_residual":equality,
        "primal_violation":max(abs(equality),*inequalities),
        "dual_violation":max(Fraction(0),-min(multiplier)),
        "stationarity_norm":max(abs(z) for z in stationarity),
        "complementarity_norm":max(abs(z) for z in products),
        "objective":x*x/25+x*y/50+9*y*y/100,
    }
    for key,value in expected.items():
        assert dict(report)[key]==float(value)
    for key,values in (("inequality_residuals",inequalities),
                       ("stationarity",stationarity),("complementarity",products)):
        assert dict(report)[key]==tuple(map(float,values))
    if expected_pass is not None:
        assert report["passes"] is expected_pass
    return report

def check_independent_kkt() -> None:
    for caps in ((0.6,1),(1,1),(1,0.2),(0.6,0.4)):
        candidate=optimize(*caps)
        check_certificate_fields(candidate["weights"],candidate["lambda"],
                                 candidate["multipliers"],caps,True)
    # Isolate each residual family: the other three norms are zero.
    equality=check_certificate_fields((0,0),0,(0,0,0,0),(1,1),False)
    near(equality["primal_violation"],1)
    for value in (equality["dual_violation"], equality["stationarity_norm"], equality["complementarity_norm"]):
        assert abs(value)<1e-15
    dual=check_certificate_fields((0,1),-0.18,(-0.16,0,0,0),(1,1),False)
    near(dual["dual_violation"],0.16)
    for value in (dual["primal_violation"], dual["stationarity_norm"], dual["complementarity_norm"]):
        assert abs(value)<1e-15
    stationarity=check_certificate_fields((0.5,0.5),0,(0,0,0,0),(1,1),False)
    near(stationarity["stationarity_norm"],0.1)
    for value in (stationarity["primal_violation"], stationarity["dual_violation"], stationarity["complementarity_norm"]):
        assert abs(value)<1e-15
    complementarity=check_certificate_fields((0.5,0.5),0,(0.05,0.1,0,0),(1,1),False)
    near(complementarity["complementarity_norm"],0.05)
    for value in (complementarity["primal_violation"], complementarity["dual_violation"], complementarity["stationarity_norm"]):
        assert abs(value)<1e-15
    # The second-cap multiplier has a separate closed-form benchmark.
    near(optimize(1,0.2)["multipliers"][3],0.016)

def check_financial_range() -> None:
    for capital,cost_bps in ((1000000,10),(1e308,10),(1e-308,1e308)):
        result=financial_report((1,0),(0.5,0.5),capital,cost_bps)
        # Gross equals capital for these exact half-weight changes.
        gross=result["gross_traded_notional"]
        expected_cost=float(Fraction.from_float(gross)*Fraction.from_float(float(cost_bps))/10000)
        assert math.isclose(result["modeled_transaction_cost"],expected_cost,
                            rel_tol=1e-12,abs_tol=0)
        near(result["gross_turnover"],1)
        for value in (result["expected_return"], result["gross_turnover"], result["gross_traded_notional"], result["modeled_transaction_cost"]):
            assert math.isfinite(value)
        assert all(math.isfinite(value) for value in result["signed_trades"])
    rejects(ValueError,financial_report,(1,0),(.5,.5),5e-324,1e308)
    rejects(ValueError,financial_report,(1,0),(0,1),1.,5e-324)
    rejects(ValueError,financial_report,(1,0),(0,1),0.,10)
    huge=financial_report((1,0),(0.5,0.5),1e308,10)
    assert math.isclose(huge["modeled_transaction_cost"],1e305,rel_tol=1e-12)
    # A smallest-subnormal gross with a huge cost multiplier remains nonzero.
    tiny=financial_report((1,0),(0,1),5e-324,1e308)
    expected=float(Fraction.from_float(1e-323)*Fraction.from_float(1e308)/10000)
    assert tiny["modeled_transaction_cost"]==expected>0
    idle=financial_report((0.5,0.5),(0.5,0.5),1e308,1e308)
    assert idle["gross_turnover"]==idle["gross_traded_notional"]==idle["modeled_transaction_cost"]==0
    rejects(OverflowError,financial_report,(1,0),(0,1),1e308,10)
    rejects(OverflowError,financial_report,(1,0),(0.5,0.5),1e308,1e308)
    rejects(TypeError,financial_report,(1,0),(0,1),True,10)
    rejects(TypeError,financial_report,(1,0),(0,1),100,True)

def run() -> None:
    check_financial_range()
    check_independent_kkt()
    a=assessment()
    s=a["allocation"]
    assert s["certificate"]["passes"]
    near(s["weights"][0],0.6)
    near(s["weights"][1],0.4)
    near(s["variance"],0.0336)
    near(s["lambda"],-0.084)
    near(s["multipliers"][2],0.028)
    near(objective((0.6,0.4)),0.0336)
    near(gradient((0.6,0.4))[0],0.056)
    near(gradient((0.6,0.4))[1],0.084)
    f=a["financial_report"]
    near(f["expected_return"],0.068)
    near(f["gross_turnover"],0.2)
    near(f["gross_traded_notional"],200000)
    near(f["modeled_transaction_cost"],200)
    assert not f["taxes_included"]
    assert not f["market_impact_included"]
    # Inactive first cap: unconstrained-on-budget benchmark.
    unconstrained=optimize(1,1)
    assert unconstrained["certificate"]["passes"]
    near(unconstrained["weights"][0],8/11)
    near(unconstrained["variance"],7/220)
    # Binding second cap: the optimizer must certify the opposite regime.
    second_cap=optimize(1,0.2)
    assert second_cap["certificate"]["passes"]
    near(second_cap["weights"][0],0.8)
    near(second_cap["weights"][1],0.2)
    assert second_cap["multipliers"][3]>0
    # Both caps exactly sum to one: feasible but multiplier nonuniqueness.
    endpoint=optimize(0.6,0.4)
    assert endpoint["certificate"]["passes"]
    # Negative cases: feasibility, stationarity, and multiplier signs.
    bad=verify_candidate((0.7,0.3),-0.084,(0,0,0.028,0))
    assert not bad["passes"] and bad["primal_violation"]>0
    nonstationary=verify_candidate((0.5,0.5),0,(0,0,0,0))
    assert not nonstationary["passes"]
    wrong_sign=verify_candidate((0.6,0.4),-0.084,(0,0,-0.028,0))
    assert not wrong_sign["passes"]
    rejects(ValueError,validate_caps,0.4,0.4)
    # A tolerance in the certificate must not turn an empty interval feasible.
    rejects(ValueError,optimize,0.5,0.499999999999995)
    assert optimize(0.5,0.5)["certificate"]["passes"]
    rejects(ValueError,optimize,-0.1,1)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,financial_report,(0.6,0.4),(0.5,0.5),-1)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    rejects(ValueError,optimize,.7,.3)
    assert optimize(1,1e-20)["weights"]==(1.,1e-20)
    assert optimize(math.nextafter(8/11,0),1)["multipliers"][2]>0
    assert optimize(1,3/11)["multipliers"][3]>0
    assert verify_candidate((.5,math.nextafter(.5,1)),0,(0,0,0,0))["equality_residual"]==2**-53
    rejects(OverflowError,objective,(1e308,-1e308))
    for i in range(33):
        for j in range(33):
            caps=(i/32,j/32)
            if i+j<32:
                rejects(ValueError,optimize,*caps)
                continue
            sol=optimize(*caps)
            w=sol["weights"]
            assert w==allocation(*caps)["weights"]
            cert=check_certificate_fields(w,sol["lambda"],sol["multipliers"],caps,True)
            assert cert["positive_definite"] and cert["gradient"]==gradient(w)
            if j==32:
                other=verify(w,sol["lambda"],sol["multipliers"][:3],caps[0])
                assert other["passes"] and other["objective"]==sol["variance"]
            current=(j/32,1-j/32)
            costs=financial_report(w,current)
            ref=trade_report(w,current)
            assert costs["signed_trades"]==ref["signed_trades"]
            assert costs["modeled_transaction_cost"]==ref["modeled_cost"]
    print("PASS: Section 17.9 independent analytic reference checks")

if __name__=="__main__":
    run()
