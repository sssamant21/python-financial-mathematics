"""Book 02 Section 16.9: deterministic calibration optimizer project."""
import json
import math
from fractions import Fraction
from typing import TypedDict
from section_16_08 import metrics as checked_metrics
from section_16_01 import finite as finite
from section_16_08 import (_rounded_calibration, Rows, Metrics,
                           observations as validate_rows, price as price)

class Record(TypedDict):
    iteration: int
    rate: float
    loss: float
    gradient: float

class Run(TypedDict):
    method: str
    start: float
    rate: float
    loss: float
    gradient: float
    iterations: int
    status: str
    history: list[Record]
    runtime_certified: bool

class Prices(Metrics):
    residuals: tuple[float, ...]

class Evidence(Run):
    training: Prices
    holdout: Prices
    recomputed_loss: float
    recomputed_gradient: float
    provisional_acceptance: bool

class Assessment(TypedDict):
    analytical_rate: float
    curvature: float
    objective_units: str
    runs: list[Evidence]
    training: Prices
    holdout: Prices
    provisional_acceptance: bool
    runtime_certified: bool
    independent_review_completed: bool


TRAIN=((1.0,1050.0),(2.0,1100.0),(3.0,1150.0))
HOLDOUT=((4.0,1201.0),)
STARTS=(-0.10,0.0,0.10)

_FIXTURE = TRAIN, HOLDOUT, STARTS

def normalized_residuals(rate: float, rows: Rows = TRAIN) -> tuple[float, ...]:
    return tuple(_rounded_calibration(Fraction(finite(price(rate,t)-y,"price residual"))/1000,"normalized residual")
                 for t,y in validate_rows(rows))

def objective(rate: float, rows: Rows = TRAIN) -> float:
    e=normalized_residuals(rate,rows)
    return _rounded_calibration(sum((Fraction(v)**2 for v in e), Fraction())/2,"objective")

def gradient(rate: float, rows: Rows = TRAIN) -> float:
    data=validate_rows(rows)
    e=normalized_residuals(rate,data)
    return _rounded_calibration(sum((Fraction(t)*Fraction(v) for (t,_),v in zip(data,e)), Fraction()),"gradient")

def curvature(rows: Rows = TRAIN) -> float:
    return _rounded_calibration(sum((Fraction(t)**2 for t,_ in validate_rows(rows)), Fraction()),"curvature")

def analytical_rate(rows: Rows = TRAIN) -> float:
    data=validate_rows(rows)
    denominator=sum((Fraction(t)**2 for t,_ in data), Fraction())
    numerator=sum((Fraction(t)*(Fraction(y)-1000)/1000 for t,y in data), Fraction())
    return _rounded_calibration(numerator/denominator,"analytical rate")

def optimize(start: float, method: str = "gradient_descent", step: float = 0.05,
             tolerance: float = 1e-9, max_iterations: int = 100) -> Run:
    x=finite(start,"start")
    alpha=finite(step,"step")
    tol=finite(tolerance,"tolerance")
    if method not in ("gradient_descent","newton"):
        raise ValueError("unsupported method")
    if alpha<=0 or tol<0:
        raise ValueError("invalid step or tolerance")
    if type(max_iterations) is not int or not 1<=max_iterations<=100000:
        raise ValueError("invalid iteration budget")
    h=curvature()
    history: list[Record] = []
    status="max_iterations"
    for k in range(max_iterations+1):
        g=gradient(x)
        f=objective(x)
        history.append({"iteration":k,"rate":x,"loss":f,"gradient":g})
        if abs(g)<=tol:
            status="gradient_tolerance"
            break
        if k==max_iterations:
            break
        direction=-alpha*g if method=="gradient_descent" else -g/h
        trial=finite(x+direction,"updated rate")
        if trial == x:
            status="stagnation"
            break
        x=trial
    return {"method":method,"start":float(start),"rate":x,
            "loss":history[-1]["loss"],"gradient":history[-1]["gradient"],
            "iterations":len(history)-1,"status":status,
            "history":history,"runtime_certified":False}

def price_metrics(rate: float, rows: Rows) -> Prices:
    e=tuple(finite(price(rate,t)-y,"price residual")
            for t,y in validate_rows(rows))
    return {"residuals":e,**checked_metrics(e)}

def _consistent(run: Run, start: float, method: str) -> bool:
    """Replay the fixed project settings, including the first stopping index."""
    if not all(key in run for key in Run.__required_keys__):
        return False
    history = run["history"]
    if not isinstance(history, list):
        return False
    if any(type(v) not in (int,float) or not math.isfinite(v)
           for v in (run["rate"],run["loss"],run["gradient"],run["start"])):
        return False
    if (run["method"] != method or run["start"] != start or
            run["status"] != "gradient_tolerance" or run["runtime_certified"] is not False or
            type(run["iterations"]) is not int or not 1 <= len(history) <= 101 or
            run["iterations"] != len(history)-1):
        return False
    x = start
    for k, row in enumerate(history):
        if not isinstance(row,dict) or not Record.__required_keys__.issubset(row):
            return False
        if any(type(v) not in (int,float) or not math.isfinite(v)
               for v in (row["rate"],row["loss"],row["gradient"])):
            return False
        g, f = gradient(x, TRAIN), objective(x, TRAIN)
        if (type(row["iteration"]) is not int or row["iteration"] != k or
                row["rate"] != x or row["gradient"] != g or row["loss"] != f):
            return False
        if abs(g) <= 1e-9:
            return (k == len(history)-1 and run["rate"] == x and
                    run["gradient"] == g and run["loss"] == f)
        x += -0.05*g if method == "gradient_descent" else -g/curvature(TRAIN)
    return False

def assessment() -> Assessment:
    benchmark = analytical_rate(TRAIN)
    runs: list[Evidence] = []
    for method in ("gradient_descent","newton"):
        for start in STARTS:
            run = optimize(start,method)
            candidate = finite(run["rate"],"candidate")
            training = price_metrics(candidate,TRAIN)
            validation = price_metrics(candidate,HOLDOUT)
            loss = objective(candidate,TRAIN)
            slope = gradient(candidate,TRAIN)
            passed = (
                _consistent(run,start,method) and abs(candidate-benchmark)<=1e-8 and
                abs(run["gradient"])<=1e-8 and abs(slope)<=1e-8 and
                training["mae"]<=1e-5 and training["rmse"]<=1e-5 and
                all(abs(e+1)<=1e-5 for e in validation["residuals"]))
            runs.append({**run, "training":training, "holdout":validation,
                         "recomputed_loss":loss, "recomputed_gradient":slope,
                         "provisional_acceptance":passed})
    train=price_metrics(benchmark,TRAIN)
    holdout=price_metrics(benchmark,HOLDOUT)
    accepted = ((TRAIN,HOLDOUT,STARTS) == _FIXTURE and len(runs)==6 and
                all(run_data["provisional_acceptance"] for run_data in runs) and
                train["mae"]<=1e-5 and train["rmse"]<=1e-5 and
                abs(gradient(benchmark,TRAIN))<=1e-8 and
                all(abs(e+1)<=1e-5 for e in holdout["residuals"]))
    return {"analytical_rate":benchmark,"curvature":curvature(TRAIN),
            "objective_units":"Loss is half the sum of squared rounded price residuals normalized by 1000; training and holdout metrics use price units. Zero loss need not imply exact fit.",
            "runs":runs,"training":train,"holdout":holdout,
            "provisional_acceptance":accepted,
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
