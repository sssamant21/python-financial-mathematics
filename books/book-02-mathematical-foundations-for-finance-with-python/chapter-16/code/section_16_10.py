"""Book 02 Section 16.10: chapter-wide applied optimization lab."""
import json
from typing import TypedDict
from collections.abc import Sequence
from fractions import Fraction
from section_16_01 import finite as finite
from section_16_04 import portfolio_variance as portfolio_variance
from section_16_08 import (_rounded_calibration, Rows, Metrics, observations as validate,
                           price)

model_price = price
from section_16_08 import metrics as checked_metrics

TRAIN=((1.0,1050.0),(2.0,1100.0),(3.0,1150.0))
HOLDOUT=((4.0,1201.0),)

class Run(TypedDict):
    method: str
    start: float
    rate: float
    loss: float
    gradient: float
    iterations: int
    status: str

class Candidate(Run):
    training_residuals: tuple[float, ...]
    holdout_residuals: tuple[float, ...]
    training_metrics: Metrics
    holdout_metrics: Metrics
    recomputed_loss: float
    recomputed_gradient: float
    acceptance_checks: dict[str, bool]
    provisional_acceptance: bool

class Assessment(TypedDict):
    analytical_rate: float
    gradient_at_reference: float
    hessian: float
    runs: list[Candidate]
    exercise_objectives: dict[str, object]
    acceptance_limits: dict[str, float]
    acceptance_scope: str
    calibration_units: str
    provisional_acceptance: bool
    benchmark_metric_rate: float
    training_metrics: Metrics
    holdout_metrics: Metrics
    portfolio_variance: float
    runtime_certified: bool
    independent_review_completed: bool

def residuals(rate: float, rows: Rows) -> tuple[float, ...]:
    return tuple(finite(model_price(rate,t)-p,"residual") for t,p in validate(rows))

def loss(rate: float, rows: Rows = TRAIN) -> float:
    data=validate(rows)
    return _rounded_calibration(sum((Fraction(v)**2 for v in residuals(rate,data)), Fraction())/2_000_000,"loss")

def gradient(rate: float, rows: Rows = TRAIN) -> float:
    data=validate(rows)
    return _rounded_calibration(sum((Fraction(t)*Fraction(v)/1000 for (t,_),v in zip(data,residuals(rate,data))), Fraction()),"gradient")

def hessian(rows: Rows = TRAIN) -> float:
    return _rounded_calibration(sum((Fraction(t)**2 for t,_ in validate(rows)), Fraction()),"hessian")

def analytical_rate(rows: Rows = TRAIN) -> float:
    data=validate(rows)
    denominator=sum((Fraction(t)**2 for t,_ in data), Fraction())
    numerator=sum((Fraction(t)*(Fraction(y)-1000)/1000 for t,y in data), Fraction())
    return _rounded_calibration(numerator/denominator,"analytical rate")

def solve(start: float, method: str = "newton", step: float = 0.05,
          tol: float = 1e-9, max_iterations: int = 100) -> Run:
    x=finite(start,"start")
    alpha=finite(step,"step")
    tolerance=finite(tol,"tolerance")
    if method not in ("newton","gradient_descent"):
        raise ValueError("unsupported method")
    if alpha<=0 or tolerance<0 or type(max_iterations) is not int or not 1<=max_iterations<=100000:
        raise ValueError("invalid solver controls")
    status="max_iterations"
    for k in range(max_iterations+1):
        g=gradient(x)
        if abs(g)<=tolerance:
            status="gradient_tolerance"
            break
        if k==max_iterations:
            break
        direction=-g/hessian() if method=="newton" else -alpha*g
        trial=finite(x+direction,"updated rate")
        if trial == x:
            status="stagnation"
            break
        x=trial
    return {"method":method,"start":float(start),"rate":x,"loss":loss(x),
            "gradient":gradient(x),"iterations":k,"status":status}

def metrics(errors: Sequence[float]) -> Metrics:
    return checked_metrics(errors)

def exercise_objectives() -> dict[str, object]:
    """Compute the exact exercise scopes, separate from the aggregate model."""
    from section_16_05 import gradient_descent,quadratic_loss,quadratic_gradient
    from section_16_06 import newton_solve
    single=((2.0,1100.0),)
    stationary=analytical_rate(single)
    def shifted_loss(x: float) -> float:
        return quadratic_loss(x,a=1.0,b=3.0)
    def shifted_gradient(x: float) -> float:
        return quadratic_gradient(x,a=1.0,b=3.0)
    return {
        "single_observation":{
            "rows":single,"stationary_rate":stationary,
            "curvature":hessian(single),
            "stationary_loss":loss(stationary,single),
            "stationary_gradient":gradient(stationary,single),
            "evaluations":[{"rate":r,"loss":loss(r,single),
                            "gradient":gradient(r,single)}
                           for r in (-0.125,0.0,0.125,0.25)],
        },
        "shifted_quadratic":{
            "curvature":1.0,"center":3.0,
            "gradient_descent":[{
                "step":step,"result":gradient_descent(
                    0.0,shifted_loss,shifted_gradient,step=step,
                    tolerance=0.0,max_iterations=2)}
                for step in (0.5,1.0,2.0,3.0)],
            "newton":newton_solve(0.0,shifted_gradient,lambda x:1.0,
                                  tolerance=0.0,max_iterations=1),
        },
        "three_observation_curvature":hessian(),
    }

def _expected_stop(start: float, method: str) -> tuple[int, float]:
    """Closed form for the three fixed observations and default step."""
    error = Fraction(str(start)) - Fraction(1,20)
    factor = Fraction(0) if method == "newton" else Fraction(3,10)
    for k in range(101):
        if abs(14*error) <= Fraction(1,10**9):
            return k, float(Fraction(1,20)+error)
        error *= factor
    raise ValueError("reference path exceeded the project budget")

def assessment() -> Assessment:
    reference=analytical_rate()
    plan = [(method,start) for method in ("newton","gradient_descent")
            for start in (-0.1,0.0,0.1)]
    runs: list[Candidate] = []
    limits={"rate_abs":1e-8,"gradient_abs":1e-8,"loss_consistency_abs":1e-12,
            "training_mae":1e-5,"training_rmse":1e-5,"holdout_max_abs":1.01}
    for method,start in plan:
        run = solve(start,method)
        count, expected_rate = _expected_stop(start,method)
        candidate=finite(run["rate"],"candidate rate")
        train_errors=residuals(candidate,TRAIN)
        holdout_errors=residuals(candidate,HOLDOUT)
        training = metrics(train_errors)
        holdout = metrics(holdout_errors)
        actual_loss = loss(candidate,TRAIN)
        actual_gradient = gradient(candidate,TRAIN)
        reported_gradient=finite(run["gradient"],"reported gradient")
        reported_loss=finite(run["loss"],"reported loss")
        checks={
            "identity":run["method"]==method and finite(run["start"],"start")==start,
            "stopping_index":type(run["iterations"]) is int and run["iterations"]==count,
            "reference_path":abs(candidate-expected_rate)<=5e-16,
            "stopping_tolerance":abs(actual_gradient)<=1e-9,
            "reported_gradient_consistency":reported_gradient==actual_gradient,
            "nonnegative_loss":reported_loss>=0,
            "status":run["status"]=="gradient_tolerance",
            "rate_error":abs(candidate-reference)<=limits["rate_abs"],
            "solver_gradient":abs(reported_gradient)<=limits["gradient_abs"],
            "recomputed_gradient":abs(actual_gradient)<=limits["gradient_abs"],
            "reported_loss_consistency":abs(reported_loss-actual_loss)<=limits["loss_consistency_abs"],
            "training_mae":training["mae"]<=limits["training_mae"],
            "training_rmse":training["rmse"]<=limits["training_rmse"],
            "holdout_max_abs":holdout["max_abs"]<=limits["holdout_max_abs"],
        }
        runs.append({**run, "training_residuals":train_errors, "holdout_residuals":holdout_errors,
                     "training_metrics":training, "holdout_metrics":holdout,
                     "recomputed_loss":actual_loss, "recomputed_gradient":actual_gradient,
                     "acceptance_checks":checks, "provisional_acceptance":all(checks.values())})
    return {"analytical_rate":reference,"gradient_at_reference":gradient(reference),
            "hessian":hessian(),"runs":runs,
            "exercise_objectives":exercise_objectives(),
            "acceptance_limits":limits,
            "acceptance_scope":"synthetic_numerical_only",
            "calibration_units":"Residuals and error metrics use price units. Loss is half the sum of squared price residuals divided by 1000 squared. A zero gradient does not imply zero loss.",
            "provisional_acceptance":len(runs)==6 and all(item["provisional_acceptance"] for item in runs),
            "benchmark_metric_rate":reference,
            "training_metrics":metrics(residuals(reference,TRAIN)),
            "holdout_metrics":metrics(residuals(reference,HOLDOUT)),
            "portfolio_variance":portfolio_variance(0.6,0.4),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
