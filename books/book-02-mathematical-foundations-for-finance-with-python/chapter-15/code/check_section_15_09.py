"""Independent analytic reference checks for Book 02 Section 15.9."""
import math
from collections.abc import Callable, Sequence
from itertools import product
from typing import ParamSpec
from decimal import Decimal, localcontext
from section_15_09 import (assessment,valuation,jacobian,hessians,
                           scenario,centered_jacobian_column,quadratic_form,Triple)

P = ParamSpec("P")

def close(a: float, b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-11),(a,b)

def vector(a: Sequence[float], b: Sequence[float]) -> None:
    assert len(a)==len(b)
    for x,y in zip(a,b):
        close(x,y)

def rejects(exc: type[Exception], fn: Callable[P, object], *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def path_series_reference(base: Triple, shock: Triple) -> tuple[tuple[Decimal, Decimal, Decimal], ...]:
    """Expand (p+u*dp)*exp(sign*(r+u*dr)*(t+u*dt)) through u**2.

    Decimal arithmetic and path coefficients avoid the engine's Jacobian,
    Hessians, dot product and quadratic-form helper.
    """
    with localcontext() as context:
        context.prec=90
        p,r,t=(Decimal(x) for x in base)
        dp,dr,dt=(Decimal(x) for x in shock)
        q=t*dr+r*dt
        z=dr*dt
        result=[]
        for sign,weight in ((Decimal(1),Decimal(1)),
                            (Decimal(-1),Decimal("0.5"))):
            scale=weight*(sign*r*t).exp()
            exact=weight*(p+dp)*(sign*(r+dr)*(t+dt)).exp()-scale*p
            first=scale*(dp+sign*p*q)
            correction=scale*(sign*p*z+p*q*q/2+sign*dp*q)
            result.append((exact,first,first+correction))
        return tuple(result)

def check_path_series() -> None:
    # Full signed shocks, isolated mixed pairs, single axes, and zero shock.
    cases: tuple[tuple[Triple, Triple], ...] = (
        ((1000,0.05,2),(100,0.01,0.5)),
        ((800,-0.03,3),(-25,-0.02,0.2)),
        ((1000,0.05,2),(100,0.01,0)),
        ((1000,0.05,2),(100,0,0.5)),
        ((1000,0.05,2),(0,0.01,0.5)),
        ((1000,0.05,2),(100,0,0)),
        ((1000,0.05,2),(0,0.01,0)),
        ((1000,0.05,2),(0,0,0.5)),
        ((1000,0.05,2),(0,0,0)),
    )
    grid = [((1000.0,r,t),(dp,dr,dt)) for r,t,dp,dr,dt in product(
        (-0.1,0.0,0.05,0.2), (0.5,2.0,10.0), (-100.0,0.0,100.0),
        (-0.01,0.0,0.01), (-0.5,0.0,0.5))]
    for base,shock in [*cases, *grid]:
        report=scenario(base,shock)
        expected=path_series_reference(base,shock)
        for index, observed in enumerate((report["exact_changes"], report["first_order_changes"],
                                          report["second_order_changes"])):
            vector(observed,tuple(float(row[index]) for row in expected))
        close(report["portfolio_exact_change"], float(sum(row[0] for row in expected)))
        for index, signed, absolute, change, error, magnitude in (
            (1, report["first_order_errors"], report["absolute_first_order_errors"],
             report["portfolio_first_order_change"], report["portfolio_first_order_error"],
             report["absolute_portfolio_first_order_error"]),
            (2, report["second_order_errors"], report["absolute_second_order_errors"],
             report["portfolio_second_order_change"], report["portfolio_second_order_error"],
             report["absolute_portfolio_second_order_error"])):
            errors=tuple(float(row[index]-row[0]) for row in expected)
            vector(signed,errors)
            vector(absolute,tuple(abs(x) for x in errors))
            portfolio_error=float(sum(row[index]-row[0] for row in expected))
            close(change,float(sum(row[index] for row in expected)))
            close(error,portfolio_error)
            close(magnitude,abs(portfolio_error))


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    check_path_series()
    rejects(TypeError, quadratic_form, ((True,),), (1,))
    rejects(ValueError, quadratic_form, ((1, 2),), (1,))
    rejects(ValueError, scenario, (1, 2), (1, 2, 3))
    tiny = scenario((1000,0.05,2),(1e-16,0,0))
    assert math.isclose(tiny["exact_changes"][0],1e-16*math.exp(0.1),rel_tol=1e-14)
    assert math.isclose(tiny["exact_changes"][1],5e-17*math.exp(-0.1),rel_tol=1e-14)
    assert tiny["second_order_errors"] == (0,0)
    assert jacobian(5e-324,0,1)[1][0] == 0.5
    assert hessians(1e-300,0,1e200)[0][1][1] == 1e100
    a=assessment()
    e=math.exp(0.1)
    d=math.exp(-0.1)
    vector(a["base_values"],(1000*e,500*d))
    vector(a["shocked_values"],(1100*math.exp(0.15),550*math.exp(-0.15)))
    vector(a["jacobian"][0],(e,2000*e,50*e))
    vector(a["jacobian"][1],(0.5*d,-1000*d,-25*d))
    h1,h2=a["hessians"]
    vector(h1[0],(0,2*e,0.05*e))
    vector(h1[1],(2*e,4000*e,1100*e))
    vector(h1[2],(0.05*e,1100*e,2.5*e))
    vector(h2[0],(0,-d,-0.025*d))
    vector(h2[1],(-d,2000*d,-450*d))
    vector(h2[2],(-0.025*d,-450*d,1.25*d))
    for h in (h1,h2):
        for i in range(3):
            for j in range(3):
                close(h[i][j],h[j][i])
    vector(a["exact_changes"],(
        1100*math.exp(0.15)-1000*e,
        550*math.exp(-0.15)-500*d))
    vector(a["first_order_changes"],(145*e,27.5*d))
    vector(a["second_order_changes"],(155.5125*e,23.25625*d))
    for i in range(2):
        close(a["first_order_errors"][i],
              a["first_order_changes"][i]-a["exact_changes"][i])
        close(a["second_order_errors"][i],
              a["second_order_changes"][i]-a["exact_changes"][i])
    close(a["portfolio_exact_change"],sum(a["exact_changes"]))
    close(a["portfolio_first_order_change"],sum(a["first_order_changes"]))
    close(a["portfolio_second_order_change"],sum(a["second_order_changes"]))
    for col in range(3):
        vector(a["finite_difference_columns"][col],
               (a["jacobian"][0][col],a["jacobian"][1][col]))
    zero=scenario((1000,0.05,2),(0,0,0))
    vector(zero["exact_changes"],(0,0))
    vector(zero["first_order_changes"],(0,0))
    vector(zero["second_order_changes"],(0,0))
    rejects(ValueError,valuation,0,0.05,2)
    rejects(ValueError,scenario,(1000,0.05,2),(-1100,0,0))
    rejects(ValueError,scenario,(1000,0.05,2),(0,0,-3))
    rejects(ValueError,centered_jacobian_column,(1000,0.05,0),2,1e-4)
    rejects(TypeError,valuation,True,0.05,2)
    rejects(ValueError,valuation,1000,float("nan"),2)
    assert a["runtime_certified"] is False
    assert a["independent_review_completed"] is False
    print("PASS: Section 15.9 independent reference checks")

if __name__=="__main__":
    run()
