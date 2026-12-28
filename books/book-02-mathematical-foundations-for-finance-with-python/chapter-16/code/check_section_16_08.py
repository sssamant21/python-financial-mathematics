"""Independent analytic checks for Book 02 Section 16.8; not certification."""
import math
from itertools import product
from decimal import Decimal, localcontext
from section_16_08 import analytical_gradient

if not __debug__:
    raise SystemExit("Run with assertions enabled")

from section_16_08 import TRAINING,assessment,price,metrics,weighted_loss,fit_rate,curvature,gradient

def near(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8),(a,b)

def check_weighted() -> None:
    with localcontext() as ctx:
        ctx.prec = 100
        for t, p, q, w in product((1,2,4), (980,1040,1110), (950,1080,1150), (0,1,3,8)):
            rows = ((1, p),(t,q))
            weights = (1,w)
            # Average the individually implied rates with squared-sensitivity weights.
            a = Decimal(p-1000)/1000
            b = Decimal(q-1000)/(1000*t)
            ref = (a+w*t*t*b)/(1+w*t*t)
            r = fit_rate(rows,weights)
            assert r == float(ref) == fit_rate(rows,(7,7*w))
            assert curvature(rows,weights) == 1_000_000*(1+w*t*t)
            g = 1000*(1000*Decimal(r)+1000-p)+1000*w*t*(1000*t*Decimal(r)+1000-q)
            assert analytical_gradient(r,rows,weights) == float(g)
    for invalid in ((0,0),(-1,1),(1,), (1,math.nan)):
        try:
            fit_rate(((1,1040),(1,1080)),invalid)
        except ValueError:
            continue
        raise AssertionError("invalid weights accepted")

def run() -> None:
    check_weighted()
    a=assessment()
    assert a["weighted_example"] == {"ordinary_rate":0.06,"weighted_rate":0.07,
                                     "loss":600.0,"curvature":4_000_000.0}
    assert weighted_loss(0.06,((1,1040),(1,1080)),(1,3)) == 800
    assert gradient(2**-55,((1,1000),)) == 0
    assert analytical_gradient(2**-55,((1,1000),)) == 1_000_000*2**-55
    assert a["analytical_gradient"] == 700_000 / 2**54
    near(a["fitted_rate"],0.05)
    assert a["training_residuals"]==(0.0,0.0,0.0)
    assert a["holdout_residuals"]==(-1.0,)
    near(a["training_metrics"]["rmse"],0)
    near(a["holdout_metrics"]["rmse"],1)
    near(a["holdout_metrics"]["bias"],-1)
    near(a["gradient"],0)
    near(a["curvature"],14_000_000)
    near(a["weighted_loss"],0)
    near(price(0.05,4),1200)
    near(metrics((-1,0,1))["mae"],2/3)
    near(metrics((-1,0,1))["rmse"],math.sqrt(2/3))
    near(metrics((-1,0,1))["bias"],0)
    near(metrics((-1,0,1))["max_abs"],1)
    near(weighted_loss(0.04,((1,1050),),(2,)),100)
    near(fit_rate(TRAINING),0.05)
    near(gradient(0.05,TRAINING),0)
    near(curvature(TRAINING),14_000_000)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 16.8 analytic reference checks")

if __name__=="__main__":
    run()
