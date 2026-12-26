"""Independent reference checks for Book 02 Section 12.7."""
from collections.abc import Callable
import math
from section_12_07 import Pair,Rows,infinity_norm,Matrix2,Vector2,finite,inverse_rows,condition_inf,solve,perturbation_study,assessment

def close(a: float,b: float,rel: float=1e-8,abs_tol: float=1e-8) -> None:
    assert math.isclose(a,b,rel_tol=rel,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    report=assessment()
    stable=report["well_conditioned"]
    fragile=report["nearly_dependent"]
    close(stable["condition_number_inf"],3)
    close(fragile["condition_number_inf"],40004.0001)
    close(stable["before"]["positions"]["BOND_A"],2)
    close(stable["before"]["positions"]["BOND_B"],1)
    close(stable["after"]["positions"]["BOND_A"],2.01)
    close(stable["after"]["positions"]["BOND_B"],0.98)
    close(fragile["before"]["positions"]["HEDGE_A"],1)
    close(fragile["before"]["positions"]["HEDGE_B"],1)
    close(fragile["after"]["positions"]["HEDGE_A"],-9)
    close(fragile["after"]["positions"]["HEDGE_B"],11)
    close(fragile["after"]["gross"],20)
    assert stable["bound_satisfied"] and fragile["bound_satisfied"]
    assert not stable["high_sensitivity_warning"]
    assert fragile["high_sensitivity_warning"]
    assert not stable["runtime_certified"] and not fragile["runtime_certified"]
    a=Matrix2(("RATE","CREDIT"),("A","B"),((2,1),(1,-1)),"standardized_sensitivity")
    b=Vector2(("RATE","CREDIT"),(5,1),"standardized_exposure")
    assert solve(a,b)==solve(a,Vector2(("CREDIT","RATE"),(1,5),"standardized_exposure"))
    rejects(ValueError,condition_inf,Matrix2(("RATE","CREDIT"),("A","B"),((1,2),(2,4)),"standardized_sensitivity"))
    rejects(ValueError,solve,a,Vector2(("RATE","WRONG"),(5,1),"standardized_exposure"))
    rejects(ValueError,Matrix2,("RATE","RATE"),("A","B"),((1,2),(3,4)),"standardized_sensitivity")
    rejects(ValueError,Matrix2,("RATE","CREDIT"),("A","B"),((1,2),(3,)),"standardized_sensitivity")
    rejects(ValueError,Vector2,("RATE","CREDIT"),(1,float("nan")),"standardized_exposure")
    rejects(TypeError,finite,True,"entry")
    def matrix(rows: Rows) -> Matrix2:
        return Matrix2(("RATE","CREDIT"),("A","B"),rows,"standardized_sensitivity")
    def vector(values: Pair) -> Vector2:
        return Vector2(("RATE","CREDIT"),values,"standardized_exposure")
    close(infinity_norm(a.rows),3)
    close(infinity_norm(inverse_rows(a)),1)
    close(stable["relative_position_change_inf"],0.01)
    close(stable["worst_case_bound"],0.018)
    close(fragile["relative_position_change_inf"],10)
    close(fragile["worst_case_bound"],20.001)
    close(fragile["after"]["net"],2)
    rejects(ValueError,infinity_norm,((1,2),(3,)))
    rejects(ValueError,infinity_norm,())
    rejects(TypeError,infinity_norm,[b"12"])
    rejects(TypeError,Matrix2,{"A","B"},a.column_labels,a.rows,a.unit)
    rejects(TypeError,Vector2,b.labels,{1,2},b.unit)
    rejects(ValueError,perturbation_study,a,vector((0,0)),b)
    rejects(ValueError,perturbation_study,a,b,Vector2(("RATE","X"),(1,2),b.unit))
    rejects(ValueError,condition_inf,matrix(((1,0),(0,1e-15))))
    # The float 0.001 is slightly larger than 1/1000. Its reciprocal rounds up.
    zero = vector((0,0))
    below = perturbation_study(matrix(((1,0),(0,0.001))), b, zero)
    assert below["condition_number_inf"] == 1000 and not below["high_sensitivity_warning"]
    for scale in (1000,math.nextafter(1000,math.inf)):
        assert perturbation_study(matrix(((scale,0),(0,1))), b, zero)["high_sensitivity_warning"]
    assert perturbation_study(a,b,vector((2**-54,0)))["relative_target_change_inf"] == 0
    tiny=matrix(((5e-324,0),(0,5e-324)))
    assert condition_inf(tiny)==1
    assert solve(tiny,vector((5e-324,5e-324)))["positions"]=={"A":1.0,"B":1.0}
    assert condition_inf(matrix(((1e308,1e308),(1e308,-1e308))))==2
    assert solve(matrix(((3,0),(0,3))),vector((1,1)))["residual"]=={"RATE":2**-54,"CREDIT":2**-54}
    rejects(ValueError,inverse_rows,matrix(((1e308,1e-308),(0,1e308))))
    rejects(ValueError,solve,matrix(((1e308,0),(0,1e308))),vector((5e-324,0)))
    print("PASS: Section 12.7 independent reference checks")

if __name__=="__main__":
    run()
