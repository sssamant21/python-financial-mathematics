"""Independent reference checks for Book 02 Section 13.2."""
from collections.abc import Callable
from itertools import permutations, product, combinations
import math
from section_13_02 import finite,checked_labels,pivot_basis,achieved,assessment

def rejects(exc: type[Exception],fn: Callable[..., object],*args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_grid() -> None:
    factors, names = ("R","C"), ("A","B","C")
    for flat in product((-1,0,1),repeat=6):
        u,v = flat[:3], flat[3:]
        result = pivot_basis((u,v),factors,names)
        independent = {(i,j) for i,j in combinations(range(3),2) if u[i]*v[j] != u[j]*v[i]}
        expected = 2 if independent else int(any(flat))
        assert result["rank"] == result["dimension"] == result["numerical_rank"] == expected
        chosen = [names.index(name) for name in result["basis_instruments"]]
        assert len(chosen) == expected
        if expected == 2:
            assert (chosen[0],chosen[1]) in independent
        elif expected == 1:
            assert u[chosen[0]] or v[chosen[0]]
        assert result["redundant_instruments"] == [name for i,name in enumerate(names) if i not in chosen]
    data = ((2,1,4),(1,-1,2))
    for order in permutations(range(3)):
        rows = tuple(tuple(row[i] for i in order) for row in data)
        ids = tuple(names[i] for i in order)
        basis = pivot_basis(rows,factors,ids)
        assert basis["rank"] == 2 and "B" in basis["basis_instruments"]
        for k in range(-10,11):
            t = k/2
            assert achieved(rows,factors,ids,{"A":2-2*t,"B":1,"C":t}) == {"R":5,"C":1}


def check_limits() -> None:
    f,n = ("R","C"), ("A","B")
    for small in (1e-14,1e-12,math.nextafter(1e-12,1)):
        r = pivot_basis(((1,0),(0,small)),f,n)
        assert r["rank"] == 2 and not r["redundant_instruments"]
        assert r["numerical_rank"] == (2 if small > 1e-12 else 1)
    assert pivot_basis(((1e308,1e308),(1e308,-1e308)),f,n)["rank"] == 2
    assert achieved(((1e308,1e308),),("R",),n,{"A":2,"B":-2}) == {"R":0}
    assert achieved(((1e-200,1e-200),),("R",),n,{"A":2e-124,"B":2e-124}) == {"R":5e-324}
    rejects(ValueError,achieved,((1e-200,),),("R",),("A",),{"A":1e-200})
    rejects(ValueError,achieved,((1e308,),),("R",),("A",),{"A":2})
    rejects(TypeError,pivot_basis,(b"12",b"34"),f,n)
    rejects(TypeError,checked_labels,set(n),"instruments")
    rejects(TypeError,checked_labels,"AB","instruments")


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_grid()
    check_limits()
    report=assessment()
    basis=report["basis"]
    assert basis["rank"]==2 and basis["dimension"]==2
    assert basis["basis_instruments"]==["BOND_A","BOND_B"]
    assert basis["redundant_instruments"]==["BOND_C"]
    assert report["allocation_one"]==report["allocation_two"]=={"RATE":5.0,"CREDIT":1.0}
    assert not basis["runtime_certified"]
    factors=("RATE","CREDIT")
    reordered=pivot_basis(((4,2,1),(2,1,-1)),factors,("BOND_C","BOND_A","BOND_B"))
    assert reordered["rank"]==2
    assert pivot_basis(((1,2),(2,4)),factors,("A","B"))["rank"]==1
    assert pivot_basis(((0,0),(0,0)),factors,("A","B"))["rank"]==0
    assert pivot_basis(((1,0),(0,1)),factors,("A","B"))["rank"]==2
    rejects(ValueError,checked_labels,("A","A"),"instruments")
    rejects(ValueError,pivot_basis,((1,2),(3,)),factors,("A","B"))
    rejects(ValueError,achieved,((1,0),(0,1)),factors,("A","B"),{"A":1,"WRONG":2})
    rejects(ValueError,pivot_basis,((1,0),(0,float("nan"))),factors,("A","B"))
    rejects(TypeError,finite,True,"value")
    print("PASS: Section 13.2 independent reference checks")

if __name__=="__main__":
    run()
