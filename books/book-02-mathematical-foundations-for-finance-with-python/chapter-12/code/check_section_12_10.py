"""Independent reference checks for Section 12.10 cumulative assessment."""
from collections.abc import Callable
from itertools import permutations, product
import math
from section_12_10 import finite,checked_labels,align,gaussian_solve,condition_inf,assess,assessment

def close(actual: float,expected: float,rel: float=1e-8,abs_tol: float=1e-8) -> None:
    assert math.isclose(actual,expected,rel_tol=rel,abs_tol=abs_tol),(actual,expected)

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_decisions() -> None:
    eq, ids = ("RATE","CREDIT"), ("X","Y")
    rows = ((3,0),(0,1))
    # The nearest float to 1/3 leaves a small positive residual.
    edge = 2**-54
    for cap in (3.0, math.nextafter(3.0,0)):
        for limit in (edge, math.nextafter(edge,0)):
            r = assess(rows,eq,ids,eq,(1,1),eq,(limit,0),cap)
            assert r["residual"] == {"RATE":edge, "CREDIT":0}
            assert r["factor_pass"] == {"RATE":limit == edge,"CREDIT":True}
            assert r["condition_pass"] == (cap == 3)
            assert r["condition_limit"] == cap
            assert r["factor_tolerances"] == {"RATE":limit,"CREDIT":0}
            assert (r["decision"] == "ACCEPT") == (cap == 3 and limit == edge)
    rejects(TypeError,checked_labels,"XY","ids")
    rejects(TypeError,align,ids,{1,2},ids)
    rejects(TypeError,gaussian_solve,(b"12",b"34"),(1,2))
    rejects(TypeError,gaussian_solve,rows,{1,2})
    rejects(TypeError,assess,rows,set(eq),ids,eq,(1,1),eq,(0,0))
    rejects(ValueError,assess,rows,eq,ids,eq,(1,1),eq,(0,0),math.nan)
    # Nonsymmetric system requires a row swap in its original ordering.
    data = ((0,2),(1,3))
    orders = tuple(permutations(range(2)))
    for fi,ii,bi,ti in product(orders, repeat=4):
        m = tuple(tuple(data[i][j] for j in ii) for i in fi)
        result = assess(m, tuple(eq[i] for i in fi), tuple(ids[i] for i in ii),
                        tuple(eq[i] for i in bi), tuple((2,5)[i] for i in bi),
                        tuple(eq[i] for i in ti), tuple((0.15,0.1)[i] for i in ti))
        assert result["target"] == {"RATE":2,"CREDIT":5}
        assert result["positions"] == {"X":2,"Y":1}
        assert result["factor_tolerances"] == {"RATE":0.15,"CREDIT":0.1}
        assert result["condition_number_inf"] == 10
        assert result["decision"] == "ACCEPT"


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_decisions()
    a=((2,1),(1,-1))
    report=assessment()
    ref=report["reference"]
    assert ref["decision"]=="ACCEPT"
    close(ref["positions"]["BOND_A"],2)
    close(ref["positions"]["BOND_B"],1)
    close(ref["condition_number_inf"],3)
    assert all(abs(v)<1e-10 for v in ref["residual"].values())
    fragile=report["fragile"]
    assert fragile["decision"]=="REJECT"
    assert fragile["reason"]=="condition_guardrail_exceeded"
    close(fragile["condition_number_inf"],40004.0001)
    assert not ref["runtime_certified"]
    assert align(("CREDIT","RATE"),(1,5),("RATE","CREDIT"))==(5.0,1.0)
    assert gaussian_solve(((0,1),(2,3)),(1,5))==(1.0,1.0)
    close(condition_inf(a),3)
    reordered=assess(a,("RATE","CREDIT"),("BOND_A","BOND_B"),
                     ("RATE","CREDIT"),(5,1),("RATE","CREDIT"),(0.15,0.10))
    assert reordered==ref
    rejects(ValueError,gaussian_solve,((1,2),(2,4)),(3,6))
    rejects(ValueError,assess,a,("RATE","CREDIT"),("BOND_A","BOND_B"),
            ("RATE","WRONG"),(5,1),("RATE","CREDIT"),(0.15,0.10))
    rejects(ValueError,assess,a,("RATE","CREDIT"),("BOND_A","BOND_B"),
            ("RATE","CREDIT"),(5,1),("RATE","CREDIT"),(-0.15,0.10))
    rejects(ValueError,checked_labels,("RATE","RATE"),"factors")
    rejects(ValueError,gaussian_solve,((1,2),(3,)),(1,2))
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    print("PASS: Section 12.10 independent reference checks")

if __name__=="__main__":
    run()
