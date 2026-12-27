"""Independent reference checks for Book 02 Section 13.6."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from section_13_05 import solve_one_column
from section_13_06 import finite,labels,solve_qr,assessment

def close(actual: float, expected: float) -> None:
    assert math.isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-10),(actual,expected)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object, **kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def grid() -> None:
    keys = ("R","C","L")
    names = ("A","B")
    b = (2,3,6)
    full = 0
    for data in product((-1,0,1),repeat=6):
        a = (data[:2],data[2:4],data[4:])
        u,v = data[::2],data[1::2]
        # The cross product spans the orthogonal complement for independent columns.
        normal = tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))
        if not any(normal):
            rejects(ValueError,solve_qr,keys,names,a,keys,b,1e-30)
            continue
        full += 1
        result = solve_qr(keys,names,a,keys,b)
        alpha = Fraction(sum(x*y for x,y in zip(normal,b)),sum(x*x for x in normal))
        for key,z in zip(keys,normal):
            close(result["residual_target_minus_achieved"][key],float(alpha*z))
        close(result["objective_half_squared_l2"],float(sum((alpha*z)**2 for z in normal)/2))
        assert result["scaled_stationarity"] < 1e-14
    assert full == 624
    for col in product((-1,0,1),repeat=3):
        if any(col):
            qr = solve_qr(keys,("A",),tuple((x,) for x in col),keys,b)
            direct = solve_one_column(keys,col,keys,b,keys,(0,0,0))
            close(qr["positions"]["A"],direct["position"])
            close(qr["objective_half_squared_l2"],direct["objective_half_squared_l2"])


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    grid()
    result=assessment()["reference"]
    close(result["positions"]["BOND_A"],7/3)
    close(result["positions"]["BOND_B"],10/3)
    close(result["achieved"]["LIQUIDITY"],17/3)
    close(result["residual_target_minus_achieved"]["RATE"],-1/3)
    close(result["residual_target_minus_achieved"]["CREDIT"],-1/3)
    close(result["residual_target_minus_achieved"]["LIQUIDITY"],1/3)
    close(result["objective_half_squared_l2"],1/6)
    for g in result["gradient"].values():
        close(g,0)
    assert not result["runtime_certified"]
    factors=("RATE","CREDIT","LIQUIDITY")
    reordered=solve_qr(factors,("BOND_B","BOND_A"),((0,1),(1,0),(1,1)),
                       factors,(2,3,6))
    close(reordered["positions"]["BOND_A"],7/3)
    close(reordered["positions"]["BOND_B"],10/3)
    exact=solve_qr(("RATE","CREDIT"),("A","B"),((1,0),(0,1)),
                   ("RATE","CREDIT"),(4,8))
    close(exact["positions"]["A"],4)
    close(exact["positions"]["B"],8)
    close(exact["objective_half_squared_l2"],0)
    rejects(ValueError,solve_qr,("RATE","CREDIT"),("A","B"),((1,1),(2,2)),
            ("RATE","CREDIT"),(3,6))
    rejects(ValueError,solve_qr,("RATE",),("A","B"),((1,2),),("RATE",),(3,))
    rejects(ValueError,solve_qr,("RATE","CREDIT"),("A","B"),((1,0),(0,1)),
            ("RATE","WRONG"),(3,6))
    rejects(ValueError,solve_qr,("RATE","CREDIT"),("A","B"),((1,0),(0,float("nan"))),
            ("RATE","CREDIT"),(3,6))
    rejects(ValueError,labels,("RATE","RATE"),"factors")
    rejects(TypeError,finite,True,"entry")
    k = ("X","Y")
    names = ("A","B")
    for d in (1e-14,1e-150,1e150):
        diag = solve_qr(k,names,((1,0),(0,d)),k,(1,d))
        assert diag["positions"] == {"A":1,"B":1}
    assert solve_qr(k,names,((0,1),(1,0)),k,(3,4))["positions"] == {"A":4,"B":3}
    near = ((1,1),(0,1e-14))
    rejects(ValueError,solve_qr,k,names,near,k,(2,1e-14))
    assert solve_qr(k,names,near,k,(2,1e-14),1e-15)["positions"] == {"A":1,"B":1}
    rejects(ValueError,solve_qr,k,names,((1,0),(0,1)),k,(1,2),0)
    rejects(ValueError,solve_qr,k,names,near,k,(1,2),unit="USD")
    rejects(TypeError,solve_qr,k,names,near,k,{1,2})
    rejects(ValueError,solve_qr,k,("A",),((1,),(0,)),k,(0,1e-200))
    large = solve_qr(k,("A",),((1,),(0,)),k,(0,1.5e154))
    assert large["objective_half_squared_l2"] == float(Fraction(1.5e154)**2/2)
    tiny = solve_qr(("X",),("A",),((1e-308,),),("X",),(1,))
    close(tiny["positions"]["A"],1e308)
    assert tiny["gradient_underflow"] == ["A"] and tiny["scaled_stationarity"] > 0
    print("PASS: Section 13.6 independent reference checks")

if __name__=="__main__":
    run()
