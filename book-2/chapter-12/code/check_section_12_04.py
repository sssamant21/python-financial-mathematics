"""Independent reference checks for Section 12.4."""
from collections.abc import Callable
import math
from section_12_04 import Solution,Matrix,Vector,finite,solve,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_boundaries() -> None:
    eq = ("RATE", "CREDIT")
    ids = ("A", "B")
    unit = "standardized_sensitivity"
    target = Vector(eq, (0,0), "standardized_exposure")
    def diag(p: float) -> Matrix:
        return Matrix(eq, ids, ((1,0),(0,p)), unit)
    for pivot, reason in ((0.0,"singular"), (1e-12,"threshold"),
                          (math.nextafter(1e-12,0),"threshold")):
        try:
            solve(diag(pivot), target)
        except ValueError as error:
            assert reason in str(error)
        else:
            raise AssertionError("expected pivot rejection")
    assert solve(diag(math.nextafter(1e-12,math.inf)), target)["relative_residual_inf"] == 0
    for tolerance in (0,-1,math.nan,math.inf):
        rejects(ValueError,solve,diag(1),target,tolerance)
    rejects(TypeError,solve,diag(1),target,True)
    rejects(TypeError,Vector,"AB",(1,2),target.unit)
    rejects(TypeError,Vector,eq,{1,2},target.unit)
    rejects(TypeError,Matrix,set(eq),ids,((1,2),(3,4)),unit)
    rejects(TypeError,Matrix,eq,ids,(b"12",b"34"),unit)
    rejects(ValueError,Matrix,eq,("A","A"),((1,2),(3,4)),unit)
    rejects(ValueError,Vector,eq,(math.inf,0),target.unit)
    rejects(ValueError,solve,Matrix(eq,ids,((1,2),(2,4)),unit),Vector(eq,(1,3),target.unit))
    # Rows are factors. A nonsymmetric matrix makes a transpose error visible.
    rows = [[2,3],[1,-1]]
    matrix = Matrix(eq, ids, rows, unit)
    rows[0][0] = 99
    result = solve(matrix, Vector(eq[::-1], (1,7), target.unit))
    assert result["solution"] == {"A":2, "B":1}
    assert result["residual"] == {"RATE":0,"CREDIT":0}


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_boundaries()
    result=assessment()
    for case in (result["financial_match"], result["zero_pivot_case"]):
        assert case["relative_residual_inf"] == 0
        assert tuple(case["residual"].values()) == (0, 0)
    close(result["financial_match"]["solution"]["BOND_A"],2)
    close(result["financial_match"]["solution"]["BOND_B"],1)
    close(result["financial_match"]["relative_residual_inf"],0)
    close(result["zero_pivot_case"]["solution"]["X"],1)
    close(result["zero_pivot_case"]["solution"]["Y"],1)
    a=Matrix(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    x=solve(a,Vector(("RATE","CREDIT"),(5,1),"standardized_exposure"))
    y=solve(a,Vector(("CREDIT","RATE"),(1,5),"standardized_exposure"))
    assert x["solution"]==y["solution"]
    rejects(ValueError,solve,a,Vector(("RATE","WRONG"),(5,1),"standardized_exposure"))
    rejects(ValueError,solve,Matrix(("E1","E2"),("X","Y"),((1,2),(2,4)),"standardized_sensitivity"),Vector(("E1","E2"),(3,6),"standardized_exposure"))
    rejects(ValueError,solve,Matrix(("E1",),("X","Y"),((1,2),),"standardized_sensitivity"),Vector(("E1",),(3,),"standardized_exposure"))
    rejects(ValueError,Matrix,("E1","E1"),("X","Y"),((1,2),(2,3)),"standardized_sensitivity")
    rejects(ValueError,Matrix,("E1",),("X",),((float("nan"),),),"standardized_sensitivity")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,solve,a,Vector(("RATE","CREDIT"),(5,1),"USD"))
    def system(rows: tuple[tuple[float,...],...], b: tuple[float,...]) -> Solution:
        labels=tuple(str(i) for i in range(len(rows)))
        return solve(Matrix(labels,labels,rows,"standardized_sensitivity"),Vector(labels,b,"standardized_exposure"))
    assert system(((1e308,1e308),(1e308,-1e308)),(1e308,0))["solution"]=={"0":.5,"1":.5}
    assert system(((1e308,),),(1e308,))["relative_residual_inf"]==0
    assert system(((3,),),(1,))["residual"]["0"]==2**-54
    rejects(ValueError,system,((1e308,),),(5e-324,))
    assert result["financial_match"]["runtime_certified"] is False
    print("PASS: Section 12.4 independent reference checks")

if __name__=="__main__":
    run()
