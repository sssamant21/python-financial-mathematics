"""Independent reference checks for Book 02 Section 13.3."""
from collections.abc import Callable
from fractions import Fraction
from itertools import combinations, product
from section_13_03 import attainable
import math
from section_13_03 import finite,labels,analyze,achieved,assessment

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    check_grid()
    result=assessment()
    spaces=result["spaces"]
    assert spaces["rank"]==2 and spaces["nullity"]==1
    assert spaces["column_space_basis_instruments"]==["BOND_A","BOND_B"]
    z=spaces["null_space_basis"][0]
    assert math.isclose(z["BOND_A"],-2,abs_tol=1e-10)
    assert math.isclose(z["BOND_B"],0,abs_tol=1e-10)
    assert math.isclose(z["BOND_C"],1,abs_tol=1e-10)
    factors=("RATE","CREDIT")
    instruments=("BOND_A","BOND_B","BOND_C")
    matrix=((2,1,4),(1,-1,2))
    assert achieved(matrix,factors,instruments,z)=={"RATE":0.0,"CREDIT":0.0}
    assert result["allocation_one"]==result["allocation_two"]=={"RATE":5.0,"CREDIT":1.0}
    assert result["rank_one"]["rank"]==1 and result["rank_one"]["nullity"]==1
    assert analyze(((0,0),(0,0)),factors,("A","B"))["nullity"]==2
    assert analyze(((1,0),(0,1)),factors,("A","B"))["nullity"]==0
    rejects(ValueError,labels,("RATE","RATE"),"factors")
    rejects(ValueError,analyze,((1,2),(3,)),factors,("A","B"))
    rejects(ValueError,achieved,((1,0),(0,1)),factors,("A","B"),{"A":1,"WRONG":2})
    rejects(ValueError,analyze,((1,0),(0,float("nan"))),factors,("A","B"))
    rejects(TypeError,finite,True,"value")
    assert not spaces["runtime_certified"]
    assert result["attainable_3_6"] and not result["attainable_3_7"]
    print("PASS: Section 13.3 independent reference checks")


def check_grid() -> None:
    keys = ("RATE", "CREDIT")
    names = ("A", "B", "C")
    for data in product((-1, 0, 1), repeat=6):
        rows = (data[:3], data[3:])
        columns = list(zip(*rows))
        full = any(a*d != b*c for (a,b),(c,d) in combinations(columns, 2))
        rank = 2 if full else int(any(data))
        report = analyze(rows, keys, names)
        assert report["rank"] == rank
        basis = report["exact_null_space_basis"]
        assert len(basis) == report["nullity"] == 3-rank
        free = [name for name in names if name not in report["column_space_basis_instruments"]]
        assert len(free) == len(basis)
        for i, vector in enumerate(basis):
            assert [Fraction(vector[k]) for k in free] == [int(i == j) for j in range(len(free))]
            for row in rows:
                assert sum(x*Fraction(vector[k]) for x,k in zip(row,names)) == 0
        for u,v in product((-1,0,1), repeat=2):
            expected = full or (u,v) == (0,0) or (rank == 1 and all(a*v == b*u for a,b in columns))
            assert attainable(rows, keys, names, {"CREDIT":v, "RATE":u}) == expected

    pair = names[:2]
    small = ((1,0),(0,1e-14))
    report = analyze(small, keys, pair)
    assert report["nullity"] == 0 and report["numerical_nullity"] == 1
    assert analyze(small, keys, pair, 1e-15)["numerical_rank"] == 2
    assert analyze(((3,1),), ("X",), pair)["exact_null_space_basis"] == [{"A":"-1/3","B":"1"}]
    assert analyze(((1e308,1e308),(-1e308,1e308)), keys, pair)["rank"] == 2
    assert achieved(((1e308,1e308),), ("X",), pair, {"A":2,"B":-2}) == {"X":0}
    assert not attainable(((1,2),(2,4)), keys, pair, {"RATE":3,"CREDIT":math.nextafter(6,7)})
    rejects(ValueError, attainable, small, keys, pair, {"RATE":1})
    rejects(ValueError, attainable, small, keys, pair, {"RATE":1,"CREDIT":math.inf})
    rejects(TypeError, analyze, small, set(keys), pair)
    rejects(TypeError, analyze, small, keys, "AB")
    rejects(ValueError, analyze, small, keys, pair, 0)
    rejects(ValueError, analyze, ((5e-324,1),), ("X",), pair)
    rejects(ValueError, analyze, ((1e308,5e-324),), ("X",), pair)
    for t in range(-10,11):
        x = dict(zip(names, (2-t,1,t/2)))
        assert achieved(((2,1,4),(1,-1,2)), keys, names, x) == {"RATE":5,"CREDIT":1}


if __name__ == "__main__":
    run()
