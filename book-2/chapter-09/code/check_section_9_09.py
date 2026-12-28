"""Independent reference checks for Section 9.9 chapter project."""
import json
import math
from typing import Callable
from decimal import Decimal, localcontext
from section_9_08 import parallel_report

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")

from section_9_09 import finite, validate_flows, baseline, scenario, project_report

def close(a: float, b: float, rel_tol: float=1e-9, abs_tol: float=1e-8) -> None:
    assert math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol), (a, b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected " + exc.__name__)

def run() -> None:
    sample: list[tuple[float, float]] = [(120, 0.5), (120, 1), (120, 2), (1120, 3)]
    r = 0.04
    discounted = [c * math.exp(-r * t) for c, t in sample]
    expected_v = math.fsum(discounted)
    expected_d1 = -math.fsum(t * v for (_, t), v in zip(sample, discounted))
    expected_d2 = math.fsum(t*t*v for (_, t), v in zip(sample, discounted))
    b = baseline(sample, r)
    close(b["value"], expected_v)
    close(b["first"], expected_d1)
    close(b["second"], expected_d2)
    assert b["convexity"] + 1e-12 >= b["duration"]**2
    one = baseline([(10000, 5)], 0.04)
    close(one["duration"], 5)
    close(one["convexity"], 25)
    report = project_report(sample, r, [-100, -50, 0, 50, 100])
    assert len(report["scenarios"]) == 5
    assert report["validation"]["in_model_bound_checks_pass"]
    assert not report["validation"]["runtime_certified"]
    assert not report["validation"]["independent_review_completed"]
    json.dumps(report, allow_nan=False)
    for row in report["scenarios"]:
        h = row["shock_bp"] / 10000
        exact = math.fsum(v * math.expm1(-t*h)
                          for (_, t), v in zip(sample, discounted))
        close(row["exact_change"], exact)
        close(row["linear_change"], expected_d1*h)
        close(row["quadratic_change"], expected_d1*h + 0.5*expected_d2*h*h)
        assert row["linear_bound_pass"] and row["quadratic_bound_pass"]
        if h > 0:
            assert row["exact_change"] < 0
        if h < 0:
            assert row["exact_change"] > 0
        if h == 0:
            close(row["exact_change"], 0)
            close(row["linear_change"], 0)
            close(row["quadratic_change"], 0)
    for h_bp in (-100, -1, 0, 1, 100):
        row = scenario([(10000, 5)], 0.04, h_bp)
        v = 10000*math.exp(-0.2)
        h = h_bp/10000
        close(row["exact_change"], v*math.expm1(-5*h))
        assert row["linear_bound_pass"] and row["quadratic_bound_pass"]
    rejects(ValueError, validate_flows, [])
    rejects(ValueError, baseline, [(0, 1)], 0.04)
    rejects(ValueError, baseline, [(100, -1)], 0.04)
    rejects(ValueError, project_report, sample, 0.04, [0, 50])
    rejects(ValueError, project_report, sample, 0.04, [-50, 50])
    rejects(TypeError, finite, True, "value")
    rejects(ValueError, finite, float("nan"), "value")
    tiny = math.ulp(0.)
    for invalid in ([-tiny,0.,tiny],[-1.,0.,tiny],[-tiny,0.,1.]):
        rejects(ValueError, project_report, sample, r, invalid)
    assert scenario([(1,1)],0,tiny)["shock_decimal"] == 0
    ladder = [-100,-50,-25,-10,0,10,25,50,100]
    full = project_report(iter(sample), r, iter(ladder))
    previous = parallel_report(sample,r,ladder)
    assert [x["shock_bp"] for x in full["scenarios"]] == ladder
    assert json.loads(json.dumps(full,allow_nan=False)) == full
    with localcontext() as ctx:
        ctx.prec = 110
        for result, prior in zip(full["scenarios"],previous["scenarios"],strict=True):
            assert result["exact_value"] == prior["exact_value"]
            assert result["exact_change"] == prior["exact_change"]
            assert result["linear_change"] == prior["linear_change"]
            assert result["quadratic_change"] == prior["quadratic_change"]
            bump = Decimal(result["shock_bp"]/10000)
            e1 = e2 = upper1 = upper2 = Decimal(0)
            for cash, years in sample:
                discounted_cash = Decimal(cash)*(-Decimal(r)*Decimal(years)).exp()
                x = -bump*Decimal(years)
                residual = discounted_cash*(x.exp()-1-x)
                e1 += residual
                e2 += residual-discounted_cash*x*x/2
                high = max(discounted_cash,discounted_cash*x.exp())
                upper1 += high*x*x/2
                upper2 += high*abs(x)**3/6
            assert result["linear_error"] == float(e1)
            assert result["quadratic_error"] == float(e2)
            assert result["linear_bound"] == float(upper1)
            assert result["quadratic_bound"] == float(upper2)
            assert 0 <= e1 <= upper1 and abs(e2) <= upper2
            assert e2*bump <= 0
    print("PASS: Section 9.9 project reference checks")

if __name__ == "__main__":
    run()
