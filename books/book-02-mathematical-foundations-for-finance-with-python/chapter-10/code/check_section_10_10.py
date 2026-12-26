"""Independent checks for Chapter 10 integrated assessment."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from section_10_10 import Assessment
from section_10_06 import p_integral_from_one
from section_10_08 import equal_payment_pv, continuous_pv
from section_10_10 import assessment
from section_10_09 import Stream,Curve,analytic_pv,numerical_pv,discrete_pv
from section_10_07 import integrate
from section_10_06 import perpetuity_pv,tail_value

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 1e-7) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def moment(r: Decimal, k: Decimal, power: int, years: int = 4) -> Decimal:
    # Expand exp(-rt) and exp(-kt²/2) separately, then integrate each product.
    total = Decimal(0)
    a = Decimal(1)
    for i in range(45):
        b = Decimal(1)
        for j in range(30 if k else 1):
            degree = 1 + power + i + 2*j
            total += a*b*years**degree/degree
            b *= -k/(2*(j+1))
        a *= -r/(i+1)
    return total


def check_portfolio(report: Assessment) -> None:
    case = report["integrated_case"]
    grids = case["simpson_reconciliation"]
    assert [g["subintervals"] for g in grids] == [128, 256, 512]
    assert report["numerical_contract"]["affine_simpson_subintervals"] == 512
    assert report["numerical_contract"]["flat_reconciliation_tolerance"] == 1e-6
    with localcontext() as ctx:
        ctx.prec = 80
        exercise9 = 900*moment(Decimal("0.03"), Decimal("0.004"), 0, 3)
        close(report["examples"]["affine_level_pv"], float(exercise9), 0, 2e-11)
        for base, slope in (("0.05", "0"), ("0.03", "0.005")):
            r, k = Decimal(base), Decimal(slope)
            net = r - Decimal("0.02")
            m0, m1 = moment(r, k, 0), moment(r, k, 1)
            components = [1000*m0, 200*m0 + 50*m1, 150*moment(net, k, 0)]
            payment = 500*(-2*r-2*k).exp()
            total = float(sum(components, payment))
            derivative = -(1200*m1 + 50*moment(r, k, 2) + 150*moment(net, k, 1) + 2*payment)
            if k:
                close(case["affine_numerical_total"], total, 0, 3e-11)
                estimate = case["affine_rate_derivative_1bp_bump"]
            else:
                for actual, expected in zip(case["flat_analytic_components"], components, strict=True):
                    close(actual, float(expected), 0, 2e-12)
                close(case["flat_analytic_discrete"], float(payment), 0, 1e-12)
                close(case["flat_analytic_total"], total, 0, 2e-12)
                for grid in grids:
                    close(grid["total_pv"], total, 0, 4e-10)
                    assert grid["absolute_error"] == abs(grid["total_pv"] - case["flat_analytic_total"])
                estimate = case["flat_rate_derivative_1bp_bump"]
            close(estimate, float(derivative), 0, 0.0002)


def check_boundaries() -> None:
    assert tail_value(1, 0, 0.04, 115.12) > 0.25
    assert tail_value(1, 0, 0.04, 115.13) < 0.25
    rejects(ValueError, p_integral_from_one, 1)
    assert p_integral_from_one(1.5) == 2
    rejects(ValueError, integrate, math.exp, 0, 1, 15, "simpson")
    target = continuous_pv(100, 0.05, 1)
    previous = [math.inf]*3
    for n in (2, 4, 8, 16):
        values = [equal_payment_pv(100, 0.05, 1, n, t) for t in ("begin", "mid", "end")]
        assert values[0] > target > values[1] > values[2]
        errors = [abs(v-target) for v in values]
        assert all(e < p for e, p in zip(errors, previous))
        previous = errors


def run() -> None:
    report=assessment()
    check_portfolio(report)
    check_boundaries()
    e=report["examples"]
    close(e["accumulation_linear"],1470)
    close(e["fundamental_theorem_at_2"],1280/3)
    close(e["substitution_integral"],1-math.exp(-4))
    close(e["level_stream_pv"],analytic_pv(Stream("constant",1500),Curve(0.04),4))
    close(e["growing_stream_pv"],analytic_pv(Stream("exponential",800,0.025),Curve(0.05),5))
    close(e["growth_matches_discount_pv"],analytic_pv(Stream("exponential",800,0.05),Curve(0.05),5))
    close(e["zero_rate_linear_pv"],analytic_pv(Stream("linear",1000,100),Curve(0),2))
    close(e["level_perpetuity_pv"],perpetuity_pv(900,0,0.045))
    close(e["growing_perpetuity_pv"],perpetuity_pv(1200,0.02,0.06))
    close(e["tail_one_percent_years"],math.log(100)/0.04)
    close(e["discrete_two_payments_pv"],discrete_pv([(1,500),(2,500)],Curve(0.05)))
    close(e["quadrature_midpoint"],0.3125)
    close(e["quadrature_trapezoid"],0.375)
    close(e["quadrature_simpson"],1/3)
    case=report["integrated_case"]
    grids=case["simpson_reconciliation"]
    assert len(grids)==3
    assert case["maximum_reported_absolute_discrepancy"] == max(row["absolute_error"] for row in grids)
    assert report["model"]["horizon_years"] == 4
    assert report["model"]["payments"] == [{"time_years":2,"amount":500}]
    assert report["units"]["parallel_shift_derivative"] == "currency*years"
    assert report["units"]["curve_slope"] == "1/year^2"
    assert report["numerical_contract"]["flat_simpson_subintervals"] == [row["subintervals"] for row in grids]
    assert report["numerical_contract"]["parallel_shift_bump"] == 0.0001
    assert report["numerical_contract"]["refinement_is_error_certificate"] is False
    assert len(report["assumptions"]) == 4
    assert grids[-1]["absolute_error"]<1e-6
    assert grids[-1]["absolute_error"]<=grids[0]["absolute_error"]+1e-10
    assert case["flat_rate_derivative_1bp_bump"]<0
    assert case["affine_rate_derivative_1bp_bump"]<0
    assert case["affine_numerical_total"]>0
    rejects(ValueError,perpetuity_pv,1000,0.05,0.05)
    rejects(ValueError,integrate,lambda t:t,0,1,3,"simpson")
    rejects(ValueError,analytic_pv,Stream("constant",1000),Curve(0.03,0.005),4)
    assert report["runtime_certified"] is False
    assert report["independent_review_completed"] is False
    print("PASS: Section 10.10 independent reference checks")

if __name__=="__main__":
    run()
