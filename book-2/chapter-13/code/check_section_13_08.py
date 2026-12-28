"""Independent reference checks for Book 02 Section 13.8."""
import math
from collections.abc import Callable
from fractions import Fraction
from section_13_06 import solve_qr
from section_13_03 import analyze
from section_13_08 import finite,solve_redundant_hedges,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_sweep() -> None:
    keys = ("RATE","CREDIT")
    names = ("BOND_A","BOND_B")
    rows = ((1,1),(2,2))
    spaces = analyze(rows,keys,names)
    assert spaces["rank"] == spaces["nullity"] == 1
    assert spaces["null_space_basis"] == [{"BOND_A":-1.0,"BOND_B":1.0}]
    limits = {"RATE":0.4,"CREDIT":1.1}
    for exponent in range(-256,257):
        lam = 2.0**exponent
        result = solve_redundant_hedges(lam,limits)
        w = Fraction(lam)
        # Cramer's rule on the two-by-two penalized normal equations.
        det = (5+w)**2 - 25
        t = (15*(5+w)-75)/det
        assert Fraction(result["exact_position_each"]) == t
        assert result["total_objective"] == float(Fraction(45,2)-15*t)
        assert result["data_objective"] == float(Fraction(5,2)*(3-2*t)**2)
        assert result["penalty_objective"] == float(w*t*t)
        assert all(g == 0 for g in result["gradient"].values())
        assert result["decision"] == ("ACCEPT" if exponent <= 0 else "REJECT")

    # Compare both coordinates and the complete loss to augmented Householder QR.
    augmented_keys = (*keys,"PENALTY_A","PENALTY_B")
    for i in range(-128,129):
        strength = 2.0**(i/8)
        d = math.sqrt(strength)
        qr = solve_qr(augmented_keys,names,(*rows,(d,0),(0,d)),
                      augmented_keys,(3,6,0,0))
        ridge = solve_redundant_hedges(strength,limits)
        for name in names:
            close(qr["positions"][name],ridge["positions"][name])
        assert math.isclose(qr["objective_half_squared_l2"],ridge["total_objective"],
                            rel_tol=1e-12)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_sweep()
    p=assessment()["reference"]
    close(p["positions"]["BOND_A"],1.25)
    close(p["positions"]["BOND_B"],1.25)
    close(p["achieved"]["RATE"],2.5)
    close(p["achieved"]["CREDIT"],5)
    close(p["residual_target_minus_achieved"]["RATE"],0.5)
    close(p["residual_target_minus_achieved"]["CREDIT"],1)
    close(p["data_objective"],0.625)
    close(p["penalty_objective"],3.125)
    close(p["total_objective"],3.75)
    for value in p["gradient"].values():
        close(value,0)
    assert p["factor_pass"]=={"RATE":False,"CREDIT":True}
    assert p["decision"]=="REJECT"
    assert not p["runtime_certified"]
    limits={"RATE":0.4,"CREDIT":1.1}
    low=solve_redundant_hedges(0.5,limits)
    high=solve_redundant_hedges(20,limits)
    assert low["positions"]["BOND_A"]>p["positions"]["BOND_A"]>high["positions"]["BOND_A"]
    rejects(ValueError,solve_redundant_hedges,0,limits)
    rejects(ValueError,solve_redundant_hedges,-1,limits)
    rejects(ValueError,solve_redundant_hedges,2,{"RATE":0.4})
    rejects(ValueError,solve_redundant_hedges,2,{"RATE":-1,"CREDIT":1.1})
    rejects(ValueError,solve_redundant_hedges,2,{"RATE":0.4,"CREDIT":float("nan")})
    rejects(TypeError,finite,True,"entry")
    boundary = {"RATE":0.5,"CREDIT":1.0}
    assert solve_redundant_hedges(2,boundary)["decision"] == "ACCEPT"
    for key in boundary:
        tighter = {**boundary,key:math.nextafter(boundary[key],0)}
        assert solve_redundant_hedges(2,tighter)["decision"] == "REJECT"
    tiny = solve_redundant_hedges(1e-16,{"RATE":0,"CREDIT":0})
    assert tiny["decision"] == "REJECT" and tiny["data_objective"] > 0
    assert solve_redundant_hedges(1e308,limits)["penalty_objective"] > 0
    rejects(ValueError,solve_redundant_hedges,1e-200,limits)
    rejects(ValueError,solve_redundant_hedges,math.inf,limits)
    rejects(ValueError,solve_redundant_hedges,2,limits,"USD")
    rejects(TypeError,solve_redundant_hedges,True,limits)
    print("PASS: Section 13.8 independent reference checks")

if __name__=="__main__":
    run()
