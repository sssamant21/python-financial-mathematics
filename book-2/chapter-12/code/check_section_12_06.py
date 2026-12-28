"""Independent reference checks for Book 02 Section 12.6."""
from collections.abc import Callable
import math
from section_12_06 import Rows,Matrix2,Vector2,finite,determinant,inverse,solve_exposures,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_contract() -> None:
    eq, ids = ("RATE","CREDIT"), ("A","B")
    unit = "standardized_sensitivity"
    rows = [[1,2],[0,1]]
    a = Matrix2(eq,ids,rows,unit)
    rows[0][0] = 9
    inv = inverse(a)
    assert inv.rows == ((1,-2),(0,1))
    assert (inv.row_labels,inv.column_labels) == (ids,eq)
    assert inv.unit == "inverse_standardized_sensitivity" and inverse(inv) == a
    assert inverse(Matrix2(eq,ids,rows,"dimensionless")).unit == "dimensionless"
    rejects(ValueError,inverse,Matrix2(eq,ids,rows,"USD"))
    rejects(TypeError,Matrix2,set(eq),ids,rows,unit)
    rejects(TypeError,Matrix2,eq,"AB",rows,unit)
    rejects(TypeError,Matrix2,eq,ids,(b"12",b"34"),unit)
    rejects(TypeError,Vector2,eq,{1,2},"standardized_exposure")
    rejects(ValueError,Vector2,eq,(1,math.inf),"standardized_exposure")
    target = Vector2(eq,(1,0.5),"standardized_exposure")
    edge = Matrix2(eq,ids,((1,0),(0,0.5)),unit)
    assert determinant(edge) == 0.5
    for tol in (0.5,math.nextafter(0.5,1),0,-1,1,math.nan,math.inf):
        rejects(ValueError,inverse,edge,tol)
        rejects(ValueError,solve_exposures,edge,target,tol)
    below = math.nextafter(0.5,0)
    assert inverse(edge,below).rows == ((1,0),(0,2))
    assert solve_exposures(edge,target,below)["quantities"] == {"A":1,"B":1}
    rejects(ValueError,solve_exposures,Matrix2(eq,ids,((1,2),(2,4)),unit),target)
    rejects(TypeError,solve_exposures,edge,target,True)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_contract()
    report=assessment()
    close(report["determinant"],-3)
    for row,expected in zip(report["inverse"],((1/3,1/3),(1/3,-2/3))):
        for actual,want in zip(row,expected):
            close(actual,want)
    a=Matrix2(("RATE","CREDIT"),("BOND_A","BOND_B"),
              ((2,1),(1,-1)),"standardized_sensitivity")
    inv=inverse(a)
    for left,right in ((a.rows,inv.rows),(inv.rows,a.rows)):
        for i in range(2):
            for j in range(2):
                close(sum(left[i][k]*right[k][j] for k in range(2)),1 if i==j else 0)
    result=report["exposure_match"]
    close(result["quantities"]["BOND_A"],2)
    close(result["quantities"]["BOND_B"],1)
    for residual in result["residual"].values():
        close(residual,0)
    reordered=solve_exposures(a,Vector2(("RATE","CREDIT"),(5,1),"standardized_exposure"))
    assert reordered["quantities"]==result["quantities"]
    singular=Matrix2(("R","C"),("A","B"),((1,2),(2,4)),"standardized_sensitivity")
    close(determinant(singular),0)
    rejects(ValueError,inverse,singular)
    rejects(ValueError,solve_exposures,a,Vector2(("RATE","WRONG"),(5,1),"standardized_exposure"))
    rejects(ValueError,solve_exposures,a,Vector2(("RATE","CREDIT"),(5,1),"USD"))
    rejects(ValueError,Matrix2,("RATE","RATE"),("A","B"),((1,2),(3,4)),"standardized_sensitivity")
    rejects(ValueError,Matrix2,("RATE","CREDIT"),("A","B"),((1,2),(3,)),"standardized_sensitivity")
    rejects(ValueError,Matrix2,("RATE","CREDIT"),("A","B"),((1,float("nan")),(3,4)),"standardized_sensitivity")
    rejects(TypeError,finite,True,"entry")
    def matrix(rows: Rows) -> Matrix2:
        return Matrix2(("E1","E2"),("X","Y"),rows,"standardized_sensitivity")
    assert determinant(matrix(((1e308,1e308),(1e308,1e308))))==0
    rejects(ValueError,determinant,matrix(((1e-200,0),(0,1e-200))))
    rejects(ValueError,inverse,matrix(((1e308,1e-308),(0,1e308))))
    assert solve_exposures(matrix(((5e-324,0),(0,5e-324))),Vector2(("E1","E2"),(5e-324,5e-324),"standardized_exposure"))["quantities"]=={"X":1.,"Y":1.}
    assert solve_exposures(matrix(((3,0),(0,3))),Vector2(("E1","E2"),(1,1),"standardized_exposure"))["residual"]=={"E1":2**-54,"E2":2**-54}
    rejects(ValueError,solve_exposures,matrix(((1e308,0),(0,1e308))),Vector2(("E1","E2"),(5e-324,0),"standardized_exposure"))
    assert result["runtime_certified"] is False
    print("PASS: Section 12.6 independent reference checks")

if __name__=="__main__":
    run()
