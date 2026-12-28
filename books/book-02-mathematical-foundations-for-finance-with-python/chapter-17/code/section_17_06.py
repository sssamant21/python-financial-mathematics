"""Book 02 Section 17.6: two-asset convex quadratic programming lab."""
import json
import math
from fractions import Fraction

from collections.abc import Mapping
from typing import TypedDict

Pair = tuple[float, float]
Solution = TypedDict("Solution", {
    "weights": Pair, "variance": float, "gradient": Pair, "lambda": float,
    "multipliers": tuple[float, float, float], "cap": float
})

class Report(TypedDict):
    equality_residual: float
    inequalities: tuple[float, ...]
    stationarity: tuple[float, ...]
    complementarity: tuple[float, ...]
    dual_multipliers: tuple[float, ...]
    dual_violation: float
    tolerance: float
    passes: bool

class Assessment(TypedDict):
    covariance: tuple[Pair, Pair]
    canonical_hessian: tuple[Pair, Pair]
    positive_definite: bool
    solution: Solution
    kkt: Report
    benchmark: Solution
    benchmark_kkt: Report
    runtime_certified: bool
    independent_review_completed: bool

def finite(value: object, name: str) -> float:
    if not isinstance(value, (int,float)) or type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

SIGMA=((0.04,0.01),(0.01,0.09))
Q=((0.08,0.02),(0.02,0.18))

def report_float(q: Fraction, name: str) -> float:
    try: value=float(q)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if q and value==0:
        raise ValueError(f"{name} underflow")
    return value

def variance(w1: float, w2: float) -> float:
    x,y=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    return report_float((4*x*x+2*x*y+9*y*y)/100,"variance")

def gradient(w1: float, w2: float) -> Pair:
    x,y=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    return (report_float((4*x+y)/50,"gradient1"),
            report_float((x+9*y)/50,"gradient2"))

def positive_definite() -> bool:
    return Q[0][1] == Q[1][0] and Q[0][0]>0 and Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0]>0

def solve(cap: float = 0.6) -> Solution:
    u=finite(cap,"cap")
    if not 0<=u<=1:
        raise ValueError("cap must lie in [0,1]")
    # Solve the stated decimal-coefficient model before displaying floats.
    exact_x=min(Fraction(u),Fraction(8,11))
    x,y=float(exact_x),float(1-exact_x)
    grad=gradient(x,y)
    lam=float((8*exact_x-9)/50)
    mu_cap=float(max(Fraction(0),(8-11*exact_x)/50))
    return {"cap":u,"weights":(x,y),"variance":variance(x,y),
            "gradient":grad,"lambda":lam,
            "multipliers":(0.0,0.0,mu_cap)}

def kkt_report(solution: Mapping[str, object], tolerance: float = 1e-9) -> Report:
    tol=finite(tolerance,"tolerance")
    if tol<0:
        raise ValueError("tolerance must be nonnegative")
    weights,multipliers=solution["weights"],solution["multipliers"]
    if not isinstance(weights,(list,tuple)) or len(weights)!=2:
        raise ValueError("two weights required")
    if not isinstance(multipliers,(list,tuple)) or len(multipliers)!=3:
        raise ValueError("three inequality multipliers required")
    a,b=(Fraction(finite(v,"weight")) for v in weights)
    m=tuple(Fraction(finite(v,"multiplier")) for v in multipliers)
    lam=Fraction(finite(solution["lambda"],"lambda"))
    u=Fraction(finite(solution["cap"],"cap"))
    if not 0<=u<=1:
        raise ValueError("cap must lie in [0,1]")
    g=(-a,-b,a-u)
    stationarity=((4*a+b)/50+lam-m[0]+m[2],
                  (a+9*b)/50+lam-m[1])
    products=tuple(v*z for v,z in zip(m,g))
    equality=a+b-1
    def display(q: Fraction, name: str) -> float:
        return report_float(q,name+" residual")
    return {"tolerance":tol, "dual_multipliers":tuple(map(float,m)),
            "dual_violation":max(0.0, -float(min(m))),
            "equality_residual":display(equality,"equality"),
            "inequalities":tuple(display(v,"inequality") for v in g),
            "stationarity":tuple(display(v,"stationarity") for v in stationarity),
            "complementarity":tuple(display(v,"complementarity") for v in products),
            "passes":abs(equality)<=tol and all(z<=tol for z in g)
            and all(v>=-tol for v in m)
            and all(abs(z)<=tol for z in stationarity)
            and all(abs(z)<=tol for z in products)}

def verify_solution(solution: Solution, cap: float) -> Report:
    """Check the requested model and displayed fields separately from KKT."""
    report = kkt_report(solution)
    weights = solution["weights"]
    if (solution["cap"] != cap or not report["passes"]
            or solution["variance"] != variance(*weights)
            or solution["gradient"] != gradient(*weights)):
        raise ValueError("inconsistent QP solution")
    return report

def assessment() -> Assessment:
    solution=solve()
    benchmark=solve(1.0)
    return {"covariance":SIGMA,"canonical_hessian":Q,
            "positive_definite":positive_definite(),
            "solution":solution,"kkt":verify_solution(solution,0.6),
            "benchmark":benchmark,"benchmark_kkt":verify_solution(benchmark,1.0),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
