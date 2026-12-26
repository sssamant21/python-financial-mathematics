"""Independent reference checks for Section 12.8."""
from collections.abc import Callable
from itertools import permutations, product
import math
from section_12_08 import Evaluation,ExposureMatrix,Vector,finite,evaluate,assessment

def close(a: float | None,b: float) -> None:
    assert a is not None
    assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_limits() -> None:
    matrix = ExposureMatrix(("R",),("X",),((1,),),"standardized_sensitivity")
    def case(x: float, target: float, limit: float) -> Evaluation:
        return evaluate(matrix,Vector(("X",),(x,),"quantity"),
                        Vector(("R",),(target,),"standardized_exposure"),
                        Vector(("R",),(limit,),"standardized_exposure"))
    for sign in (1,-1):
        for amount, expected in ((math.nextafter(1,0),True),(1,True),(math.nextafter(1,2),False)):
            result = case(sign*amount,0,1)
            assert result["accepted"] is expected
            assert result["relative_target_residual_inf"] is None
            assert result["absolute_residual"]["R"] == amount
            assert result["residual_target_minus_actual"]["R"] == -sign*amount
    zero = case(0,0,0)
    assert zero["accepted"] and zero["relative_target_residual_inf"] == 0
    assert zero["normwise_backward_error_inf"] == 0
    # Exact residual 1 + 2**-54 displays as 1 but exceeds the limit.
    rounded = case(-2**-54,1,1)
    assert rounded["residual_inf"] == 1 and not rounded["accepted"]
    assert case(-3,-2,1)["residual_target_minus_actual"]["R"] == 1


def check_orders() -> None:
    orders = tuple(permutations((0,1)))
    for fi,ii,pi,bi,ti in product(orders,repeat=5):
        factors = ("RATE","CREDIT")
        instruments = ("A","B")
        data = ((2,1),(1,-1))
        unit = "standardized_exposure"
        m = ExposureMatrix(tuple(factors[i] for i in fi),tuple(instruments[j] for j in ii),
                           tuple(tuple(data[i][j] for j in ii) for i in fi),"standardized_sensitivity")
        p = Vector(tuple(instruments[i] for i in pi),tuple((1.9,1.1)[i] for i in pi),"quantity")
        b = Vector(tuple(factors[i] for i in bi),tuple((5,1)[i] for i in bi),unit)
        t = Vector(tuple(factors[i] for i in ti),tuple((0.15,0.10)[i] for i in ti),unit)
        r = evaluate(m,p,b,t)
        assert r["factor_pass"] == {"RATE":True,"CREDIT":False} and not r["accepted"]
        close(r["absolute_residual"]["RATE"],0.1)
        close(r["absolute_residual"]["CREDIT"],0.2)
        assert (r["factors"],r["instruments"],r["sensitivities"]) == (m.factors,m.instruments,m.rows)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_limits()
    check_orders()
    report=assessment()
    assert report["exact"]["accepted"]
    assert not report["imperfect"]["accepted"]
    imperfect=report["imperfect"]
    close(imperfect["achieved"]["RATE"],4.9)
    close(imperfect["achieved"]["CREDIT"],0.8)
    close(imperfect["residual_target_minus_actual"]["RATE"],0.1)
    close(imperfect["residual_target_minus_actual"]["CREDIT"],0.2)
    close(imperfect["residual_inf"],0.2)
    close(imperfect["relative_target_residual_inf"],0.04)
    close(imperfect["normwise_backward_error_inf"],0.2/10.7)
    assert imperfect["factor_pass"]=={"RATE":True,"CREDIT":False}
    a=ExposureMatrix(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    p=Vector(("BOND_A","BOND_B"),(1.9,1.1),"quantity")
    b=Vector(("RATE","CREDIT"),(5,1),"standardized_exposure")
    limits=Vector(("RATE","CREDIT"),(0.15,0.10),"standardized_exposure")
    assert evaluate(a,p,b,limits)==imperfect
    rejects(ValueError,evaluate,a,p,Vector(("RATE","WRONG"),(5,1),"standardized_exposure"),limits)
    rejects(ValueError,evaluate,a,p,b,Vector(("RATE","CREDIT"),(-1,0.1),"standardized_exposure"))
    rejects(ValueError,ExposureMatrix,("RATE","RATE"),("A","B"),((1,2),(3,4)),"standardized_sensitivity")
    rejects(ValueError,ExposureMatrix,("RATE","CREDIT"),("A","B"),((1,2),(3,)),"standardized_sensitivity")
    rejects(ValueError,Vector,("RATE",),(float("nan"),),"standardized_exposure")
    rejects(TypeError,finite,True,"value")
    rejects(TypeError,Vector,"AB",(1,2),"quantity")
    rejects(TypeError,Vector,p.labels,{1,2},"quantity")
    rejects(TypeError,ExposureMatrix,set(a.factors),a.instruments,a.rows,a.unit)
    rejects(TypeError,ExposureMatrix,a.factors,a.instruments,(b"12",b"34"),a.unit)
    rejects(ValueError,evaluate,a,p,b,Vector(b.labels,(1,2),"USD"))
    rejects(ValueError,evaluate,a,p,b,Vector(("RATE",),(1,),b.unit))
    rejects(ValueError,evaluate,a,Vector(p.labels,p.values,"USD"),b,limits)
    rejects(ValueError,ExposureMatrix,a.factors,a.instruments,a.rows,"USD")
    assert not imperfect["runtime_certified"]
    print("PASS: Section 12.8 independent reference checks")

if __name__=="__main__":
    run()
