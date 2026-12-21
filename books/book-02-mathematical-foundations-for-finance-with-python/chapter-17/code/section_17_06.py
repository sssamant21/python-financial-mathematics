"""Book 02 Section 17.6: two-asset convex quadratic programming lab."""
import json
import math
from fractions import Fraction

def finite(value,name):
    if type(value) not in (int,float):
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

def report_float(q,name):
    try: value=float(q)
    except OverflowError as exc:
        raise ValueError(f"{name} outside floating-point range") from exc
    if q and value==0:
        raise ValueError(f"{name} underflow")
    return value

def variance(w1,w2):
    x,y=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    return report_float((4*x*x+2*x*y+9*y*y)/100,"variance")

def gradient(w1,w2):
    x,y=Fraction(finite(w1,"w1")),Fraction(finite(w2,"w2"))
    return (report_float((4*x+y)/50,"gradient1"),
            report_float((x+9*y)/50,"gradient2"))

def positive_definite():
    return Q[0][0]>0 and Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0]>0

def solve(cap=0.6):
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

def kkt_report(solution,tolerance=1e-9):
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
    def display(q,name):
        return report_float(q,name+" residual")
    return {"equality_residual":display(equality,"equality"),
            "inequalities":tuple(display(v,"inequality") for v in g),
            "stationarity":tuple(display(v,"stationarity") for v in stationarity),
            "complementarity":tuple(display(v,"complementarity") for v in products),
            "passes":abs(equality)<=tol and all(z<=tol for z in g)
            and all(v>=-tol for v in m)
            and all(abs(z)<=tol for z in stationarity)
            and all(abs(z)<=tol for z in products)}

def assessment():
    solution=solve()
    return {"covariance":SIGMA,"canonical_hessian":Q,
            "positive_definite":positive_definite(),
            "solution":solution,"kkt":kkt_report(solution),
            "benchmark":solve(1.0),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
