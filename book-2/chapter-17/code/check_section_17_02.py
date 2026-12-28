"""Independent analytic reference checks for Book 02 Section 17.2."""
import math
from fractions import Fraction
from collections.abc import Callable

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_17_02 import (assessment,finite,variance,optimal_portfolio,
                           residuals,value_function,value_derivative)

def near(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def reference(b: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    # Solve the three simultaneous equations by exact row reduction.
    rows = [[Fraction(v) for v in row] for row in
            ((8,2,100,0),(2,18,100,0),(1,1,0,b))]
    for j in range(3):
        pivot = rows[j][j]
        rows[j] = [v/pivot for v in rows[j]]
        for i in range(3):
            if i != j:
                rows[i] = [v-rows[i][j]*u for v,u in zip(rows[i],rows[j])]
    return rows[0][-1], rows[1][-1], rows[2][-1]

def check_budgets() -> None:
    budgets = [k/16 for k in range(-128,129)] + [0.1,-0.1,1e-140,1e140]
    for budget in budgets:
        b = Fraction(budget)
        x,y,lam = reference(b)
        report = optimal_portfolio(budget)
        assert report["weights"] == (float(x),float(y))
        assert report["multiplier"] == float(lam)
        assert value_derivative(budget) == float(-lam)
        assert value_function(budget) == float(-lam*b/2)
        a,c = map(Fraction,report["weights"])
        assert report["variance"] == float((11*a*a-16*a*(a+c)+9*(a+c)**2)/100)
        checks = residuals(*report["weights"],report["multiplier"],budget)
        assert checks["feasibility"] == float(a+c-b)
        limit = 2*math.ulp(abs(budget))
        assert abs(checks["feasibility"]) <= limit
        assert max(map(abs,checks["stationarity"])) <= limit
    for k in range(-64,65):
        b0 = k/16
        h = 1/64
        slope = (value_function(b0+h)-value_function(b0-h))/(2*h)
        assert math.isclose(slope,-optimal_portfolio(b0)["multiplier"],
                            rel_tol=1e-12,abs_tol=1e-14)

def run() -> None:
    check_budgets()
    rejects(ValueError,optimal_portfolio,1e-200)
    rejects(ValueError,value_function,1e-200)
    rejects(ValueError,optimal_portfolio,1e200)
    rejects(ValueError,value_derivative,math.ulp(0.0))
    a=assessment()
    sol=a["solution"]
    near(a["centered_sensitivity"],-sol["multiplier"])
    near(sol["weights"][0],8/11)
    near(sol["weights"][1],3/11)
    near(sum(sol["weights"]),1)
    near(sol["variance"],7/220)
    near(sol["multiplier"],-7/110)
    near(variance(*sol["weights"]),7/220)
    near(a["residuals"]["feasibility"],0)
    for g in a["residuals"]["stationarity"]:
        near(g,0)
    near(a["tangent_curvature"],0.22)
    near(a["value_derivative"],7/110)
    near(a["value_derivative"],-sol["multiplier"])
    near(value_function(2),4*7/220)
    scaled=optimal_portfolio(2)
    near(scaled["weights"][0],16/11)
    near(scaled["weights"][1],6/11)
    near(scaled["variance"],4*7/220)
    near(scaled["multiplier"],-14/110)
    r=residuals(*scaled["weights"],scaled["multiplier"],2)
    near(r["feasibility"],0)
    for g in r["stationarity"]:
        near(g,0)
    rejects(TypeError,finite,True,"x")
    rejects(ValueError,optimal_portfolio,float("nan"))
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 17.2 independent analytic reference checks")

if __name__=="__main__":
    run()
