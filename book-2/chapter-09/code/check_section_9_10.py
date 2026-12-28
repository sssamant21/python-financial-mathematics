"""Independent checks for Section 9.10 cumulative assessment."""
import math
from section_9_10 import assessment
from fractions import Fraction
from unittest.mock import patch
from section_9_05 import single_report

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_9_07 import call_payoff,put_payoff,call_slopes,put_slopes

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-8),(a,b)

def run() -> None:
    result=assessment()
    flows: list[tuple[float, float]] = [(120,0.5),(120,1),(120,2),(1120,3)]
    discounted=[c*math.exp(-0.04*t) for c,t in flows]
    value=math.fsum(discounted)
    first=-math.fsum(t*v for (_,t),v in zip(flows,discounted))
    second=math.fsum(t*t*v for (_,t),v in zip(flows,discounted))
    close(result["baseline_value"],value)
    close(result["duration"],-first/value)
    close(result["convexity"],second/value)
    assert result["in_model_checks_passed"]
    assert [row["shock_bp"] for row in result["scenarios"]] == [-100,-50,-25,0,25,50,100]
    # An empty or duplicated grid must never earn a pass via all([]).
    for invalid in ([], result["scenarios"][:-1] + result["scenarios"][:1]):
        with patch("section_9_10.project_report", return_value={"scenarios": invalid}):
            try:
                assessment()
            except AssertionError:
                pass
            else:
                raise AssertionError("invalid assessment grid accepted")
    for row in result["scenarios"]:
        h=row["shock_bp"]/10000
        exact=math.fsum(v*math.expm1(-t*h) for (_,t),v in zip(flows,discounted))
        close(row["exact_change"],exact)
        close(row["linear_change"],first*h)
        close(row["quadratic_change"],first*h+0.5*second*h*h)
        low = min(.04,.04+h)
        b1 = math.fsum(c*t**2*math.exp(-low*t) for c,t in flows)*h*h/2
        b2 = math.fsum(c*t**3*math.exp(-low*t) for c,t in flows)*abs(h)**3/6
        for actual, expected in ((row["linear_bound"],b1),(row["quadratic_bound"],b2)):
            assert math.isclose(actual,expected,rel_tol=1e-13,abs_tol=0)
        assert row["absolute_linear_error"] <= row["linear_bound"]
        assert row["absolute_quadratic_error"] <= row["quadratic_bound"]
        assert row["linear_bound_pass"] and row["quadratic_bound_pass"]
        if h==0:
            close(exact,0)
        elif h>0:
            assert exact<0
        else:
            assert exact>0
    for spot in (98,100,102):
        close(call_payoff(spot,100)-put_payoff(spot,100),spot-100)
    assert not call_slopes(100,100)["differentiable"]
    assert not put_slopes(100,100)["differentiable"]
    close((call_payoff(102,100)-call_payoff(98,100))/4,0.5)
    close(25/10000,0.0025)
    close(-75/10000,-0.0075)
    assert result["runtime_certified"] is False
    assert result["independent_review_completed"] is False
    # Exercise 8. Check the decimal boundary with exact rational arithmetic.
    budget = Fraction(8,10000)
    assert 8*Fraction(46415,10**6)**3 <= budget < 8*Fraction(46416,10**6)**3
    # Exercises 9–13. Check displayed rounding against the Section 9.5 report.
    one = single_report(10000,5,.04,.001)
    answers = (one["baseline_value"],one["first_derivative"],one["second_derivative"],
               one["linear_change"],one["quadratic_change"],one["exact_change"])
    assert [round(x,6) for x in answers] == [8187.307531,-40936.537654,204682.688269,
                                            -40.936538,-40.834196,-40.834367]
    assert round(one["quadratic_error"],9) == -.000170356
    assert round(one["quadratic_bound"],8) == .00017057
    print("PASS: Section 9.10 cumulative reference checks")

if __name__=="__main__":
    run()
