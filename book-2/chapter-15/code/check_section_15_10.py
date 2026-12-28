"""Independent analytic reference checks for Book 02 Section 15.10."""
import math
from collections.abc import Callable
from typing import ParamSpec
from section_15_09 import scenario, centered_jacobian_column
from section_15_10 import assessment,finite

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-8),(a,b)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    a=assessment()
    assert a["worked_exercises"]==50
    assert a["hands_on_steps"]==12
    close(a["polynomial_base"],15)
    close(a["polynomial_gradient"][0],8)
    close(a["polynomial_gradient"][1],11)
    assert a["polynomial_hessian"]==((2.0,3.0),(3.0,4.0))
    close(a["polynomial_exact_change"],-1.37)
    e=math.exp(0.1)
    d=math.exp(-0.1)
    close(a["engine_base_values"][0],1000*e)
    close(a["engine_base_values"][1],500*d)
    close(a["engine_exact_changes"][0],1100*math.exp(0.15)-1000*e)
    close(a["engine_exact_changes"][1],550*math.exp(-0.15)-500*d)
    close(a["engine_first_order_changes"][0],145*e)
    close(a["engine_first_order_changes"][1],27.5*d)
    close(a["engine_portfolio_exact_change"],sum(a["engine_exact_changes"]))
    report = a["engine_report"]
    assert report["base_inputs"] == (1000, 0.05, 2)
    assert report["shock"] == (100, 0.01, 0.5)
    slopes = ((e, 2000*e, 50*e), (d/2, -1000*d, -25*d))
    exact = (1100*math.exp(0.15)-1000*e, 550*math.exp(-0.15)-500*d)
    first = (145*e, 27.5*d)
    second = (155.5125*e, 23.25625*d)
    for i in range(2):
        close(report["shocked_values"][i], (1000*e, 500*d)[i]+exact[i])
        close(a["engine_second_order_changes"][i], second[i])
        for j in range(3):
            close(report["jacobian"][i][j], slopes[i][j])
            close(report["finite_difference_columns"][j][i], slopes[i][j])
            for k in range(3):
                close(report["hessians"][i][j][k], report["hessians"][i][k][j])
        correction = sum(report["shock"][j]*report["hessians"][i][j][k]*report["shock"][k]
                         for j in range(3) for k in range(3))/2
        close(correction, second[i]-first[i])
    for estimates, changes, errors, absolute, total, signed, magnitude in (
        (first, report["first_order_changes"], report["first_order_errors"],
         report["absolute_first_order_errors"], report["portfolio_first_order_change"],
         report["portfolio_first_order_error"], report["absolute_portfolio_first_order_error"]),
        (second, report["second_order_changes"], report["second_order_errors"],
         report["absolute_second_order_errors"], report["portfolio_second_order_change"],
         report["portfolio_second_order_error"], report["absolute_portfolio_second_order_error"])
    ):
        for i in range(2):
            close(changes[i], estimates[i])
            close(errors[i], estimates[i]-exact[i])
            close(absolute[i], abs(estimates[i]-exact[i]))
        close(total, sum(estimates))
        close(signed, sum(estimates)-sum(exact))
        close(magnitude, abs(signed))
        assert magnitude < sum(absolute)  # Opposing signs in this scenario.
    rejects(ValueError, scenario, (1000,0.05,2), (-1000,0,0))
    rejects(ValueError, scenario, (1000,0.05,2), (0,0,-3))
    rejects(TypeError, scenario, (True,0.05,2), (0,0,0))
    rejects(ValueError, centered_jacobian_column, (1000,0.05,0), 2, 1e-4)
    rejects(ValueError, finite, {"nested": [(1, float("inf"))]})
    close(a["iso_value_slope"],-40)
    close(a["iso_variance_slope"],-2/3)
    close(a["feasible_variance_derivative"],-0.028)
    close(a["future_value_taylor_change"],0.0510125*1000*e)
    rejects(ValueError,finite,{"bad":float("nan")})
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.10 independent reference checks")

if __name__=="__main__":
    run()
