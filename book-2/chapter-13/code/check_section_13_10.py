"""Independent chapter-wide reference checks for Section 13.10."""
import math
from fractions import Fraction
from itertools import product
from section_13_10 import assessment
from section_13_06 import solve_qr
from section_13_07 import solve_weighted
from section_13_08 import solve_redundant_hedges
from section_13_09 import analyze


def close(a: float, b: float) -> None:
    assert math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-10), (a, b)


def capstone() -> None:
    factors = ("RATE", "CREDIT", "LIQUIDITY")
    names = ("BOND_A", "BOND_B")
    units = dict.fromkeys(factors, "standardized_exposure")
    limits = dict(zip(factors, (0.4, 0.4, 0.25), strict=True))
    for a, b, c in product(range(-2, 7), repeat=3):
        # The residual lies on the normal (-1,-1,1) to the attainable plane.
        d = Fraction(c - a - b, 3)
        expected = (a + d, b + d)
        flags = {k: abs(d) <= lim for k, lim in limits.items()}
        for scale in (1, 1000):
            labels = units if scale == 1 else {**units, "RATE": "milli_exposure"}
            result = analyze(
                factors, names, ((scale, 0), (0, 1), (1, 1)),
                {"RATE": a * scale, "CREDIT": b, "LIQUIDITY": c},
                {"RATE": scale, "CREDIT": 1, "LIQUIDITY": 1},
                {**limits, "RATE": limits["RATE"] * scale}, labels,
                target_units=labels, scale_units=labels, limit_units=labels,
            )
            for name, x in zip(names, expected, strict=True):
                close(result["positions"][name], float(x))
                close(result["weighted_gradient"][name], 0)
            for key, z in zip(factors, (-d, -d, d), strict=True):
                close(result["standardized_residual"][key], float(z))
                raw = float(z) * (scale if key == "RATE" else 1)
                close(result["residual_target_minus_achieved"][key], raw)
            close(result["weighted_objective"], float(3*d*d/2))
            assert result["factor_pass"] == flags
            assert result["decision"] == ("ACCEPT" if all(flags.values()) else "REJECT")
    try:
        analyze(factors, names, ((1, 1), (0, 0), (1, 1)),
                {"RATE": 2, "CREDIT": 3, "LIQUIDITY": 6},
                dict.fromkeys(factors, 1.0), limits, units)
    except ValueError as error:
        assert str(error) == "full column rank required"
    else:
        raise AssertionError("Analyzer accepted duplicate columns")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without optimization")
    capstone()
    report=assessment()
    assert report["chapter"]=="13" and report["section"]=="13.10"
    close(report["qr_positions"]["BOND_A"],7/3)
    close(report["qr_positions"]["BOND_B"],10/3)
    close(report["qr_objective"],1/6)
    close(report["weighted_position"],3.25)
    close(report["weighted_objective"],0.0625)
    close(report["ridge_positions"]["BOND_A"],1.25)
    close(report["ridge_positions"]["BOND_B"],1.25)
    close(report["ridge_total_objective"],3.75)
    assert report["project_decision"]=="REJECT"
    assert not report["runtime_certified"]
    assert not report["independent_review_completed"]
    f=("RATE","CREDIT","LIQUIDITY")
    instruments=("BOND_A","BOND_B")
    matrix=((1,0),(0,1),(1,1))
    target={"RATE":2,"CREDIT":3,"LIQUIDITY":6}
    scales={k:1 for k in f}
    limits={"RATE":0.4,"CREDIT":0.4,"LIQUIDITY":0.25}
    units={k:"standardized_exposure" for k in f}
    project=analyze(f,instruments,matrix,target,scales,limits,units)
    close(project["weighted_objective"],1/6)
    assert project["factor_pass"]["LIQUIDITY"] is False
    assert project["decision"]=="REJECT"
    weighted=solve_weighted(("RATE","CREDIT"),
        {"RATE":1,"CREDIT":2},{"RATE":3,"CREDIT":7},
        {"RATE":1,"CREDIT":2},{"RATE":0.2,"CREDIT":0.6},
        {"RATE":"rate_units","CREDIT":"credit_units"})
    close(weighted["weighted_gradient"],0)
    ridge=solve_redundant_hedges(2,{"RATE":0.4,"CREDIT":1.1})
    close(ridge["data_objective"]+ridge["penalty_objective"],ridge["total_objective"])
    close(weighted["residual_target_minus_achieved"]["RATE"], -0.25)
    close(weighted["residual_target_minus_achieved"]["CREDIT"], 0.5)
    close(weighted["standardized_residual"]["CREDIT"], 0.25)
    close(ridge["data_objective"], 0.625)
    close(ridge["penalty_objective"], 3.125)
    try:
        solve_qr(("RATE","CREDIT"),("A","B"),
                 ((1,1),(2,2)),("RATE","CREDIT"),(3,6))
    except ValueError as error:
        assert str(error) == "dependent columns in represented input"
    else:
        raise AssertionError("QR accepted duplicate columns")
    print("PASS: Section 13.10 chapter-wide reference checks")

if __name__=="__main__":
    run()
