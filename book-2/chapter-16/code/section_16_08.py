"""Book 02 Section 16.8: residual-based calibration validation."""
import json
from collections.abc import Sequence
from typing import TypedDict
from section_16_01 import finite as finite

Rows = Sequence[Sequence[float]]
Weights = Sequence[float]

class Metrics(TypedDict):
    mae: float
    rmse: float
    bias: float
    max_abs: float

class Assessment(TypedDict):
    fitted_rate: float
    residual_precision: str
    training_residuals: tuple[float, ...]
    training_metrics: Metrics
    holdout_residuals: tuple[float, ...]
    holdout_metrics: Metrics
    gradient: float
    analytical_gradient: float
    curvature: float
    weighted_loss: float
    weighted_example: dict[str, float]
    rank_deficient_example: dict[str, object]
    runtime_certified: bool
    independent_review_completed: bool

import math
from fractions import Fraction

TRAINING=((1.0,1050.0),(2.0,1100.0),(3.0,1150.0))
HOLDOUT=((4.0,1201.0),)

def observations(rows: Rows) -> tuple[tuple[float, float], ...]:
    if not isinstance(rows,(list,tuple)) or not rows:
        raise ValueError("observations must be a nonempty sequence")
    clean=[]
    for row in rows:
        if not isinstance(row,(list,tuple)) or len(row)!=2:
            raise ValueError("each observation must have time and price")
        t,y=finite(row[0],"time"),finite(row[1],"price")
        if t<=0:
            raise ValueError("time must be positive")
        clean.append((t,y))
    return tuple(clean)

def price(rate: float, time: float) -> float:
    r,t=finite(rate,"rate"),finite(time,"time")
    if t<=0:
        raise ValueError("time must be positive")
    return finite(1000*(1+t*r),"model price")

def residuals(rate: float, rows: Rows) -> tuple[float, ...]:
    return tuple(finite(price(rate,t)-y,"residual")
                 for t,y in observations(rows))

def metrics(errors: Sequence[float]) -> Metrics:
    if not isinstance(errors,(tuple,list)) or not errors:
        raise ValueError("errors must be a nonempty sequence")
    e=tuple(finite(v,"residual") for v in errors)
    n=len(e)
    exact=tuple(Fraction(v) for v in e)
    scale=max(abs(v) for v in e)
    # Normalize before squaring; the norm itself may exceed float range even
    # though the root-mean-square is finite. Means use exact represented sums
    # to preserve cancellation and avoid overflowing an intermediate total.
    rms=0.0 if scale==0 else scale*math.sqrt(math.fsum((v/scale)**2 for v in e)/n)
    return {"mae":finite(float(sum(map(abs,exact))/n),"mae"),
            "rmse":finite(rms,"rmse"),
            "bias":finite(float(sum(exact)/n),"bias"),
            "max_abs":scale}

def _rounded_calibration(value: Fraction, name: str) -> float:
    """Round a complete exact expression, rejecting nonzero-to-zero loss."""
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if value!=0 and result==0:
        raise ValueError(f"{name} underflows floating-point range")
    return finite(result,name)

def _weights(weights: Weights, count: int) -> tuple[Fraction, ...]:
    if not isinstance(weights,(list,tuple)) or len(weights) != count:
        raise ValueError("weights must match observations")
    w = tuple(Fraction(finite(v,"weight")) for v in weights)
    if any(v < 0 for v in w) or not any(w):
        raise ValueError("weights must be nonnegative with positive total")
    return w

def weighted_loss(rate: float, rows: Rows, weights: Weights) -> float:
    data = observations(rows)
    w = _weights(weights, len(data))
    e = residuals(rate, data)
    exact = sum((a*Fraction(b)**2 for a,b in zip(w,e)), Fraction())/2
    return _rounded_calibration(exact,"weighted loss")

def _coefficients(rows: Rows, weights: Weights | None) -> tuple[Fraction, Fraction]:
    data = observations(rows)
    w = _weights(weights if weights is not None else (1,)*len(data), len(data))
    numerator, denominator = Fraction(), Fraction()
    for (t,y), weight in zip(data,w):
        slope = 1000*Fraction(t)
        numerator += weight*slope*(Fraction(y)-1000)
        denominator += weight*slope**2
    return numerator, denominator

def fit_rate(rows: Rows, weights: Weights | None = None) -> float:
    numerator, denominator = _coefficients(rows, weights)
    return _rounded_calibration(numerator/denominator,"fitted rate")

def gradient(rate: float, rows: Rows) -> float:
    """Unweighted diagnostic using the displayed prices."""
    data = observations(rows)
    exact = sum((1000*Fraction(t)*Fraction(e) for (t,_),e in
                 zip(data,residuals(rate,data))), Fraction())
    return _rounded_calibration(exact,"gradient")

def analytical_gradient(rate: float, rows: Rows, weights: Weights | None = None) -> float:
    numerator, denominator = _coefficients(rows, weights)
    exact = denominator*Fraction(finite(rate,"rate")) - numerator
    return _rounded_calibration(exact,"analytical gradient")

def curvature(rows: Rows, weights: Weights | None = None) -> float:
    return _rounded_calibration(_coefficients(rows, weights)[1],"curvature")

def rank_deficient_example() -> dict[str, object]:
    """Fixed m(a,b)=a+b lab; rank from exact small-matrix minors, not SVD."""
    data=(2.0,3.0,4.0)
    jacobian=tuple((1.0,1.0) for _ in data)
    minors=tuple(jacobian[i][0]*jacobian[j][1]-jacobian[i][1]*jacobian[j][0]
                 for i in range(len(data)) for j in range(i+1,len(data)))
    rank=2 if any(minors) else int(any(v for row in jacobian for v in row))
    normal=tuple(tuple(sum(row[i]*row[j] for row in jacobian)
                       for j in range(2)) for i in range(2))
    def evaluate(a: float, b: float, offset: float = 0.0) -> dict[str, object]:
        prediction=a+b
        errors=tuple(prediction-y for y in data)
        grad=tuple(sum(row[j]*e for row,e in zip(jacobian,errors)) for j in range(2))
        return {"offset":offset,"parameters":(a,b),
                "predictions":tuple(prediction for _ in data),"residuals":errors,
                "loss":float(sum(Fraction(e)**2 for e in errors)/2),"gradient":grad}
    offsets=(-4.0,-0.5,0.0,0.5,4.0)
    return {"observations":data,"jacobian":jacobian,"jacobian_minors":minors,
            "jacobian_rank":rank,"normal_matrix":normal,
            "normal_determinant":normal[0][0]*normal[1][1]-normal[0][1]*normal[1][0],
            "null_direction":(1.0,-1.0),"fitted_sum":sum(data)/len(data),
            "optimal_family":[evaluate(1.0+d,2.0-d,d) for d in offsets],
            "nonoptimal_family":[evaluate(d,-d,d) for d in offsets],
            "off_null_probe":evaluate(2.0,2.0),"individual_parameters_identified":False}

def assessment() -> Assessment:
    noisy = ((1.,1040.),(1.,1080.))
    weights = (1.,3.)
    fitted = fit_rate(noisy,weights)
    rate=fit_rate(TRAINING)
    train_errors=residuals(rate,TRAINING)
    holdout_errors=residuals(rate,HOLDOUT)
    return {"fitted_rate":rate,
            "residual_precision": "Residuals use rounded model prices; zero reported loss does not establish exact mathematical fit.",
            "training_residuals":train_errors,
            "training_metrics":metrics(train_errors),
            "holdout_residuals":holdout_errors,
            "holdout_metrics":metrics(holdout_errors),
            "gradient":gradient(rate,TRAINING),
            "analytical_gradient":analytical_gradient(rate,TRAINING),
            "weighted_example":{"ordinary_rate":fit_rate(noisy),"weighted_rate":fitted,
                                "loss":weighted_loss(fitted,noisy,weights),
                                "curvature":curvature(noisy,weights)},
            "curvature":curvature(TRAINING),
            "weighted_loss":weighted_loss(rate,TRAINING,(1,2,1)),
            "rank_deficient_example":rank_deficient_example(),
            "runtime_certified":False,
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
